"""The fuller person pages of the long read Iron and tinplate (src/iron.py, 19 November 2026): Richard Crawshay of
Cyfarthfa and John Hanbury of Pontypool. See src/person_long.py for the format. Every source was read before it went in
(EDITORIAL.md, "Sources beside the claims"); the it-* chips are in src/iron.py, the g09-*, g12-*, mr-*, ib-* and g03-*
chips are the site's. biography.wales, museum.wales and gracesguide.co.uk were read through web search (the cloud cannot
open them). Nothing negative about the figures of Welsh history; no Wikipedia.
"""
from refs import JOHN_DAVIES
from refs2 import ENCYC, DWB
from iron import FIGS as _IF, MINCHINTON as _MIN

CITES = {}
LONG = {}

_GAW = ("b", "Gwyn A. Williams", "The Merthyr Rising", "Croom Helm, London, 1978; University of Wales Press, 1988",
        "The Rising of 1831 and the iron town of the Crawshays.", "Gwrthryfel 1831 a thref haearn y Crawshays.")

# ---------------------------------------------------------------- Richard Crawshay
LONG["richard-crawshay"] = dict(
    en=[
        "Richard Crawshay came to Merthyr Tydfil from the London iron trade and made the Cyfarthfa works one of the great ironworks of the world. He was the first of the Crawshays of Cyfarthfa, the family that ran the works for more than a century and gave Merthyr its castle.",
        "|| Born | 1739, Normanton, near Leeds[[cite:g12-dwb-crawshay]]",
        "|| Work | Iron merchant and ironmaster[[cite:g12-dwb-crawshay]]",
        "|| Cyfarthfa | Took the lease in 1786; sole owner from 1794[[cite:g12-dwb-crawshay,mr-crawshay-dwb]]",
        "|| Method | Henry Cort’s puddling and rolling[[cite:g12-dwb-crawshay]]",
        "|| Died | 1810, at Llandaff[[cite:it-dwb-crawshay-death]]",
        "## From Yorkshire to London",
        "Richard Crawshay was born in 1739 at Normanton, near Leeds, the son of a Yorkshire farmer. At sixteen, after a quarrel with his father, he left home and went to London. There he found work in an iron warehouse, won the trust of his master, and in time became the owner of the business himself.[[cite:g12-dwb-crawshay,it-dwb-crawshay-death]]",
        "The London trade taught him what iron the world wanted and what it would pay. Bar iron for smiths and engineers, and cannon for the navy and the army, were sold through warehouses like his, and much of that iron came from the new furnaces of south Wales.",
        "## To Merthyr",
        "Cyfarthfa had been founded at Merthyr in 1765 by Anthony Bacon, one of the four great works that grew up at the head of the Taff valley, where coal, ironstone and limestone lay close at hand.[[cite:mr-ggat,g12-bbc-cyfarthfa]] Crawshay took a share in it, and after Bacon’s death in 1786 he took the lease of the works. In 1794 he became its sole owner.[[cite:g12-dwb-crawshay,mr-crawshay-dwb]]",
        "!! cyfarthfa",
        "## Puddling and rolling",
        "The furnaces made pig iron, which is brittle. To make the strong wrought iron that smiths and engineers needed, it had to be worked again. Henry Cort had found a new way: the iron was stirred in a furnace until the impurities burned away, the ‘puddling’ process, and then passed through grooved rollers instead of being hammered. Crawshay adopted Cort’s methods of puddling and the rolling mill at Cyfarthfa, and the new way made wrought iron in great quantities.[[cite:g12-dwb-crawshay]]",
        "The works grew immensely. Lord Nelson was said to favour Cyfarthfa iron for his cannon and came to see the works in 1802, and the Crawshays took a pile of cannon balls as the company’s crest.[[cite:g12-bbc-cyfarthfa]] Cyfarthfa became one of the largest ironworks in the world.[[cite:mr-crawshay-dwb]]",
        "## The wager of 1804",
        "Richard Crawshay has his place in the story of the railway too. When Samuel Homfray of Penydarren brought Richard Trevithick to Merthyr with a steam engine on wheels, Crawshay and Homfray are said to have wagered 500 guineas each on whether it could haul a load along the tramroad. On 21 February 1804 the engine drew ten tons of iron and seventy men from Penydarren to Abercynon, the first steam railway journey in the world.[[cite:g09-mw-trevithick,graces-penydarren]]",
        "## The Crawshays of Cyfarthfa",
        "Richard Crawshay died in 1810, at Llandaff.[[cite:it-dwb-crawshay-death]] His son William Crawshay I ran the family’s selling house in London, and his grandson William Crawshay II became the real master of Cyfarthfa and of the works at Hirwaun. Generally called the ‘Iron King’, William built Cyfarthfa Castle above the works in 1824–5, and in his time the works grew greater still.[[cite:mr-crawshay-dwb,g09-cadw-cyfarthfa]]",
        "!! castle",
        "The family kept Cyfarthfa for more than a century. Robert Thompson Crawshay, born at Cyfarthfa in 1817, carried on the works until the coming of Bessemer steel transformed the trade, and his sons ran it as Crawshay Brothers until it was joined to Guest, Keen and Nettlefolds in 1902.[[cite:g12-dwb-crawshay]]",
        "Today the castle the Crawshays built is Merthyr’s museum and art gallery, and the stone remains of the Cyfarthfa blast furnaces still stand below it.[[cite:g09-cadw-cyfarthfa,g12-coflein-cyffurnaces]] The whole story of the iron is told in my long read Iron and tinplate, and the story of Merthyr in 1831 in Iron, Power and Protest.",
    ],
    cy=[
        "Daeth Richard Crawshay i Ferthyr Tudful o fasnach haearn Llundain a gwnaeth waith Cyfarthfa yn un o weithfeydd haearn mawr y byd. Ef oedd y cyntaf o Crawshays Cyfarthfa, y teulu a redodd y gwaith am fwy na chanrif ac a roddodd ei gastell i Ferthyr.",
        "|| Ganed | 1739, Normanton, ger Leeds[[cite:g12-dwb-crawshay]]",
        "|| Gwaith | Masnachwr haearn a meistr haearn[[cite:g12-dwb-crawshay]]",
        "|| Cyfarthfa | Cymerodd y les yn 1786; unig berchennog o 1794[[cite:g12-dwb-crawshay,mr-crawshay-dwb]]",
        "|| Dull | Pwdlo a rholio Henry Cort[[cite:g12-dwb-crawshay]]",
        "|| Bu farw | 1810, yn Llandaf[[cite:it-dwb-crawshay-death]]",
        "## O swydd Efrog i Lundain",
        "Ganed Richard Crawshay yn 1739 yn Normanton, ger Leeds, yn fab i ffermwr o swydd Efrog. Yn un ar bymtheg oed, wedi ffrae â’i dad, gadawodd ei gartref ac aeth i Lundain. Yno cafodd waith mewn warws haearn, enillodd ymddiriedaeth ei feistr, ac ymhen amser daeth yn berchennog y busnes ei hun.[[cite:g12-dwb-crawshay,it-dwb-crawshay-death]]",
        "Dysgodd masnach Llundain iddo pa haearn a fynnai’r byd a faint a dalai amdano. Gwerthid barrau haearn i ofaint a pheirianwyr, a gynnau i’r llynges a’r fyddin, drwy warysau fel ei un ef, a deuai llawer o’r haearn hwnnw o ffwrneisi newydd de Cymru.",
        "## I Ferthyr",
        "Sefydlwyd Cyfarthfa ym Merthyr yn 1765 gan Anthony Bacon, un o’r pedwar gwaith mawr a dyfodd ym mlaenau Cwm Taf, lle roedd glo, mwyn haearn a chalchfaen wrth law.[[cite:mr-ggat,g12-bbc-cyfarthfa]] Cymerodd Crawshay gyfran ynddo, ac wedi marw Bacon yn 1786 cymerodd les y gwaith. Yn 1794 daeth yn unig berchennog.[[cite:g12-dwb-crawshay,mr-crawshay-dwb]]",
        "!! cyfarthfa",
        "## Pwdlo a rholio",
        "Gwnâi’r ffwrneisi haearn crai, sy’n frau. I wneud yr haearn gyr cryf yr oedd ei angen ar ofaint a pheirianwyr, rhaid oedd ei weithio eto. Roedd Henry Cort wedi cael ffordd newydd: troid yr haearn mewn ffwrnais nes llosgi’r amhureddau, y broses ‘bwdlo’, ac yna ei basio drwy roleri rhychog yn hytrach na’i guro â morthwyl. Mabwysiadodd Crawshay ddulliau Cort o bwdlo a’r felin rolio yng Nghyfarthfa, a gwnâi’r dull newydd haearn gyr mewn symiau mawr.[[cite:g12-dwb-crawshay]]",
        "Tyfodd y gwaith yn aruthrol. Dywedid bod yr Arglwydd Nelson yn ffafrio haearn Cyfarthfa i’w ynnau ac iddo ddod i weld y gwaith yn 1802, a mabwysiadodd y Crawshays bentwr o beli canon yn arwydd y cwmni.[[cite:g12-bbc-cyfarthfa]] Daeth Cyfarthfa yn un o weithfeydd haearn mwyaf y byd.[[cite:mr-crawshay-dwb]]",
        "## Bet 1804",
        "Mae gan Richard Crawshay ei le yn hanes y rheilffordd hefyd. Pan ddaeth Samuel Homfray o Benydarren â Richard Trevithick i Ferthyr ag injan ager ar olwynion, dywedir i Crawshay a Homfray fetio 500 gini yr un ar a allai dynnu llwyth ar hyd y dramffordd. Ar 21 Chwefror 1804 tynnodd yr injan ddeg tunnell o haearn a saith deg o ddynion o Benydarren i Abercynon, y daith reilffordd stêm gyntaf yn y byd.[[cite:g09-mw-trevithick,graces-penydarren]]",
        "## Crawshays Cyfarthfa",
        "Bu farw Richard Crawshay yn 1810, yn Llandaf.[[cite:it-dwb-crawshay-death]] Rhedai ei fab William Crawshay I dŷ gwerthu’r teulu yn Llundain, a daeth ei ŵyr William Crawshay II yn wir feistr ar Gyfarthfa ac ar y gwaith yn Hirwaun. Fe’i gelwid yn gyffredin yn ‘Frenin yr Haearn’, a chododd Gastell Cyfarthfa uwchben y gwaith yn 1824–5, ac yn ei amser ef tyfodd y gwaith yn fwy fyth.[[cite:mr-crawshay-dwb,g09-cadw-cyfarthfa]]",
        "!! castle",
        "Cadwodd y teulu Gyfarthfa am fwy na chanrif. Daliodd Robert Thompson Crawshay, a aned yng Nghyfarthfa yn 1817, ati â’r gwaith nes i ddyfodiad dur Bessemer drawsnewid y fasnach, a rhedodd ei feibion ef fel Crawshay Brothers nes ei uno â Guest, Keen and Nettlefolds yn 1902.[[cite:g12-dwb-crawshay]]",
        "Heddiw mae’r castell a gododd y Crawshays yn amgueddfa ac oriel gelf Merthyr, ac mae olion carreg ffwrneisi chwyth Cyfarthfa yn dal i sefyll oddi tano.[[cite:g09-cadw-cyfarthfa,g12-coflein-cyffurnaces]] Adroddir hanes cyfan yr haearn yn fy erthygl Haearn a thunplat, a hanes Merthyr yn 1831 yn Haearn, Grym a Phrotest.",
    ],
    figs={"cyfarthfa": _IF["cyfarthfa"], "castle": _IF["castle"]},
    refs=[_GAW, _MIN, DWB, JOHN_DAVIES, ENCYC],
)

# ---------------------------------------------------------------- John Hanbury
LONG["john-hanbury"] = dict(
    en=[
        "John Hanbury of Pontypool is remembered as the father of the British tinplate industry. At his ironworks in the hills of Gwent a rolling mill pressed hot iron into thin, even plate, and in the 1720s a great tinplating works was added beside it. From that beginning grew the trade that made south Wales the tinplate workshop of the world.",
        "|| Christened | 1664, St Nicholas, Gloucester[[cite:it-dwb-hanbury]]",
        "|| Home | Pontypool, Monmouthshire[[cite:it-dwb-hanbury]]",
        "|| Great work | The Pontypool rolling mill and tinplate works, 1720s[[cite:it-mw-hanbury,it-graces-pontypool]]",
        "|| Parliament | Gloucester from 1701; Monmouthshire 1720–1734[[cite:it-dwb-hanbury]]",
        "|| Died | 14 June 1734; buried at Trevethin, Pontypool[[cite:it-dwb-hanbury]]",
        "## The Hanburys of Pontypool",
        "John Hanbury was christened at the church of St Nicholas in Gloucester in 1664, the son of Capel Hanbury. His family held the ironworks at Pontypool, in the valley of the Afon Lwyd, and John made it the heart of his life.[[cite:it-dwb-hanbury]] The family brought skilled men to the works: Thomas Allgood, a Quaker from Northamptonshire, came to Pontypool at the invitation of his friend Richard Hanbury, and his son Edward became John Hanbury’s principal agent at the ironworks.[[cite:it-dwb-allgood]]",
        "## The rolling mill",
        "Before the rolling mill, thin iron plate was beaten out under the hammer, slowly and unevenly. At Pontypool hot iron was passed instead between heavy iron rollers, which pressed it into sheets that were thin, smooth and the same all over. The Dictionary of Welsh Biography credits Hanbury with founding the rolling mill, and names his agent Thomas Cooke of Stourbridge, who is credited with inventing it, and William Payne, who improved the iron.[[cite:it-dwb-hanbury]] It was the work of a team, and Hanbury was the ironmaster who brought them together and made it pay.",
        "## The first tinplate of Britain",
        "Iron plate is strong and cheap, but it rusts. Dipped in molten tin, it comes out bright and keeps for years. In the 1720s Hanbury and Edward Allgood added a large tinplating works at Pontypool, and the making of tinplate on a commercial scale began there, the first in Britain.[[cite:it-mw-hanbury,it-graces-pontypool]] Amgueddfa Cymru keeps a portrait of Hanbury printed on tinplate, and calls him the father of the British tinplate industry.[[cite:it-mw-hanbury]]",
        "Tinplate could be cut, bent and soldered into boxes and lanterns, pots and pans, and later into the cans that carried food across the world. The Allgoods made Pontypool famous for a second craft as well: japanning, a hard, glossy lacquer laid on iron and tinplate trays, boxes and urns. Pontypool ware was prized across Britain, and the Allgood family kept the craft alive at Pontypool and Usk for more than 150 years.[[cite:it-dwb-allgood]]",
        "## In Parliament",
        "Hanbury was a public man as well as an ironmaster. He was first elected for Gloucester in 1701 and sat for the city in three Parliaments in a row. He lost the seat in 1715, and in March 1720 he was returned for Monmouthshire, the county of his works, which he represented until his death.[[cite:it-dwb-hanbury]]",
        "## What grew from Pontypool",
        "John Hanbury died on 14 June 1734 and was buried at Trevethin church, Pontypool. The ironworks passed to his third son, Capel Hanbury.[[cite:it-dwb-hanbury]]",
        "The trade he began spread across the south. A tinplate works was founded at Kidwelly in 1737, and its buildings still stand.[[cite:it-archiveshub-kidwelly,it-cadw-kidwelly]] At the height of the trade there were 288 tinplate works in Glamorgan, 91 in Carmarthenshire and 57 in Monmouthshire, and Llanelli was called Tinopolis.[[cite:ib-llanellich]] In the early 1890s south Wales made over 80 per cent of the world’s tinplate.[[cite:it-pcw-emigration]] Tinplate is still made at Trostre in Llanelli today.[[cite:g03-tata-trostre]] The whole story is told in my long read Iron and tinplate.",
    ],
    cy=[
        "Cofir John Hanbury o Bont-y-pŵl fel tad diwydiant tunplat Prydain. Yn ei waith haearn ym mryniau Gwent gwasgai melin rolio haearn poeth yn blât tenau, gwastad, ac yn y 1720au ychwanegwyd gwaith tunplatio mawr wrth ei ymyl. O’r dechrau hwnnw tyfodd y fasnach a wnaeth dde Cymru’n weithdy tunplat y byd.",
        "|| Bedyddiwyd | 1664, San Nicolas, Caerloyw[[cite:it-dwb-hanbury]]",
        "|| Cartref | Pont-y-pŵl, Sir Fynwy[[cite:it-dwb-hanbury]]",
        "|| Gwaith mawr | Melin rolio a gwaith tunplat Pont-y-pŵl, y 1720au[[cite:it-mw-hanbury,it-graces-pontypool]]",
        "|| Senedd | Caerloyw o 1701; Sir Fynwy 1720–1734[[cite:it-dwb-hanbury]]",
        "|| Bu farw | 14 Mehefin 1734; claddwyd yn Nhrefddyn, Pont-y-pŵl[[cite:it-dwb-hanbury]]",
        "## Hanburys Pont-y-pŵl",
        "Bedyddiwyd John Hanbury yn eglwys San Nicolas yng Nghaerloyw yn 1664, yn fab i Capel Hanbury. Daliai ei deulu’r gwaith haearn ym Mhont-y-pŵl, yn nyffryn Afon Lwyd, a gwnaeth John ef yn galon ei fywyd.[[cite:it-dwb-hanbury]] Daeth y teulu â dynion medrus i’r gwaith: daeth Thomas Allgood, Crynwr o Swydd Northampton, i Bont-y-pŵl ar wahoddiad ei gyfaill Richard Hanbury, a daeth ei fab Edward yn brif asiant John Hanbury yn y gwaith haearn.[[cite:it-dwb-allgood]]",
        "## Y felin rolio",
        "Cyn y felin rolio, curid plât haearn tenau dan y morthwyl, yn araf ac yn anwastad. Ym Mhont-y-pŵl yn hytrach pasid haearn poeth rhwng rholeri haearn trwm, a’i gwasgai’n ddalennau tenau, llyfn a’r un fath drwyddynt. Mae’r Bywgraffiadur yn rhoi’r clod i Hanbury am sefydlu’r felin rolio, ac yn enwi ei asiant Thomas Cooke o Stourbridge, a gydnabyddir am ei dyfeisio, a William Payne, a wellodd yr haearn.[[cite:it-dwb-hanbury]] Gwaith tîm ydoedd, a Hanbury oedd y meistr haearn a’u dug ynghyd ac a wnaeth iddo dalu.",
        "## Tunplat cyntaf Prydain",
        "Mae plât haearn yn gryf ac yn rhad, ond mae’n rhydu. O’i drochi mewn tun tawdd, daw allan yn ddisglair ac mae’n para am flynyddoedd. Yn y 1720au ychwanegodd Hanbury ac Edward Allgood waith tunplatio mawr ym Mhont-y-pŵl, a dechreuwyd gwneud tunplat ar raddfa fasnachol yno, y cyntaf ym Mhrydain.[[cite:it-mw-hanbury,it-graces-pontypool]] Mae Amgueddfa Cymru yn cadw portread o Hanbury wedi’i argraffu ar dunplat, ac yn ei alw’n dad diwydiant tunplat Prydain.[[cite:it-mw-hanbury]]",
        "Gellid torri, plygu a sodro tunplat yn flychau a llusernau, potiau a sosbenni, ac yn ddiweddarach yn duniau a gludai fwyd ar draws y byd. Gwnaeth yr Allgoods Bont-y-pŵl yn enwog am ail grefft hefyd: japanio, farnais galed, sgleiniog ar hambyrddau, blychau ac yrnau haearn a thunplat. Roedd nwyddau Pont-y-pŵl yn werthfawr ar draws Prydain, a chadwodd teulu Allgood y grefft yn fyw ym Mhont-y-pŵl a Brynbuga am fwy na 150 o flynyddoedd.[[cite:it-dwb-allgood]]",
        "## Yn y Senedd",
        "Roedd Hanbury yn ddyn cyhoeddus yn ogystal â meistr haearn. Fe’i hetholwyd gyntaf dros Gaerloyw yn 1701 ac eisteddodd dros y ddinas mewn tair Senedd yn olynol. Collodd y sedd yn 1715, ac ym Mawrth 1720 fe’i hetholwyd dros Sir Fynwy, sir ei weithfeydd, a’i chynrychioli hyd ei farw.[[cite:it-dwb-hanbury]]",
        "## Yr hyn a dyfodd o Bont-y-pŵl",
        "Bu farw John Hanbury ar 14 Mehefin 1734 a’i gladdu yn eglwys Trefddyn, Pont-y-pŵl. Aeth y gwaith haearn i’w drydydd mab, Capel Hanbury.[[cite:it-dwb-hanbury]]",
        "Lledodd y fasnach a ddechreuodd ar draws y de. Sefydlwyd gwaith tunplat yng Nghydweli yn 1737, ac mae ei adeiladau’n dal i sefyll.[[cite:it-archiveshub-kidwelly,it-cadw-kidwelly]] Ar anterth y fasnach roedd 288 o weithfeydd tunplat ym Morgannwg, 91 yn Sir Gaerfyrddin a 57 yn Sir Fynwy, a gelwid Llanelli yn Tinopolis, Tre’r Sosban.[[cite:ib-llanellich]] Ar ddechrau’r 1890au gwnâi de Cymru dros 80 y cant o dunplat y byd.[[cite:it-pcw-emigration]] Gwneir tunplat yn Nhrostre yn Llanelli hyd heddiw.[[cite:g03-tata-trostre]] Adroddir yr hanes cyfan yn fy erthygl Haearn a thunplat.",
    ],
    figs={"kidwelly": _IF["kidwelly"]},
    refs=[_MIN, DWB, JOHN_DAVIES, ENCYC],
)

CITES["it-dwb-crawshay-death"] = dict(
    short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="CRAWSHAY family, of Cyfarthfa, Glamorganshire, industrialists",
    by=("National Library of Wales", "Llyfrgell Genedlaethol Cymru"),
    note=("Richard Crawshay (1739–1810) was born near Leeds, the son of a Yorkshire yeoman; after quarrelling with his father he left home at sixteen; he died in 1810 at Llandaff.",
          "Ganed Richard Crawshay (1739–1810) ger Leeds, yn fab i iwmon o swydd Efrog; wedi ffrae â’i dad gadawodd ei gartref yn un ar bymtheg oed; bu farw yn 1810 yn Llandaf."),
    url="https://biography.wales/article/s-CRAW-CYF-1739", lang="en")
