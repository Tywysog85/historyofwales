"""The Lost Railway Stations of Wales, a ten-minute long read (story-lost-railway-stations.html,
/en/long-reads/lost-railway-stations, /cy/erthyglau/gorsafoedd-coll-cymru). 14 December 2026, night run, new topics.

The closed lines and halts of Wales: the railways reaching the towns and villages in the 1860s, the country stations and
their people, request halts, the names on the boards, the report of 27 March 1963 and the closures that followed, the
Central Wales line that was saved, and what survives. It repeats neither story-mid-wales-railway (only linked; the
Brecon lines' last trains are told in a few lines with that page's own cites) nor story-corris-railway, nor the end of
droving (story-end-of-the-drove, linked).

Read for this page (no Wikipedia):
  Hansard: Commons 27 March 1963 (Marples's statement, the report published that day); Commons 29 April 1963 (T. W.
    Jones, Merioneth: 'Wales will be denuded', 100 passengers stranded at Barmouth, Bala-Blaenau and Trawsfynydd);
    Commons 30 April 1963 (Tudor Watkins, Brecon and Radnor: 42 stations, the buses that did not run for 10 weeks, the
    TUCC report on the Central Wales line, Lady Megan Lloyd George at the inquiry).
  The National Archives, press release for the facsimile of The Reshaping of British Railways (31 January 2013).
  The Railway Hub (Heritage Railway), 'Great Beeching Survivors': Marples's refusal of 3 March 1964 and his reasons.
  Clyne Valley Community Project, the Llanelly Railway's Pontarddulais-Swansea branch (closure 14 June 1964).
  Traws Link Cymru, 'History of the Lines' (Carmarthen-Aberystwyth dates, floods near Llanilar, 22 February 1965).
  Hanes y Bont, 'M & M Railway' (Lord Lisburne, the name Strata Florida, David Davies and Beeston's contract).
  Gwili Railway, About Us; Llangollen Railway, Our Story; Bala Lake Railway Trust; Great Little Trains of Wales (Bala
    Lake and Brecon Mountain pages); dolgellau.wales, 'Railway (Town)'; Heneb, Henllan historic landscape area.
  C. P. Gasquoine, The Story of the Cambrian (1922, Project Gutenberg 20074): the 1860 Sunday School fares, the first
    train from Borth, Burke at Carno, stationmasters' silk hats and wages, the excursionists from the valleys.
  Llangammarch Wells Historical Society, 'Drovers'; Transport for Wales, request stops; Nation.Cymru on Sugar Loaf
    (19 November 2026); Grace's Guide, Caernarvonshire Railway; Railway Codes, bilingual Welsh station signs.
Notes where sources differ:
  - Carmarthen-Aberystwyth: Gwili Railway gives passenger traffic ending in December 1964; Traws Link gives the floods of
    December 1964 near Llanilar and the last passenger train Lampeter-Carmarthen on 22 February 1965. Both are told:
    trains never ran to Aberystwyth after the floods, the last train in the south ran on 22 February 1965.
  - Sugar Loaf's opening date is garbled in the sources (1899/1989/1984); no date is given here.
  - Swansea Victoria branch: 14 June 1964 (Clyne Valley); others give 15 June. The page says June 1964 and cites Clyne.
"""
_B, _W = "b", "w"  # same as refs.B, W (no import: refs imports this module)

_K = "lr-nt-rail-"

_H27 = "https://api.parliament.uk/historic-hansard/commons/1963/mar/27/railways-board-proposals"
_H29 = "https://api.parliament.uk/historic-hansard/commons/1963/apr/29/railways"
_H30 = "https://api.parliament.uk/historic-hansard/commons/1963/apr/30/railways"
_TNA = "https://cdn.nationalarchives.gov.uk/documents/press-release-reshaping-british-railways.pdf"
_HUB = "https://www.therailwayhub.co.uk/68270/great-beeching-survivors/"
_CLYNE = "https://clynevalleycommunityproject.uk/history/lnwr/"
_TRAWS = "https://trawslinkcymru.org.uk/en/history-of-the-lines/"
_HANES = "https://hanesybont.uk/mm-railway/"
_GWILI = "https://gwili-railway.co.uk/about-us/"
_LLR = "https://llangollen-railway.co.uk/our-story/"
_BALA = "https://www.balalakerailwaytrust.org.uk/"
_GLTW_BALA = "https://www.greatlittletrainsofwales.co.uk/en/railways/bala-lake"
_GLTW_BMR = "https://www.greatlittletrainsofwales.co.uk/en/railways/brecon-mountain"
_DOLG = "http://dolgellau.wales/features/railway-town.php"
_HENEB = "https://heneb.org.uk/hcla/drefach-felindre/henllan/"
_GASQ = "https://www.gutenberg.org/ebooks/20074"
_LLANG = "https://www.llangammarchhistory.co.uk/drovers.html"
_TFW = "https://tfw.wales/help-and-contact/rail/faq/on-board/how-do-i-get-on-or-off-the-train-at-a-request-stop"
_NATION = "https://nation.cymru/news/britains-busiest-and-quietest-railway-stations-revealed-with-one-welsh-station-among-the-quietest/"
_GRACE = "https://www.gracesguide.co.uk/Caernarvonshire_Railway"
_CODES = "https://www.railwaycodes.org.uk/stations/bilingualcy.shtm"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_HBY = ("House of Commons, Hansard (in my own words, quotes as spoken)", "Tŷ’r Cyffredin, Hansard (yn fy ngeiriau fy hun, y dyfyniadau fel y’u llefarwyd)")

CITES = dict([
    _src("h27", "Hansard, 27 March 1963", "Hansard, 27 Mawrth 1963",
         "Railways Board (Proposals), HC Deb 27 March 1963", *_HBY,
         "Ernest Marples, Minister of Transport: the Railways Board’s proposals for reshaping the British railways system were published today, copies in the Vote Office since noon; the Government agreed that extensive reshaping was essential, and reductions in the present subsidy of about £150 million would release resources; he would meet the bus operators on 9 April; in the remoter areas there would be special problems, in Scotland and Wales and parts of England, and he would see that adequate alternative transport was available before a passenger closure.",
         "Ernest Marples, y Gweinidog Trafnidiaeth: cyhoeddwyd cynigion Bwrdd y Rheilffyrdd i ail-lunio rheilffyrdd Prydain y diwrnod hwnnw, gyda chopïau ar gael er hanner dydd; cytunai’r Llywodraeth fod angen ail-lunio helaeth, ac y byddai torri’r cymhorthdal presennol o tua £150 miliwn yn rhyddhau adnoddau; byddai’n cyfarfod â chwmnïau bysiau ar 9 Ebrill; byddai problemau arbennig yn yr ardaloedd pellennig, yn yr Alban a Chymru a rhannau o Loegr, a byddai’n sicrhau bod trafnidiaeth arall ddigonol ar gael cyn cau gwasanaeth teithwyr.",
         _H27),
    _src("h29", "Hansard, 29 April 1963 (T. W. Jones)", "Hansard, 29 Ebrill 1963 (T. W. Jones)",
         "Railways, HC Deb 29 April 1963, cc. 804–807", *_HBY,
         "T. W. Jones, Member for Merioneth: ‘I speak tonight as a Welshman … For practical purposes, Wales will be denuded of all its railway system’, with only Chester–Holyhead and Bristol–Fishguard left; Merioneth would be served only by the Cambrian coast line; one day the summer before about 100 passengers were stranded at Barmouth station, unable to get on a full train, yet the Barmouth–Ruabon line was to close; the Bala–Blaenau Ffestiniog branch had been closed and its track lifted although an atomic power station was being built at Trawsfynydd beside it.",
         "T. W. Jones, Aelod dros Feirionnydd: ‘I speak tonight as a Welshman … For practical purposes, Wales will be denuded of all its railway system’, gyda dim ond Caer–Caergybi a Bryste–Abergwaun ar ôl; byddai Meirionnydd yn cael ei gwasanaethu gan lein arfordir y Cambrian yn unig; un diwrnod yr haf cynt bu tua 100 o deithwyr yn sownd yng ngorsaf Abermaw, yn methu mynd ar drên llawn, ac eto roedd lein Abermaw–Rhiwabon i gau; caewyd cangen y Bala–Blaenau Ffestiniog a chodi’r cledrau er bod atomfa’n cael ei chodi yn Nhrawsfynydd wrth ei hymyl.",
         _H29),
    _src("h30", "Hansard, 30 April 1963 (Tudor Watkins)", "Hansard, 30 Ebrill 1963 (Tudor Watkins)",
         "Railways, HC Deb 30 April 1963, cc. 974–980", *_HBY,
         "Tudor Watkins, Member for Brecon and Radnor: the Minister had decided to close the four lines coming into Brecon; the replacement buses were to start on 1 January, but in the bad weather they did not run for 10 weeks to St Harmon, Pantydwr and Tylwch in Radnorshire, nor to Llangorse and Trefeinon in Breconshire; ‘42 stations are to be closed in one constituency’; he and Lady Megan Lloyd George, Member for Carmarthen, had spent two days at the public inquiry on the Central Wales line; the TUCC reported that widespread hardship would arise, the main section running 100 miles through a rural locality with no alternative bus service; he spoke for his constituents ‘and the redundant railwayman’.",
         "Tudor Watkins, Aelod dros Frycheiniog a Maesyfed: roedd y Gweinidog wedi penderfynu cau’r pedair lein i Aberhonddu; roedd y bysiau i ddechrau ar 1 Ionawr, ond yn y tywydd garw ni redasant am 10 wythnos i Sain Harmon, Pantydwr a Thylwch yn Sir Faesyfed, nac i Langors a Threfeinon yn Sir Frycheiniog; ‘42 stations are to be closed in one constituency’; bu ef a’r Fonesig Megan Lloyd George, Aelod dros Gaerfyrddin, ddau ddiwrnod yn yr ymchwiliad cyhoeddus i Lein Canolbarth Cymru; adroddodd y pwyllgor y byddai caledi eang, gyda’r brif ran yn rhedeg 100 milltir drwy ardal wledig heb fws yn lle’r trên; siaradai dros ei etholwyr ‘and the redundant railwayman’.",
         _H30),
    _src("tna", "The National Archives: The Reshaping of British Railways", "Yr Archifau Gwladol: The Reshaping of British Railways",
         "Press release: New Book Title ‘The Reshaping of British Railways’ (31 January 2013)", "The National Archives", "Yr Archifau Gwladol",
         "Dr Beeching’s report The Reshaping of British Railways (1963) identified 2,363 stations and 5,000 miles of railway line for closure, over 50% of all stations and 30% of route miles; despite protests that saved some stations and lines, the majority were closed as planned.",
         "Nododd adroddiad Dr Beeching, The Reshaping of British Railways (1963), 2,363 o orsafoedd a 5,000 milltir o reilffordd i’w cau, dros hanner yr holl orsafoedd a 30% o’r milltiroedd; er i brotestiadau achub rhai gorsafoedd a leiniau, caewyd y rhan fwyaf fel y cynlluniwyd.",
         _TNA),
    _src("hub", "The Railway Hub: Great Beeching Survivors", "The Railway Hub: Great Beeching Survivors",
         "Great Beeching Survivors", "The Railway Hub (Heritage Railway)", "The Railway Hub (Heritage Railway)",
         "On 3 March 1964 Ernest Marples refused consent to the closure of the Central Wales line between Craven Arms, Pontarddulais and Llanelli: it served several central Wales towns and villages, some with no other public transport and few with even a daily bus, and it gave a cross-country link between Swansea, west Wales and the north of England; he agreed to close the branch from Pontarddulais to Swansea Victoria from June 1964; between Llandovery and Craven Arms only Knighton and Llandrindod Wells took more than £5 a day; a second closure threat in 1967 was rejected on social grounds; in 1972 a Light Railway Order covered the 78¾ miles from Craven Arms to Pantyffynnon.",
         "Ar 3 Mawrth 1964 gwrthododd Ernest Marples ganiatáu cau Lein Canolbarth Cymru rhwng Craven Arms, Pontarddulais a Llanelli: gwasanaethai nifer o drefi a phentrefi rhai heb drafnidiaeth gyhoeddus arall, a phrin yr un â hyd yn oed fws dyddiol, a rhoddai gyswllt rhwng Abertawe, gorllewin Cymru a gogledd Lloegr; cytunodd i gau’r gangen o Bontarddulais i Abertawe Victoria o Fehefin 1964; rhwng Llanymddyfri a Craven Arms dim ond Trefyclo a Llandrindod a gymerai fwy na £5 y dydd; gwrthodwyd ail fygythiad i’w chau yn 1967 ar dir cymdeithasol; yn 1972 daeth Gorchymyn Rheilffordd Ysgafn dros y 78¾ milltir o Craven Arms i Bantyffynnon.",
         _HUB),
    _src("clyne", "Clyne Valley Community Project: the Pontarddulais–Swansea line", "Prosiect Cymunedol Cwm Clun: lein Pontarddulais–Abertawe",
         "The Clyne Valley Section of the Llanelly Railway & Dock Company’s Pontardulais to Swansea Branch", "Clyne Valley Community Project", "Prosiect Cymunedol Cwm Clun",
         "Passenger traffic between Pontarddulais and Swansea ceased on 14 June 1964 and local freight on 5 October 1965; Gowerton station was called Gower Road until 8 June 1886; Mumbles Road station opened on 4 December 1867; Swansea Low Level was later renamed Victoria; in 1980 Swansea City Council bought about 700 acres of the Clyne Valley, including the old track, which was made into a path for walking and cycling, now part of National Cycle Network route 4.",
         "Daeth teithio rhwng Pontarddulais ac Abertawe i ben ar 14 Mehefin 1964 a’r nwyddau lleol ar 5 Hydref 1965; Gower Road oedd enw gorsaf Tre-gŵyr hyd 8 Mehefin 1886; agorodd gorsaf Mumbles Road ar 4 Rhagfyr 1867; ailenwyd Swansea Low Level yn Victoria; yn 1980 prynodd Cyngor Dinas Abertawe tua 700 erw o Gwm Clun, gan gynnwys yr hen drac, a wnaed yn llwybr cerdded a beicio, sydd bellach yn rhan o lwybr 4 y Rhwydwaith Beicio Cenedlaethol.",
         _CLYNE),
    _src("traws", "Traws Link Cymru: History of the Lines", "Traws Link Cymru: Hanes y Leiniau",
         "History of the Lines", "Traws Link Cymru", "Traws Link Cymru",
         "1860, the line opened north from Carmarthen to Cynwyl Elfed; 1864, to Pencader and Llandysul; 1866, the Manchester and Milford Railway extended it through Lampeter to Strata Florida; 1867, Aberystwyth; 1906, the Great Western took over; in December 1964 the Ystwyth in flood washed away track near Llanilar; the last passenger train from Lampeter to Carmarthen ran on 22 February 1965; freight to the Pont Llanio creamery ended in 1970, and to the Felin Fach and Newcastle Emlyn creameries in 1973; the track was lifted in 1975; early traffic included livestock, milk and cheese.",
         "1860, agorodd y lein tua’r gogledd o Gaerfyrddin i Gynwyl Elfed; 1864, i Bencader a Llandysul; 1866, estynnodd Rheilffordd Manceinion ac Aberdaugleddau hi drwy Lanbedr Pont Steffan i Ystrad Fflur; 1867, Aberystwyth; 1906, daeth y Great Western yn berchen arni; yn Rhagfyr 1964 golchodd afon Ystwyth mewn llif y trac i ffwrdd ger Llanilar; rhedodd y trên teithwyr olaf o Lanbedr i Gaerfyrddin ar 22 Chwefror 1965; daeth nwyddau i hufenfa Pont Llanio i ben yn 1970, ac i hufenfeydd Felin-fach a Chastellnewydd Emlyn yn 1973; codwyd y trac yn 1975; roedd anifeiliaid, llaeth a chaws ymhlith y nwyddau cynnar.",
         _TRAWS),
    _src("hanes", "Hanes y Bont: the M & M Railway", "Hanes y Bont: Rheilffordd y M & M",
         "M & M Railway", "Hanes y Bont (Pontrhydfendigaid history)", "Hanes y Bont (hanes Pontrhydfendigaid)",
         "In April 1864 the Manchester and Milford signed a contract with David Davies of Llandinam and Frederick Beeston to build the 27 miles from Pencader to Pontrhydfendigaid; Lord Lisburne of Trawsgoed, who held nearly all the land between Tregaron and Pontrhydfendigaid, wanted the station called Ystrad Meurig, but the company named it Strata Florida; the line over the hills to Llanidloes was never built, and David Davies told his men at a dinner that he would not finish it because it might not pay.",
         "Yn Ebrill 1864 arwyddodd y Manchester and Milford gytundeb â David Davies, Llandinam, a Frederick Beeston i adeiladu’r 27 milltir o Bencader i Bontrhydfendigaid; mynnai’r Arglwydd Lisburne o Drawsgoed, a ddaliai bron yr holl dir rhwng Tregaron a Phontrhydfendigaid, alw’r orsaf yn Ystrad Meurig, ond Strata Florida a roddodd y cwmni arni; ni chodwyd y lein dros y bryniau i Lanidloes erioed, a dywedodd David Davies wrth ei weithwyr mewn cinio na fyddai’n ei gorffen am na fyddai efallai’n talu.",
         _HANES),
    _src("gwili", "Gwili Railway: About Us", "Rheilffordd Gwili: Amdanom",
         "About Us", "Gwili Railway", "Rheilffordd Gwili",
         "The last milk train ran in September 1973; the Gwili Railway Company was formed in April 1975 and bought 8 miles of trackbed between Abergwili Junction and Llanpumsaint; the first passenger train ran in 1978; Bronwydd Arms, three miles north of Carmarthen, is its base; the southern extension to Abergwili Junction was completed in 2017; the line runs about 4 miles beside the River Gwili to Danycoed.",
         "Rhedodd y trên llaeth olaf ym Medi 1973; ffurfiwyd Cwmni Rheilffordd Gwili yn Ebrill 1975 a phrynodd 8 milltir o hen drac rhwng Cyffordd Abergwili a Llanpumsaint; rhedodd y trên teithwyr cyntaf yn 1978; Bronwydd Arms, dair milltir i’r gogledd o Gaerfyrddin, yw ei chartref; cwblhawyd yr estyniad deheuol i Gyffordd Abergwili yn 2017; mae’r lein yn rhedeg tua 4 milltir ar lan afon Gwili i Ddanycoed.",
         _GWILI),
    _src("llr", "Llangollen Railway: Our Story", "Rheilffordd Llangollen: Ein Hanes",
         "Our Story", "Llangollen Railway", "Rheilffordd Llangollen",
         "The Vale of Llangollen Railway opened for freight on 1 December 1861 and for passengers on 2 June 1862; the extension to Corwen opened in May 1865; passenger services were formally withdrawn on 18 January 1965 and general goods ended in April 1968; in 1972 the Flint and Deeside Railway Preservation Society took the first steps; a lease on Llangollen station was secured in 1975 and the first open day held on 13 September 1975; trains reached Pentrefelin in 1981, Berwyn in 1986, Deeside Halt in 1990, Glyndyfrdwy in 1993 and Carrog in 1996; Corwen East in 2014; Corwen Central opened on 2 June 2023.",
         "Agorodd Rheilffordd Dyffryn Llangollen i nwyddau ar 1 Rhagfyr 1861 ac i deithwyr ar 2 Mehefin 1862; agorodd yr estyniad i Gorwen ym Mai 1865; daeth gwasanaeth teithwyr i ben yn swyddogol ar 18 Ionawr 1965 a’r nwyddau cyffredinol yn Ebrill 1968; yn 1972 cymerodd Cymdeithas Cadw Rheilffordd y Fflint a Glannau Dyfrdwy y camau cyntaf; cafwyd prydles ar orsaf Llangollen yn 1975 a chynnal y diwrnod agored cyntaf ar 13 Medi 1975; cyrhaeddodd y trenau Bentrefelin yn 1981, Berwyn yn 1986, Deeside Halt yn 1990, Glyndyfrdwy yn 1993 a Charrog yn 1996; Corwen East yn 2014; agorodd Corwen Central ar 2 Mehefin 2023.",
         _LLR),
    _src("bala", "Bala Lake Railway Trust", "Ymddiriedolaeth Rheilffordd Llyn Tegid",
         "Introducing the Bala Lake Railway", "Bala Lake Railway Trust", "Ymddiriedolaeth Rheilffordd Llyn Tegid",
         "The Great Western line through Bala opened in August 1868; in 1896 the GWR enlarged Llanuwchllyn station with a longer building, a new signal box, a passing loop and a second platform; passenger services ended on Monday 18 January 1965 and goods on 1 January 1968; the local engineer George Barnes, with Tom Jones CBE, saw what the lakeside section could be; Rheilffordd Llyn Tegid Ltd was the first company registered in the Welsh language; trains began in 1972 on a 2 ft gauge line laid with equipment from the slate quarries of north Wales.",
         "Agorodd lein y Great Western drwy’r Bala yn Awst 1868; yn 1896 helaethodd y GWR orsaf Llanuwchllyn gydag adeilad hwy, caban signal newydd, dolen basio ac ail blatfform; daeth y gwasanaeth teithwyr i ben ddydd Llun 18 Ionawr 1965 a’r nwyddau ar 1 Ionawr 1968; gwelodd y peiriannydd lleol George Barnes, gyda Tom Jones CBE, beth allai’r darn ar lan y llyn fod; Rheilffordd Llyn Tegid Cyf. oedd y cwmni cyntaf a gofrestrwyd yn Gymraeg; dechreuodd y trenau yn 1972 ar lein 2 droedfedd wedi’i gosod ag offer o chwareli llechi’r gogledd.",
         _BALA),
    _src("gltw", "Great Little Trains of Wales: Bala Lake; Brecon Mountain", "Trenau Bach Arbennig Cymru: Llyn Tegid; Mynydd Brycheiniog",
         "Bala Lake Railway; Brecon Mountain Railway", "Great Little Trains of Wales", "Trenau Bach Arbennig Cymru",
         "Bala Lake: a 9-mile return journey beside Llyn Tegid; every train starts at Llanuwchllyn, which keeps the original standard-gauge station buildings and signal box. Brecon Mountain: built on part of the abandoned Brecon and Merthyr Railway, first built in 1859; trains run from Pant near Merthyr Tydfil to Torpantau and back by Pontsticill, a 10-mile round journey.",
         "Llyn Tegid: taith 9 milltir yno ac yn ôl ar lan y llyn; mae pob trên yn cychwyn yn Llanuwchllyn, sy’n cadw adeiladau a chaban signal gwreiddiol yr orsaf lled safonol. Mynydd Brycheiniog: wedi’i chodi ar ran o hen Reilffordd Aberhonddu a Merthyr, a godwyd gyntaf yn 1859; rhed y trenau o Pant ger Merthyr Tudful i Dorpantau ac yn ôl drwy Bontsticill, taith gron o 10 milltir.",
         _GLTW_BALA),
    _src("dolg", "dolgellau.wales: Railway Town", "dolgellau.wales: Tref y Rheilffordd",
         "Railway (Town)", "dolgellau.wales", "dolgellau.wales",
         "Dolgellau station, a crossing station on the Ruabon–Barmouth line, opened on 4 August 1868 and closed to passengers on 18 January 1965; it was the last Great Western station and the start of the Cambrian line to Barmouth Junction; its name went from Dolgelly to Dolgelley and to Dolgellau in 1960; in 1924 it had a station master, clerks, signalmen, porters and guards, and took £6,577 in passenger fares, £1,485 in parcels and £9,930 in goods, £17,992 in all; the station was demolished in the late 1970s and the A470 bypass follows 1.5 miles of the trackbed; the rest, by Penmaenpool and Arthog to Morfa Mawddach, is the Mawddach Trail.",
         "Agorodd gorsaf Dolgellau, gorsaf groesi ar lein Rhiwabon–Abermaw, ar 4 Awst 1868 a chaeodd i deithwyr ar 18 Ionawr 1965; hi oedd gorsaf olaf y Great Western a dechrau lein y Cambrian i Gyffordd Abermaw; aeth ei henw o Dolgelly i Dolgelley ac i Dolgellau yn 1960; yn 1924 roedd ganddi orsaf-feistr, clercod, signalwyr, porthorion a gardiau, a chymerodd £6,577 mewn tocynnau, £1,485 mewn parseli a £9,930 mewn nwyddau, £17,992 i gyd; dymchwelwyd yr orsaf ddiwedd y 1970au ac mae ffordd osgoi’r A470 yn dilyn 1.5 milltir o’r hen drac; Llwybr Mawddach yw’r gweddill, drwy Benmaenpwl ac Arthog i Forfa Mawddach.",
         _DOLG),
    _src("heneb", "Heneb: Henllan", "Heneb: Henllan",
         "Henllan, Historic Landscape Character Area (Drefach Felindre)", "Heneb (the Trust for Welsh Archaeology)", "Heneb (Ymddiriedolaeth Archaeoleg Cymru)",
         "The Great Western line opened with a station at Henllan in 1895 and clearly sped the village’s growth; the line and station closed in 1973; a short stretch has reopened as a tourist railway.",
         "Agorodd lein y Great Western gyda gorsaf yn Henllan yn 1895 a chyflymodd dwf y pentref; caeodd y lein a’r orsaf yn 1973; ailagorwyd darn byr fel rheilffordd i ymwelwyr.",
         _HENEB),
    _src("gasq", "Gasquoine, The Story of the Cambrian, 1922", "Gasquoine, The Story of the Cambrian, 1922",
         "The Story of the Cambrian: A Biography of a Railway", "C. P. Gasquoine, Oswestry, 1922 (Project Gutenberg; in my own words)", "C. P. Gasquoine, Croesoswallt, 1922 (Project Gutenberg; yn fy ngeiriau fy hun)",
         "In 1860 six trains ran each way between Oswestry and Welshpool on weekdays, and a Sunday School trip offered ‘covered carriages, 1s.; first-class, 2s.’ for the return journey; on the day the first train ran from Borth, 100 excursionists left at 8.30 a.m. and 530 took tickets for the 1 p.m. train of thirty coaches, packed to the doors, and in the carriages they ‘sang hymns’; Burke, stationmaster at Carno, booked thirty or forty farm labourers on ‘cattle tickets’ when the passenger tickets ran out; stationmasters were important men, often in tall silk hats, on 15 or 16 shillings a week; every year the Cambrian carried hosts of excursionists from the valleys of south Wales to the resorts of Cardigan Bay.",
         "Yn 1860 rhedai chwe thrên bob ffordd rhwng Croesoswallt a’r Trallwng ar ddyddiau’r wythnos, a chynigiai trip Ysgol Sul ‘covered carriages, 1s.; first-class, 2s.’ am y daith yno ac yn ôl; ar y diwrnod y rhedodd y trên cyntaf o’r Borth, gadawodd 100 o deithwyr am 8.30 y bore a phrynodd 530 docynnau i drên 1 o’r gloch o ddeg ar hugain o gerbydau, yn llawn i’r drysau, ac yn y cerbydau ‘sang hymns’; pan aeth y tocynnau teithwyr yn brin, rhoddodd Burke, gorsaf-feistr Carno, ‘cattle tickets’ i ddeg ar hugain neu ddeugain o weision ffermydd; roedd gorsaf-feistri’n wŷr pwysig, yn aml mewn hetiau sidan uchel, ar 15 neu 16 swllt yr wythnos; bob blwyddyn cariai’r Cambrian dyrfaoedd o deithwyr o gymoedd y de i drefi glan môr Bae Ceredigion.",
         _GASQ),
    _src("llang", "Llangammarch Wells Historical Society: Drovers", "Cymdeithas Hanes Llangamarch: Y Porthmyn",
         "Drovers", "Llangammarch Wells Historical Society", "Cymdeithas Hanes Llangamarch",
         "The end of cattle droving was signalled by the coming of the railways, though not until the late 1850s did they have the network to take the drover’s place; sheep droving went on well into the 20th century; the late Dai Jones of Abergwesyn, one of the last drovers, walked sheep to Brecon market.",
         "Daeth diwedd porthmona gwartheg gyda dyfodiad y rheilffyrdd, er nad oedd ganddynt rwydwaith i gymryd lle’r porthmon tan ddiwedd y 1850au; parhaodd porthmona defaid ymhell i’r ugeinfed ganrif; cerddodd y diweddar Dai Jones, Abergwesyn, un o’r porthmyn olaf, ddefaid i farchnad Aberhonddu.",
         _LLANG),
    _src("tfw", "Transport for Wales: request stops", "Trafnidiaeth Cymru: arosfannau ar gais",
         "How do I get on or off the train at a request stop?", "Transport for Wales", "Trafnidiaeth Cymru",
         "To board at a request stop, raise your hand as the train approaches so the driver sees you; trains slow down on the approach; to get off, tell the conductor in good time, and the conductor arranges the stop with the driver.",
         "I fynd ar drên mewn arhosfan ar gais, codwch eich llaw wrth i’r trên nesáu er mwyn i’r gyrrwr eich gweld; mae’r trenau’n arafu wrth nesáu; i ddod oddi arno, dywedwch wrth y gard mewn da bryd, a bydd y gard yn trefnu’r stop gyda’r gyrrwr.",
         _TFW),
    _src("nation", "Nation.Cymru: Sugar Loaf", "Nation.Cymru: Sugar Loaf",
         "Britain’s busiest and quietest railway stations revealed (19 November 2026)", "Nation.Cymru", "Nation.Cymru",
         "The Central Wales Extension Railway opened the line on 8 October 1868; Sugar Loaf was built to serve cottages of railway workers such as signalmen and track gangers, whose children travelled by train to school in Llanwrtyd Wells; it is now a request stop, used mainly by walkers and cyclists, and the tenth least used station in Britain in 2025/26.",
         "Agorodd y Central Wales Extension Railway y lein ar 8 Hydref 1868; codwyd Sugar Loaf i wasanaethu bythynnod gweithwyr y rheilffordd megis signalwyr a gweithwyr y trac, a’u plant yn mynd ar y trên i’r ysgol yn Llanwrtyd; arhosfan ar gais yw hi bellach, a ddefnyddir yn bennaf gan gerddwyr a beicwyr, a’r ddegfed orsaf leiaf ei defnydd ym Mhrydain yn 2025/26.",
         _NATION),
    _src("grace", "Grace’s Guide: Caernarvonshire Railway", "Grace’s Guide: Rheilffordd Sir Gaernarfon",
         "Caernarvonshire Railway", "Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History",
         "Later worked by the LNWR and then the LMS; the line from Afon Wen to Caernarfon closed in December 1964 under the Beeching cuts.",
         "Fe’i gweithiwyd wedyn gan yr LNWR ac yna’r LMS; caeodd y lein o Afon Wen i Gaernarfon yn Rhagfyr 1964 dan doriadau Beeching.",
         _GRACE),
    _src("codes", "Railway Codes: bilingual Welsh station signs", "Railway Codes: arwyddion gorsafoedd dwyieithog",
         "Bilingual Welsh station signs", "Railway Codes and other data", "Railway Codes and other data",
         "Every known instance of Welsh officially used on British stations: Cardiff Central ‘Caerdydd Canolog’ with ‘croeso i Gaerdydd’; Swansea ‘Abertawe’; Newport ‘Casnewydd’ with ‘Croeso i Gasnewydd’; Llanfairpwll with its full long name.",
         "Pob enghraifft hysbys o’r Gymraeg yn swyddogol ar orsafoedd Prydain: Caerdydd Canolog gyda ‘croeso i Gaerdydd’; Abertawe; Casnewydd gyda ‘Croeso i Gasnewydd’; Llanfairpwll gyda’i henw hir llawn.",
         _CODES),
])

TITLE = "The Lost Railway Stations of Wales"
TITLE_CY = "Gorsafoedd Coll Cymru"

# shared cite keys from story-mid-wales-railway (src/lr_midwales_railway.py)
_MWR = "[[cite:mwr-closed,mwr-hansard62]]"
_SIX = "[[cite:mwr-sixbells]]"


def c(*k):
    return "[[cite:" + ",".join(_K + x for x in k) + "]]"


P_EN = [
    "There was a time when the railway reached deep into the valleys of Wales. Crowds sang hymns in the carriages of the first trains, milk churns went by rail from the farms of Ceredigion to the creameries, and the children of a signalman’s cottage on the Sugar Loaf rode the train to school at Llanwrtyd Wells. Little stations and halts stood in fields and at crossroads, each with its name board and its lamp. Most of them are gone now. This is the story of those lost stations: how the railway came to the towns and villages of Wales, the people who worked it, and what happened when the trains stopped.",
    "The Cymry (the Welsh) built and ran these lines: contractors such as David Davies of Llandinam, and the porters, signalmen, gangers and station masters of the country stations, whose names on the boards were in Cymraeg (Welsh). The story of the lost stations is their story too.",
    "|| The age of building | 1860–1868: Carmarthen to Aberystwyth, Ruabon to Barmouth, the Central Wales line" + c("traws", "llr", "dolg", "nation"),
    "|| The report | ‘The Reshaping of British Railways’, published on 27 March 1963: 2,363 stations and 5,000 miles of line marked for closure" + c("h27", "tna"),
    "|| The great closures in Wales | The Brecon lines (December 1962), Caernarfon to Afon Wen (December 1964), Ruabon to Barmouth (18 January 1965), Carmarthen to Aberystwyth (22 February 1965)" + _MWR + c("grace", "llr", "traws"),
    "|| The line that was saved | The Central Wales line, reprieved on 3 March 1964, now the Heart of Wales line" + c("hub"),
    "|| How we know | Recorded: Hansard, the railway companies’ own histories, station accounts and the heritage railways’ records",
    "## The Iron Road Reaches the Villages",
    "The great main lines along the coasts of north and south Wales came first. The 1860s brought the railway into the heart of the country. In the north-east, the Vale of Llangollen Railway opened for goods on 1 December 1861 and for passengers on 2 June 1862, and the line was carried on up the Dee to Corwen in May 1865." + c("llr") + " From there the track climbed past Llandderfel to Bala and along the shore of Llyn Tegid, and on 4 August 1868 the first trains ran into Dolgellau, where the Great Western met the Cambrian line from Barmouth Junction." + c("dolg", "bala"),
    "In the south-west, a line opened north from Carmarthen to Cynwyl Elfed in 1860 and reached Pencader and Llandysul in 1864. In 1866 the Manchester and Milford Railway carried it on through Lampeter to Strata Florida, and in 1867 it reached Aberystwyth." + c("traws") + " Its builders dreamed of a trunk line from Lancashire to the great harbour at Milford Haven, over the hills by Llanidloes. In April 1864 the company signed a contract with David Davies of Llandinam and Frederick Beeston to build the 27 miles from Pencader to Pontrhydfendigaid. The mountain section was never built. Davies himself told his workmen at a dinner that he would not carry the line over the hills to Llanidloes, because it might not pay." + c("hanes"),
    "-> person-david-davies-llandinam.html | David Davies of Llandinam",
    "Through the middle of Wales, the Central Wales Extension Railway opened its line on 8 October 1868, and with it the long route from Craven Arms by Knighton, Llandrindod Wells and Llandovery to Llanelli and Swansea was complete." + c("nation"),
    "The arrival of a railway was a great day. When the Cambrian’s first train left Borth for Machynlleth, Aberystwyth emptied onto the road. A hundred people took the first train at half past eight in the morning; 530 more took tickets for the one o’clock train of thirty coaches, packed to the doors, and those who failed to find a seat formed an avenue a mile long through which it steamed out. In the carriages, the old history of the Cambrian records, the passengers talked, ate, drank and ‘sang hymns’." + c("gasq"),
    "## Country Stations and Their People",
    "A country station was a small world of its own. In 1924 Dolgellau, a busy station in a market town, had a station master, clerks, signalmen, porters and guards. That year it took £6,577 in passenger fares, £1,485 in parcels and £9,930 in goods, £17,992 in all." + c("dolg") + " The station master was a figure in the community. In the early days of the Cambrian, its historian wrote, station masters were important men, often wearing tall silk hats, though some were thought well paid on 15 or 16 shillings a week." + c("gasq"),
    "They had to think quickly. When an excursion rush to the sea used up every ticket at Carno, the station master, a man called Burke, booked thirty or forty farm labourers on cattle tickets rather than leave them behind on the platform." + c("gasq"),
    "Chapels and Sunday Schools filled the trains. As early as 1860, when six trains a day ran each way between Oswestry and Welshpool, a Sunday School trip advertised ‘covered carriages, 1s.; first-class, 2s.’ for the return journey. In later years the Cambrian carried hosts of excursionists every year from the valleys of south Wales to the resorts of Cardigan Bay." + c("gasq") + "",
    "-> story-valleys-to-the-wells.html | When the Valleys Went to the Wells",
    "The farms used the railway every day. On the Carmarthen to Aberystwyth line the traffic from the beginning included livestock, milk and cheese, and in the twentieth century the churns went by train to the creameries at Pont Llanio near Tregaron, Felin Fach and Newcastle Emlyn." + c("traws") + " The railways also ended an older way of life. Long-distance cattle droving, which had taken Welsh black cattle on foot to the fairs of England for centuries, came to an end with the railways, once the network was in place from the late 1850s. Sheep droving went on well into the twentieth century. Dai Jones of Abergwesyn, one of the last of the drovers, still walked sheep over the hills to Brecon market." + c("llang"),
    "-> story-end-of-the-drove.html | The End of the Drove",
    "## Halts and Request Stops",
    "Not every stopping place had a building. Many were simple halts: a short platform, a nameboard, a lamp and a shelter, where a train stopped only if someone wanted it to. The rule has hardly changed. To board at a request stop today, you raise your hand as the train comes in sight, and it slows down so that the driver can see you; to get off, you tell the conductor in good time and the conductor arranges the stop with the driver." + c("tfw"),
    "One of the most remarkable halts in Wales is Sugar Loaf, high on the Central Wales line between Llanwrtyd Wells and Llandovery. It was built to serve the cottages of the railway’s own workers, signalmen and track gangers, who lived on that lonely summit, and their children travelled down by train to school in Llanwrtyd Wells. Sugar Loaf is still a request stop, used now mainly by walkers and cyclists, and in 2025/26 it was the tenth least used station in Britain." + c("nation"),
    "## The Names on the Boards",
    "The name board was the first thing a traveller saw, and the names were Welsh. The railway companies often spelt them in their own way. Dolgellau station was ‘Dolgelly’, then ‘Dolgelley’, and took its true Welsh spelling only in 1960." + c("dolg") + " Gowerton, on the line from Pontarddulais to Swansea, was called Gower Road until 8 June 1886." + c("clyne"),
    "A name could be fought over. When the Manchester and Milford built its station near Pontrhydfendigaid, Lord Lisburne of Trawsgoed, who held nearly all the land between Tregaron and Pontrhydfendigaid, wanted it called Ystrad Meurig. The company named it Strata Florida, after the great abbey of the princes of Deheubarth nearby." + c("hanes"),
    "Today the boards of Wales speak both languages: Caerdydd Canolog at Cardiff Central, with ‘croeso i Gaerdydd’ beneath; Abertawe at Swansea; Casnewydd at Newport. Llanfairpwll in Anglesey carries its full long name on its board, letter by letter." + c("codes") + " On the shore of Llyn Tegid, the company that brought trains back to the old Bala line in 1972, Rheilffordd Llyn Tegid, was the first company ever registered in the Welsh language." + c("bala"),
    "## The Report of 27 March 1963",
    "By the early 1960s the railways were losing money, and the Government was paying the railways a subsidy of about £150 million. On 27 March 1963 the British Railways Board, under its chairman Dr Richard Beeching, published ‘The Reshaping of British Railways’. That afternoon Ernest Marples, the Minister of Transport, told the House of Commons that the Government agreed extensive reshaping was essential, and that he would meet the bus companies on 9 April." + c("h27") + " The report marked 2,363 stations and 5,000 miles of line for closure, over half of all the stations in Britain and nearly a third of the route miles." + c("tna"),
    "Welsh members stood up for their country. On 29 April 1963 T. W. Jones, Member for Merioneth, told the House: ‘I speak tonight as a Welshman … For practical purposes, Wales will be denuded of all its railway system.’ Only Chester to Holyhead and Bristol to Fishguard would be left, and Merioneth would have nothing but the Cambrian coast line. He told how, one day the summer before, about 100 passengers had been left stranded at Barmouth station because the train was full, yet the line from Barmouth to Ruabon was to close. And he told how the branch from Bala to Blaenau Ffestiniog had been shut and its track lifted, just as thousands of workers were needed to build the atomic power station at Trawsfynydd beside it." + c("h29"),
    "## The Brecon Lines and the Long Winter",
    "Brecon had lost its trains even before the report came out. Four railway lines met there, the Mid-Wales line from Moat Lane and the Hereford line among them, and in 1962 all four were marked for closure together. The last passenger trains ran at the end of December 1962." + _MWR + " On Sunday 30 December a farewell excursion of the Stephenson Locomotive Society ran from Shrewsbury down the Mid-Wales line through Rhayader and Builth Wells to Brecon, the last train ever to cover the whole route." + _SIX,
    "-> story-mid-wales-railway.html | The Lost Line: the Mid-Wales Railway",
    "Then came one of the hardest winters of the century. The buses that were to take the trains’ place were due to start on 1 January 1963. Tudor Watkins, Member for Brecon and Radnor, told the Commons in April that for 10 weeks the buses had not reached St Harmon, Pantydwr and Tylwch in Radnorshire, nor Llangorse and Trefeinon in Breconshire. ‘42 stations are to be closed in one constituency,’ he said, and if he stopped for a minute and a half at each of them, the time a train stood at a platform, he would speak for a very long time." + c("h30"),
    "## The Closures of 1964 and 1965",
    "The other country lines followed. The line from Caernarfon south to Afon Wen, through Pant Glas and Bryncir, closed in December 1964." + c("grace") + " On the Pontarddulais to Swansea branch, through Gowerton, Dunvant, Killay and Mumbles Road, the passenger trains ran for the last time in June 1964, and Swansea Victoria station closed with them." + c("clyne", "hub"),
    "The Ruabon to Barmouth line was to close on 18 January 1965, and it did, with its stations at Llangollen, Corwen, Bala Junction, Llanuwchllyn and Dolgellau. Goods traffic went on until 1968." + c("llr", "bala", "dolg") + " The Carmarthen to Aberystwyth line ended in water. In December 1964 the River Ystwyth in flood washed away the track near Llanilar, and trains never ran to Aberystwyth again. The last passenger train from Lampeter to Carmarthen ran on 22 February 1965." + c("traws"),
    "Yet the milk kept the southern end alive. Milk trains ran to the creamery at Pont Llanio until 1970, and to Felin Fach and Newcastle Emlyn until 1973; the last milk train ran in September 1973, and the track was lifted in 1975." + c("traws", "gwili") + " Henllan, on the Newcastle Emlyn branch, had had its station since 1895; it closed with the line in 1973." + c("heneb"),
    "## The Line That Was Saved",
    "One great line was fought for and saved. The Central Wales line, from Craven Arms to Llanelli and Swansea, had been put forward for closure even before the report. Tudor Watkins and Lady Megan Lloyd George, Member for Carmarthen, sat together for two days at the public inquiry. The consultative committee found that widespread hardship would follow, for the main section ran 100 miles through a rural district where no bus could take the train’s place. Watkins spoke for his constituents ‘and the redundant railwayman’." + c("h30"),
    "-> person-megan-lloyd-george.html | Megan Lloyd George",
    "On 3 March 1964 Marples refused to close it. The line served towns and villages in central Wales, some with no other public transport and few with even a daily bus, and it linked Swansea and west Wales with the north of England. Even so, between Llandovery and Craven Arms only Knighton and Llandrindod Wells took more than £5 a day at the booking office. A second threat came in 1967 and was turned down on social grounds, and in 1972 the 78¾ miles from Craven Arms to Pantyffynnon were made a light railway to save money." + c("hub") + " The line runs still, as the Heart of Wales line, with its request stops at the little halts.",
    "## What Survives",
    "The lost lines have not all vanished. At Dolgellau the station was pulled down in the late 1970s, and the A470 bypass now runs along a mile and a half of the old trackbed; beyond the town the line by Penmaenpool and Arthog to Morfa Mawddach is the Mawddach Trail, for walkers and cyclists." + c("dolg") + " In the Clyne Valley above Swansea, the city council bought about 700 acres in 1980, the old track among them, and made it a path that is now part of National Cycle Network route 4." + c("clyne") + " At Pant Glas, between Caernarfon and Afon Wen, the old station building stood beside the former line when it was photographed in 2007.",
    "Others have trains again, run by volunteers. At Llangollen the Flint and Deeside Railway Preservation Society began work in 1972, secured a lease on the station in 1975 and held its first open day on 13 September that year. Its trains reached Berwyn in 1986, Glyndyfrdwy in 1993 and Carrog in 1996, and the new station at Corwen opened on 2 June 2023." + c("llr") + " At Llanuwchllyn, at the head of Llyn Tegid, the local engineer George Barnes and Tom Jones CBE saw what the lakeside line could be. Laid with 2-foot track and equipment from the slate quarries of the north, the Bala Lake Railway opened in 1972, and every train starts from the old Great Western station, which keeps its buildings and signal box." + c("bala", "gltw"),
    "On the Carmarthen line the Gwili Railway Company was formed in April 1975 and bought 8 miles of trackbed between Abergwili Junction and Llanpumsaint. Its first passenger train ran in 1978. From its base at Bronwydd Arms, three miles north of Carmarthen, its trains now run about 4 miles beside the River Gwili." + c("gwili") + " At Henllan a short stretch of the Newcastle Emlyn branch has come back to life as the Teifi Valley Railway." + c("heneb") + " And above Merthyr Tydfil the Brecon Mountain Railway runs from Pant to Torpantau on part of the old Brecon and Merthyr line of 1859, past the reservoir at Pontsticill." + c("gltw"),
    "-> story-corris-railway.html | The Corris Railway",
    "-> town-dolgellau.html | Dolgellau",
    "-> town-tregaron.html | Tregaron",
    "-> town-lampeter.html | Lampeter",
    "Look closely in the Welsh countryside and the lost stations are still there: a platform edge in the grass, a station house with a bay window and a garden where the goods yard was, a bridge that carries a lane over nothing, a straight green track running away through the fields. They were named in Cymraeg, worked by the people of the parishes they served, and for a hundred years they carried the milk, the parcels, the Sunday Schools and the excursionists of the villages of Wales. The trains have gone from most of them, but the names on the old boards still mark the map of Wales.",
    "## Further Reading",
    "C. P. Gasquoine’s The Story of the Cambrian (1922) is free on Project Gutenberg and tells the coming of the railway to mid Wales in the words of the time. Hansard for 27 March, 29 April and 30 April 1963 gives the report and the Welsh members’ answers to it. Traws Link Cymru sets out the history of the Carmarthen to Aberystwyth line, and Hanes y Bont the story of the Manchester and Milford at Pontrhydfendigaid. The Llangollen Railway, the Bala Lake Railway Trust and the Gwili Railway each tell their own line’s story, and the dolgellau.wales site has the station at Dolgellau in detail.",
]

P_CY = [
    "Bu adeg pan gyrhaeddai’r rheilffordd ymhell i gymoedd Cymru. Canai tyrfaoedd emynau yng ngherbydau’r trenau cyntaf, âi caniau llaeth ar y trên o ffermydd Ceredigion i’r hufenfeydd, ac âi plant bwthyn signalwr ar y Sugar Loaf ar y trên i’r ysgol yn Llanwrtyd. Safai gorsafoedd ac arosfannau bach mewn caeau ac ar groesffyrdd, pob un â’i bwrdd enw a’i lamp. Mae’r rhan fwyaf ohonynt wedi mynd bellach. Dyma hanes y gorsafoedd coll: sut y daeth y rheilffordd i drefi a phentrefi Cymru, y bobl a’i gweithiai, a beth a ddigwyddodd pan beidiodd y trenau.",
    "Y Cymry a gododd ac a redodd y leiniau hyn: contractwyr fel David Davies, Llandinam, a phorthorion, signalwyr, gweithwyr trac a gorsaf-feistri gorsafoedd y wlad, a Chymraeg oedd yr enwau ar eu byrddau. Eu hanes hwy hefyd yw hanes y gorsafoedd coll.",
    "|| Oes yr adeiladu | 1860–1868: Caerfyrddin i Aberystwyth, Rhiwabon i Abermaw, Lein Canolbarth Cymru" + c("traws", "llr", "dolg", "nation"),
    "|| Yr adroddiad | ‘The Reshaping of British Railways’, a gyhoeddwyd ar 27 Mawrth 1963: 2,363 o orsafoedd a 5,000 milltir o lein i’w cau" + c("h27", "tna"),
    "|| Y cau mawr yng Nghymru | Leiniau Aberhonddu (Rhagfyr 1962), Caernarfon i Afon Wen (Rhagfyr 1964), Rhiwabon i Abermaw (18 Ionawr 1965), Caerfyrddin i Aberystwyth (22 Chwefror 1965)" + _MWR + c("grace", "llr", "traws"),
    "|| Y lein a achubwyd | Lein Canolbarth Cymru, a gafodd ei hachub ar 3 Mawrth 1964, Lein Calon Cymru heddiw" + c("hub"),
    "|| Sut y gwyddom | Wedi’i gofnodi: Hansard, hanesion y cwmnïau rheilffordd eu hunain, cyfrifon gorsafoedd a chofnodion y rheilffyrdd treftadaeth",
    "## Y Ffordd Haearn yn Cyrraedd y Pentrefi",
    "Daeth y prif leiniau mawr ar hyd arfordiroedd y gogledd a’r de yn gyntaf. Yn y 1860au daeth y rheilffordd i galon y wlad. Yn y gogledd-ddwyrain, agorodd Rheilffordd Dyffryn Llangollen i nwyddau ar 1 Rhagfyr 1861 ac i deithwyr ar 2 Mehefin 1862, ac estynnwyd y lein i fyny dyffryn Dyfrdwy i Gorwen ym Mai 1865." + c("llr") + " Oddi yno dringai’r trac heibio i Landderfel i’r Bala ac ar hyd glan Llyn Tegid, ac ar 4 Awst 1868 rhedodd y trenau cyntaf i Ddolgellau, lle cyfarfu’r Great Western â lein y Cambrian o Gyffordd Abermaw." + c("dolg", "bala"),
    "Yn y de-orllewin, agorodd lein tua’r gogledd o Gaerfyrddin i Gynwyl Elfed yn 1860 a chyrraedd Pencader a Llandysul yn 1864. Yn 1866 aeth Rheilffordd Manceinion ac Aberdaugleddau â hi ymlaen drwy Lanbedr Pont Steffan i Ystrad Fflur, ac yn 1867 cyrhaeddodd Aberystwyth." + c("traws") + " Breuddwydiai ei hadeiladwyr am brif lein o swydd Gaerhirfryn i harbwr mawr Aberdaugleddau, dros y bryniau heibio i Lanidloes. Yn Ebrill 1864 arwyddodd y cwmni gytundeb â David Davies, Llandinam, a Frederick Beeston i adeiladu’r 27 milltir o Bencader i Bontrhydfendigaid. Ni chodwyd y darn dros y mynydd erioed. Dywedodd Davies ei hun wrth ei weithwyr mewn cinio na fyddai’n mynd â’r lein dros y bryniau i Lanidloes, am na fyddai efallai’n talu." + c("hanes"),
    "-> person-david-davies-llandinam.html | David Davies, Llandinam",
    "Drwy ganol Cymru, agorodd y Central Wales Extension Railway ei lein ar 8 Hydref 1868, a chyda hi roedd y ffordd hir o Craven Arms drwy Drefyclo, Llandrindod a Llanymddyfri i Lanelli ac Abertawe yn gyflawn." + c("nation"),
    "Diwrnod mawr oedd dyfodiad rheilffordd. Pan adawodd trên cyntaf y Cambrian y Borth am Fachynlleth, gwagiodd Aberystwyth i’r ffordd. Aeth cant o bobl ar y trên cyntaf am hanner awr wedi wyth y bore; prynodd 530 arall docynnau i drên un o’r gloch o ddeg ar hugain o gerbydau, yn llawn i’r drysau, a ffurfiodd y rhai a fethodd gael lle rodfa filltir o hyd y stemiodd y trên drwyddi. Yn y cerbydau, medd hen hanes y Cambrian, bu’r teithwyr yn siarad, yn bwyta, yn yfed ac yn canu emynau." + c("gasq"),
    "## Gorsafoedd y Wlad a’u Pobl",
    "Byd bach ar ei ben ei hun oedd gorsaf wledig. Yn 1924 roedd gan Ddolgellau, gorsaf brysur mewn tref farchnad, orsaf-feistr, clercod, signalwyr, porthorion a gardiau. Y flwyddyn honno cymerodd £6,577 mewn tocynnau teithwyr, £1,485 mewn parseli a £9,930 mewn nwyddau, £17,992 i gyd." + c("dolg") + " Roedd yr orsaf-feistr yn ŵr o bwys yn y gymdogaeth. Yn nyddiau cynnar y Cambrian, ysgrifennodd ei hanesydd, roedd gorsaf-feistri’n wŷr pwysig, yn aml mewn hetiau sidan uchel, er bod rhai’n cael eu hystyried yn gyfoethog ar 15 neu 16 swllt yr wythnos." + c("gasq"),
    "Roedd rhaid iddynt feddwl yn gyflym. Pan aeth pob tocyn yng Ngharno mewn rhuthr i’r môr, rhoddodd yr orsaf-feistr, gŵr o’r enw Burke, docynnau gwartheg i ddeg ar hugain neu ddeugain o weision ffermydd yn hytrach na’u gadael ar y platfform." + c("gasq"),
    "Llenwai’r capeli a’r Ysgolion Sul y trenau. Mor gynnar ag 1860, pan redai chwe thrên y dydd bob ffordd rhwng Croesoswallt a’r Trallwng, hysbysebai trip Ysgol Sul gerbydau dan do am swllt a’r dosbarth cyntaf am ddau swllt am y daith yno ac yn ôl. Yn y blynyddoedd wedyn cariai’r Cambrian dyrfaoedd o deithwyr bob blwyddyn o gymoedd y de i drefi glan môr Bae Ceredigion." + c("gasq") + "",
    "-> story-valleys-to-the-wells.html | Pan Aeth y Cymoedd i’r Ffynhonnau",
    "Defnyddiai’r ffermydd y rheilffordd bob dydd. Ar lein Caerfyrddin i Aberystwyth roedd anifeiliaid, llaeth a chaws ymhlith y nwyddau o’r dechrau, ac yn yr ugeinfed ganrif âi’r caniau ar y trên i hufenfeydd Pont Llanio ger Tregaron, Felin-fach a Chastellnewydd Emlyn." + c("traws") + " Daeth y rheilffyrdd hefyd â hen ffordd o fyw i ben. Daeth porthmona gwartheg pell, a fu’n mynd â gwartheg duon Cymreig ar droed i ffeiriau Lloegr am ganrifoedd, i ben gyda’r rheilffyrdd, unwaith yr oedd y rhwydwaith yn ei le o ddiwedd y 1850au. Parhaodd porthmona defaid ymhell i’r ugeinfed ganrif. Roedd Dai Jones, Abergwesyn, un o’r olaf o’r porthmyn, yn dal i gerdded defaid dros y bryniau i farchnad Aberhonddu." + c("llang"),
    "-> story-end-of-the-drove.html | Diwedd y Daith",
    "## Arosfannau a Stopio ar Gais",
    "Nid oedd adeilad ym mhob man aros. Arosfannau syml oedd llawer ohonynt: platfform byr, bwrdd enw, lamp a chysgodfa, lle stopiai trên dim ond os oedd rhywun ei eisiau. Prin fod y drefn wedi newid. I fynd ar drên mewn arhosfan ar gais heddiw, rydych yn codi eich llaw wrth i’r trên ddod i’r golwg, ac mae’n arafu er mwyn i’r gyrrwr eich gweld; i ddod oddi arno, rydych yn dweud wrth y gard mewn da bryd a’r gard sy’n trefnu’r stop gyda’r gyrrwr." + c("tfw"),
    "Un o arosfannau hynotaf Cymru yw Sugar Loaf, yn uchel ar Lein Canolbarth Cymru rhwng Llanwrtyd a Llanymddyfri. Fe’i codwyd i wasanaethu bythynnod gweithwyr y rheilffordd ei hun, signalwyr a gweithwyr y trac, a drigai ar y copa unig hwnnw, ac âi eu plant i lawr ar y trên i’r ysgol yn Llanwrtyd. Mae Sugar Loaf yn dal yn arhosfan ar gais, a ddefnyddir bellach yn bennaf gan gerddwyr a beicwyr, ac yn 2025/26 hi oedd y ddegfed orsaf leiaf ei defnydd ym Mhrydain." + c("nation"),
    "## Yr Enwau ar y Byrddau",
    "Y bwrdd enw oedd y peth cyntaf a welai teithiwr, a Chymraeg oedd yr enwau. Yn aml sillafai’r cwmnïau rheilffordd hwy yn eu ffordd eu hunain. ‘Dolgelly’ oedd gorsaf Dolgellau, yna ‘Dolgelley’, a dim ond yn 1960 y cafodd ei sillafiad Cymraeg cywir." + c("dolg") + " Gower Road oedd enw Tre-gŵyr, ar y lein o Bontarddulais i Abertawe, hyd 8 Mehefin 1886." + c("clyne"),
    "Gallai enw fod yn destun ymrafael. Pan gododd y Manchester and Milford ei gorsaf ger Pontrhydfendigaid, mynnai’r Arglwydd Lisburne o Drawsgoed, a ddaliai bron yr holl dir rhwng Tregaron a Phontrhydfendigaid, ei galw’n Ystrad Meurig. Strata Florida a roddodd y cwmni arni, ar ôl abaty mawr tywysogion y Deheubarth gerllaw." + c("hanes"),
    "Heddiw mae byrddau Cymru’n siarad y ddwy iaith: Caerdydd Canolog, gyda ‘croeso i Gaerdydd’ oddi tano; Abertawe; Casnewydd. Mae Llanfairpwll ym Môn yn dangos ei henw hir llawn ar ei bwrdd, lythyren wrth lythyren." + c("codes") + " Ar lan Llyn Tegid, y cwmni a ddaeth â threnau’n ôl i hen lein y Bala yn 1972, Rheilffordd Llyn Tegid, oedd y cwmni cyntaf erioed a gofrestrwyd yn Gymraeg." + c("bala"),
    "## Adroddiad 27 Mawrth 1963",
    "Erbyn dechrau’r 1960au roedd y rheilffyrdd yn colli arian, ac roedd y Llywodraeth yn talu cymhorthdal o tua £150 miliwn i’r rheilffyrdd. Ar 27 Mawrth 1963 cyhoeddodd Bwrdd Rheilffyrdd Prydain, dan ei gadeirydd Dr Richard Beeching, ‘The Reshaping of British Railways’. Y prynhawn hwnnw dywedodd Ernest Marples, y Gweinidog Trafnidiaeth, wrth Dŷ’r Cyffredin fod y Llywodraeth yn cytuno bod angen ail-lunio helaeth, ac y byddai’n cyfarfod â’r cwmnïau bysiau ar 9 Ebrill." + c("h27") + " Nododd yr adroddiad 2,363 o orsafoedd a 5,000 milltir o lein i’w cau, dros hanner holl orsafoedd Prydain a bron draean o’r milltiroedd." + c("tna"),
    "Safodd aelodau Cymru dros eu gwlad. Ar 29 Ebrill 1963 dywedodd T. W. Jones, yr Aelod dros Feirionnydd, wrth y Tŷ ei fod yn siarad fel Cymro, ac na fyddai gan Gymru, i bob pwrpas, unrhyw reilffordd ar ôl. Dim ond Caer i Gaergybi a Bryste i Abergwaun a fyddai’n aros, ac ni fyddai gan Feirionnydd ddim ond lein arfordir y Cambrian. Adroddodd sut, un diwrnod yr haf cynt, y gadawyd tua 100 o deithwyr yn sownd yng ngorsaf Abermaw am fod y trên yn llawn, ac eto roedd y lein o Abermaw i Riwabon i gau. Ac adroddodd sut y caewyd y gangen o’r Bala i Flaenau Ffestiniog a chodi ei chledrau, yr union adeg yr oedd angen miloedd o weithwyr i godi’r atomfa yn Nhrawsfynydd wrth ei hymyl." + c("h29"),
    "## Leiniau Aberhonddu a’r Gaeaf Hir",
    "Roedd Aberhonddu wedi colli ei threnau hyd yn oed cyn i’r adroddiad ymddangos. Cyfarfu pedair lein yno, lein y Canolbarth o Moat Lane a lein Henffordd yn eu plith, ac yn 1962 nodwyd y pedair i’w cau gyda’i gilydd. Rhedodd y trenau teithwyr olaf ddiwedd Rhagfyr 1962." + _MWR + " Ddydd Sul 30 Rhagfyr rhedodd gwibdaith ffarwél Cymdeithas Locomotifau Stephenson o’r Amwythig i lawr lein y Canolbarth drwy Raeadr Gwy a Llanfair-ym-Muallt i Aberhonddu, y trên olaf erioed i deithio’r ffordd gyfan." + _SIX,
    "-> story-mid-wales-railway.html | Y Lein a Gollwyd: Rheilffordd Canolbarth Cymru",
    "Yna daeth un o aeafau caletaf y ganrif. Roedd y bysiau a oedd i gymryd lle’r trenau i ddechrau ar 1 Ionawr 1963. Dywedodd Tudor Watkins, yr Aelod dros Frycheiniog a Maesyfed, wrth Dŷ’r Cyffredin ym mis Ebrill na fu’r bysiau’n cyrraedd Sain Harmon, Pantydwr a Thylwch yn Sir Faesyfed, na Llangors a Threfeinon yn Sir Frycheiniog, am 10 wythnos. Roedd 42 o orsafoedd i gau mewn un etholaeth, meddai, a phe bai’n aros am funud a hanner wrth bob un, yr amser y safai trên wrth blatfform, byddai’n siarad am amser maith iawn." + c("h30"),
    "## Cau 1964 a 1965",
    "Dilynodd leiniau eraill y wlad. Caeodd y lein o Gaernarfon tua’r de i Afon Wen, drwy Bant Glas a Bryncir, yn Rhagfyr 1964." + c("grace") + " Ar gangen Pontarddulais i Abertawe, drwy Dre-gŵyr, Dynfant, Cilâ a Mumbles Road, rhedodd y trenau teithwyr am y tro olaf ym Mehefin 1964, a chaeodd gorsaf Abertawe Victoria gyda hwy." + c("clyne", "hub"),
    "Roedd lein Rhiwabon i Abermaw i gau ar 18 Ionawr 1965, a dyna a ddigwyddodd, gyda’i gorsafoedd yn Llangollen, Corwen, Cyffordd y Bala, Llanuwchllyn a Dolgellau. Parhaodd y nwyddau tan 1968." + c("llr", "bala", "dolg") + " Mewn dŵr y daeth diwedd lein Caerfyrddin i Aberystwyth. Yn Rhagfyr 1964 golchodd afon Ystwyth mewn llif y trac i ffwrdd ger Llanilar, ac ni redodd trên i Aberystwyth fyth wedyn. Rhedodd y trên teithwyr olaf o Lanbedr Pont Steffan i Gaerfyrddin ar 22 Chwefror 1965." + c("traws"),
    "Ac eto cadwodd y llaeth y pen deheuol yn fyw. Rhedodd trenau llaeth i hufenfa Pont Llanio tan 1970, ac i Felin-fach a Chastellnewydd Emlyn tan 1973; rhedodd y trên llaeth olaf ym Medi 1973, a chodwyd y trac yn 1975." + c("traws", "gwili") + " Bu gorsaf yn Henllan, ar gangen Castellnewydd Emlyn, er 1895; caeodd gyda’r lein yn 1973." + c("heneb"),
    "## Y Lein a Achubwyd",
    "Bu brwydr dros un lein fawr, a chafodd ei hachub. Roedd Lein Canolbarth Cymru, o Craven Arms i Lanelli ac Abertawe, wedi’i chynnig i’w chau hyd yn oed cyn yr adroddiad. Eisteddodd Tudor Watkins a’r Fonesig Megan Lloyd George, yr Aelod dros Gaerfyrddin, gyda’i gilydd am ddau ddiwrnod yn yr ymchwiliad cyhoeddus. Barnodd y pwyllgor ymgynghorol y byddai caledi eang yn dilyn, gan fod y brif ran yn rhedeg 100 milltir drwy ardal wledig lle na allai bws gymryd lle’r trên. Siaradodd Watkins dros ei etholwyr a thros weithwyr y rheilffordd a fyddai’n colli eu gwaith." + c("h30"),
    "-> person-megan-lloyd-george.html | Megan Lloyd George",
    "Ar 3 Mawrth 1964 gwrthododd Marples ei chau. Gwasanaethai’r lein drefi a phentrefi yng nghanolbarth Cymru, rhai heb drafnidiaeth gyhoeddus arall a phrin yr un ohonynt â hyd yn oed fws dyddiol, a chysylltai Abertawe a gorllewin Cymru â gogledd Lloegr. Er hynny, rhwng Llanymddyfri a Craven Arms dim ond Trefyclo a Llandrindod a gymerai fwy na £5 y dydd yn y swyddfa docynnau. Daeth ail fygythiad yn 1967 a gwrthodwyd ef ar dir cymdeithasol, ac yn 1972 gwnaed y 78¾ milltir o Craven Arms i Bantyffynnon yn rheilffordd ysgafn i arbed arian." + c("hub") + " Mae’r lein yn dal i redeg, fel Lein Calon Cymru, gyda’i harosfannau ar gais yn yr hen orsafoedd bach.",
    "## Yr Hyn Sydd ar Ôl",
    "Nid yw’r leiniau coll i gyd wedi diflannu. Yn Nolgellau tynnwyd yr orsaf i lawr ddiwedd y 1970au, ac mae ffordd osgoi’r A470 bellach yn rhedeg ar hyd milltir a hanner o’r hen drac; y tu hwnt i’r dref mae’r lein heibio i Benmaenpwl ac Arthog i Forfa Mawddach yn Llwybr Mawddach, i gerddwyr a beicwyr." + c("dolg") + " Yng Nghwm Clun uwchben Abertawe, prynodd cyngor y ddinas tua 700 erw yn 1980, gyda’r hen drac yn eu plith, a’i wneud yn llwybr sydd bellach yn rhan o lwybr 4 y Rhwydwaith Beicio Cenedlaethol." + c("clyne") + " Ym Mhant Glas, rhwng Caernarfon ac Afon Wen, roedd hen adeilad yr orsaf yn sefyll wrth yr hen lein pan dynnwyd ei lun yn 2007.",
    "Mae trenau eto ar eraill, yn cael eu rhedeg gan wirfoddolwyr. Yn Llangollen dechreuodd Cymdeithas Cadw Rheilffordd y Fflint a Glannau Dyfrdwy ar y gwaith yn 1972, cafodd brydles ar yr orsaf yn 1975 a chynnal ei diwrnod agored cyntaf ar 13 Medi y flwyddyn honno. Cyrhaeddodd ei threnau Berwyn yn 1986, Glyndyfrdwy yn 1993 a Charrog yn 1996, ac agorodd yr orsaf newydd yng Nghorwen ar 2 Mehefin 2023." + c("llr") + " Yn Llanuwchllyn, ym mhen Llyn Tegid, gwelodd y peiriannydd lleol George Barnes a Tom Jones CBE beth allai’r lein ar lan y llyn fod. Gyda thrac 2 droedfedd ac offer o chwareli llechi’r gogledd, agorodd Rheilffordd Llyn Tegid yn 1972, ac mae pob trên yn cychwyn o hen orsaf y Great Western, sy’n cadw ei hadeiladau a’i chaban signal." + c("bala", "gltw"),
    "Ar lein Caerfyrddin ffurfiwyd Cwmni Rheilffordd Gwili yn Ebrill 1975 a phrynodd 8 milltir o hen drac rhwng Cyffordd Abergwili a Llanpumsaint. Rhedodd ei drên teithwyr cyntaf yn 1978. O’i chartref ym Mronwydd Arms, dair milltir i’r gogledd o Gaerfyrddin, mae ei threnau’n rhedeg tua 4 milltir ar lan afon Gwili bellach." + c("gwili") + " Yn Henllan mae darn byr o gangen Castellnewydd Emlyn wedi dod yn fyw eto fel Rheilffordd Dyffryn Teifi." + c("heneb") + " Ac uwchben Merthyr Tudful mae Rheilffordd Mynydd Brycheiniog yn rhedeg o Pant i Dorpantau ar ran o hen lein Aberhonddu a Merthyr o 1859, heibio i gronfa ddŵr Pontsticill." + c("gltw"),
    "-> story-corris-railway.html | Rheilffordd Corris",
    "-> town-dolgellau.html | Dolgellau",
    "-> town-tregaron.html | Tregaron",
    "-> town-lampeter.html | Llanbedr Pont Steffan",
    "Edrychwch yn ofalus yng nghefn gwlad Cymru ac mae’r gorsafoedd coll yno o hyd: ymyl platfform yn y glaswellt, tŷ gorsaf â ffenest fwa a gardd lle bu’r iard nwyddau, pont sy’n cario lôn dros ddim, llwybr gwyrdd syth yn rhedeg i ffwrdd drwy’r caeau. Cymraeg oedd eu henwau, pobl y plwyfi a wasanaethent a’u gweithiai, ac am gan mlynedd buont yn cario llaeth, parseli, Ysgolion Sul a theithwyr pentrefi Cymru. Mae’r trenau wedi mynd o’r rhan fwyaf ohonynt, ond mae’r enwau ar yr hen fyrddau yn dal i nodi map Cymru.",
    "## Darllen Pellach",
    "Mae The Story of the Cambrian gan C. P. Gasquoine (1922) am ddim ar Project Gutenberg ac yn adrodd dyfodiad y rheilffordd i’r canolbarth yng ngeiriau’r oes. Mae Hansard am 27 Mawrth, 29 Ebrill a 30 Ebrill 1963 yn rhoi’r adroddiad ac atebion aelodau Cymru iddo. Mae Traws Link Cymru yn gosod allan hanes lein Caerfyrddin i Aberystwyth, a Hanes y Bont hanes y Manchester and Milford ym Mhontrhydfendigaid. Mae Rheilffordd Llangollen, Ymddiriedolaeth Rheilffordd Llyn Tegid a Rheilffordd Gwili bob un yn adrodd hanes eu lein eu hunain, ac mae gwefan dolgellau.wales yn disgrifio gorsaf Dolgellau yn fanwl.",
]

STORY = dict(id="lost-railway-stations", era="industrial", art="book", mins=12, figs={},
  people=["david-davies-llandinam", "megan-lloyd-george"],
  places=[],
  links=[("story-mid-wales-railway.html", "The Lost Line: the Mid-Wales Railway", "Y Lein a Gollwyd: Rheilffordd Canolbarth Cymru"),
         ("story-corris-railway.html", "The Corris Railway", "Rheilffordd Corris"),
         ("story-end-of-the-drove.html", "The End of the Drove", "Diwedd y Daith"),
         ("story-valleys-to-the-wells.html", "When the Valleys Went to the Wells", "Pan Aeth y Cymoedd i’r Ffynhonnau"),
         ("story-erwood.html", "Erwood: Where the Drovers Crossed the Wye", "Erwyd: Lle Croesai’r Porthmyn afon Gwy"),
         ("person-david-davies-llandinam.html", "David Davies of Llandinam", "David Davies, Llandinam"),
         ("person-megan-lloyd-george.html", "Megan Lloyd George", "Megan Lloyd George"),
         ("town-dolgellau.html", "Dolgellau", "Dolgellau"),
         ("town-tregaron.html", "Tregaron", "Tregaron"),
         ("town-lampeter.html", "Lampeter", "Llanbedr Pont Steffan")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The closed lines and lost halts of Wales: the railway reaching the villages in the 1860s, station masters, Sunday School trips and milk trains, the request stop at Sugar Loaf, the Welsh names on the boards, the report of 27 March 1963 and the closures from Brecon to Barmouth and Aberystwyth, the Central Wales line that was saved, and the heritage railways at Llangollen, Bala, Gwili and Pant.",
  sumCy="Leiniau caeedig ac arosfannau coll Cymru: y rheilffordd yn cyrraedd y pentrefi yn y 1860au, gorsaf-feistri, tripiau Ysgol Sul a threnau llaeth, yr arhosfan ar gais ar y Sugar Loaf, yr enwau Cymraeg ar y byrddau, adroddiad 27 Mawrth 1963 a’r cau o Aberhonddu i Abermaw ac Aberystwyth, Lein Canolbarth Cymru a achubwyd, a’r rheilffyrdd treftadaeth yn Llangollen, y Bala, Gwili a Phant.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "lost-railway-stations": dict(cy_slug="gorsafoedd-coll-cymru", picture="g:buil-llanfairpwll",
        related=["mid-wales-railway", "corris-railway", "end-of-the-drove"],
        subjects=["industry", "modern", "buildings"], dwb=[],
        refs=[(_B, "C. P. Gasquoine", "The Story of the Cambrian: A Biography of a Railway", "Woodall, Minshall, Thomas and Co., Oswestry, 1922",
               "The coming of the railway to mid Wales, its stations, staff and excursions, in the words of the time.",
               "Dyfodiad y rheilffordd i’r canolbarth, ei gorsafoedd, ei staff a’i gwibdeithiau, yng ngeiriau’r oes.", _GASQ),
              (_W, "House of Commons", "Hansard: Railways Board (Proposals), 27 March 1963; Railways, 29 and 30 April 1963", "UK Parliament",
               "The report announced, and T. W. Jones and Tudor Watkins speaking for Merioneth, Brecon and Radnor.",
               "Cyhoeddi’r adroddiad, a T. W. Jones a Tudor Watkins yn siarad dros Feirionnydd, Brycheiniog a Maesyfed.", _H29),
              (_W, "Traws Link Cymru", "History of the Lines", "trawslinkcymru.org.uk",
               "The Carmarthen to Aberystwyth line from 1860 to the lifting of the track in 1975.",
               "Lein Caerfyrddin i Aberystwyth o 1860 hyd godi’r trac yn 1975.", _TRAWS),
              (_W, "Llangollen Railway", "Our Story", "llangollen-railway.co.uk",
               "The Vale of Llangollen line, its closure in 1965 and its rebuilding by volunteers from 1972.",
               "Lein Dyffryn Llangollen, ei chau yn 1965 a’i hailgodi gan wirfoddolwyr o 1972.", _LLR),
              (_W, "Bala Lake Railway Trust", "Introducing the Bala Lake Railway", "balalakerailwaytrust.org.uk",
               "Llanuwchllyn station, the closure of 1965 and Rheilffordd Llyn Tegid, the first company registered in Welsh.",
               "Gorsaf Llanuwchllyn, cau 1965 a Rheilffordd Llyn Tegid, y cwmni cyntaf a gofrestrwyd yn Gymraeg.", _BALA),
              (_W, "dolgellau.wales", "Railway (Town)", "dolgellau.wales",
               "Dolgellau station from 1868 to 1965: its names, its staff, its takings in 1924 and the trackbed today.",
               "Gorsaf Dolgellau o 1868 hyd 1965: ei henwau, ei staff, ei henillion yn 1924 a’r hen drac heddiw.", _DOLG)]),
}
