"""The fuller person pages of the Age of Revival, part four: the two new people of the long read The Copper Kingdom
(src/copper.py, which adds them to the people of the site), 17 November 2026, written up to the usual three minutes the
same day, as Ifan asked for the silver long read ("make sure all the pages are written and presented in the same
format"): Jonathan Roose, mine captain of Mynydd Parys, and John Henry Vivian of the Hafod works in Swansea (an
industrial-age man, kept here beside Roose because they belong to one story).
See src/person_long.py for the format. Sources read November 2026 (on GitHub, tools/text_research.py): Wikipedia on
Parys Mountain, John Henry Vivian, Vivian and Sons and the Hafod Copperworks; parysmountain.co.uk on Roose and the
mountain's timeline; the Richard Burton Archives on the 1833 trial; Faraday's letters. The cu-* chips are in
src/copper.py.
"""
from copper import FIGS as _CF, HARRIS, REES, PENNANT, EVANS

CITES = {}
LONG = {}

# ---------------------------------------------------------------- Jonathan Roose
LONG["jonathan-roose"] = dict(
    en=[
        "Jonathan Roose was the mine captain whose men struck the Great Lode of Mynydd Parys on 2 March 1768, the find that made a quiet Anglesey hill the greatest copper mine of its age. He stayed on the mountain for the rest of his working life, and his gravestone in Amlwch says that he first drew its riches from the ground.[[cite:cu-roose,cu-parys-wiki]]",
        "|| Work | Mine captain for Charles Roe and Company of Macclesfield, then under Thomas Williams[[cite:cu-parys-timeline,cu-roose]]",
        "|| Great find | 2 March 1768, Mynydd Parys[[cite:cu-roose,cu-parys-wiki]]",
        "|| Found by | Rowland Pugh, one of his miners[[cite:cu-roose]]",
        "|| Died | 6 February 1815[[cite:cu-roose]]",
        "|| Buried | Amlwch parish church[[cite:cu-roose]]",
        "## The company from Macclesfield",
        "Copper had been looked for on Mynydd Parys for years before Roose came. In 1762 Sir Nicholas Bayly of Plas Newydd let a Scot, Alexander Frazer, search the old workings, but he found too little to pay. In 1764 Bayly leased the eastern end of the hill, the land later called the Mona mine, to Charles Roe and Company of Macclesfield for twenty-one years, and mining began the next spring with a handful of men and a manager.[[cite:cu-parys-wiki,cu-parys-timeline]]",
        "The work went badly. The shafts filled with water, the ore came up thin, and after three years of spending the company was ready to give the mountain up.[[cite:cu-parys-wiki]]",
        "## The last throw",
        "Roose was the company’s mine captain, the man who led the miners underground. Before he let them go he tried once more. He split his men into small gangs and set each to dig in a different place close to a stream on the hill, where old workings and copper-coloured water showed that the ancients had been there before them.[[cite:cu-roose]]",
        "On 2 March 1768 one of those gangs broke into a great bed of rich ore only seven feet below the surface. The miner whose pick found it, Rowland Pugh, was rewarded with a bottle of spirits, a yearly chairing, and a cottage free of rent for the rest of his life.[[cite:cu-roose,cu-parys-wiki]] The day was kept as a festival by the miners of Parys until at least 1858.[[cite:cu-parys-wiki]]",
        "!! pugh",
        "## The great opencast",
        "From that day Mynydd Parys grew at astonishing speed. The miners dug the ore out from the top, opening a vast pit with sheer walls, worked from windlasses and ropes on the cliff edge. By the 1780s the Parys and Mona mines together were the largest in Europe and ruled the copper trade of the world, and when Thomas Williams of Llanidan took charge of both, Roose was still there, guiding the work in the great opencast at its height.[[cite:cu-parys-wiki,cu-roose,rv-twilliams-wiki]]",
        "Roose saw the mountain’s other riches won too. Water draining through the old workings was led into ponds full of scrap iron, where the copper in it settled out as a rich mud, and by 1772 scrap iron was being delivered to the mine for this work.[[cite:cu-parys-timeline,cu-parys-wiki]]",
        "## His memorial",
        "Jonathan Roose died on 6 February 1815, after close on fifty years on the mountain. His gravestone in Amlwch parish church carries a long verse in his honour. It says that he first found the mountain’s wondrous riches, that he heard the miners’ first shout of joy, and that he toiled for more than fifty years to guide its treasures out.[[cite:cu-roose]]",
        "The verse ends with a hope that has come true: that even when his name was forgotten, the great mines he drained would stand as his monument. The red pit of Mynydd Parys, still open on the hill above Amlwch, is that monument today.[[cite:cu-roose]]",
    ],
    cy=[
        "Jonathan Roose oedd capten y mwynfeydd y trawodd ei ddynion Wythïen Fawr Mynydd Parys ar 2 Mawrth 1768, y darganfyddiad a wnaeth fryn tawel ym Môn yn fwynfa gopr fwyaf ei hoes. Arhosodd ar y mynydd am weddill ei oes waith, ac mae ei garreg fedd yn Amlwch yn dweud mai ef a dynnodd ei gyfoeth o’r ddaear gyntaf.[[cite:cu-roose,cu-parys-wiki]]",
        "|| Gwaith | Capten mwynfeydd Charles Roe and Company o Macclesfield, yna dan Thomas Williams[[cite:cu-parys-timeline,cu-roose]]",
        "|| Y darganfyddiad mawr | 2 Mawrth 1768, Mynydd Parys[[cite:cu-roose,cu-parys-wiki]]",
        "|| Fe’i cafwyd gan | Rowland Pugh, un o’i fwynwyr[[cite:cu-roose]]",
        "|| Bu farw | 6 Chwefror 1815[[cite:cu-roose]]",
        "|| Claddwyd | Eglwys blwyf Amlwch[[cite:cu-roose]]",
        "## Y cwmni o Macclesfield",
        "Bu chwilio am gopr ar Fynydd Parys am flynyddoedd cyn i Roose gyrraedd. Yn 1762 caniataodd Syr Nicholas Bayly o Blas Newydd i Albanwr, Alexander Frazer, chwilio’r hen weithfeydd, ond cafodd rhy ychydig i dalu. Yn 1764 rhoddodd Bayly ben dwyreiniol y bryn, y tir a alwyd wedyn yn fwynfa Mona, ar brydles i Charles Roe and Company o Macclesfield am un mlynedd ar hugain, a dechreuodd y mwyngloddio’r gwanwyn canlynol gydag ychydig o ddynion a rheolwr.[[cite:cu-parys-wiki,cu-parys-timeline]]",
        "Aeth y gwaith yn wael. Llanwai’r siafftiau â dŵr, deuai’r mwyn i fyny’n denau, ac wedi tair blynedd o wario roedd y cwmni’n barod i roi’r mynydd heibio.[[cite:cu-parys-wiki]]",
        "## Y cynnig olaf",
        "Roose oedd capten mwynfeydd y cwmni, y gŵr a arweiniai’r mwynwyr dan ddaear. Cyn eu gollwng, rhoddodd gynnig arall arni. Rhannodd ei ddynion yn fintai bychain a gosod pob un i gloddio mewn man gwahanol ger nant ar y bryn, lle dangosai hen weithfeydd a dŵr lliw copr fod yr hynafiaid wedi bod yno o’u blaen.[[cite:cu-roose]]",
        "Ar 2 Mawrth 1768 torrodd un o’r mintai hynny i mewn i wely mawr o fwyn cyfoethog ddim ond saith troedfedd dan yr wyneb. Cafodd y mwynwr y trawodd ei gaib arno, Rowland Pugh, botel o wirod, cadeirio bob blwyddyn, a bwthyn heb rent am weddill ei oes.[[cite:cu-roose,cu-parys-wiki]] Cadwyd y diwrnod yn ŵyl gan fwynwyr Parys hyd o leiaf 1858.[[cite:cu-parys-wiki]]",
        "!! pugh",
        "## Y gwaith agored mawr",
        "O’r diwrnod hwnnw tyfodd Mynydd Parys yn rhyfeddol o gyflym. Cloddiai’r mwynwyr y mwyn o’r top, gan agor pwll anferth â waliau serth, a weithid o winshis a rhaffau ar ymyl y clogwyn. Erbyn y 1780au mwynfeydd Parys a Mona gyda’i gilydd oedd y mwyaf yn Ewrop ac yn rheoli masnach gopr y byd, a phan gymerodd Thomas Williams o Lanidan ofal y ddwy, roedd Roose yno o hyd, yn llywio’r gwaith yn y pwll agored mawr ar ei anterth.[[cite:cu-parys-wiki,cu-roose,rv-twilliams-wiki]]",
        "Gwelodd Roose ennill cyfoeth arall y mynydd hefyd. Arweinid y dŵr a ddraeniai drwy’r hen weithfeydd i byllau llawn hen haearn, lle setlai’r copr ynddo’n llaid cyfoethog, ac erbyn 1772 roedd hen haearn yn cael ei gludo i’r fwynfa ar gyfer y gwaith hwn.[[cite:cu-parys-timeline,cu-parys-wiki]]",
        "## Ei gofeb",
        "Bu farw Jonathan Roose ar 6 Chwefror 1815, wedi bron hanner can mlynedd ar y mynydd. Mae ei garreg fedd yn eglwys blwyf Amlwch yn dwyn pennill hir er anrhydedd iddo. Dywed mai ef a gafodd gyfoeth rhyfeddol y mynydd gyntaf, mai ef a glywodd floedd lawen gyntaf y mwynwyr, ac iddo lafurio am fwy na hanner can mlynedd i ddwyn ei drysorau allan.[[cite:cu-roose]]",
        "Daw’r pennill i ben â gobaith a ddaeth yn wir: hyd yn oed pan anghofid ei enw, y byddai’r mwynfeydd mawr a ddraeniodd yn sefyll yn gofeb iddo. Pwll coch Mynydd Parys, sy’n dal ar agor ar y bryn uwchben Amlwch, yw’r gofeb honno heddiw.[[cite:cu-roose]]",
    ],
    figs={"pugh": _CF["pugh"]},
    refs=[HARRIS, PENNANT],
)

# ---------------------------------------------------------------- John Henry Vivian
LONG["john-henry-vivian"] = dict(
    en=[
        "John Henry Vivian was the master of the Hafod works on the River Tawe, for a time the largest copperworks in the world, and one of the men who made Swansea Copperopolis. A Fellow of the Royal Society and Member of Parliament for Swansea for more than twenty years, he gave his name to a mineral and his family to the city.[[cite:cu-vivian-wiki,pg-vivians-wiki,in-hafod-wiki]]",
        "|| Born | 9 August 1785, Truro, Cornwall[[cite:cu-vivian-wiki]]",
        "|| Father | John Vivian, copper smelter[[cite:cu-vivian-wiki,pg-vivians-wiki]]",
        "|| Works | Penclawdd by 1806; the Hafod, Swansea, from 1810[[cite:pg-vivians-wiki]]",
        "|| Parliament | Member for Swansea District, 1832–1855[[cite:cu-vivian-wiki]]",
        "|| Honours | Fellow of the Royal Society; the mineral vivianite[[cite:cu-vivian-wiki]]",
        "|| Died | 10 February 1855[[cite:cu-vivian-wiki]]",
        "## From Cornwall to the Tawe",
        "John Henry Vivian was born at Truro on 9 August 1785, the son of John Vivian, a Cornish copper smelter, and his wife Betsey. His father settled in the Swansea district about 1800 as managing partner of the copper works at Penclawdd and Loughor, and by 1806 the young John Henry was running the works at Penclawdd himself.[[cite:cu-vivian-wiki,pg-vivians-wiki]]",
        "## The Hafod works",
        "Between 1808 and 1810 the family firm, Vivian and Sons, leased land at Hafod, on the west bank of the Tawe above Swansea, from the Duke of Beaufort and the Earl of Jersey, and in 1810 the new Hafod works began to smelt. Ships could sail up the river to its wharves with Cornish ore, while coal came down to it by tramroad and canal.[[cite:pg-vivians-wiki,in-hafod-wiki,k8-hafod-vsb]]",
        "Under John Henry the Hafod grew into the greatest copperworks of its day. By 1823, ten thousand of Swansea’s fifteen thousand people depended on copper, and in the 1840s the Hafod alone made a quarter of the copper of the United Kingdom, with more than a thousand people at work there.[[cite:in-hafod-wiki,pg-vivians-wiki]] As the Cornish mines gave out, its ore came from further afield, from Chile and Australia.[[cite:vsb-hafod]]",
        "!! hafod",
        "## A man of science",
        "Vivian treated smelting as a science. He was elected a Fellow of the Royal Society, and the mineral vivianite, a blue-green phosphate of iron, is named after him.[[cite:cu-vivian-wiki]] The great scientist Michael Faraday visited the Hafod in 1819, and in 1826 he wrote to Vivian that he was particularly anxious to see his ‘magnificent flue’.[[cite:k8-hafod-vsb,cu-faraday-letter]]",
        "## The copper smoke",
        "That flue was Vivian’s answer to the copper smoke. Roasting the ore poured sulphur fumes over the valley, and the farmers to the east suffered for it. In the early 1820s Vivian built long flues and condensers to carry and catch the smoke, and in 1823 he published an account of the measures taken at the Hafod.[[cite:cu-faraday-letter,cu-newell]]",
        "The farmers were not satisfied. In 1833 eleven tenant farmers of Llansamlet indicted John Henry Vivian and his brother for public nuisance, in the case remembered as the Great Copper Trial at Carmarthen. The judge held that the hardship of a handful of farmers was not a public nuisance, and the jury found the Vivians not guilty.[[cite:cu-trial-brief,cu-trial-gallery]] In later years the firm learned to turn the smoke itself into sulphuric acid and fertiliser.[[cite:pg-vivians-wiki]]",
        "## Swansea’s Member of Parliament",
        "In 1832, the year of the Reform Act, Vivian was elected the first Member of Parliament for the new Swansea District, and he held the seat until his death. He was also a justice of the peace and a deputy lieutenant.[[cite:cu-vivian-wiki]]",
        "## His family",
        "In 1816 he married Sarah Jones of Reigate, and they had eight children. Their son Henry Hussey Vivian, who ran the Hafod from 1845, became the first Baron Swansea, and another son, Glynn Vivian, left the city the art gallery that bears his name.[[cite:cu-vivian-wiki,pg-vivians-wiki]]",
        "John Henry Vivian died on 10 February 1855. His statue stands in Swansea today, near the river where his works once lit the valley.[[cite:cu-vivian-wiki]]",
        "!! vivian",
    ],
    cy=[
        "John Henry Vivian oedd meistr gwaith yr Hafod ar afon Tawe, am gyfnod y gwaith copr mwyaf yn y byd, ac un o’r gwŷr a wnaeth Abertawe’n Copperopolis. Yn Gymrawd o’r Gymdeithas Frenhinol ac yn Aelod Seneddol dros Abertawe am fwy nag ugain mlynedd, rhoddodd ei enw i fwyn a’i deulu i’r ddinas.[[cite:cu-vivian-wiki,pg-vivians-wiki,in-hafod-wiki]]",
        "|| Ganed | 9 Awst 1785, Truro, Cernyw[[cite:cu-vivian-wiki]]",
        "|| Ei dad | John Vivian, toddwr copr[[cite:cu-vivian-wiki,pg-vivians-wiki]]",
        "|| Gweithfeydd | Pen-clawdd erbyn 1806; yr Hafod, Abertawe, o 1810[[cite:pg-vivians-wiki]]",
        "|| Y Senedd | Aelod dros Ardal Abertawe, 1832–1855[[cite:cu-vivian-wiki]]",
        "|| Anrhydeddau | Cymrawd o’r Gymdeithas Frenhinol; y mwyn vivianite[[cite:cu-vivian-wiki]]",
        "|| Bu farw | 10 Chwefror 1855[[cite:cu-vivian-wiki]]",
        "## O Gernyw i’r Tawe",
        "Ganed John Henry Vivian yn Truro ar 9 Awst 1785, yn fab i John Vivian, toddwr copr o Gernyw, a’i wraig Betsey. Ymsefydlodd ei dad yn ardal Abertawe tua 1800 yn bartner rheoli gweithfeydd copr Pen-clawdd a Chasllwchwr, ac erbyn 1806 roedd John Henry ifanc yn rhedeg y gwaith ym Mhen-clawdd ei hun.[[cite:cu-vivian-wiki,pg-vivians-wiki]]",
        "## Gwaith yr Hafod",
        "Rhwng 1808 a 1810 cymerodd cwmni’r teulu, Vivian a’i Feibion, dir yn yr Hafod ar brydles, ar lan orllewinol y Tawe uwchben Abertawe, gan Ddug Beaufort ac Iarll Jersey, ac yn 1810 dechreuodd gwaith newydd yr Hafod doddi. Gallai llongau hwylio i fyny’r afon at ei geiau â mwyn o Gernyw, tra deuai glo i lawr ato ar dramffordd a chamlas.[[cite:pg-vivians-wiki,in-hafod-wiki,k8-hafod-vsb]]",
        "Dan John Henry tyfodd yr Hafod yn waith copr mwyaf ei ddydd. Erbyn 1823 roedd deng mil o bymtheng mil o bobl Abertawe yn dibynnu ar gopr, ac yn y 1840au gwnâi’r Hafod ar ei ben ei hun chwarter copr y Deyrnas Unedig, gyda mwy na mil o bobl yn gweithio yno.[[cite:in-hafod-wiki,pg-vivians-wiki]] Wrth i fwynfeydd Cernyw ddihysbyddu, deuai ei fwyn o bellach, o Chile ac Awstralia.[[cite:vsb-hafod]]",
        "!! hafod",
        "## Gŵr gwyddoniaeth",
        "Trin toddi fel gwyddoniaeth a wnâi Vivian. Fe’i hetholwyd yn Gymrawd o’r Gymdeithas Frenhinol, ac enwyd y mwyn vivianite, ffosffad haearn glaswyrdd, ar ei ôl.[[cite:cu-vivian-wiki]] Ymwelodd y gwyddonydd mawr Michael Faraday â’r Hafod yn 1819, ac yn 1826 ysgrifennodd at Vivian ei fod yn arbennig o awyddus i weld ei ‘ffliw godidog’.[[cite:k8-hafod-vsb,cu-faraday-letter]]",
        "## Mwg y copr",
        "Y ffliw hwnnw oedd ateb Vivian i fwg y copr. Tywalltai rhostio’r mwyn fygdarth sylffwr dros y cwm, a dioddefai’r ffermwyr i’r dwyrain o’i herwydd. Ar ddechrau’r 1820au cododd Vivian ffliwiau hirion a chyddwysyddion i gludo a dal y mwg, ac yn 1823 cyhoeddodd hanes y camau a gymerwyd yn yr Hafod.[[cite:cu-faraday-letter,cu-newell]]",
        "Nid oedd y ffermwyr yn fodlon. Yn 1833 cyhuddodd un ar ddeg o ffermwyr tenant Llansamlet John Henry Vivian a’i frawd o niwsans cyhoeddus, yn yr achos a gofir fel Achos Mawr y Copr yng Nghaerfyrddin. Dyfarnodd y barnwr nad oedd caledi llond llaw o ffermwyr yn niwsans cyhoeddus, a chafodd y rheithgor y Vivianiaid yn ddieuog.[[cite:cu-trial-brief,cu-trial-gallery]] Mewn blynyddoedd diweddarach dysgodd y cwmni droi’r mwg ei hun yn asid sylffwrig ac yn wrtaith.[[cite:pg-vivians-wiki]]",
        "## Aelod Seneddol Abertawe",
        "Yn 1832, blwyddyn y Ddeddf Ddiwygio, etholwyd Vivian yn Aelod Seneddol cyntaf Ardal newydd Abertawe, a daliodd y sedd hyd ei farw. Roedd hefyd yn ynad heddwch ac yn ddirprwy raglaw.[[cite:cu-vivian-wiki]]",
        "## Ei deulu",
        "Yn 1816 priododd Sarah Jones o Reigate, a chawsant wyth o blant. Daeth eu mab Henry Hussey Vivian, a redodd yr Hafod o 1845, yn Farwn Abertawe cyntaf, a gadawodd mab arall, Glynn Vivian, i’r ddinas yr oriel gelf sy’n dwyn ei enw.[[cite:cu-vivian-wiki,pg-vivians-wiki]]",
        "Bu farw John Henry Vivian ar 10 Chwefror 1855. Saif ei gerflun yn Abertawe heddiw, ger yr afon lle bu ei weithfeydd unwaith yn goleuo’r cwm.[[cite:cu-vivian-wiki]]",
        "!! vivian",
    ],
    figs={"hafod": _CF["hafod"], "vivian": _CF["vivian"]},
    refs=[REES, HARRIS],
)
