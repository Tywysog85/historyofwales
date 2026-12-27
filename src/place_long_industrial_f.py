"""More fuller place pages of the Industrial age (src/place_long.py explains the format): the three places of the long
read Iron and tinplate (src/iron.py, 19 November 2026): Cyfarthfa Castle, the Dowlais ironworks and the Kidwelly tinplate
works. House rules (EDITORIAL.md): nothing negative about the figures of Welsh history; no Wikipedia. The it-* chips are in
src/iron.py and src/person_long_industrial_k.py; g09-*, g12-*, mr-*, pi-* and ib-* are the site's.
"""
from refs import JOHN_DAVIES
from refs2 import ENCYC
from iron import MINCHINTON as _MIN

CITES = {}
LONG = {}

_GAW = ("b", "Gwyn A. Williams", "The Merthyr Rising", "Croom Helm, London, 1978; University of Wales Press, 1988",
        "The Rising of 1831 and the iron town that made it.", "Gwrthryfel 1831 a’r dref haearn a’i gwnaeth.")

# ---------------------------------------------------------------- Cyfarthfa Castle
LONG["cyfarthfa-castle"] = dict(
    en=[
        "Cyfarthfa Castle stands in its park on the hillside above the Taf at Merthyr Tydfil, looking down on the place where the Cyfarthfa ironworks once roared day and night. It was built as the home of the Crawshays, the ironmasters of Cyfarthfa, and it is now Merthyr’s own museum and art gallery.",
        "|| Built | 1824–5, for William Crawshay II[[cite:g09-cadw-cyfarthfa]]",
        "|| Architect | Robert Lugar of London[[cite:g09-cadw-cyfarthfa]]",
        "|| Cost | £30,000[[cite:g09-cadw-cyfarthfa]]",
        "|| Bought by the town | 1909[[cite:g09-cadw-cyfarthfa]]",
        "|| Today | Cyfarthfa Castle Museum and Art Gallery[[cite:g12-cyfarthfa-museum]]",
        "## The works below",
        "The Cyfarthfa ironworks was founded in 1765 by Anthony Bacon, one of the four great works that made Merthyr the iron capital of the world.[[cite:mr-ggat,g12-bbc-cyfarthfa]] Richard Crawshay took it on after Bacon’s death, became its sole owner in 1794 and brought in Henry Cort’s puddling and rolling; Lord Nelson was said to favour Cyfarthfa iron for his cannon, and the Crawshays took a pile of cannon balls as their crest.[[cite:g12-dwb-crawshay,g12-bbc-cyfarthfa]]",
        "Richard’s grandson, William Crawshay II, was the real master of Cyfarthfa and of the works at Hirwaun. People called him the ‘Iron King’, and in his time the works grew immensely.[[cite:mr-crawshay-dwb]]",
        "## The Iron King’s castle",
        "In 1824–5 William Crawshay II built his castle on the slope facing his works, to the design of the London architect Robert Lugar, at a cost of £30,000.[[cite:g09-cadw-cyfarthfa]] It was built in the castle style of its day, with battlements and round towers, and from its windows the ironmaster could look across to his furnaces. The family lived there for most of the nineteenth century; Robert Thompson Crawshay, William’s son, was born at Cyfarthfa in 1817 and was given the works and the castle.[[cite:g12-dwb-crawshay]]",
        "## The furnaces",
        "The Cyfarthfa works ran until after the First World War, when it closed and was taken down to the ground.[[cite:g12-bbc-cyfarthfa]] The great stone bank of its blast furnaces still stands below the castle, and is recorded in the national monuments record.[[cite:g12-coflein-cyffurnaces]] When ground was cleared for a new store, archaeologists uncovered the remains of the works: a canal, tram lines, the foundations of coking plants and huge flues for hot air, which they recorded before the site was covered again.[[cite:g12-bbc-cyfarthfa]]",
        "## A castle for the people",
        "In 1909 the castle was sold to Merthyr Corporation, and its grand rooms became a museum and art gallery for the people of the town.[[cite:g09-cadw-cyfarthfa]] The house of the ironmasters now keeps the story of the ironworkers, the town and its art. In 2025 the castle marked two hundred years, and the Welsh Government, through Cadw, and Merthyr Tydfil council set aside £4.5 million between them for its conservation.[[cite:it-gov-cyfarthfa200]]",
        "Work to restore the castle and its park is going on, and the museum reopened in March 2026 after a short closure for improvements; in 2025 it welcomed more than 59,000 visitors.[[cite:it-nation-cyfarthfa-2026]] Because the work is still going on, it is worth checking the museum’s own website before you go.[[cite:g12-cyfarthfa-museum]]",
        "## Around Cyfarthfa",
        "From the castle it is a short way to the other sites of iron Merthyr: Dowlais, once the largest ironworks in the world, the line of Trevithick’s tramroad of 1804 from Penydarren, and the town where the Rising of 1831 began.[[cite:g12-dwb-guest,g09-mw-trevithick,mr-gaw-1959]] The whole story is told in my long reads Iron and tinplate and Iron, Power and Protest.",
    ],
    cy=[
        "Saif Castell Cyfarthfa yn ei barc ar y llethr uwchben Taf ym Merthyr Tudful, yn edrych i lawr ar y fan lle bu gwaith haearn Cyfarthfa yn rhuo ddydd a nos. Fe’i codwyd yn gartref i’r Crawshays, meistri haearn Cyfarthfa, ac mae bellach yn amgueddfa ac oriel gelf Merthyr ei hun.",
        "|| Codwyd | 1824–5, i William Crawshay II[[cite:g09-cadw-cyfarthfa]]",
        "|| Pensaer | Robert Lugar o Lundain[[cite:g09-cadw-cyfarthfa]]",
        "|| Cost | £30,000[[cite:g09-cadw-cyfarthfa]]",
        "|| Prynwyd gan y dref | 1909[[cite:g09-cadw-cyfarthfa]]",
        "|| Heddiw | Amgueddfa ac Oriel Gelf Castell Cyfarthfa[[cite:g12-cyfarthfa-museum]]",
        "## Y gwaith islaw",
        "Sefydlwyd gwaith haearn Cyfarthfa yn 1765 gan Anthony Bacon, un o’r pedwar gwaith mawr a wnaeth Ferthyr yn brifddinas haearn y byd.[[cite:mr-ggat,g12-bbc-cyfarthfa]] Cymerodd Richard Crawshay ef wedi marw Bacon, daeth yn unig berchennog yn 1794 a daeth â phwdlo a rholio Henry Cort i mewn; dywedid bod yr Arglwydd Nelson yn ffafrio haearn Cyfarthfa i’w ynnau, a mabwysiadodd y Crawshays bentwr o beli canon yn arwydd.[[cite:g12-dwb-crawshay,g12-bbc-cyfarthfa]]",
        "Ŵyr Richard, William Crawshay II, oedd gwir feistr Cyfarthfa a’r gwaith yn Hirwaun. Fe’i gelwid yn ‘Frenin yr Haearn’, ac yn ei amser ef tyfodd y gwaith yn aruthrol.[[cite:mr-crawshay-dwb]]",
        "## Castell Brenin yr Haearn",
        "Yn 1824–5 cododd William Crawshay II ei gastell ar y llethr gyferbyn â’i waith, i gynllun y pensaer Robert Lugar o Lundain, ar gost o £30,000.[[cite:g09-cadw-cyfarthfa]] Fe’i codwyd yn null castell ei ddydd, â murfylchau a thyrau crwn, ac o’i ffenestri gallai’r meistr haearn edrych draw at ei ffwrneisi. Bu’r teulu’n byw yno am y rhan fwyaf o’r bedwaredd ganrif ar bymtheg; ganed Robert Thompson Crawshay, mab William, yng Nghyfarthfa yn 1817, a rhoddwyd y gwaith a’r castell iddo.[[cite:g12-dwb-crawshay]]",
        "## Y ffwrneisi",
        "Bu gwaith Cyfarthfa’n gweithio hyd wedi’r Rhyfel Byd Cyntaf, pan gaeodd a chael ei dynnu i lawr i’r llawr.[[cite:g12-bbc-cyfarthfa]] Mae clawdd carreg mawr ei ffwrneisi chwyth yn dal i sefyll islaw’r castell, ac fe’i cofnodir yng nghofnod henebion y genedl.[[cite:g12-coflein-cyffurnaces]] Pan gliriwyd tir ar gyfer siop newydd, datgelodd archaeolegwyr olion y gwaith: camlas, llinellau tram, sylfeini ffyrnau golosg a ffliwiau mawr i aer poeth, a’u cofnodi cyn gorchuddio’r safle eto.[[cite:g12-bbc-cyfarthfa]]",
        "## Castell i’r bobl",
        "Yn 1909 gwerthwyd y castell i Gorfforaeth Merthyr, a daeth ei ystafelloedd crand yn amgueddfa ac oriel gelf i bobl y dref.[[cite:g09-cadw-cyfarthfa]] Mae tŷ’r meistri haearn bellach yn cadw hanes y gweithwyr haearn, y dref a’i chelf. Yn 2025 nododd y castell ddau gan mlynedd, a neilltuodd Llywodraeth Cymru, drwy Cadw, a chyngor Merthyr Tudful £4.5 miliwn rhyngddynt ar gyfer ei gadwraeth.[[cite:it-gov-cyfarthfa200]]",
        "Mae gwaith i adfer y castell a’i barc yn mynd rhagddo, ac ailagorodd yr amgueddfa ym Mawrth 2026 wedi cau am gyfnod byr ar gyfer gwelliannau; yn 2025 croesawodd fwy na 59,000 o ymwelwyr.[[cite:it-nation-cyfarthfa-2026]] Gan fod y gwaith yn dal i fynd rhagddo, mae’n werth gwirio gwefan yr amgueddfa ei hun cyn mynd.[[cite:g12-cyfarthfa-museum]]",
        "## O gwmpas Cyfarthfa",
        "O’r castell mae’n daith fer at safleoedd eraill y Merthyr haearn: Dowlais, a fu unwaith yn waith haearn mwyaf y byd, llwybr tramffordd Trevithick yn 1804 o Benydarren, a’r dref lle dechreuodd Gwrthryfel 1831.[[cite:g12-dwb-guest,g09-mw-trevithick,mr-gaw-1959]] Adroddir yr hanes cyfan yn fy erthyglau Haearn a thunplat a Haearn, Grym a Phrotest.",
    ],
    refs=[_GAW, _MIN, JOHN_DAVIES, ENCYC],
)

# ---------------------------------------------------------------- the Dowlais ironworks
LONG["dowlais-ironworks"] = dict(
    en=[
        "On the high ground at the head of the Taf, above Merthyr, stood Dowlais, for a time the largest ironworks in the world. Its furnaces made the iron and then the steel for railways across the world, and it was the home of the Guests: Josiah John Guest, who raised it to the first place, and Lady Charlotte Guest, who ran it after him and gave the world the Mabinogion in English.",
        "|| Founded | 1759, by a partnership of nine[[cite:g09-graces-dowlaisco,g12-ggat-dowlais]]",
        "|| Largest in the world | By 1840, with eighteen furnaces[[cite:g12-dwb-guest]]",
        "|| In 1845 | 7,300 workers; 89,000 tons of iron a year[[cite:g09-graces-dowlaisco]]",
        "|| First Bessemer steel | Rolled at Dowlais in 1865[[cite:g09-graces-dowlaisco]]",
        "|| Still standing | The Blast Engine House (grade II*) and the works stables (grade II)[[cite:it-cadw-dowlais-engine,it-coflein-dowlais-stables]]",
        "## The first coke furnace",
        "Dowlais was founded in 1759 by a partnership headed by Isaac Wilkinson, an ironmaster from Bersham.[[cite:g12-ggat-dowlais]] It was probably the first works in south Wales to smelt iron with coke instead of charcoal, and it was the first of the four great works of Merthyr, followed by Plymouth, Cyfarthfa and Penydarren.[[cite:mr-ggat]] In the same year John Guest came from Broseley in Shropshire to manage it, and by 1782 he had shares in the Dowlais Iron Company. His son Thomas brought in steam power, new furnaces and a forge.[[cite:g12-dwb-guest]] Dowlais was the first works at Merthyr to install steam blowing engines, in 1798.[[cite:g12-ggat-dowlais]]",
        "## The Guests of Dowlais",
        "Josiah John Guest, born at Dowlais on 2 February 1785, knew every detail of making iron. He raised Dowlais from third place at Merthyr to first, ahead of Cyfarthfa, and by 1840 it had eighteen furnaces, the largest and most productive ironworks in the world. In 1832 he became the first Member of Parliament for Merthyr, and he held the seat until his death in 1852.[[cite:g12-dwb-guest]]",
        "In 1833 he married Lady Charlotte Bertie. She took an active part in the business and in the welfare of the workers and their families, learned Middle Welsh within days of coming to Dowlais, and published the Mabinogion, the earliest prose literature of Britain, between 1838 and 1849. The Dowlais Central Schools, designed by Sir Charles Barry, were part of a forward-looking scheme of education for the Dowlais workforce from infancy to adulthood. When Sir John died in 1852, Lady Charlotte ran the works herself.[[cite:pi-cguest-dwb]]",
        "## Rails for the world",
        "Dowlais made the rails of the Stockton and Darlington Railway in 1821, and the Big Mill of 1830 and the Little Mill of 1840 were built to roll rails.[[cite:g12-ggat-dowlais]] In 1845 the works employed 7,300 people and its eighteen furnaces made 89,000 tons of iron a year. The Goat Mill, a powerful new mill for large rails, was built in 1857–9.[[cite:g09-graces-dowlaisco]]",
        "## Iron into steel",
        "Dowlais was the first licensee of Henry Bessemer’s process, and the first Bessemer steel was rolled there in 1865.[[cite:g09-graces-dowlaisco]] William Menelaus, general manager from 1856, led the change from iron to steel. In 1891 the Dowlais Company built a new steelworks on the coast at East Moors in Cardiff, and in 1905, under Guest, Keen and Nettlefolds, a new blast furnace plant was added at Dowlais.[[cite:g12-ggat-dowlais]]",
        "## What you can see",
        "The great works has gone, and its site is now an industrial park, with the buried bases of the blast furnaces beneath it.[[cite:g12-ggat-dowlais]] The Blast Engine House still stands: it was built in 1905–7 for Guest, Keen and Nettlefolds to blow the new furnaces, and it is listed grade II*.[[cite:it-cadw-dowlais-engine]] Nearby are the Dowlais stables, built for Sir Josiah John Guest in 1820 round a yard served by its own railway; the rooms above were a school for boys until the Dowlais Schools were built in 1854–5.[[cite:it-coflein-dowlais-stables]] The whole story is told in my long read Iron and tinplate.",
    ],
    cy=[
        "Ar y tir uchel ym mlaenau Taf, uwchben Merthyr, safai Dowlais, am gyfnod y gwaith haearn mwyaf yn y byd. Gwnâi ei ffwrneisi’r haearn ac yna’r dur i reilffyrdd ar draws y byd, ac yno roedd cartref y Guests: Josiah John Guest, a’i cododd i’r lle cyntaf, a’r Arglwyddes Charlotte Guest, a’i rhedodd ar ei ôl ac a roddodd y Mabinogion yn Saesneg i’r byd.",
        "|| Sefydlwyd | 1759, gan bartneriaeth o naw[[cite:g09-graces-dowlaisco,g12-ggat-dowlais]]",
        "|| Mwyaf yn y byd | Erbyn 1840, â deunaw ffwrnais[[cite:g12-dwb-guest]]",
        "|| Yn 1845 | 7,300 o weithwyr; 89,000 tunnell o haearn y flwyddyn[[cite:g09-graces-dowlaisco]]",
        "|| Y dur Bessemer cyntaf | Rholiwyd yn Nowlais yn 1865[[cite:g09-graces-dowlaisco]]",
        "|| Yn dal i sefyll | Tŷ’r Injan Chwyth (gradd II*) a stablau’r gwaith (gradd II)[[cite:it-cadw-dowlais-engine,it-coflein-dowlais-stables]]",
        "## Y ffwrnais olosg gyntaf",
        "Sefydlwyd Dowlais yn 1759 gan bartneriaeth dan arweiniad Isaac Wilkinson, meistr haearn o Bers.[[cite:g12-ggat-dowlais]] Hwn yn ôl pob tebyg oedd y gwaith cyntaf yn ne Cymru i doddi haearn â golosg yn lle siarcol, a hwn oedd y cyntaf o bedwar gwaith mawr Merthyr, ac yna Plymouth, Cyfarthfa a Phenydarren.[[cite:mr-ggat]] Yr un flwyddyn daeth John Guest o Broseley yn swydd Amwythig i’w reoli, ac erbyn 1782 roedd ganddo gyfranddaliadau yng Nghwmni Haearn Dowlais. Daeth ei fab Thomas ag ager, ffwrneisi newydd a gefail.[[cite:g12-dwb-guest]] Dowlais oedd y gwaith cyntaf ym Merthyr i osod peiriannau chwythu ager, yn 1798.[[cite:g12-ggat-dowlais]]",
        "## Guests Dowlais",
        "Roedd Josiah John Guest, a aned yn Nowlais ar 2 Chwefror 1785, yn gwybod pob manylyn o wneud haearn. Cododd Dowlais o’r trydydd lle ym Merthyr i’r cyntaf, o flaen Cyfarthfa, ac erbyn 1840 roedd ganddo ddeunaw ffwrnais, y gwaith haearn mwyaf a mwyaf cynhyrchiol yn y byd. Yn 1832 daeth yn Aelod Seneddol cyntaf Merthyr, a daliodd y sedd hyd ei farw yn 1852.[[cite:g12-dwb-guest]]",
        "Yn 1833 priododd yr Arglwyddes Charlotte Bertie. Cymerodd hi ran weithgar yn y busnes ac yn lles y gweithwyr a’u teuluoedd, dysgodd Gymraeg Canol o fewn dyddiau i ddod i Ddowlais, a chyhoeddodd y Mabinogion, rhyddiaith gynharaf Prydain, rhwng 1838 a 1849. Roedd Ysgolion Canolog Dowlais, a gynlluniwyd gan Syr Charles Barry, yn rhan o gynllun blaengar i addysgu gweithlu Dowlais o’u babandod hyd at eu bod yn oedolion. Pan fu farw Syr John yn 1852, rhedodd yr Arglwyddes Charlotte y gwaith ei hun.[[cite:pi-cguest-dwb]]",
        "## Cledrau i’r byd",
        "Gwnaeth Dowlais gledrau Rheilffordd Stockton a Darlington yn 1821, a chodwyd y Felin Fawr yn 1830 a’r Felin Fach yn 1840 i rolio cledrau.[[cite:g12-ggat-dowlais]] Yn 1845 cyflogai’r gwaith 7,300 o bobl a gwnâi ei ddeunaw ffwrnais 89,000 tunnell o haearn y flwyddyn. Codwyd Melin y Gafr, melin newydd bwerus i gledrau mawr, yn 1857–9.[[cite:g09-graces-dowlaisco]]",
        "## Haearn yn ddur",
        "Dowlais oedd y cyntaf i gael trwydded ar gyfer proses Henry Bessemer, a rholiwyd y dur Bessemer cyntaf yno yn 1865.[[cite:g09-graces-dowlaisco]] Arweiniodd William Menelaus, rheolwr cyffredinol o 1856, y newid o haearn i ddur. Yn 1891 cododd Cwmni Dowlais waith dur newydd ar yr arfordir yn East Moors yng Nghaerdydd, ac yn 1905, dan Guest, Keen and Nettlefolds, ychwanegwyd ffwrneisi chwyth newydd yn Nowlais.[[cite:g12-ggat-dowlais]]",
        "## Yr hyn sydd i’w weld",
        "Mae’r gwaith mawr wedi mynd, a’i safle bellach yn barc diwydiannol, â sylfeini claddedig y ffwrneisi chwyth oddi tano.[[cite:g12-ggat-dowlais]] Mae Tŷ’r Injan Chwyth yn dal i sefyll: fe’i codwyd yn 1905–7 i Guest, Keen and Nettlefolds i chwythu’r ffwrneisi newydd, ac mae’n rhestredig gradd II*.[[cite:it-cadw-dowlais-engine]] Gerllaw mae stablau Dowlais, a godwyd i Syr Josiah John Guest yn 1820 o gwmpas iard â’i rheilffordd ei hun; bu’r ystafelloedd uwchben yn ysgol i fechgyn nes codi Ysgolion Dowlais yn 1854–5.[[cite:it-coflein-dowlais-stables]] Adroddir yr hanes cyfan yn fy erthygl Haearn a thunplat.",
    ],
    refs=[_GAW, _MIN, JOHN_DAVIES, ENCYC],
)

# ---------------------------------------------------------------- the Kidwelly tinplate works
LONG["kidwelly-tinplate"] = dict(
    en=[
        "On the edge of Kidwelly, by the Gwendraeth, stands the oldest tinplate works left in Britain. Tinplate was made here from 1737 until 1941, and its engine house, chimney and mill buildings still show how the bright plate that went round the world was rolled, cleaned, tinned and packed.",
        "|| Founded | 1737, by Charles Gwynn[[cite:it-archiveshub-kidwelly]]",
        "|| Closed | 1941[[cite:it-archiveshub-kidwelly]]",
        "|| Oldest | The second oldest site of tinplate making in Britain, and the oldest still standing[[cite:it-cadw-kidwelly,it-nation-kidwelly-2022]]",
        "|| Listed | The cold roll engine house grade II*; the chimney, boxing room and assorting room too[[cite:it-cadw-kidwelly]]",
        "|| Today | A museum until 2017; closed while plans to restore it go ahead[[cite:it-nation-kidwelly-2024]]",
        "## Tinplate comes west",
        "Tinplate making in Britain began at Pontypool in the 1720s, under John Hanbury and his agent Edward Allgood.[[cite:it-mw-hanbury,it-graces-pontypool]] Kidwelly followed soon after. In 1737 Charles Gwynn founded the works that came to be known as the Lower Works, and it is the second oldest site in Britain where tinplate was made.[[cite:it-archiveshub-kidwelly,it-cadw-kidwelly]] The first tinplate works of south Wales were at Pontypool in 1720 and at Kidwelly in 1737.[[cite:ib-llanellich]]",
        "## How the plate was made",
        "Bars of iron, and later of steel, were heated and passed again and again through the hot rolls until they were thin sheets. The sheets were then cleaned in acid, the pickling, softened in furnaces, passed through the cold rolls to give them a smooth face, and dipped in molten tin. In the boxing room and the assorting room the finished plates were sorted and packed for the ships. Women worked in the trade too, sorting the plates and cleaning, polishing and pickling them.[[cite:it-cadw-kidwelly,ib-llanellich]]",
        "The buildings that survive at Kidwelly are from the later years of the works. The chimney was put up in 1912 for a boiler house that gave steam to the machines at the upper end of the site, and the cold roll engine house was built in 1919 to hold the great horizontal engine that drove the cold rolls.[[cite:it-cadw-kidwelly]]",
        "## Tinopolis and the world",
        "From Kidwelly and Pontypool the trade spread across the coalfield. At its height there were 288 tinplate works in Glamorgan, 91 in Carmarthenshire and 57 in Monmouthshire, and nearby Llanelli was called Tinopolis.[[cite:ib-llanellich]] In the early 1890s south Wales made over 80 per cent of the world’s tinplate, and before the McKinley tariff of 1890 three-quarters of what it sent abroad went to the United States.[[cite:it-pcw-emigration,it-spectator-1903]]",
        "The works passed through the hands of several companies. In 1939 it was bought by the Llanelly Associated Tinplate Companies, and it closed in 1941.[[cite:it-archiveshub-kidwelly]]",
        "## The museum",
        "For many years the old works was the Kidwelly Industrial Museum, run by a trust of volunteers with help from the county and town councils. The trust took the difficult decision to close the museum in 2017, and the 13-acre site is now in the care of Carmarthenshire County Council’s museums service.[[cite:it-nation-kidwelly-2022]] In November 2024 the council’s cabinet backed long-term plans to restore and modernise the works and open it again.[[cite:it-nation-kidwelly-2024]] For now it is closed to visitors.",
        "Kidwelly Castle, where Gwenllian fought for Deheubarth in 1136, stands a short walk away in the same town. The whole story of Welsh tinplate is told in my long read Iron and tinplate.",
    ],
    cy=[
        "Ar gyrion Cydweli, ger y Gwendraeth, saif y gwaith tunplat hynaf sydd ar ôl ym Mhrydain. Gwnaed tunplat yma o 1737 hyd 1941, ac mae ei dŷ injan, ei simnai ac adeiladau’r felin yn dal i ddangos sut y rholiwyd, y glanhawyd, y tuniwyd ac y paciwyd y plât disglair a aeth o amgylch y byd.",
        "|| Sefydlwyd | 1737, gan Charles Gwynn[[cite:it-archiveshub-kidwelly]]",
        "|| Caeodd | 1941[[cite:it-archiveshub-kidwelly]]",
        "|| Hynaf | Yr ail safle hynaf i wneud tunplat ym Mhrydain, a’r hynaf sy’n dal i sefyll[[cite:it-cadw-kidwelly,it-nation-kidwelly-2022]]",
        "|| Rhestredig | Tŷ’r injan rholio oer gradd II*; y simnai, yr ystafell bacio a’r ystafell ddidoli hefyd[[cite:it-cadw-kidwelly]]",
        "|| Heddiw | Amgueddfa hyd 2017; ar gau tra bo cynlluniau i’w adfer yn mynd rhagddynt[[cite:it-nation-kidwelly-2024]]",
        "## Tunplat yn dod i’r gorllewin",
        "Dechreuodd gwneud tunplat ym Mhrydain ym Mhont-y-pŵl yn y 1720au, dan John Hanbury a’i asiant Edward Allgood.[[cite:it-mw-hanbury,it-graces-pontypool]] Dilynodd Cydweli yn fuan wedyn. Yn 1737 sefydlodd Charles Gwynn y gwaith a ddaeth i’w alw’r Gwaith Isaf, a dyma’r ail safle hynaf ym Mhrydain lle gwnaed tunplat.[[cite:it-archiveshub-kidwelly,it-cadw-kidwelly]] Roedd gweithfeydd tunplat cyntaf de Cymru ym Mhont-y-pŵl yn 1720 ac yng Nghydweli yn 1737.[[cite:ib-llanellich]]",
        "## Sut y gwnaed y plât",
        "Twymid barrau o haearn, ac yn ddiweddarach o ddur, a’u pasio dro ar ôl tro drwy’r rholeri poeth nes eu bod yn ddalennau tenau. Yna glanhawyd y dalennau mewn asid, y piclo, eu meddalu mewn ffwrneisi, eu pasio drwy’r rholeri oer i roi wyneb llyfn iddynt, a’u trochi mewn tun tawdd. Yn yr ystafell bacio a’r ystafell ddidoli trefnid y platiau gorffenedig a’u pacio ar gyfer y llongau. Gweithiai menywod yn y fasnach hefyd, yn didoli’r platiau ac yn eu glanhau, eu caboli a’u piclo.[[cite:it-cadw-kidwelly,ib-llanellich]]",
        "Mae’r adeiladau sydd wedi goroesi yng Nghydweli yn perthyn i flynyddoedd diweddarach y gwaith. Codwyd y simnai yn 1912 i dŷ boeler a roddai ager i’r peiriannau ym mhen uchaf y safle, a chodwyd tŷ’r injan rholio oer yn 1919 i gartrefu’r injan lorweddol fawr a yrrai’r rholeri oer.[[cite:it-cadw-kidwelly]]",
        "## Tre’r Sosban a’r byd",
        "O Gydweli a Phont-y-pŵl lledodd y fasnach ar draws y maes glo. Ar ei hanterth roedd 288 o weithfeydd tunplat ym Morgannwg, 91 yn Sir Gaerfyrddin a 57 yn Sir Fynwy, a gelwid Llanelli gerllaw yn Tinopolis, Tre’r Sosban.[[cite:ib-llanellich]] Ar ddechrau’r 1890au gwnâi de Cymru dros 80 y cant o dunplat y byd, a chyn tariff McKinley 1890 âi tri chwarter yr hyn a anfonai dramor i’r Unol Daleithiau.[[cite:it-pcw-emigration,it-spectator-1903]]",
        "Aeth y gwaith drwy ddwylo sawl cwmni. Yn 1939 fe’i prynwyd gan Llanelly Associated Tinplate Companies, a chaeodd yn 1941.[[cite:it-archiveshub-kidwelly]]",
        "## Yr amgueddfa",
        "Am flynyddoedd lawer bu’r hen waith yn Amgueddfa Ddiwydiannol Cydweli, a redid gan ymddiriedolaeth o wirfoddolwyr â chymorth y cynghorau sir a thref. Penderfynodd yr ymddiriedolaeth gau’r amgueddfa yn 2017, ac mae’r safle 13 erw bellach yng ngofal gwasanaeth amgueddfeydd Cyngor Sir Caerfyrddin.[[cite:it-nation-kidwelly-2022]] Ym mis Tachwedd 2024 cefnogodd cabinet y cyngor gynlluniau tymor hir i adfer a moderneiddio’r gwaith a’i agor eto.[[cite:it-nation-kidwelly-2024]] Am y tro mae ar gau i ymwelwyr.",
        "Saif Castell Cydweli, lle ymladdodd Gwenllian dros Ddeheubarth yn 1136, daith gerdded fer i ffwrdd yn yr un dref. Adroddir hanes cyfan tunplat Cymru yn fy erthygl Haearn a thunplat.",
    ],
    refs=[_MIN, JOHN_DAVIES, ENCYC],
)

CITES["it-cadw-dowlais-engine"] = dict(
    short=("Cadw", "Cadw"), t="Dowlais Works Blast Engine House (listed building 11491, grade II*)",
    by=("Cadw, listed buildings", "Cadw, adeiladau rhestredig"),
    note=("A blowing engine house of 1905–7, built for Guest, Keen and Nettlefolds to provide blast for the new blast furnace plant at the Dowlais Works, completed in 1909; listed grade II* on 22 August 1975.",
          "Tŷ peiriant chwythu o 1905–7, a godwyd i Guest, Keen and Nettlefolds i roi chwyth i’r ffwrneisi chwyth newydd yng Ngwaith Dowlais, a gwblhawyd yn 1909; rhestredig gradd II* ar 22 Awst 1975."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11491", lang="en")
CITES["it-gov-cyfarthfa200"] = dict(
    short=("Welsh Government, 2025", "Llywodraeth Cymru, 2025"), t="Cyfarthfa celebrates 200 years with £4.5 million boost",
    by=("Welsh Government news", "Newyddion Llywodraeth Cymru"),
    note=("Published 4 July 2025: as Cyfarthfa Castle marked two hundred years, £4.5 million for urgent conservation of the oldest part of the castle and of Pont-y-Cafnau, £2.25 million each from the Welsh Government, through Cadw, and Merthyr Tydfil County Borough Council.",
          "Cyhoeddwyd 4 Gorffennaf 2025: wrth i Gastell Cyfarthfa nodi dau gan mlynedd, £4.5 miliwn ar gyfer cadwraeth frys ar ran hynaf y castell ac ar Bont-y-Cafnau, £2.25 miliwn yr un gan Lywodraeth Cymru, drwy Cadw, a Chyngor Bwrdeistref Sirol Merthyr Tudful."),
    url="https://media.service.gov.wales/news/cyfarthfa-celebrates-200-years-with-gbp-4-5million-boost", lang="en")
CITES["it-nation-cyfarthfa-2026"] = dict(
    short=("Nation.Cymru, 2026", "Nation.Cymru, 2026"), t="Major heritage attraction reopens after improvements",
    by=("Nation.Cymru", "Nation.Cymru"),
    note=("Cyfarthfa Castle welcomed visitors back in March 2026 after a short closure for improvements funded by the Welsh Government’s Brilliant Basics scheme; the site had more than 59,000 visitors in 2025, a rise of 75 per cent on the year before, and restoration work goes on.",
          "Croesawodd Castell Cyfarthfa ymwelwyr yn ôl ym Mawrth 2026 wedi cau am gyfnod byr ar gyfer gwelliannau a ariannwyd gan gynllun Pethau Pwysig Llywodraeth Cymru; cafodd y safle fwy na 59,000 o ymwelwyr yn 2025, cynnydd o 75 y cant ar y flwyddyn cynt, ac mae’r gwaith adfer yn parhau."),
    url="https://nation.cymru/news/major-heritage-attraction-reopens-after-improvements", lang="en")
