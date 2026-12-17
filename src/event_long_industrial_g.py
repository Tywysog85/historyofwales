"""More fuller event pages: the two timeline events of the long read Iron and tinplate (src/iron.py, 19 November 2026):
tinplate at Pontypool (the 1720s; Revival age) and the McKinley tariff (1890). See src/event_long.py for the format. Every
source was read before it went in (EDITORIAL.md, "Sources beside the claims"); the it-* chips are in src/iron.py, the
ib-*, g03-* and g12-* chips are the site's. Nothing negative about the figures of Welsh history; no Wikipedia.
"""
from refs import JOHN_DAVIES
from refs2 import ENCYC
from iron import MINCHINTON as _MIN

CITES = {}
LONG = {}

_LEWIS = ("b", "Ronald L. Lewis", "Iron Artisans: Welsh Immigrants and the American Age of Steel", "University of Pittsburgh Press, 2023",
          "The Welsh ironworkers and tinplate men of America.", "Gweithwyr haearn a dynion tunplat Cymreig America.")

LONG["Tinplate at Pontypool"] = dict(
    en=[
        "In the 1720s, at the ironworks of John Hanbury in the valley of the Afon Lwyd, iron plate rolled thin and even in a rolling mill was dipped in molten tin, and the tinplate industry of Britain began. Over the next two centuries it made south Wales the tinplate workshop of the world.",
        "|| When | The 1720s (the sources give 1720 or 1725)[[cite:it-graces-pontypool,it-mw-hanbury]]",
        "|| Where | Pontypool, Monmouthshire[[cite:it-dwb-hanbury]]",
        "|| Who | John Hanbury and his agent Edward Allgood[[cite:it-mw-hanbury]]",
        "|| What followed | Kidwelly 1737, and Tinopolis[[cite:it-archiveshub-kidwelly,ib-llanellich]]",
        "## Iron in the hills of Gwent",
        "The Hanbury family held the ironworks at Pontypool from the seventeenth century. John Hanbury, christened at Gloucester in 1664, made it the centre of his life, and from 1720 he sat in Parliament for Monmouthshire, the county of his works.[[cite:it-dwb-hanbury]] The works had skilled men from far afield: the Quaker Thomas Allgood came from Northampton about 1660, and his son Edward became Hanbury’s principal agent.[[cite:it-dwb-allgood]]",
        "## The rolling mill",
        "Thin iron plate had been beaten out under the hammer, a slow job that left the sheet uneven. At Pontypool hot iron was passed instead between heavy rollers, which pressed out sheets that were thin and the same all over. The Dictionary of Welsh Biography credits Hanbury with founding the rolling mill, and credits his agent Thomas Cooke of Stourbridge with inventing it and William Payne with improving the iron.[[cite:it-dwb-hanbury]]",
        "## Bright plate",
        "Thin iron plate is strong but rusts. Dipped in molten tin it comes out bright, and it keeps. In the 1720s Hanbury and Edward Allgood added a large tinplating works at Pontypool, and tinplate was made there on a commercial scale for the first time in Britain.[[cite:it-mw-hanbury,it-graces-pontypool]] The sources do not agree on the year: Grace’s Guide gives 1720, others say the first plates went out in 1725, so the 1720s is the safe answer.[[cite:it-graces-pontypool]] Amgueddfa Cymru keeps a portrait of Hanbury printed on tinplate in about 1720, and calls him the father of the British tinplate industry.[[cite:it-mw-hanbury]]",
        "Tinplate could be cut and bent and soldered into lanterns and boxes, plates and pans. The Allgoods made Pontypool famous too for japanning, a hard, shining lacquer on trays, boxes and urns of iron and tinplate, a craft they kept up at Pontypool and Usk for more than 150 years.[[cite:it-dwb-allgood]]",
        "## The trade spreads west",
        "In 1737 a second tinplate works was founded at Kidwelly, and its later buildings still stand, the oldest tinplate works left in Britain.[[cite:it-archiveshub-kidwelly,it-cadw-kidwelly,it-nation-kidwelly-2022]] Works followed across the coalfield, near the coal and the ports. At the height of the trade there were 288 tinplate works in Glamorgan, 91 in Carmarthenshire and 57 in Monmouthshire, and Llanelli was called Tinopolis.[[cite:ib-llanellich]]",
        "By the early 1890s south Wales made over 80 per cent of the world’s tinplate, and its cans carried the meat, fruit and oil of America and the world.[[cite:it-pcw-emigration,it-spectator-1903]] Tinplate is still made at Trostre in Llanelli today.[[cite:g03-tata-trostre]]",
        "## Remembering Hanbury",
        "John Hanbury died on 14 June 1734 and lies at Trevethin church, Pontypool; the works passed to his son Capel.[[cite:it-dwb-hanbury]] His life is told on his own page, and the whole story of Welsh tinplate in my long read Iron and tinplate.",
    ],
    cy=[
        "Yn y 1720au, yng ngwaith haearn John Hanbury yn nyffryn Afon Lwyd, trochwyd plât haearn a rholiwyd yn denau ac yn wastad mewn melin rolio mewn tun tawdd, a dechreuodd diwydiant tunplat Prydain. Dros y ddwy ganrif nesaf gwnaeth hwn dde Cymru’n weithdy tunplat y byd.",
        "|| Pryd | Y 1720au (mae’r ffynonellau’n rhoi 1720 neu 1725)[[cite:it-graces-pontypool,it-mw-hanbury]]",
        "|| Ble | Pont-y-pŵl, Sir Fynwy[[cite:it-dwb-hanbury]]",
        "|| Pwy | John Hanbury a’i asiant Edward Allgood[[cite:it-mw-hanbury]]",
        "|| Yr hyn a ddilynodd | Cydweli 1737, a Thre’r Sosban[[cite:it-archiveshub-kidwelly,ib-llanellich]]",
        "## Haearn ym mryniau Gwent",
        "Daliai teulu Hanbury y gwaith haearn ym Mhont-y-pŵl o’r ail ganrif ar bymtheg. Gwnaeth John Hanbury, a fedyddiwyd yng Nghaerloyw yn 1664, ef yn ganolbwynt ei fywyd, ac o 1720 eisteddodd yn y Senedd dros Sir Fynwy, sir ei weithfeydd.[[cite:it-dwb-hanbury]] Roedd gan y gwaith ddynion medrus o bell: daeth y Crynwr Thomas Allgood o Northampton tua 1660, a daeth ei fab Edward yn brif asiant Hanbury.[[cite:it-dwb-allgood]]",
        "## Y felin rolio",
        "Curid plât haearn tenau dan y morthwyl, gwaith araf a adawai’r ddalen yn anwastad. Ym Mhont-y-pŵl yn hytrach pasid haearn poeth rhwng rholeri trwm, a wasgai ddalennau tenau a’r un fath drwyddynt. Mae’r Bywgraffiadur yn rhoi’r clod i Hanbury am sefydlu’r felin rolio, ac i’w asiant Thomas Cooke o Stourbridge am ei dyfeisio ac i William Payne am wella’r haearn.[[cite:it-dwb-hanbury]]",
        "## Plât disglair",
        "Mae plât haearn tenau yn gryf ond yn rhydu. O’i drochi mewn tun tawdd daw allan yn ddisglair, ac mae’n para. Yn y 1720au ychwanegodd Hanbury ac Edward Allgood waith tunplatio mawr ym Mhont-y-pŵl, a gwnaed tunplat yno ar raddfa fasnachol am y tro cyntaf ym Mhrydain.[[cite:it-mw-hanbury,it-graces-pontypool]] Nid yw’r ffynonellau’n cytuno ar y flwyddyn: mae Grace’s Guide yn rhoi 1720, ac eraill yn dweud i’r platiau cyntaf fynd allan yn 1725, felly’r 1720au yw’r ateb diogel.[[cite:it-graces-pontypool]] Mae Amgueddfa Cymru yn cadw portread o Hanbury a argraffwyd ar dunplat tua 1720, ac yn ei alw’n dad diwydiant tunplat Prydain.[[cite:it-mw-hanbury]]",
        "Gellid torri, plygu a sodro tunplat yn llusernau a blychau, platiau a sosbenni. Gwnaeth yr Allgoods Bont-y-pŵl yn enwog hefyd am japanio, farnais galed, sgleiniog ar hambyrddau, blychau ac yrnau haearn a thunplat, crefft a gadwasant ym Mhont-y-pŵl a Brynbuga am fwy na 150 o flynyddoedd.[[cite:it-dwb-allgood]]",
        "## Y fasnach yn lledu i’r gorllewin",
        "Yn 1737 sefydlwyd ail waith tunplat yng Nghydweli, ac mae ei adeiladau diweddarach yn dal i sefyll, y gwaith tunplat hynaf sydd ar ôl ym Mhrydain.[[cite:it-archiveshub-kidwelly,it-cadw-kidwelly,it-nation-kidwelly-2022]] Dilynodd gweithfeydd ar draws y maes glo, yn agos at y glo a’r porthladdoedd. Ar anterth y fasnach roedd 288 o weithfeydd tunplat ym Morgannwg, 91 yn Sir Gaerfyrddin a 57 yn Sir Fynwy, a gelwid Llanelli yn Tinopolis, Tre’r Sosban.[[cite:ib-llanellich]]",
        "Erbyn dechrau’r 1890au gwnâi de Cymru dros 80 y cant o dunplat y byd, a chariai ei duniau gig, ffrwythau ac olew America a’r byd.[[cite:it-pcw-emigration,it-spectator-1903]] Gwneir tunplat yn Nhrostre yn Llanelli hyd heddiw.[[cite:g03-tata-trostre]]",
        "## Cofio Hanbury",
        "Bu farw John Hanbury ar 14 Mehefin 1734 ac mae’n gorwedd yn eglwys Trefddyn, Pont-y-pŵl; aeth y gwaith i’w fab Capel.[[cite:it-dwb-hanbury]] Adroddir ei fywyd ar ei dudalen ei hun, a hanes cyfan tunplat Cymru yn fy erthygl Haearn a thunplat.",
    ],
    refs=[_MIN, JOHN_DAVIES, ENCYC],
)

LONG["The McKinley tariff"] = dict(
    en=[
        "In 1890 the Congress of the United States passed the McKinley tariff, which laid a heavy duty on foreign tinplate. The mills of south Wales made most of the world’s tinplate, and America was its greatest customer. The tariff shook the mills of the south-west and sent thousands of Welsh tinplate workers across the Atlantic.",
        "|| When | 1890; felt in the mills from 1891[[cite:it-irwin-nber,it-spectator-1903]]",
        "|| Where it struck | The tinplate works of Glamorgan, Carmarthenshire and Monmouthshire[[cite:ib-llanellich]]",
        "|| Out of work | Some 10,000 tinplate workers by the autumn of 1892[[cite:ib-llanellich]]",
        "|| Emigration | The greatest wave of Welsh tinplate emigration, in the 1890s[[cite:it-mw-emigration]]",
        "## The tinplate of the world",
        "By the 1880s the tinplate trade of south Wales was at its height. There were 288 works in Glamorgan, 91 in Carmarthenshire and 57 in Monmouthshire, and Llanelli was called Tinopolis. In 1890 nearly 2,000 tinplate workers, men and women, marched through Llanelli.[[cite:ib-llanellich]] In the early 1890s south Wales made over 80 per cent of the world’s tinplate.[[cite:it-pcw-emigration]]",
        "The great buyer was the United States, where Welsh tinplate was made into cans for meat, fruit and oil. Before the McKinley tariff, three-quarters of the tinplate sent abroad from south Wales went there.[[cite:it-spectator-1903]]",
        "## The tariff",
        "In 1890 Congress passed a new tariff, named after William McKinley. It put a heavy duty on imported tinplate, so that an American industry could grow up behind it, and in the 1890s American tinplate works did grow quickly.[[cite:it-irwin-nber,it-jones-lewis]]",
        "The makers of south Wales knew what was coming. In the first months of 1891 they strained every nerve to send their plates into the United States before the duty came in.[[cite:it-spectator-1903]]",
        "## Hard years at home",
        "Then the orders fell away. Mills stood idle or worked short time, and by the autumn of 1892 some 10,000 tinplate workers were out of work, some for good and some for a time.[[cite:ib-llanellich]] Production in Wales fell steeply.[[cite:it-jones-lewis]] It was a hard time for the tinplate towns of the south-west (Dyfed), and for the families who lived by the mills.",
        "## Welsh skill in America",
        "The new American works needed men who knew the trade, and Wales had them. The 1890s saw the greatest single wave of emigration of Welsh tinplate workers; most went to the United States, and many settled there for good.[[cite:it-mw-emigration]] Their skills were in high demand, and they built up networks of work and family that reached back across the Atlantic to the valleys and towns they came from.[[cite:it-jones-lewis]]",
        "Around Pittsburgh, in mill towns such as Homestead and Braddock, Welsh ironworkers and tinplate men helped to build the American age of steel, and built Welsh communities of their own.[[cite:it-lewis-artisans]] Other countries too recruited Welsh workers to open new works and train their own people.[[cite:it-mw-emigration]]",
        "## The mills fight back",
        "The Welsh mills did not give up, and the trade lives on: tinplate is still made at Trostre in Llanelli today.[[cite:g03-tata-trostre]] The whole story, from Pontypool in the 1720s to Tinopolis, is told in my long read Iron and tinplate.",
    ],
    cy=[
        "Yn 1890 pasiodd Cyngres yr Unol Daleithiau dariff McKinley, a osododd doll drom ar dunplat tramor. De Cymru a wnâi’r rhan fwyaf o dunplat y byd, ac America oedd ei chwsmer mwyaf. Ysgydwodd y tariff felinau’r de-orllewin ac anfon miloedd o weithwyr tunplat o Gymru dros yr Iwerydd.",
        "|| Pryd | 1890; teimlwyd ef yn y melinau o 1891[[cite:it-irwin-nber,it-spectator-1903]]",
        "|| Ble y trawodd | Gweithfeydd tunplat Morgannwg, Sir Gaerfyrddin a Sir Fynwy[[cite:ib-llanellich]]",
        "|| Allan o waith | Tua 10,000 o weithwyr tunplat erbyn hydref 1892[[cite:ib-llanellich]]",
        "|| Ymfudo | Y don fwyaf o ymfudo gan weithwyr tunplat Cymru, yn y 1890au[[cite:it-mw-emigration]]",
        "## Tunplat y byd",
        "Erbyn y 1880au roedd masnach dunplat de Cymru ar ei hanterth. Roedd 288 o weithfeydd ym Morgannwg, 91 yn Sir Gaerfyrddin a 57 yn Sir Fynwy, a gelwid Llanelli yn Tinopolis, Tre’r Sosban. Yn 1890 gorymdeithiodd bron 2,000 o weithwyr tunplat, yn ddynion a menywod, drwy Lanelli.[[cite:ib-llanellich]] Ar ddechrau’r 1890au gwnâi de Cymru dros 80 y cant o dunplat y byd.[[cite:it-pcw-emigration]]",
        "Y prynwr mawr oedd yr Unol Daleithiau, lle gwnaed tunplat Cymru yn duniau i gig, ffrwythau ac olew. Cyn tariff McKinley, âi tri chwarter y tunplat a anfonid dramor o dde Cymru yno.[[cite:it-spectator-1903]]",
        "## Y tariff",
        "Yn 1890 pasiodd y Gyngres dariff newydd, a enwyd ar ôl William McKinley. Gosododd doll drom ar dunplat a fewnforid, er mwyn i ddiwydiant Americanaidd dyfu y tu ôl iddi, ac yn y 1890au tyfodd gweithfeydd tunplat America’n gyflym.[[cite:it-irwin-nber,it-jones-lewis]]",
        "Gwyddai gwneuthurwyr de Cymru beth oedd i ddod. Ym misoedd cyntaf 1891 gwnaethant eu gorau glas i anfon eu platiau i’r Unol Daleithiau cyn i’r doll ddod i rym.[[cite:it-spectator-1903]]",
        "## Blynyddoedd caled gartref",
        "Yna diflannodd yr archebion. Safai melinau’n segur neu weithio oriau byr, ac erbyn hydref 1892 roedd tua 10,000 o weithwyr tunplat allan o waith, rhai am byth a rhai am dro.[[cite:ib-llanellich]] Syrthiodd y cynhyrchu yng Nghymru’n serth.[[cite:it-jones-lewis]] Roedd yn gyfnod caled i drefi tunplat y de-orllewin, ac i’r teuluoedd a oedd yn byw wrth y melinau.",
        "## Medr Cymru yn America",
        "Roedd ar weithfeydd newydd America angen dynion a adwaenai’r grefft, ac roedd gan Gymru rai. Yn y 1890au y daeth y don fwyaf o ymfudo gan weithwyr tunplat Cymru; aeth y rhan fwyaf i’r Unol Daleithiau, ac ymgartrefodd llawer yno am byth.[[cite:it-mw-emigration]] Roedd galw mawr am eu medr, a chodasant rwydweithiau gwaith a theulu a ymestynnai’n ôl dros yr Iwerydd i’r cymoedd a’r trefi y daethant ohonynt.[[cite:it-jones-lewis]]",
        "O gwmpas Pittsburgh, mewn trefi melinau fel Homestead a Braddock, helpodd gweithwyr haearn a dynion tunplat o Gymru i adeiladu oes dur America, a chodasant gymunedau Cymreig eu hunain.[[cite:it-lewis-artisans]] Byddai gwledydd eraill hefyd yn recriwtio gweithwyr o Gymru i agor gweithfeydd newydd a hyfforddi eu pobl eu hunain.[[cite:it-mw-emigration]]",
        "## Y melinau’n ymladd yn ôl",
        "Ni roddodd melinau Cymru’r gorau iddi, ac mae’r fasnach yn fyw o hyd: gwneir tunplat yn Nhrostre yn Llanelli hyd heddiw.[[cite:g03-tata-trostre]] Adroddir yr hanes cyfan, o Bont-y-pŵl yn y 1720au i Dre’r Sosban, yn fy erthygl Haearn a thunplat.",
    ],
    refs=[_MIN, _LEWIS, JOHN_DAVIES, ENCYC],
)
