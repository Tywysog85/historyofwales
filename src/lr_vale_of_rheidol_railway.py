"""The Vale of Rheidol Railway, a ten-minute long read (story-vale-of-rheidol-railway.html,
/en/long-reads/vale-of-rheidol-railway, /cy/erthyglau/rheilffordd-cwm-rheidol). 22 December 2026, written for the
anniversary of the first passenger trains to Devil's Bridge on 22 December 1902.

The little line from Aberystwyth up the Rheidol valley to Pontarfynach: the lead mines and the reason for the line, the
Act of 6 August 1897, Szlumper and Pethick Brothers, the 1ft 11 3/4in gauge, the opening, the climb, the falls of the
Mynach, the lead and timber traffic and the harbour branch, the Cambrian (1913) and the Great Western (1923), the
engines Edward VII, Prince of Wales and Rheidol and the Swindon engines Nos 7, 8 and 9, British Rail's last steam line,
the sale of 1989, the Engine Shed museum (2024) and the line today. It repeats neither story-corris-railway,
story-mid-wales-railway nor story-lost-railway-stations (only linked).

Read for this page (no Wikipedia):
  Vale of Rheidol Railway, History (vor.wales/history): Act of 6 August 1897, main line and harbour branch, capital
    slow to raise, work from 1901 under Sir James Szlumper, Plynlimon & Hafan material and the engine renamed Rheidol,
    opened to the public 22 December 1902, the five first stations, lead ore and pit props, the electric scheme of 1912,
    the Cwm Rheidol mine closed in the Great War, goods and the harbour branch ended 1923, winter trains ended 1930,
    closed after summer 1939, British Railways 1948, BR's last steam railway until 1989, the trust.
  Vale of Rheidol Railway, Locomotives (vor.wales/locomotives): Nos 7 and 8 (Swindon 1923), No 9 (1924), the Davies &
    Metcalf engines No 1 Edward VII and No 2 Prince of Wales (GWR 1212, 1213), the 1213 'overhaul', 1212 scrapped 1932,
    renumbering 1948, names given 1955/6, weight, width, tractive effort, No 10 built at Pant in 1987.
  C. P. Gasquoine, The Story of the Cambrian (1922, Project Gutenberg 20074): Act of 6 August 1897, power to widen to
    standard gauge, Alfred Herbert chairman, goods August 1902 and passengers December, the Aberaeron Order of 1898
    (expired 1904), the 1913 amalgamation, 21 miles of Cambrian narrow gauge.
  Cadw listing 10706 (via British Listed Buildings): Devil's Bridge station, 1902, Grade II, listed 4 April 1989;
    Sir James and William Szlumper, Pethick Bros of Plymouth, A & J Main & Co; reached Devil's Bridge by July 1902.
  Great Little Trains of Wales, Vale of Rheidol (11 3/4 miles, an hour each way, climbs 700ft, the falls 4 minutes'
    walk); Britain Express (the stations and halts); Devil's Bridge Waterfalls, home and History pages (the bridges of
    the 11th century, 1753 and 1901, Thomas Johnes's lodge of 1790, the hotel of 1815, Wordsworth, 300ft falls).
  Hansard: written answers 10 April 1967 (Elystan Morgan, John Morris), 20 March 1989 (Geraint Howells, Michael
    Portillo), 12 June 1989 (John Marek, Portillo: £306,500).
  Nation.Cymru, 6 November 2026 (Brecon Mountain Railway joins the Vale of Rheidol; common management 1988-1996).
  RailAdvent, 21 March 2024, and Time Out, May 2024 (the Engine Shed museum).
  Statkraft, A history of the Rheidol hydropower scheme (Humpidge 1881, construction 1957-1964, Capel Blaen Rheidol).
Notes where sources differ:
  - Cambrian control: vor.wales says 1912; Gasquoine and Cadw give the amalgamation of 1913. The page says Cambrian
    directors ran it before 1913 and it was absorbed in 1913.
  - The Great Western: the grouping is often given as 1922; vor.wales, Cadw and Britain Express give 1923, used here.
  - Gauge: Gasquoine calls it two feet; the railway gives 1ft 11 3/4in, used here.
"""
_B, _W = "b", "w"  # same as refs.B, W (no import: refs imports this module)

_K = "lr-vor-"

_HIST = "https://vor.wales/history/"
_LOCO = "https://vor.wales/locomotives/"
_TT27 = "https://vor.wales/timetable-fares/"
_PLAN27 = "https://vor.wales/itineraries/"
_GASQ = "https://www.gutenberg.org/ebooks/20074"
_CADW = "https://britishlistedbuildings.co.uk/300010706-devils-bridge-station-pontarfynach"
_GLTW = "https://www.greatlittletrainsofwales.co.uk/en/railways/vale-of-rheidol"
_BEX = "https://www.britainexpress.com/wales/ceredigion/Vale-of-Rheidol-Railway.htm"
_DBF = "https://devilsbridgewaterfalls.co.uk/"
_DBFH = "https://devilsbridgewaterfalls.co.uk/devils-bridge-village/history/"
_H67 = "https://api.parliament.uk/historic-hansard/written-answers/1967/apr/10/vale-of-rheidol-line"
_H89M = "https://api.parliament.uk/historic-hansard/written-answers/1989/mar/20/vale-of-rheidol-narrow-gauge-railway"
_H89J = "https://api.parliament.uk/historic-hansard/written-answers/1989/jun/12/vale-of-rheidol-railway"
_NATION = "https://nation.cymru/culture/welsh-heritage-railways-are-reunited-after-almost-30-years/"
_RADV = "https://www.railadvent.co.uk/2024/03/exhibits-are-prepared-for-display-at-new-aberystwyth-museum.html"
_TOUT = "https://www.timeout.com/uk/news/a-brand-new-steam-train-museum-has-opened-in-wales-051524"
_STAT = "https://www.statkraft.co.uk/a-history-of-statkrafts-rheidol-hydropower-scheme/"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_HBY = ("House of Commons, Hansard (in my own words)", "Tŷ’r Cyffredin, Hansard (yn fy ngeiriau fy hun)")
_VOR = ("Vale of Rheidol Railway", "Rheilffordd Cwm Rheidol")

CITES = dict([
    _src("hist", "Vale of Rheidol Railway, History", "Rheilffordd Cwm Rheidol, Hanes", "History", *_VOR,
         "The line authorised by Act of Parliament on 6 August 1897, a main line to Devil’s Bridge and a harbour branch; capital slow to raise locally; work begun in 1901 under Sir James Szlumper; materials and an engine, renamed Rheidol, from the Plynlimon & Hafan Tramway; opened to the public on 22 December 1902 with stations at Aberystwyth, Llanbadarn, Capel Bangor, Nantyronen and Devil’s Bridge; lead ore carried to Aberystwyth for shipping, and timber, mainly pit props for the coal mines of the south; electric working from the Rheidol considered in 1912 and shelved; the Ystumtuen or Cwm Rheidol mine closed in the First World War; goods and the harbour branch ended in 1923; winter trains withdrawn in 1930; closed after the summer of 1939 for the war; British Railways from 1948; the last steam railway owned by British Rail until privatised in 1989; now owned by a charitable trust.",
         "Awdurdodwyd y lein gan Ddeddf Seneddol ar 6 Awst 1897, prif lein i Bontarfynach a changen i’r harbwr; araf oedd codi’r cyfalaf yn lleol; dechreuwyd y gwaith yn 1901 dan Syr James Szlumper; daeth deunyddiau ac injan, a ailenwyd yn Rheidol, o Dramffordd Plynlimon a’r Hafan; agorodd i’r cyhoedd ar 22 Rhagfyr 1902 gyda gorsafoedd yn Aberystwyth, Llanbadarn, Capel Bangor, Nantyronen a Phontarfynach; cariwyd mwyn plwm i Aberystwyth i’w gludo ar longau, a choed, propiau pyllau glo’r de yn bennaf; ystyriwyd trydan o afon Rheidol yn 1912 a’i roi o’r neilltu; caeodd gwaith Ystumtuen neu Gwm Rheidol yn y Rhyfel Byd Cyntaf; daeth y nwyddau a changen yr harbwr i ben yn 1923; tynnwyd trenau’r gaeaf yn 1930; caeodd wedi haf 1939 am y rhyfel; y Rheilffyrdd Prydeinig o 1948; y rheilffordd stêm olaf yn eiddo i British Rail hyd ei phreifateiddio yn 1989; bellach yn eiddo i ymddiriedolaeth elusennol.",
         _HIST),
    _src("loco", "Vale of Rheidol Railway, Locomotives", "Rheilffordd Cwm Rheidol, Locomotifau", "Our Locomotives", *_VOR,
         "No. 7 Owain Glyndŵr and No. 8 Llywelyn built by the Great Western at Swindon in 1923, No. 9 Prince of Wales in 1924, all 2-6-2 tanks; they replaced the Davies & Metcalf engines No. 1 Edward VII and No. 2 Prince of Wales, renumbered 1212 and 1213; the Board allowed only two new engines, so 1212 was kept as a spare until scrapped in 1932, while 1213 was scrapped and a new engine sent to Aberystwyth as an ‘overhauled’ 1213; British Railways renumbered it No. 9 in 1948; built for a 1ft 11¾in gauge, each weighs over 25 tons and is more than eight feet wide, with 10,510lb tractive effort, the most powerful of their gauge built for a British railway; unlined black from the late 1940s, repainted green and named in 1955/6; Owain Glyndŵr took the castle at Aberystwyth in 1404; No. 10, a diesel, was assembled at the Brecon Mountain Railway’s workshop at Pant in 1987.",
         "Adeiladwyd Rhif 7 Owain Glyndŵr a Rhif 8 Llywelyn gan y Great Western yn Swindon yn 1923, a Rhif 9 Prince of Wales yn 1924, pob un yn injan danc 2-6-2; daethant yn lle injans Davies & Metcalf, Rhif 1 Edward VII a Rhif 2 Prince of Wales, a ailrifwyd yn 1212 a 1213; dim ond dwy injan newydd a ganiataodd y Bwrdd, felly cadwyd 1212 wrth gefn nes ei sgrapio yn 1932, tra sgrapiwyd 1213 ac anfon injan newydd i Aberystwyth fel 1213 ‘wedi’i hailwampio’; rhoes y Rheilffyrdd Prydeinig Rif 9 iddi yn 1948; wedi’u hadeiladu ar gyfer lled 1 troedfedd 11¾ modfedd, mae pob un dros 25 tunnell ac yn fwy nag wyth troedfedd o led, gyda grym tynnu o 10,510 pwys, y mwyaf pwerus o’u lled a adeiladwyd i reilffordd ym Mhrydain; du plaen o ddiwedd y 1940au, eu peintio’n wyrdd a’u henwi yn 1955/6; cipiodd Owain Glyndŵr y castell yn Aberystwyth yn 1404; cydosodwyd Rhif 10, injan ddiesel, yng ngweithdy Rheilffordd Mynydd Brycheiniog ym Mhant yn 1987.",
         _LOCO),
    _src("gasq", "Gasquoine, The Story of the Cambrian (1922)", "Gasquoine, The Story of the Cambrian (1922)",
         "The Story of the Cambrian: A Biography of a Railway", "C. P. Gasquoine", "C. P. Gasquoine",
         "The Vale of Rheidol Light Railway, authorised by Act of 6 August 1897, with power to widen to standard gauge, ran just over a dozen miles from Aberystwyth to the gorge of Devil’s Bridge; its directors were later all drawn from the Cambrian board, with Alfred Herbert of Burway, South Croydon, as chairman; opened for goods in August 1902 and for passengers the following December; an Order of 1898 for an extension from Aberystwyth to Aberaeron was never attempted and expired in 1904; under the 1913 amalgamation its stock became Cambrian stock, giving the Cambrian, with the Welshpool and Llanfair line opened in 1903, twenty-one miles of narrow gauge.",
         "Awdurdodwyd Rheilffordd Ysgafn Cwm Rheidol gan Ddeddf 6 Awst 1897, gyda hawl i’w lledu i’r lled safonol, a rhedai ychydig dros ddwsin o filltiroedd o Aberystwyth i geunant Pontarfynach; yn ddiweddarach daeth ei chyfarwyddwyr i gyd o fwrdd y Cambrian, gydag Alfred Herbert o Burway, South Croydon, yn gadeirydd; agorodd i nwyddau ym mis Awst 1902 ac i deithwyr y mis Rhagfyr canlynol; ni cheisiwyd erioed estyniad o Aberystwyth i Aberaeron a ganiatawyd gan Orchymyn yn 1898, a daeth i ben yn 1904; dan uno 1913 aeth ei stoc yn stoc y Cambrian, gan roi i’r Cambrian, gyda lein y Trallwng a Llanfair a agorwyd yn 1903, un filltir ar hugain o lein gul.",
         _GASQ),
    _src("cadw", "Cadw listing 10706, Devil’s Bridge Station", "Rhestriad Cadw 10706, Gorsaf Pontarfynach",
         "Devil’s Bridge Station, Pontarfynach", "Cadw (listed building record, via British Listed Buildings)", "Cadw (cofnod adeilad rhestredig, drwy British Listed Buildings)",
         "A corrugated-iron station of 1902, reportedly lengthened in 1905, built for the Vale of Rheidol Light Railway Company formed in 1897; work began from Aberystwyth early in 1901 and reached Devil’s Bridge by July 1902; engineers Sir James and William Szlumper, contractors Pethick Bros of Plymouth, most buildings from A & J Main & Co. of London; opened to freight first and to regular passengers from December 1902; Cambrian 1913, Great Western 1923, British Railways 1948, sold 1989; Grade II, listed 4 April 1989, as the last station building of original type on any narrow-gauge railway in Wales.",
         "Gorsaf haearn rhychiog o 1902, a estynnwyd yn 1905 yn ôl yr hanes, i Gwmni Rheilffordd Ysgafn Cwm Rheidol a ffurfiwyd yn 1897; dechreuodd y gwaith o Aberystwyth yn gynnar yn 1901 a chyrraedd Pontarfynach erbyn Gorffennaf 1902; peirianwyr Syr James a William Szlumper, contractwyr Pethick Bros o Plymouth, y rhan fwyaf o’r adeiladau gan A & J Main & Co. o Lundain; agor i nwyddau’n gyntaf ac i deithwyr yn rheolaidd o Ragfyr 1902; Cambrian 1913, Great Western 1923, y Rheilffyrdd Prydeinig 1948, ei gwerthu 1989; Gradd II, rhestrwyd 4 Ebrill 1989, fel yr adeilad gorsaf olaf o’r math gwreiddiol ar unrhyw reilffordd gul yng Nghymru.",
         _CADW),
    _src("gltw", "Great Little Trains of Wales, Vale of Rheidol", "Trenau Bach Arbennig Cymru, Cwm Rheidol",
         "Vale of Rheidol Railway", "Great Little Trains of Wales", "Great Little Trains of Wales",
         "Opened in 1902 to carry lead ore, timber and passengers; the narrow gauge follows the contours with sharp curves and steep gradients; the journey of 11¾ miles takes about an hour each way, climbing 700ft (200m) from Aberystwyth to Devil’s Bridge; trains wait an hour at Devil’s Bridge; engines and carriages built for the line by the Great Western in the 1920s and 1930s; the falls are a 4-minute walk from the station.",
         "Agorwyd yn 1902 i gario mwyn plwm, coed a theithwyr; mae’r lein gul yn dilyn y tir gyda throeon tyn a llethrau serth; mae’r daith o 11¾ milltir yn cymryd tuag awr bob ffordd, gan ddringo 700 troedfedd (200m) o Aberystwyth i Bontarfynach; mae’r trenau’n aros awr ym Mhontarfynach; adeiladwyd yr injans a’r cerbydau i’r lein gan y Great Western yn y 1920au a’r 1930au; mae’r rhaeadrau 4 munud o gerdded o’r orsaf.",
         _GLTW),
    _src("tt27", "Vale of Rheidol Railway, 2027 timetable", "Rheilffordd Cwm Rheidol, amserlen 2027",
         "2027 Timetable", "Vale of Rheidol Railway", "Rheilffordd Cwm Rheidol",
         "For passengers returning on the same train, it departs Devil’s Bridge 45 minutes after arrival.",
         "I deithwyr sy’n dychwelyd ar yr un trên, mae’n gadael Pontarfynach 45 munud ar ôl cyrraedd.",
         _TT27),
    _src("plan27", "Vale of Rheidol Railway, Plan Your Day", "Rheilffordd Cwm Rheidol, cynllunio’r diwrnod",
         "Plan Your Day", "Vale of Rheidol Railway", "Rheilffordd Cwm Rheidol",
         "On a yellow timetable day the last train stops for only 30 minutes at Devil’s Bridge before it returns at 17:00.",
         "Ar ddiwrnod amserlen felen, dim ond 30 munud y mae’r trên olaf yn aros ym Mhontarfynach cyn dychwelyd am 17:00.",
         _PLAN27),
    _src("bex", "Britain Express, Vale of Rheidol Railway", "Britain Express, Rheilffordd Cwm Rheidol",
         "Vale of Rheidol Railway", "Britain Express", "Britain Express",
         "An Act of 1897 for a narrow-gauge light railway from the lead mines to Aberystwyth; work begun 1901; opened 22 December 1902; passenger service seasonal from 1930; stops today at Llanbadarn, Glanyrafon, Capel Bangor, Nantyronen, Aberffrwd, Rheidol Falls and Rhiwfron, a request stop.",
         "Deddf 1897 i reilffordd ysgafn gul o’r mwyngloddiau plwm i Aberystwyth; dechrau’r gwaith 1901; agor 22 Rhagfyr 1902; gwasanaeth tymhorol o 1930; arosfannau heddiw yn Llanbadarn, Glanyrafon, Capel Bangor, Nantyronen, Aberffrwd, Rheidol Falls a Rhiwfron, arhosfan ar gais.",
         _BEX),
    _src("dbf", "Devil’s Bridge Waterfalls", "Rhaeadrau Pontarfynach", "Devil’s Bridge Waterfalls",
         "Devil’s Bridge Waterfalls", "Rhaeadrau Pontarfynach",
         "The 300ft waterfalls, visited by many thousands since the 18th century; 220 slate steps down to the Punchbowl; Wordsworth wrote of the ‘Torrent at the Devil’s Bridge’.",
         "Y rhaeadrau 300 troedfedd, a welwyd gan filoedd lawer ers y 18fed ganrif; 220 o risiau llechi i lawr i’r Punchbowl; ysgrifennodd Wordsworth am y ‘Torrent at the Devil’s Bridge’.",
         _DBF),
    _src("dbfh", "Devil’s Bridge Waterfalls, History", "Rhaeadrau Pontarfynach, Hanes", "History of Devil’s Bridge",
         "Devil’s Bridge Waterfalls", "Rhaeadrau Pontarfynach",
         "A bridge recorded here from the 11th century; the lowest stone bridge thought to be built in the 12th century by the Cistercian monks of Strata Florida, 9 miles away; the second bridge built in 1753; iron railings in 1814; the top bridge in 1901; Thomas Johnes of Hafod built a hunting lodge here in 1790 and a hotel opened in 1815; early visitors came by coach from Aberystwyth; Wordsworth’s poem of 1824; Pontarfynach, the bridge on the Mynach, the monk.",
         "Cofnodir pont yma o’r 11eg ganrif; credir i’r bont garreg isaf gael ei chodi yn y 12fed ganrif gan fynachod Sistersaidd Ystrad Fflur, 9 milltir i ffwrdd; codwyd yr ail bont yn 1753; rheiliau haearn yn 1814; y bont uchaf yn 1901; cododd Thomas Johnes o’r Hafod borthdy hela yma yn 1790 ac agorodd gwesty yn 1815; deuai’r ymwelwyr cynnar mewn coets o Aberystwyth; cerdd Wordsworth yn 1824; Pontarfynach, y bont ar afon Mynach.",
         _DBFH),
    _src("h67", "Hansard, 10 April 1967", "Hansard, 10 Ebrill 1967", "Vale of Rheidol Line, HC Deb 10 April 1967, vol. 744, cc. 145–146W", *_HBY,
         "Elystan Morgan, Member for Cardiganshire, asked for an assurance that the Minister of Transport would not consent to the closure of the Vale of Rheidol railway; John Morris answered that she had received no closure proposal, and would study every consideration if one were made and objected to.",
         "Gofynnodd Elystan Morgan, Aelod dros Sir Aberteifi, am sicrwydd na fyddai’r Gweinidog Trafnidiaeth yn cydsynio i gau Rheilffordd Cwm Rheidol; atebodd John Morris nad oedd wedi derbyn cynnig i’w chau, ac yr ystyriai bob dim pe deuai cynnig a gwrthwynebiad iddo.",
         _H67),
    _src("h89m", "Hansard, 20 March 1989", "Hansard, 20 Mawrth 1989", "Vale of Rheidol Narrow Gauge Railway, HC Deb 20 March 1989, vol. 149, c. 402W", *_HBY,
         "Geraint Howells asked about the sale; Michael Portillo answered that British Rail proposed to sell the line to the Brecon Mountain Railway company, subject to the Secretary of State’s consent, and a decision would be announced as soon as possible.",
         "Holodd Geraint Howells am y gwerthu; atebodd Michael Portillo fod British Rail yn bwriadu gwerthu’r lein i gwmni Rheilffordd Mynydd Brycheiniog, gyda chydsyniad yr Ysgrifennydd Gwladol, ac y cyhoeddid penderfyniad cyn gynted â phosib.",
         _H89M),
    _src("h89j", "Hansard, 12 June 1989", "Hansard, 12 Mehefin 1989", "Vale of Rheidol Railway, HC Deb 12 June 1989, vol. 154, c. 337W", *_HBY,
         "John Marek asked the net price British Rail received for selling the Vale of Rheidol railway to the Brecon Mountain Railway Company; Michael Portillo answered £306,500.",
         "Gofynnodd John Marek pa bris net a gafodd British Rail am werthu Rheilffordd Cwm Rheidol i Gwmni Rheilffordd Mynydd Brycheiniog; atebodd Michael Portillo £306,500.",
         _H89J),
    _src("nation", "Nation.Cymru, 6 November 2026", "Nation.Cymru, 6 Tachwedd 2026", "Welsh heritage railways are reunited after almost 30 years",
         "Nation.Cymru", "Nation.Cymru",
         "The Brecon Mountain Railway is now part of the Vale of Rheidol Railway; the two were under common management from 1988 to 1996, with Tony Hills at Brecon and Peter Rampton at the Vale of Rheidol; Llŷr ap Iolo is chief executive; the Vale of Rheidol celebrates its 125th anniversary in 2027.",
         "Mae Rheilffordd Mynydd Brycheiniog bellach yn rhan o Reilffordd Cwm Rheidol; buont dan yr un rheolaeth o 1988 hyd 1996, gyda Tony Hills ym Mrycheiniog a Peter Rampton yng Nghwm Rheidol; Llŷr ap Iolo yw’r prif weithredwr; mae Cwm Rheidol yn dathlu ei phen-blwydd yn 125 oed yn 2027.",
         _NATION),
    _src("radv", "RailAdvent, 21 March 2024", "RailAdvent, 21 Mawrth 2024", "Exhibits are prepared for display at new Aberystwyth museum",
         "Mark Wilson, RailAdvent", "Mark Wilson, RailAdvent",
         "The museum, opening on 23 March 2024, is in the shed built for standard-gauge engines of the Cambrian lines, used by them from 1938 to 1968 and by the Vale of Rheidol’s narrow-gauge engines from 1968; exhibits include Fire Queen of 1848, one of the oldest narrow-gauge engines in the world, Dukedog No. 9017 back in its old shed, Palmerston of the Ffestiniog, which helped to build the Vale of Rheidol, and rolling stock saved by the late Peter Rampton.",
         "Mae’r amgueddfa, a agorai ar 23 Mawrth 2024, yn y sied a godwyd i injans lled safonol leiniau’r Cambrian, a ddefnyddiwyd ganddynt o 1938 hyd 1968 a chan injans cul Cwm Rheidol o 1968; ymhlith y pethau i’w gweld mae Fire Queen o 1848, un o’r injans cul hynaf yn y byd, Dukedog Rhif 9017 yn ôl yn ei hen sied, Palmerston o Ffestiniog, a helpodd i adeiladu Cwm Rheidol, a cherbydau a achubwyd gan y diweddar Peter Rampton.",
         _RADV),
    _src("tout", "Time Out, May 2024", "Time Out, Mai 2024", "A brand new steam train museum has opened in Wales", "Time Out", "Time Out",
         "The Engine Shed in Aberystwyth was officially opened on 3 May 2024: about 5,000 square feet in a converted engine shed of 1938.",
         "Agorwyd y Sied Injans yn Aberystwyth yn swyddogol ar 3 Mai 2024: tua 5,000 troedfedd sgwâr mewn sied injans o 1938.",
         _TOUT),
    _src("stat", "Statkraft, History of the Rheidol scheme", "Statkraft, Hanes cynllun Rheidol", "A history of Statkraft’s Rheidol Hydropower Scheme",
         "Statkraft UK", "Statkraft UK",
         "Professor Humpidge of the University College at Aberystwyth argued in 1881 that cheap electricity could be had from the waters of the Rheidol; work on the scheme began in 1957, with over 1,800 men at a cost of £10 million; Capel Blaen Rheidol, serving the valley since 1865, held its last service on 7 June 1961 and 29 graves were moved to Ponterwyd; the scheme was opened at Cwm Rheidol power station on 3 July 1964.",
         "Dadleuodd yr Athro Humpidge o’r Coleg Prifysgol yn Aberystwyth yn 1881 y gellid cael trydan rhad o ddyfroedd Rheidol; dechreuodd y gwaith ar y cynllun yn 1957, gyda thros 1,800 o ddynion a chost o £10 miliwn; cynhaliodd Capel Blaen Rheidol, a wasanaethai’r cwm ers 1865, ei oedfa olaf ar 7 Mehefin 1961 a symudwyd 29 o feddau i Bonterwyd; agorwyd y cynllun yng ngorsaf bŵer Cwm Rheidol ar 3 Gorffennaf 1964.",
         _STAT),
])

TITLE = "The Vale of Rheidol Railway"
TITLE_CY = "Rheilffordd Cwm Rheidol"

_SA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "vor-llywelyn": _f("Locomotive 8 'Llywelyn' at Aberystwyth, Vale of Rheidol Railway - geograph.org.uk - 7944294.jpg", "Rod Grealish", _SA2,
        "No. 8 Llywelyn at Aberystwyth, one of the three tank engines built at Swindon for the Vale of Rheidol in 1923 and 1924",
        "Rhif 8 Llywelyn yn Aberystwyth, un o’r tair injan danc a adeiladwyd yn Swindon i Gwm Rheidol yn 1923 a 1924", 800, 489),
    "vor-station": _f("Devil's Bridge Station, Vale of Rheidol Railway - geograph.org.uk - 772196.jpg", "OLU", _SA2,
        "Carriages at Devil’s Bridge station, the top of the line, where the timber and corrugated-iron building of 1902 still stands",
        "Cerbydau yng ngorsaf Pontarfynach, pen uchaf y lein, lle mae adeilad pren a haearn rhychiog 1902 yn dal i sefyll", 640, 480),
    "vor-climb": _f("Climbing to Devil's Bridge - geograph.org.uk - 772169.jpg", "OLU", _SA2,
        "A Vale of Rheidol train climbing high above the valley, about a mile from Devil’s Bridge",
        "Trên Cwm Rheidol yn dringo’n uchel uwchben y cwm, tua milltir o Bontarfynach", 640, 480),
}


def c(*k):
    return "[[cite:" + ",".join(_K + x for x in k) + "]]"


P_EN = [
    "On Monday 22 December 1902 the first passenger train climbed out of Aberystwyth, along the river Rheidol and up the side of its valley, to Devil’s Bridge. The line had been built for the lead mines of the hills, and it had carried ore since the summer. That winter it opened to everyone." + c("hist", "gasq") + " More than a hundred and twenty years later the trains still run, behind steam engines built for this line in the 1920s, and the climb is the same: 11¾ miles, about an hour each way, and 700 feet (200 metres) up from the sea to the gorge of the Mynach." + c("gltw"),
    "This is the story of that little railway: the mines that called for it, the men who built it, the engines named for Welsh princes, and the line that outlived every other steam railway owned by British Rail." + c("hist"),
    "|| Opened | Goods in August 1902; passengers on 22 December 1902 (recorded)" + c("gasq", "hist"),
    "|| Route | Aberystwyth to Devil’s Bridge (Pontarfynach), 11¾ miles, climbing 700 feet (recorded)" + c("gltw"),
    "|| Gauge | 1 ft 11¾ in (recorded)" + c("loco"),
    "|| Owners | Vale of Rheidol Light Railway Company; Cambrian 1913; Great Western 1923; British Railways 1948; sold 1989 (recorded)" + c("cadw"),
    "|| Engines | No. 7 Owain Glyndŵr, No. 8 Llywelyn, No. 9 Prince of Wales, built at Swindon in 1923 and 1924 (recorded)" + c("loco"),
    "## Lead in the Hills",
    "The hills east of Aberystwyth are old mining country. Silver and lead were dug here for centuries, from Cwmystwyth to the slopes of Pumlumon, and the miners of the Rheidol valley were still at work at the end of the nineteenth century. Their trouble was the road. The mines were producing ore, but there was no way to carry it in quantity down the valley to the harbour at Aberystwyth, where ships waited to take it away." + c("hist"),
    "-> story-silver-and-lead.html | Silver in the Hills",
    "-> place-cwmystwyth.html | The Cwmystwyth Mines",
    "The same road carried visitors. Since the eighteenth century travellers had made their way up to Devil’s Bridge to see the falls of the Mynach, and the early visitors went by coach from Aberystwyth." + c("dbf", "dbfh") + " A railway up the valley would serve them both: the ore and the timber coming down, the visitors going up.",
    "## The Act of 1897",
    "On 6 August 1897 Parliament passed the Act for the Vale of Rheidol Light Railway. It allowed two lines: a main line from Aberystwyth up the valley to Devil’s Bridge, and a short branch to the harbour, where ore could be loaded straight onto ships." + c("hist") + " The company was given power to widen the line one day to the standard gauge of 4 ft 8½ in, but it was built narrow, to a gauge of 1 ft 11¾ in." + c("gasq", "loco") + " A narrow line could hug the hillside, swing round sharp curves and climb where a main line could never go." + c("gltw"),
    "The company had bigger plans still. In 1898 a further Order allowed an extension south along the coast from Aberystwyth to Aberaeron, as a separate undertaking with its own capital. It was never begun, and the powers ran out in 1904." + c("gasq"),
    "Money was slow to come. The capital had to be raised locally, and it took four years before work could start." + c("hist"),
    "-> town-aberystwyth.html | Aberystwyth",
    "## Building the Line, 1901 to 1902",
    "Work began from Aberystwyth early in 1901. The engineers were Sir James Szlumper and William Szlumper, and the contractors were Pethick Brothers of Plymouth. Most of the station buildings came ready to put up from A & J Main & Co. of London." + c("cadw", "hist") + " The navvies cut the ledge along the valley side mile by mile, and by July 1902 the rails had reached Devil’s Bridge." + c("cadw"),
    "Some of the materials came from a railway that had failed. The Plynlimon & Hafan Tramway, a few miles to the north, had closed, and its rails and other parts were taken for the new line. So was its engine, a little tank engine, which was renamed Rheidol." + c("hist") + " Another engine with a long Welsh story helped in the building: Palmerston, from the Ffestiniog Railway, worked for the builders of the Vale of Rheidol." + c("radv"),
    "-> story-corris-railway.html | The Corris Railway",
    "Goods trains began to run in August 1902, carrying lead ore down the valley before the stations were ready for passengers." + c("gasq"),
    "## The First Trains, December 1902",
    "The line opened to the public on 22 December 1902. There were five stations at first: Aberystwyth, Llanbadarn, Capel Bangor, Nantyronen and Devil’s Bridge." + c("hist") + " Two new tank engines from Davies & Metcalf worked the trains. No. 1 was named Edward VII, for the new king, and No. 2 Prince of Wales." + c("loco"),
    "At the top of the line stood a station of timber and corrugated iron, four bays long, with a canopy over the platform and half-timbered gables at each end. It was lengthened in 1905. That building is still there. Cadw listed it at Grade II on 4 April 1989 as the last station building of its original type on any narrow-gauge railway in Wales." + c("cadw"),
    "!! vor-station",
    "The railway was soon part of Cardiganshire life. From the start it was built to carry passengers as well as lead ore and timber: for the people of Aberystwyth it was a way up into the hills, and for the visitors who came to the town by the main line it was the road to the falls." + c("gltw"),
    "## The Climb to Devil’s Bridge",
    "The first miles are easy, across the flat land beside the Rheidol past Llanbadarn and Glanyrafon to Capel Bangor. Then the valley narrows and the line begins to climb, clinging to the southern slope above the river. It twists in and out of every side valley, through woods and round rock faces, past Nantyronen, Aberffrwd, Rheidol Falls and Rhiwfron, where the train still stops only on request." + c("bex", "gltw"),
    "The engine works hard all the way. In under twelve miles the train climbs about 700 feet, on sharp curves and steep gradients, and the passengers look down from the carriages onto the river far below." + c("gltw"),
    "!! vor-climb",
    "## Devil’s Bridge and the Falls of the Mynach",
    "The line ends at Devil’s Bridge (Pontarfynach), whose Welsh name means the bridge on the Mynach, the monk’s river. Here the river Mynach plunges down a narrow gorge to meet the Rheidol, and the falls drop 300 feet." + c("dbf", "dbfh"),
    "Three bridges cross the gorge, one on top of another. A bridge is recorded here from the eleventh century. The lowest stone bridge is thought to have been built in the twelfth century by the Cistercian monks of Strata Florida, nine miles away. The second was built over it in 1753, for carts on the road; iron railings were added in 1814; and the top bridge, the road bridge used today, was built in 1901, while the railway was being made." + c("dbfh"),
    "Visitors came long before the trains. Thomas Johnes of Hafod built a hunting lodge here in 1790, and a hotel opened in 1815 for the travellers who came to see the falls. William Wordsworth wrote a poem on the torrent at Devil’s Bridge, dated 1824." + c("dbfh", "dbf") + " When the railway opened in 1902, a day trip that had needed a coach and a long road became an hour on the train. The station is a four-minute walk from the falls, and 220 slate steps lead down into the gorge to the Punchbowl." + c("gltw", "dbf"),
    "-> story-hafod-uchtryd.html | Hafod Uchtryd",
    "-> person-thomas-johnes.html | Thomas Johnes of Hafod",
    "## Timber, Lead and the Harbour",
    "In its early years the line earned its keep from the hills. Lead ore came down from the mines and was carried to Aberystwyth to be loaded onto ships. Timber came down too, mostly pit props for the coal mines of south Wales." + c("hist"),
    "There were bold ideas. In 1912 the company looked at working the line by electricity, made from the waters of the Rheidol itself. The plan was put aside." + c("hist") + " The idea was not new: as early as 1881 Professor Humpidge of the University College at Aberystwyth had argued that cheap electricity could be had from the Rheidol." + c("stat"),
    "But the lead was running out. The Ystumtuen or Cwm Rheidol lead mine closed during the First World War. After the war the goods traffic dwindled, and in 1923 goods trains stopped altogether and the harbour branch closed." + c("hist") + " From then on the Vale of Rheidol was a passenger railway." + c("gltw"),
    "## The Cambrian and the Great Western",
    "The little company did not stay alone for long. Its directors came more and more from the board of the Cambrian Railways, the company whose main line reached Aberystwyth, with Alfred Herbert of Burway, South Croydon, as chairman. Under the amalgamation of 1913 the Vale of Rheidol became part of the Cambrian. Together with the Welshpool and Llanfair line, opened in 1903, it gave the Cambrian twenty-one miles of narrow-gauge railway." + c("gasq", "cadw"),
    "-> story-mid-wales-railway.html | The Railways of Mid Wales",
    "In 1923 the Cambrian itself was taken into the Great Western Railway." + c("hist", "cadw") + " The engineers at Swindon looked at the tired engines at Aberystwyth and drew up something better: three new tank engines, based on the Davies & Metcalf design but bigger and stronger. The Great Western Board would pay for only two." + c("loco"),
    "What happened next is one of the best stories of any Welsh railway. Nos. 7 and 8 were built at Swindon in 1923 to replace the old No. 1 Edward VII and No. 2 Prince of Wales, which by then carried the Great Western numbers 1212 and 1213. Both old engines were sent away, officially for heavy overhaul. No. 1212 came back and served as a spare until it was scrapped in 1932. No. 1213 was quietly broken up, and in 1924 a brand-new engine, almost the same as Nos. 7 and 8, arrived at Aberystwyth carrying the number 1213, as though it were the old engine after a heavy overhaul. The Board and the accountants had their two engines on paper; the valley had three." + c("loco"),
    "The Great Western also built new carriages for the line between 1923 and 1938, and many still run today." + c("hist") + " It shaped the railway as a holiday line. Winter passenger trains were stopped in 1930, and after the summer of 1939 the line closed completely for the Second World War." + c("hist", "bex"),
    "## Owain Glyndŵr, Llywelyn and the Prince of Wales",
    "When the railways were nationalised in 1948, the Vale of Rheidol passed to British Railways. The new owners renumbered the disguised 1213 as No. 9, so that the three sisters ran as Nos. 7, 8 and 9." + c("hist", "loco"),
    "They are big engines for so narrow a track. Each weighs over 25 tons and is more than eight feet wide, and with a tractive effort of 10,510 lb they are the most powerful engines of their gauge ever built for a British railway." + c("loco"),
    "For years they ran in plain black. Then in 1955 and 1956 they were painted green and given names: No. 7 Owain Glyndŵr, No. 8 Llywelyn and No. 9 Prince of Wales. The names were chosen for Aberystwyth. Owain Glyndŵr took the castle at Aberystwyth in 1404; Llywelyn the Great is linked with the old castle of Llanbadarn, close to the line; and the title Prince of Wales carried on the name of the line’s first No. 2." + c("loco"),
    "!! vor-llywelyn",
    "-> person-owain-glyndwr.html | Owain Glyndŵr",
    "-> person-llywelyn-fawr.html | Llywelyn the Great",
    "-> place-aberystwyth-castle.html | Aberystwyth Castle",
    "## British Rail’s Last Steam",
    "In the 1960s many of the railways of mid Wales were closed, and the future of the little line was raised in Parliament. On 10 April 1967 Elystan Morgan, Member of Parliament for Cardiganshire, asked the Minister of Transport for an assurance that she would not consent to the closure of the Vale of Rheidol railway. John Morris answered for her that no proposal to close it had been received, and that any such proposal would be weighed with care." + c("h67"),
    "-> story-lost-railway-stations.html | The Lost Railway Stations of Wales",
    "The line was not closed. In 1968 its engines moved into the old engine shed beside the main-line station at Aberystwyth, built in 1938 for the standard-gauge engines of the Cambrian lines." + c("radv") + " Through the threats of closure the Vale of Rheidol carried on with its three Swindon engines, and it became the last steam railway owned by British Rail, until it was sold in 1989." + c("hist"),
    "The valley around it was changing too. Professor Humpidge’s idea of 1881 came true at last. Work on the Rheidol hydro-electric scheme began in 1957, with more than 1,800 men and a cost of £10 million, and a great dam was raised at Nant-y-moch on Pumlumon. Capel Blaen Rheidol, which had served the head of the valley since 1865, held its last service on 7 June 1961, and twenty-nine graves were moved to the cemetery at Ponterwyd. The scheme was opened at Cwm Rheidol power station on 3 July 1964." + c("stat"),
    "-> place-nant-y-moch.html | Nant-y-moch and the Rheidol Scheme",
    "## The Sale of 1989",
    "In 1989 British Rail decided to sell. On 20 March, answering Geraint Howells, Member for Ceredigion and Pembroke North, the minister Michael Portillo said that British Rail proposed to sell the line to the Brecon Mountain Railway company, subject to the Secretary of State’s consent." + c("h89m") + " On 12 June he told John Marek, Member for Wrexham, that the price paid to British Rail was £306,500." + c("h89j"),
    "The Brecon Mountain Railway at Pant, above Merthyr Tydfil, was run by Tony Hills, and its workshop had already made a diesel engine for the Rheidol, No. 10, assembled in 1987." + c("loco") + " From 1988 to 1996 the two railways were run together, with Tony Hills at Brecon and Peter Rampton at the Vale of Rheidol. Then they went their own ways." + c("nation") + " The Vale of Rheidol passed to a charitable trust, which has rebuilt engines, carriages and track." + c("hist"),
    "## The Engine Shed at Aberystwyth",
    "The late Peter Rampton saved engines and carriages for the Vale of Rheidol collection, and the trust has given them a home beside exhibits from across the world. The old engine shed of 1938 beside Aberystwyth station, home to the Rheidol engines since 1968, has become a museum. It opened on 23 March 2024 and was officially opened on 3 May 2024, in a space of about 5,000 square feet." + c("radv", "tout"),
    "Among them is Fire Queen, built in 1848 and one of the oldest narrow-gauge engines in the world. Palmerston of the Ffestiniog, which had helped to build the line, was shown there before its overhaul, and the Great Western Dukedog No. 9017 returned from the Bluebell Railway to the shed it had used more than sixty years before." + c("radv"),
    "## The Line Today",
    "Today the trains still leave Aberystwyth for Devil’s Bridge behind Owain Glyndŵr, Llywelyn and Prince of Wales, more than a hundred years after Swindon built them. They stop at the halts on the way, wait an hour at the top while the passengers walk down to the falls, and then run back down to the sea." + c("loco", "gltw") + " If you’re coming back on the same train in 2027, you have 45 minutes at Devil’s Bridge, or just 30 minutes on the last train on the yellow timetable." + c("tt27", "plan27"),
    "In November 2026 the story turned full circle. The Brecon Mountain Railway, which had bought the line from British Rail in 1989, became part of the Vale of Rheidol Railway, and Llŷr ap Iolo, its chief executive, leads both lines. The Vale of Rheidol will mark its 125th year in 2027." + c("nation"),
    "The Vale of Rheidol Railway was built for lead, and the lead is gone. Yet the line the Szlumpers laid out and Pethick Brothers cut along the hillside in 1901 and 1902 has carried the people of Aberystwyth and their visitors into the hills for more than a century, through two world wars, a string of owners and the end of steam everywhere else on British Rail. Its three Swindon engines carry the names of two princes of Wales and the title of a third, and its tin station at Devil’s Bridge still waits at the top of the climb, as it did on 22 December 1902.",
    "## Further Reading",
    "The railway’s own History and Locomotives pages tell the story of the line and of the Swindon engines, including the tale of No. 1213. C. P. Gasquoine’s The Story of the Cambrian (1922), free on Project Gutenberg, describes the Vale of Rheidol in the words of its own time. Cadw’s listing of Devil’s Bridge station gives the builders and the dates of the line, and the Devil’s Bridge Waterfalls history page tells the story of the three bridges. Hansard for 10 April 1967, 20 March 1989 and 12 June 1989 records the fight to keep the line and the price of its sale, and Statkraft’s history of the Rheidol scheme tells the story of Nant-y-moch and the valley above the railway.",
]

P_CY = [
    "Ddydd Llun 22 Rhagfyr 1902 dringodd y trên teithwyr cyntaf allan o Aberystwyth, ar hyd afon Rheidol ac i fyny ochr ei chwm, i Bontarfynach. Codwyd y lein i fwyngloddiau plwm y bryniau, ac roedd wedi cario mwyn ers yr haf. Y gaeaf hwnnw agorodd i bawb." + c("hist", "gasq") + " Fwy na chant ac ugain o flynyddoedd yn ddiweddarach mae’r trenau’n dal i redeg, y tu ôl i injans stêm a adeiladwyd i’r lein hon yn y 1920au, ac mae’r dringo yr un fath: 11¾ milltir, tuag awr bob ffordd, a 700 troedfedd (200 metr) i fyny o’r môr i geunant afon Mynach." + c("gltw"),
    "Dyma hanes y rheilffordd fach honno: y mwyngloddiau a alwodd amdani, y dynion a’i hadeiladodd, yr injans a enwyd ar ôl tywysogion Cymru, a’r lein a oroesodd bob rheilffordd stêm arall yn eiddo i British Rail." + c("hist"),
    "|| Agor | Nwyddau ym mis Awst 1902; teithwyr ar 22 Rhagfyr 1902 (cofnodwyd)" + c("gasq", "hist"),
    "|| Llwybr | Aberystwyth i Bontarfynach, 11¾ milltir, gan ddringo 700 troedfedd (cofnodwyd)" + c("gltw"),
    "|| Lled y cledrau | 1 troedfedd 11¾ modfedd (cofnodwyd)" + c("loco"),
    "|| Perchnogion | Cwmni Rheilffordd Ysgafn Cwm Rheidol; y Cambrian 1913; y Great Western 1923; y Rheilffyrdd Prydeinig 1948; ei gwerthu 1989 (cofnodwyd)" + c("cadw"),
    "|| Injans | Rhif 7 Owain Glyndŵr, Rhif 8 Llywelyn, Rhif 9 Prince of Wales, a adeiladwyd yn Swindon yn 1923 a 1924 (cofnodwyd)" + c("loco"),
    "## Plwm yn y Bryniau",
    "Hen wlad fwyngloddio yw’r bryniau i’r dwyrain o Aberystwyth. Bu cloddio am arian a phlwm yma ers canrifoedd, o Gwmystwyth i lethrau Pumlumon, ac roedd mwynwyr Cwm Rheidol wrth eu gwaith o hyd ar ddiwedd y bedwaredd ganrif ar bymtheg. Y ffordd oedd eu trafferth. Roedd y gweithfeydd yn codi mwyn, ond nid oedd modd ei gario mewn llwythi mawr i lawr y cwm i’r harbwr yn Aberystwyth, lle disgwyliai’r llongau amdano." + c("hist"),
    "-> story-silver-and-lead.html | Arian yn y Bryniau",
    "-> place-cwmystwyth.html | Mwynfeydd Cwmystwyth",
    "Ar yr un ffordd teithiai ymwelwyr. Ers y ddeunawfed ganrif deuai teithwyr i fyny i Bontarfynach i weld rhaeadrau’r Mynach, ac âi’r ymwelwyr cynnar mewn coets o Aberystwyth." + c("dbf", "dbfh") + " Byddai rheilffordd i fyny’r cwm yn gwasanaethu’r ddau: y mwyn a’r coed yn dod i lawr, a’r ymwelwyr yn mynd i fyny.",
    "## Deddf 1897",
    "Ar 6 Awst 1897 pasiodd y Senedd y Ddeddf ar gyfer Rheilffordd Ysgafn Cwm Rheidol. Caniatâi ddwy lein: prif lein o Aberystwyth i fyny’r cwm i Bontarfynach, a changen fer i’r harbwr, lle gellid llwytho’r mwyn yn syth i’r llongau." + c("hist") + " Cafodd y cwmni hawl i ledu’r lein un dydd i’r lled safonol o 4 troedfedd 8½ modfedd, ond fe’i codwyd yn gul, ar led o 1 troedfedd 11¾ modfedd." + c("gasq", "loco") + " Gallai lein gul lynu wrth ochr y bryn, troi’n dynn a dringo lle na allai prif lein fyth fynd." + c("gltw"),
    "Roedd gan y cwmni gynlluniau mwy fyth. Yn 1898 caniataodd Gorchymyn arall estyniad i’r de ar hyd yr arfordir o Aberystwyth i Aberaeron, fel menter ar wahân gyda’i chyfalaf ei hun. Ni ddechreuwyd arni erioed, a daeth yr hawliau i ben yn 1904." + c("gasq"),
    "Araf y daeth yr arian. Rhaid oedd codi’r cyfalaf yn lleol, a bu pedair blynedd cyn y gellid dechrau ar y gwaith." + c("hist"),
    "-> town-aberystwyth.html | Aberystwyth",
    "## Codi’r Lein, 1901 i 1902",
    "Dechreuodd y gwaith o Aberystwyth yn gynnar yn 1901. Y peirianwyr oedd Syr James Szlumper a William Szlumper, a’r contractwyr oedd Pethick Brothers o Plymouth. Daeth y rhan fwyaf o adeiladau’r gorsafoedd yn barod i’w codi gan A & J Main & Co. o Lundain." + c("cadw", "hist") + " Torrodd y nafis y silff ar hyd ochr y cwm filltir wrth filltir, ac erbyn Gorffennaf 1902 roedd y cledrau wedi cyrraedd Pontarfynach." + c("cadw"),
    "Daeth peth o’r deunydd o reilffordd a fethodd. Roedd Tramffordd Plynlimon a’r Hafan, ychydig filltiroedd i’r gogledd, wedi cau, a chymerwyd ei chledrau a rhannau eraill i’r lein newydd. Felly hefyd ei hinjan, injan danc fach a ailenwyd yn Rheidol." + c("hist") + " Helpodd injan arall â hanes Cymreig hir gyda’r adeiladu: bu Palmerston, o Reilffordd Ffestiniog, yn gweithio i adeiladwyr Cwm Rheidol." + c("radv"),
    "-> story-corris-railway.html | Rheilffordd Corris",
    "Dechreuodd y trenau nwyddau redeg ym mis Awst 1902, gan gario mwyn plwm i lawr y cwm cyn bod y gorsafoedd yn barod i deithwyr." + c("gasq"),
    "## Y Trenau Cyntaf, Rhagfyr 1902",
    "Agorodd y lein i’r cyhoedd ar 22 Rhagfyr 1902. Pum gorsaf oedd yno ar y dechrau: Aberystwyth, Llanbadarn, Capel Bangor, Nantyronen a Phontarfynach." + c("hist") + " Dwy injan danc newydd gan Davies & Metcalf a dynnai’r trenau. Enwyd Rhif 1 yn Edward VII, ar ôl y brenin newydd, a Rhif 2 yn Prince of Wales." + c("loco"),
    "Ym mhen y lein safai gorsaf o bren a haearn rhychiog, pedwar bae o hyd, gyda chanopi dros y platfform a thalcenni hanner-pren bob pen. Fe’i hestynnwyd yn 1905. Mae’r adeilad hwnnw yno o hyd. Rhestrodd Cadw ef yn Radd II ar 4 Ebrill 1989 fel yr adeilad gorsaf olaf o’i fath gwreiddiol ar unrhyw reilffordd gul yng Nghymru." + c("cadw"),
    "!! vor-station",
    "Daeth y rheilffordd yn rhan o fywyd Sir Aberteifi yn fuan. O’r dechrau fe’i codwyd i gario teithwyr yn ogystal â mwyn plwm a choed: i bobl Aberystwyth roedd yn ffordd i fyny i’r bryniau, ac i’r ymwelwyr a ddeuai i’r dref ar y brif lein hi oedd y ffordd at y rhaeadrau." + c("gltw"),
    "## Y Dringo i Bontarfynach",
    "Mae’r milltiroedd cyntaf yn hawdd, ar draws y tir gwastad wrth afon Rheidol heibio i Lanbadarn a Glanyrafon i Gapel Bangor. Yna mae’r cwm yn culhau a’r lein yn dechrau dringo, gan lynu wrth y llethr deheuol uwchben yr afon. Mae’n troelli i mewn ac allan o bob cwm bach, drwy goedydd a heibio i wynebau craig, heibio i Nantyronen, Aberffrwd, Rheidol Falls a Rhiwfron, lle mae’r trên yn dal i aros dim ond ar gais." + c("bex", "gltw"),
    "Mae’r injan yn gweithio’n galed yr holl ffordd. Mewn llai na deuddeng milltir mae’r trên yn dringo tua 700 troedfedd, ar droeon tyn a llethrau serth, ac mae’r teithwyr yn edrych i lawr o’r cerbydau ar yr afon ymhell islaw." + c("gltw"),
    "!! vor-climb",
    "## Pontarfynach a Rhaeadrau’r Mynach",
    "Mae’r lein yn gorffen ym Mhontarfynach, y bont ar afon Mynach. Yma mae afon Mynach yn plymio i lawr ceunant cul i gwrdd â Rheidol, ac mae’r rhaeadrau’n disgyn 300 troedfedd." + c("dbf", "dbfh"),
    "Mae tair pont yn croesi’r ceunant, y naill ar ben y llall. Cofnodir pont yma o’r unfed ganrif ar ddeg. Credir i’r bont garreg isaf gael ei chodi yn y ddeuddegfed ganrif gan fynachod Sistersaidd Ystrad Fflur, naw milltir i ffwrdd. Codwyd yr ail drosti yn 1753, i gertiau’r ffordd; ychwanegwyd rheiliau haearn yn 1814; a chodwyd y bont uchaf, pont y ffordd a ddefnyddir heddiw, yn 1901, tra oedd y rheilffordd yn cael ei hadeiladu." + c("dbfh"),
    "Daeth ymwelwyr ymhell cyn y trenau. Cododd Thomas Johnes o’r Hafod borthdy hela yma yn 1790, ac agorodd gwesty yn 1815 i’r teithwyr a ddeuai i weld y rhaeadrau. Ysgrifennodd William Wordsworth gerdd ar y llifeiriant ym Mhontarfynach, wedi’i dyddio 1824." + c("dbfh", "dbf") + " Pan agorodd y rheilffordd yn 1902, aeth taith diwrnod a fu’n galw am goets a ffordd hir yn awr ar y trên. Mae’r orsaf bedwar munud o gerdded o’r rhaeadrau, ac mae 220 o risiau llechi yn arwain i lawr i’r ceunant at y Punchbowl." + c("gltw", "dbf"),
    "-> story-hafod-uchtryd.html | Hafod Uchtryd",
    "-> person-thomas-johnes.html | Thomas Johnes o’r Hafod",
    "## Coed, Plwm a’r Harbwr",
    "Yn ei blynyddoedd cynnar enillai’r lein ei bara o’r bryniau. Deuai mwyn plwm i lawr o’r gweithfeydd a’i gario i Aberystwyth i’w lwytho ar longau. Deuai coed i lawr hefyd, propiau i byllau glo’r de yn bennaf." + c("hist"),
    "Roedd syniadau beiddgar. Yn 1912 ystyriodd y cwmni redeg y lein â thrydan, wedi’i wneud o ddyfroedd Rheidol ei hun. Rhoddwyd y cynllun o’r neilltu." + c("hist") + " Nid oedd y syniad yn newydd: mor gynnar ag 1881 roedd yr Athro Humpidge o’r Coleg Prifysgol yn Aberystwyth wedi dadlau y gellid cael trydan rhad o Reidol." + c("stat"),
    "Ond roedd y plwm yn darfod. Caeodd gwaith plwm Ystumtuen neu Gwm Rheidol yn ystod y Rhyfel Byd Cyntaf. Wedi’r rhyfel prinhaodd y nwyddau, ac yn 1923 daeth y trenau nwyddau i ben yn llwyr a chaeodd cangen yr harbwr." + c("hist") + " O hynny ymlaen rheilffordd i deithwyr oedd Cwm Rheidol." + c("gltw"),
    "## Y Cambrian a’r Great Western",
    "Ni fu’r cwmni bach ar ei ben ei hun yn hir. Deuai ei gyfarwyddwyr fwyfwy o fwrdd Rheilffyrdd y Cambrian, y cwmni yr oedd ei brif lein yn cyrraedd Aberystwyth, gydag Alfred Herbert o Burway, South Croydon, yn gadeirydd. Dan uno 1913 daeth Cwm Rheidol yn rhan o’r Cambrian. Gyda lein y Trallwng a Llanfair, a agorwyd yn 1903, rhoddai i’r Cambrian un filltir ar hugain o reilffordd gul." + c("gasq", "cadw"),
    "-> story-mid-wales-railway.html | Rheilffyrdd Canolbarth Cymru",
    "Yn 1923 cymerwyd y Cambrian ei hun i mewn i Reilffordd y Great Western." + c("hist", "cadw") + " Edrychodd peirianwyr Swindon ar yr injans blinedig yn Aberystwyth a chynllunio rhywbeth gwell: tair injan danc newydd, ar batrwm Davies & Metcalf ond yn fwy ac yn gryfach. Dim ond am ddwy y talai Bwrdd y Great Western." + c("loco"),
    "Mae’r hyn a ddigwyddodd nesaf yn un o straeon gorau unrhyw reilffordd yng Nghymru. Adeiladwyd Rhif 7 a Rhif 8 yn Swindon yn 1923 yn lle’r hen Rif 1 Edward VII a Rhif 2 Prince of Wales, a gariai erbyn hynny rifau’r Great Western, 1212 a 1213. Anfonwyd y ddwy hen injan i ffwrdd, yn swyddogol i’w hailwampio. Daeth Rhif 1212 yn ôl a gwasanaethu wrth gefn nes ei sgrapio yn 1932. Torrwyd Rhif 1213 yn ddistaw, ac yn 1924 cyrhaeddodd injan newydd sbon, bron yr un fath â Rhif 7 a Rhif 8, Aberystwyth yn cario’r rhif 1213, fel petai’n hen injan wedi’i hailwampio. Cafodd y Bwrdd a’r cyfrifwyr eu dwy injan ar bapur; cafodd y cwm dair." + c("loco"),
    "Adeiladodd y Great Western gerbydau newydd i’r lein hefyd rhwng 1923 a 1938, ac mae llawer yn dal i redeg heddiw." + c("hist") + " Lluniodd y rheilffordd yn lein gwyliau. Daeth trenau teithwyr y gaeaf i ben yn 1930, ac ar ôl haf 1939 caeodd y lein yn llwyr am yr Ail Ryfel Byd." + c("hist", "bex"),
    "## Owain Glyndŵr, Llywelyn a Thywysog Cymru",
    "Pan wladolwyd y rheilffyrdd yn 1948, aeth Cwm Rheidol i’r Rheilffyrdd Prydeinig. Rhoes y perchnogion newydd Rif 9 i’r 1213 cudd, fel bod y tair chwaer yn rhedeg fel Rhif 7, 8 a 9." + c("hist", "loco"),
    "Maent yn injans mawr i drac mor gul. Mae pob un dros 25 tunnell ac yn fwy nag wyth troedfedd o led, a chyda grym tynnu o 10,510 pwys hwy yw’r injans mwyaf pwerus o’u lled a adeiladwyd erioed i reilffordd ym Mhrydain." + c("loco"),
    "Am flynyddoedd rhedent mewn du plaen. Yna yn 1955 a 1956 cawsant eu peintio’n wyrdd a’u henwi: Rhif 7 Owain Glyndŵr, Rhif 8 Llywelyn a Rhif 9 Prince of Wales. Dewiswyd yr enwau ar gyfer Aberystwyth. Cipiodd Owain Glyndŵr y castell yn Aberystwyth yn 1404; mae Llywelyn Fawr yn gysylltiedig â hen gastell Llanbadarn, yn ymyl y lein; ac roedd teitl Tywysog Cymru yn cadw enw Rhif 2 cyntaf y lein." + c("loco"),
    "!! vor-llywelyn",
    "-> person-owain-glyndwr.html | Owain Glyndŵr",
    "-> person-llywelyn-fawr.html | Llywelyn Fawr",
    "-> place-aberystwyth-castle.html | Castell Aberystwyth",
    "## Stêm Olaf British Rail",
    "Yn y 1960au caewyd llawer o reilffyrdd canolbarth Cymru, a chodwyd dyfodol y lein fach yn y Senedd. Ar 10 Ebrill 1967 gofynnodd Elystan Morgan, Aelod Seneddol Sir Aberteifi, i’r Gweinidog Trafnidiaeth am sicrwydd na fyddai’n cydsynio i gau Rheilffordd Cwm Rheidol. Atebodd John Morris ar ei rhan na chafwyd cynnig i’w chau, ac y byddai unrhyw gynnig o’r fath yn cael ei bwyso’n ofalus." + c("h67"),
    "-> story-lost-railway-stations.html | Gorsafoedd Coll Cymru",
    "Ni chaewyd y lein. Yn 1968 symudodd ei hinjans i’r hen sied injans wrth orsaf y brif lein yn Aberystwyth, a godwyd yn 1938 i injans lled safonol leiniau’r Cambrian." + c("radv") + " Drwy’r bygythiadau i’w chau daliodd Cwm Rheidol ati gyda’i thair injan o Swindon, a daeth yn rheilffordd stêm olaf yn eiddo i British Rail, nes ei gwerthu yn 1989." + c("hist"),
    "Roedd y cwm o’i chwmpas yn newid hefyd. Daeth syniad yr Athro Humpidge yn 1881 yn wir o’r diwedd. Dechreuodd y gwaith ar gynllun trydan dŵr Rheidol yn 1957, gyda thros 1,800 o ddynion a chost o £10 miliwn, a chodwyd argae fawr yn Nant-y-moch ar Bumlumon. Cynhaliodd Capel Blaen Rheidol, a wasanaethai ben y cwm ers 1865, ei oedfa olaf ar 7 Mehefin 1961, a symudwyd naw ar hugain o feddau i fynwent Ponterwyd. Agorwyd y cynllun yng ngorsaf bŵer Cwm Rheidol ar 3 Gorffennaf 1964." + c("stat"),
    "-> place-nant-y-moch.html | Nant-y-moch a Chynllun Rheidol",
    "## Gwerthiant 1989",
    "Yn 1989 penderfynodd British Rail werthu. Ar 20 Mawrth, wrth ateb Geraint Howells, Aelod dros Geredigion a Gogledd Penfro, dywedodd y gweinidog Michael Portillo fod British Rail yn bwriadu gwerthu’r lein i gwmni Rheilffordd Mynydd Brycheiniog, gyda chydsyniad yr Ysgrifennydd Gwladol." + c("h89m") + " Ar 12 Mehefin dywedodd wrth John Marek, Aelod dros Wrecsam, mai’r pris a dalwyd i British Rail oedd £306,500." + c("h89j"),
    "Tony Hills oedd yn rhedeg Rheilffordd Mynydd Brycheiniog ym Mhant, uwchben Merthyr Tudful, ac roedd ei gweithdy eisoes wedi gwneud injan ddiesel i Reidol, Rhif 10, a gydosodwyd yn 1987." + c("loco") + " O 1988 hyd 1996 rhedwyd y ddwy reilffordd gyda’i gilydd, gyda Tony Hills ym Mrycheiniog a Peter Rampton yng Nghwm Rheidol. Yna aethant eu ffyrdd eu hunain." + c("nation") + " Aeth Cwm Rheidol i ymddiriedolaeth elusennol, sydd wedi ailgodi injans, cerbydau a thrac." + c("hist"),
    "## Y Sied Injans yn Aberystwyth",
    "Achubodd y diweddar Peter Rampton injans a cherbydau i gasgliad Cwm Rheidol, ac mae’r ymddiriedolaeth wedi rhoi cartref iddynt ochr yn ochr â phethau o bedwar ban byd. Mae hen sied injans 1938 wrth orsaf Aberystwyth, cartref injans Rheidol ers 1968, wedi dod yn amgueddfa. Agorodd ar 23 Mawrth 2024 a chafodd ei hagor yn swyddogol ar 3 Mai 2024, mewn lle o tua 5,000 troedfedd sgwâr." + c("radv", "tout"),
    "Yn eu plith mae Fire Queen, a adeiladwyd yn 1848 ac un o’r injans cul hynaf yn y byd. Dangoswyd Palmerston o Ffestiniog, a helpodd i adeiladu’r lein, yno cyn ei hailwampio, a dychwelodd Dukedog Rhif 9017 y Great Western o Reilffordd y Bluebell i’r sied a ddefnyddiai fwy na thrigain mlynedd ynghynt." + c("radv"),
    "## Y Lein Heddiw",
    "Heddiw mae’r trenau’n dal i adael Aberystwyth am Bontarfynach y tu ôl i Owain Glyndŵr, Llywelyn a Prince of Wales, fwy na chan mlynedd wedi i Swindon eu hadeiladu. Maent yn aros yn yr arosfannau ar y ffordd, yn aros awr yn y pen uchaf tra bo’r teithwyr yn cerdded i lawr at y rhaeadrau, ac yna’n rhedeg yn ôl i lawr at y môr." + c("loco", "gltw") + " Os ydych chi’n dychwelyd ar yr un trên yn 2027, mae gennych 45 munud ym Mhontarfynach, neu ddim ond 30 munud ar y trên olaf ar yr amserlen felen." + c("tt27", "plan27"),
    "Ym mis Tachwedd 2026 daeth y stori’n gylch cyfan. Daeth Rheilffordd Mynydd Brycheiniog, a brynodd y lein gan British Rail yn 1989, yn rhan o Reilffordd Cwm Rheidol, ac mae Llŷr ap Iolo, ei phrif weithredwr, yn arwain y ddwy lein. Bydd Cwm Rheidol yn nodi ei 125ed blwyddyn yn 2027." + c("nation"),
    "Codwyd Rheilffordd Cwm Rheidol i’r plwm, ac mae’r plwm wedi mynd. Eto mae’r lein a gynlluniodd y Szlumpers ac a dorrodd Pethick Brothers ar hyd ochr y bryn yn 1901 a 1902 wedi cario pobl Aberystwyth a’u hymwelwyr i’r bryniau am fwy na chanrif, drwy ddau ryfel byd, cyfres o berchnogion a diwedd stêm ym mhobman arall ar British Rail. Mae ei thair injan o Swindon yn cario enwau dau o dywysogion Cymru a theitl trydydd, ac mae ei gorsaf dun ym Mhontarfynach yn dal i ddisgwyl ym mhen y dringo, fel y gwnâi ar 22 Rhagfyr 1902.",
    "## Darllen Pellach",
    "Mae tudalennau Hanes a Locomotifau’r rheilffordd ei hun yn adrodd hanes y lein ac injans Swindon, gan gynnwys stori Rhif 1213. Mae The Story of the Cambrian gan C. P. Gasquoine (1922), am ddim ar Project Gutenberg, yn disgrifio Cwm Rheidol yng ngeiriau ei hoes ei hun. Mae rhestriad Cadw o orsaf Pontarfynach yn rhoi adeiladwyr a dyddiadau’r lein, ac mae tudalen hanes Rhaeadrau Pontarfynach yn adrodd hanes y tair pont. Mae Hansard am 10 Ebrill 1967, 20 Mawrth 1989 a 12 Mehefin 1989 yn cofnodi’r frwydr i gadw’r lein a phris ei gwerthu, ac mae hanes Statkraft o gynllun Rheidol yn adrodd stori Nant-y-moch a’r cwm uwchben y rheilffordd.",
]

STORY = dict(id="vale-of-rheidol-railway", era="industrial", art="book", mins=12, figs=FIGS,
  people=["owain-glyndwr", "llywelyn-fawr", "thomas-johnes"],
  places=[],
  links=[("story-ivor-the-engine-wales.html", "Ivor the Engine", "Ivor the Engine"),
         ("story-lost-railway-stations.html", "The Lost Railway Stations of Wales", "Gorsafoedd Coll Cymru"),
         ("story-corris-railway.html", "The Corris Railway", "Rheilffordd Corris"),
         ("story-mid-wales-railway.html", "The Railways of Mid Wales", "Rheilffyrdd Canolbarth Cymru"),
         ("place-nant-y-moch.html", "Nant-y-moch and the Rheidol Scheme", "Nant-y-moch a Chynllun Rheidol"),
         ("story-silver-and-lead.html", "Silver in the Hills", "Arian yn y Bryniau"),
         ("place-cwmystwyth.html", "The Cwmystwyth Mines", "Mwynfeydd Cwmystwyth"),
         ("story-hafod-uchtryd.html", "Hafod Uchtryd", "Hafod Uchtryd"),
         ("person-thomas-johnes.html", "Thomas Johnes of Hafod", "Thomas Johnes o’r Hafod"),
         ("place-aberystwyth-castle.html", "Aberystwyth Castle", "Castell Aberystwyth"),
         ("town-aberystwyth.html", "Aberystwyth", "Aberystwyth")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The little steam railway from Aberystwyth to Devil’s Bridge, opened to passengers on 22 December 1902: the lead mines it was built for, the Act of 1897, the Szlumpers and Pethick Brothers, the climb of 700 feet to the falls of the Mynach, the Cambrian and the Great Western, the secret third engine of 1924, Owain Glyndŵr, Llywelyn and Prince of Wales, British Rail’s last steam line, the sale of 1989 and the Engine Shed museum.",
  sumCy="Y rheilffordd stêm fach o Aberystwyth i Bontarfynach, a agorodd i deithwyr ar 22 Rhagfyr 1902: y mwyngloddiau plwm y codwyd hi iddynt, Deddf 1897, y Szlumpers a Pethick Brothers, y dringo 700 troedfedd at raeadrau’r Mynach, y Cambrian a’r Great Western, trydedd injan gudd 1924, Owain Glyndŵr, Llywelyn a Prince of Wales, lein stêm olaf British Rail, gwerthiant 1989 ac amgueddfa’r Sied Injans.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "vale-of-rheidol-railway": dict(cy_slug="rheilffordd-cwm-rheidol", picture="g:land-devils-bridge",
        related=["lost-railway-stations", "corris-railway", "mid-wales-railway"],
        subjects=["industry", "modern", "buildings"], dwb=[],
        refs=[(_W, "Vale of Rheidol Railway", "History; Our Locomotives", "vor.wales",
               "The railway’s own history of the line from 1897, and the story of the Swindon engines Nos 7, 8 and 9.",
               "Hanes y rheilffordd ei hun o’r lein o 1897, a hanes injans Swindon Rhif 7, 8 a 9.", _HIST),
              (_B, "C. P. Gasquoine", "The Story of the Cambrian: A Biography of a Railway", "Woodall, Minshall, Thomas and Co., Oswestry, 1922",
               "The Vale of Rheidol Light Railway, its Act, its opening and its joining the Cambrian in 1913.",
               "Rheilffordd Ysgafn Cwm Rheidol, ei Deddf, ei hagor a’i huno â’r Cambrian yn 1913.", _GASQ),
              (_W, "Cadw", "Devil’s Bridge Station, Pontarfynach (listed building 10706)", "via britishlistedbuildings.co.uk",
               "The station of 1902, the builders of the line and its owners.",
               "Gorsaf 1902, adeiladwyr y lein a’i pherchnogion.", _CADW),
              (_W, "House of Commons", "Hansard: Vale of Rheidol Line, 10 April 1967; Vale of Rheidol Railway, 20 March and 12 June 1989", "UK Parliament",
               "Elystan Morgan’s question on closure, and the sale of the line to the Brecon Mountain Railway for £306,500.",
               "Cwestiwn Elystan Morgan am gau’r lein, a gwerthu’r lein i Reilffordd Mynydd Brycheiniog am £306,500.", _H89J),
              (_W, "Devil’s Bridge Waterfalls", "History of Devil’s Bridge", "devilsbridgewaterfalls.co.uk",
               "The three bridges over the Mynach, Thomas Johnes’s lodge and the first visitors.",
               "Y tair pont dros afon Mynach, porthdy Thomas Johnes a’r ymwelwyr cyntaf.", _DBFH),
              (_W, "Statkraft", "A history of Statkraft’s Rheidol Hydropower Scheme", "statkraft.co.uk",
               "Professor Humpidge’s idea of 1881, the building of the scheme from 1957 and Capel Blaen Rheidol.",
               "Syniad yr Athro Humpidge yn 1881, codi’r cynllun o 1957 a Chapel Blaen Rheidol.", _STAT)]),
}
