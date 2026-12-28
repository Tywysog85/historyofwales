"""Dr Richard Griffiths (1756-1826), his tramroad, bridge and canal: a long read
(story-dr-richard-griffiths-rhondda-coal.html, /en/long-reads/dr-richard-griffiths-rhondda-coal, /cy/erthyglau/dr-richard-griffiths-glo-rhondda).

No Wikipedia. Every source cited here was opened and read. Coflein and Museum Wales refused the cloud and are not used.
13 January is the day he was christened in 1756 (Dictionary of Welsh Biography), not a birthday or an opening.
Sources that disagree, and what the page does:
- The level of 1790: the Dictionary of Welsh Biography says he leased the right to open a level at Gyfeillon in 1790 (its Cymraeg version: that he opened it), and many
  local histories call it the Rhondda's first. Gareth Harris writes that Griffiths himself denied ever working a level there. David Phillips (1924) puts the first level at Hafod. The page tells what each records and rests on the tramroad.
- The Hafod lease: 1798 (Harris), before 1802 (Dictionary): 1798.
- The canal: about 1809 (Grace's Guide), joined to the Glamorganshire Canal in 1813 (Cadw): both given.
"""
from lrkit import PD, SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-drg-")

FIGS = {
    "drg-bridge": fig("Newbridge,_Pontypridd.gif", "Unknown engraver, about 1760, National Library of Wales", PD,
        "An old print of William Edwards’s bridge at Pontypridd, finished in the year Richard Griffiths was christened",
        "Hen brint o bont William Edwards ym Mhontypridd, a orffennwyd y flwyddyn y bedyddiwyd Richard Griffiths", 381, 226),
    "drg-meet": fig("Confluence of the Rhondda and Taff, Pontypridd - geograph.org.uk - 3450638.jpg", "Jaggery", SA2,
        "The Rhondda runs into the Taff at Pontypridd. Malkin set off from here in 1803, and the tramroad came down the same valley six years later",
        "Afon Rhondda’n llifo i afon Taf ym Mhontypridd. Oddi yma y cychwynnodd Malkin yn 1803, ac i lawr yr un cwm y daeth y dramffordd chwe blynedd wedyn", 1024, 785),
    "drg-canal": fig("Glamorganshire Canal, Whitchurch, Cardiff - geograph.org.uk - 2691371.jpg", "Gareth James", SA2,
        "A stretch of the Glamorganshire Canal that still holds water, at Whitchurch. The Doctor’s coal came this way to Cardiff",
        "Darn o Gamlas Morgannwg sy’n dal i gadw dŵr, yn yr Eglwys Newydd. Ar hyd y gamlas hon y deuai glo’r Doctor i Gaerdydd", 4000, 3000),
}

_DWB = "https://biography.wales/article/s-GRIF-RIC-1756"
_CADW = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=24912"
_GW = "https://www.peoplescollection.wales/sites/default/files/Great%20Western%20Colliery%20Disaster.pdf"
_DIN = "https://peoplescollection.wales/sites/default/files/The%20Dinas%20Colliery%20explosions.pdf"
_TYN = "https://www.peoplescollection.wales/sites/default/files/The%20Tynewydd%20Colliery%20Tragedy%20of%201877.pdf"
_PHI = "https://www.peoplescollection.wales/sites/default/files/Pontypridd%20Remembered%202023.pdf"
_RCT = "https://www.visitrct.wales/Pdfs/TheDramroadWalkleaflet.pdf"
_WALK = "https://www.rctcbc.gov.uk/EN/Tourism/RhonddaHeritagePark/RelatedDocuments/HomeLearning/TramroadWalk.pdf"
_GG = "https://www.ggat.org.uk/cadw/historic_landscape/Rhondda/English/Rhondda_002.htm"
_MAL = "https://archive.org/details/b33519729"
_CAN = "https://www.gracesguide.co.uk/Glamorganshire_Canal"
_DOC = "https://www.gracesguide.co.uk/Doctor%27s_Canal"
_COF = "https://biography.wales/article/s-COFF-WAL-1784"
_TVR = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=24889"
_PRI = "https://commons.wikimedia.org/wiki/File:Newbridge,_Pontypridd.gif"

CITES = dict([
    _src("dwb", "Dictionary of Welsh Biography, Richard Griffiths", "Y Bywgraffiadur Cymreig, Richard Griffiths", "Griffiths, Richard (1756–1826), colliery pioneer", "R. T. Jenkins, Dictionary of Welsh Biography, 1959", "R. T. Jenkins, Y Bywgraffiadur Cymreig, 1959", "His christening on 13 January 1756, his family, the lease of 1790, and the comic funeral.", "Ei fedydd ar 13 Ionawr 1756, ei deulu, prydles 1790, a’r angladd digrif.", _DWB),
    _src("cadw", "Cadw, Machine Bridge", "Cadw, Pont y Doctor", "Machine Bridge (also known as Pont y Doctor)", "Cadw, listed building 24912, Grade II*", "Cadw, adeilad rhestredig 24912, Gradd II*", "The bridge of 1809, the tramroad and canal, and the tonnage of 1839.", "Pont 1809, y dramffordd a’r gamlas, a thunelli 1839.", _CADW),
    _src("gw", "Gareth Harris, the Great Western Colliery", "Gareth Harris, Glofa’r Great Western", "Great Western Colliery Disaster", "Gareth F. Harris, on People’s Collection Wales", "Gareth F. Harris, ar Gasgliad y Werin Cymru", "The Hafod lease, the route of the tramroad, his own denial, and John Calvert’s pit.", "Prydles yr Hafod, llwybr y dramffordd, ei wadiad ei hun, a phwll John Calvert.", _GW),
    _src("dinas", "Gareth Harris, Dinas", "Gareth Harris, Dinas", "The Dinas Colliery Explosions and the Heroics of Daniel Thomas", "Gareth F. Harris, Coalopolis Publishing, 2012", "Gareth F. Harris, Coalopolis Publishing, 2012", "Coffin’s tramroad to Gyfeillon, his own tram, and the women’s lift home.", "Tramffordd Coffin i’r Gyfeillon, ei dram ei hun, a’r daith adref i’r gwragedd.", _DIN),
    _src("tyn", "Gareth Harris, Tynewydd", "Gareth Harris, Tynewydd", "The Tynewydd Colliery Tragedy of 1877", "Gareth F. Harris, on People’s Collection Wales", "Gareth F. Harris, ar Gasgliad y Werin Cymru", "The Doctor’s canal joining the Glamorganshire at Dynea, and what the line did for Porth.", "Camlas y Doctor yn ymuno â Chamlas Morgannwg yn Nynea, a’r hyn a wnaeth y llinell i’r Porth.", _TYN),
    _src("phillips", "David Phillips, 1924", "David Phillips, 1924", "Coalfield Pioneers: The Early Leaders at Pontypridd", "Pontypridd Observer, 8 November 1924; in Gareth Harris, Pontypridd Remembered", "Pontypridd Observer, 8 Tachwedd 1924; yn Gareth Harris, Pontypridd Remembered", "The snails, the stalk of wheat, his parents’ marriage and the Hafod lease.", "Y malwod, y gwelltyn gwenith, priodas ei rieni a phrydles yr Hafod.", _PHI),
    _src("maesy", "Pontypridd Observer, 1952", "Pontypridd Observer, 1952", "The History of Maesycoed", "Pontypridd Observer, 17 May 1952; in Gareth Harris, Pontypridd Remembered", "Pontypridd Observer, 17 Mai 1952; yn Gareth Harris, Pontypridd Remembered", "The oaks of Pwllgwaun in 1804, and the pit of John Edmunds in 1841.", "Coed derw Pwllgwaun yn 1804, a phwll John Edmunds yn 1841.", _PHI),
    _src("rct", "Richard Griffiths’ Tramroad Trail", "Llwybr Tramffordd Richard Griffiths", "Richard Griffiths’ Tramroad Trail", "Rhondda Cynon Taf Council, leaflet, 2016", "Cyngor Rhondda Cynon Taf, taflen, 2016", "The trail, the plate rails found in 2009, the Tumble, and the market women.", "Y llwybr, y cledrau plât a gafwyd yn 2009, y Tumble, a gwragedd y farchnad.", _RCT),
    _src("walk", "Rhondda Heritage Park, the tramroad", "Parc Treftadaeth Cwm Rhondda, y dramffordd", "The Tramroad Landscape Trail", "Rhondda Heritage Park, Trehafod", "Parc Treftadaeth Cwm Rhondda, Trehafod", "Eirw Level, and William Evans at its door, aged ten.", "Lefel yr Eirw, a William Evans, deg oed, wrth ei drws.", _WALK),
    _src("ggat", "Glamorgan-Gwent Archaeological Trust, Hafod", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, yr Hafod", "Historic Landscape Characterisation: The Rhondda, 002 Hafod", "Glamorgan-Gwent Archaeological Trust", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent", "Hafod Fawr farm in 1841, and the pit of 1850.", "Fferm Hafod Fawr yn 1841, a phwll 1850.", _GG),
    _src("malkin", "Benjamin Heath Malkin, 1803", "Benjamin Heath Malkin, 1803", "The Scenery, Antiquities, and Biography, of South Wales", "Benjamin Heath Malkin, 1804, pages 183 to 186", "Benjamin Heath Malkin, 1804, tudalennau 183 i 186", "The lower Rhondda on foot in 1803: the cliffs, the timber bridge and the coal pits.", "Rhondda isaf ar droed yn 1803: y clogwyni, y bont goed a’r pyllau glo.", _MAL),
    _src("canal", "Grace’s Guide, Glamorganshire Canal", "Grace’s Guide, Camlas Morgannwg", "Glamorganshire Canal", "Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History", "Begun in 1790, open in 1794, with fifty locks.", "Dechrau yn 1790, agor yn 1794, a hanner cant o lociau.", _CAN),
    _src("doccan", "Grace’s Guide, Doctor’s Canal", "Grace’s Guide, Camlas y Doctor", "Doctor’s Canal", "Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History", "One mile long, on one level, built about 1809.", "Milltir o hyd, ar un lefel, a adeiladwyd tua 1809.", _DOC),
    _src("coffin", "Dictionary of Welsh Biography, Walter Coffin", "Y Bywgraffiadur Cymreig, Walter Coffin", "Coffin, Walter (1784–1867), colliery pioneer", "R. T. Jenkins, Dictionary of Welsh Biography, 1959", "R. T. Jenkins, Y Bywgraffiadur Cymreig, 1959", "How Coffin’s coal reached the canal by way of Gyfeillon.", "Sut y cyrhaeddai glo Coffin y gamlas drwy’r Gyfeillon.", _COF),
    _src("tvr", "Cadw, Taff Vale Railway bridge", "Cadw, pont Rheilffordd Dyffryn Taf", "Railway bridge, Pontypridd", "Cadw, listed building 24889", "Cadw, adeilad rhestredig 24889", "The Taff Vale Railway of 1840 and 1841, and Brunel.", "Rheilffordd Dyffryn Taf 1840 ac 1841, a Brunel.", _TVR),
    _src("print", "Print of the bridge, about 1760", "Print o’r bont, tua 1760", "A Remarkable Bridge at Pontyprydd in Glamorganshire", "National Library of Wales, on Wikimedia Commons", "Llyfrgell Genedlaethol Cymru, ar Gomin Wikimedia", "The words on the print: built by William Edward, a Welsh mason, in the year 1756.", "Y geiriau ar y print: codwyd gan William Edward, saer maen o Gymro, yn y flwyddyn 1756.", _PRI),
])

TITLE = "Dr Richard Griffiths: The Doctor Who Let the Rhondda’s Coal Out"
TITLE_CY = "Dr Richard Griffiths: Y Meddyg a Ollyngodd Lo’r Rhondda Allan"

P_EN = _own([
    "At Treforest, by St Dyfrig’s Church, a road goes over the Taff on three arches. It looks like an ordinary bridge. The deck is concrete of about 1910, but the stone piers underneath are a hundred years older than that. Cadw believes that they belong to the earliest railway bridge with several arches still standing anywhere in the world, three years older than the one at Laigh Milton in Scotland.[[cadw]]",
    "Its older name says who built it: Pont y Doctor, the Doctor’s bridge. He was Richard Griffiths, a physician at Cardiff who came from a farm in the hills near Pontypridd.[[cadw,dwb]] In 1809 he laid a tramroad down the valley of the Rhondda, took it across the river here, and dug a canal to meet it. By that road the coal of the Rhondda first went out to the sea.[[gw]]",
    "|| Christened | 13 January 1756",
    "|| Home | Gellifendigaid, Llanwonno parish",
    "|| Work | Physician at Cardiff",
    "|| Tramroad, bridge and canal | 1809",
    "|| Died | 1826, buried at Llanwonno",
    "## The Year of the Bridge",
    "He was the second son of William and Elizabeth Griffiths of Gellifendigaid, and the third of their nine children. They had him christened on 13 January 1756.[[dwb]] Both his parents came of old Welsh families.[[phillips]]",
    "It was a good year for bridges. Down at the Taff the mason William Edwards had been trying for ten years to get an arch to stand. The old print of his famous bridge gives its date as 1756.[[print]]",
    "!! drg-bridge",
    "The Griffiths family held farm after farm around that bridge: Gellifendigaid, Glyncoch, Gelliwasted, Gelliwion and Typica.[[gw]] They were among the first families in Llanwonno and Pontypridd to stand by the Methodists.[[dwb]] Even in 1800 there was no town of Pontypridd. There were a few cottages, a public house and a general store.[[phillips]]",
    "## Snails on the Table",
    "Richard became a doctor and practised at Cardiff, which was itself a small place then. Everybody there knew him.[[gw]] R. T. Jenkins, who wrote his life for the Dictionary of Welsh Biography, called him a sporting man and an “inveterate practical joker”.[[dwb]]",
    "Stories about him were still going round Pontypridd in 1924, when David Phillips wrote some of them down for the Pontypridd Observer. The Doctor would race snails across a table for a bet. He made as if to prick his own with a pin, saying that everyone had the right to spur his own horse. The other man took him at his word and pricked his snail in earnest. It drew in its horns and stopped, and the Doctor’s snail went on to win.[[phillips]]",
    "Another time he bet that he could pick out the longest stalk of wheat in a rick, and he did.[[phillips]] Once he even arranged a comic funeral for himself.[[dwb]]",
    "The same man looked at the hills he had come from and saw what others had not seen. Most of the landowners there had no idea what their coal was worth.[[gw]]",
    "## Up the Rhondda in 1803",
    "In 1803 a traveller, Benjamin Heath Malkin, crossed the river where the Rhondda runs into the Taff and walked up the valley. His book is a picture of the lower Rhondda as the Doctor knew it, before the tramroad.[[malkin]]",
    "!! drg-meet",
    "The valley was “very much confined”, Malkin wrote. There was room for a road and a few fields on one side. On the other the cliffs rose straight from the water, and along the top of them stood some of the finest timber in Glamorgan. Further on he came to a high bridge made of tree trunks laid together, with one prop in the middle of the river to hold it up. The people caught salmon with a basket hung from a pole across the waterfall.[[malkin]]",
    "The water was so clear that he remarked on it. Nobody could take a carriage that way. The road went through the river at a ford, and on the other side it was “almost impassable”. In the middle of all this he noted one more thing, in passing. A track on the right bank went to “some coal-pits close by”.[[malkin]]",
    "The woods ran down as far as Pontypridd. In January 1804 a London newspaper, the Star, advertised a sale of timber fit for the navy. One lot was 422 oak trees standing at Pwllgwaun, on the edge of the present town.[[maesy]] Five years later the Doctor’s road was to pass that way.",
    "So there was coal, and people knew it. Men had driven little tunnels into the hillsides where the seams came to the surface.[[gw]] The farmers came with packhorses and took home what they needed for the fire.[[dinas]] A packhorse could carry coal to a farm. It could not carry it to Cardiff at a price that anyone would pay.",
    "## The Canal Goes By",
    "By then there was a way to the sea at the foot of the valley. The Glamorganshire Canal was begun in 1790 to bring the iron of Merthyr Tydfil down to Cardiff. By 1794 boats could go the whole way, twenty-five miles, through fifty locks, and four years later the canal was carried on to the Bristol Channel, so that they could meet the ships.[[canal]] It passed close to Treforest, a few miles from the coal of the Rhondda, with the Taff and the woods between them.",
    "The Doctor began early, and the accounts of his first step differ. The Dictionary of Welsh Biography says that in 1790 he leased the right to open a level at Gyfeillon, in the lower Rhondda, and its Cymraeg version says that he opened it. It names him as the first to work the coal of the valley in a systematic way.[[dwb]] A level is a tunnel driven straight into the hill along the seam. Many local books say that the level at Gyfeillon was the first in the Rhondda. Gareth Harris records that the Doctor himself denied ever working a level there.[[gw]] David Phillips wrote that the first level was the Doctor’s at Hafod, close by.[[phillips]] They all agree about the road he made for the coal, and that was what it needed.",
    "His youngest sister, Catherine, had married Evan Morgan, who farmed Hafod Fawr, above Gyfeillon.[[dwb,gw]] In 1798 the Doctor leased all the coal under Hafod from him, and under the farm of Llandraw too, for ninety-nine years. The rent was £40 a year and four hundred loads of coal.[[gw]] Soon he had the right to open a level there as well.[[dwb]]",
    "He now had coal for a century, and no way of getting it to a boat.",
    "## The Doctor’s Road",
    "In 1809 he let part of his coal to the ironmaster Sir Jeremiah Homfray and others. In the same year he built the road to carry it.[[gw]]",
    "A tramroad was an early kind of railway. The Doctor’s had iron plate rails shaped like the letter L, so that the upright edge kept the wheels from running off. People in the valley called the trucks drams.[[rct]] There was no engine on it. It was a road for horses.[[walk]]",
    "It started from Gyfeillon and kept to the west bank of the Rhondda. It passed through what is now Hopkinstown and followed the line of Sardis Road into Pontypridd. From there it went down the Broadway to Treforest.[[gw]] Cadw gives its whole length, from the collieries to the canal, as five miles.[[cadw]]",
    "At Treforest the Taff was in the way. The Doctor paid for a bridge of three arches, with V-shaped stones on the upstream side to split the floods.[[gw,cadw]] At one end he had a machine to weigh the coal as it crossed, and from this the bridge has its other name, Machine Bridge.[[cadw]]",
    "On the far bank was the last piece. He had cut a canal of his own, a mile long and all on one level.[[doccan]] It ran down to the Glamorganshire Canal at Dynea, and Cadw gives 1813 as the year when the two were joined.[[tyn,cadw]] People called it the Doctor’s Canal, and it still goes by that name.[[doccan]]",
    "!! drg-canal",
    "Now a load of coal could leave the hillside at Hafod in a dram, cross the river on the Doctor’s bridge, go into a boat on the Doctor’s canal, and float down to Cardiff.[[gw]]",
    "## Coffin’s Coal",
    "The road was only a year or two old when another man asked to join it. Walter Coffin, a tanner’s son from Bridgend, had bought the farm of Dinas, further up the valley, and had found good coal there.[[coffin]] He talked the matter over with the Doctor. In 1811 he laid a line of his own from Dinas down to Gyfeillon, and joined it to the end of the tramroad.[[dinas]]",
    "That gave Coffin his way to the sea. In 1812 he sank the first deep mine in the Rhondda, and his coal became known far from Wales.[[dinas]] Until the railway came, it went down to the canal over the Doctor’s bridge.[[coffin,dinas]] Walter Coffin had a tram to himself. It was not much more than a box with a seat in it.[[dinas]] The line opened up the middle of the valley as well. Porth and Cymmer had been out of the way, and now there was a road to market at their doors.[[tyn]]",
    "The artist Henry Gastineau drew the place in 1830. His picture has the river, the rocks and the trees of the lower Rhondda, with the tramroad hidden in the wood, and a bridge across the water that brought the coal from the Hafod Fawr level to the line.[[rct]]",
    "In 1839 more than 200,000 tons of coal were carried over the bridge at Treforest in the year.[[cadw]] Thirty-six years before, Malkin had found a ford up the valley and a track that no carriage could use.",
    "## A Lift Home from Market",
    "The road did something else as well. For years it was the only way of getting easily from one village to the next in the lower Rhondda, and people began to use it for themselves.[[gw]]",
    "Until then the market town had been Llantrisant. That was a long walk over the hills, and a longer one back in the dark with a full basket. Now the colliers’ wives could go down to Pontypridd instead, and ride home on the trams.[[dinas]] Pontypridd soon had a market of its own, and Treforest had another.[[gw]] The women of the valleys were going to “Ponty” on market day before there was a railway to take them.[[rct]]",
    "The town grew with the road. Works that made iron goods set up at Pontypridd, and the tramroad brought them their coal.[[rct]] Gareth Harris, who has written the history of the pits round Pontypridd, calls the Doctor one of the most important benefactors the town had in its early days.[[gw]] He had seen what the canal would mean for the district, and he had taken the risk when others waited.[[gw]]",
    "Children worked beside the line as well. Eirw Level, one of the early mines near Trehafod, was open in 1842. It had twenty-five men and five boys. One of the boys, William Evans, was ten years old. He sat in the dark by an air door and opened it when a dram came.[[walk,rct]]",
    "## What Came After Him",
    "Richard Griffiths died in 1826, and they took him home to the hills to be buried. There is a memorial to him in St Gwynno’s Church at Llanwonno.[[dwb,gw]] His coal passed to the Thomas family, his nephews: the Reverend George Thomas, and Thomas Thomas of Llandaff Court.[[dwb,maesy]] The lease still had more than seventy years to run.",
    "The road went on without him, and so did the coal. In 1840 the Taff Vale Railway was opened, with Isambard Kingdom Brunel as its engineer, and a branch was made into the Rhondda.[[tvr]] After that there was less and less for the tramroad to do.[[cadw]]",
    "But under the Doctor’s leases there was far more coal than the levels had touched. It lay deep, and it took men with money and patience to reach it. In 1841 John Edmunds of Groeswen sank a pit near Pontypridd and came to good house coal within fifty yards.[[maesy]] In 1844 John Calvert began another close by, and found the same seam at fifty-four yards.[[phillips,gw]]",
    "Calvert was a Yorkshireman. The Stephensons had advised him to bid for work on the new railway, and he stayed in Wales when it was finished.[[gw]] With what he made at his first pit he took more than three hundred acres of coal at Gyfeillon, and began to sink there in 1848. It took him three years to reach the coal, 149 yards down. When the pit opened in August 1851 he roasted a whole ox for his friends and workmen, and they walked there from Pontypridd with bands and banners.[[gw]]",
    "In 1854 the Great Western Railway took that pit on trial, to make coke for its engines. Then it bought it, and the pit became the Great Western Colliery.[[gw]] The engine house of its Hetty pit is still standing across the river from the tramroad, with the steam engine of 1875 inside it. Volunteers look after it and open it to visitors on some days.[[rct]]",
    "At Hafod another pit had been sunk in 1850, on the old Hafod Fawr farm. In 1841 the owner of the farm was still a Morgan, Catharine, and there had been only three cottages at the mouth of the little valley. The village of Trehafod grew up round it.[[ggat]] John Hughes, who wrote the tune “Cwm Rhondda”, was a clerk at the Great Western Colliery. It was sung for the first time in 1907 at Capel Rhondda in Hopkinstown, close to the old line.[[rct]]",
    "## Walking the Doctor’s Road",
    "One colliery used the tramroad to the end. Coal still came along it from Pwllgwaun in the early years of the twentieth century.[[cadw]] Pontypridd’s rugby club plays on the site of that colliery now, on Sardis Road, and a coal dram stands behind the posts.[[rct]]",
    "For a mile and a half, from Trehafod to Sardis Road, the way is a public path called Richard Griffiths’ Tramroad Trail. In 2009, two hundred years after he built it, some of his iron rails were dug up at Barry Sidings, beside the path. In the middle of Pontypridd the ground outside the railway station is called the Tumble. One explanation is that it was named for the lumps of coal that fell from the drams as they went by.[[rct]]",
    "In the whole of the Rhondda there were more than fifty collieries in 1913.[[rct]] A hundred years before that, there had been one narrow road to the sea, and a doctor from Llanwonno had paid for it. The last coal went over his bridge long ago. The bridge is still there at Treforest, and still carries the road across the Taff.",
    "-> town-pontypridd.html | Pontypridd and its story",
])

P_CY = _own([
    "Yn Nhrefforest, wrth Eglwys Sant Dyfrig, mae ffordd yn croesi afon Taf ar dri bwa. Mae’n edrych fel pont gyffredin. Concrit o tua 1910 yw’r wyneb, ond mae’r pileri carreg oddi tano gan mlynedd yn hŷn na hynny. Cred Cadw eu bod yn perthyn i’r bont reilffordd gynharaf ag iddi sawl bwa sy’n dal i sefyll yn unman yn y byd, dair blynedd yn hŷn na’r un yn Laigh Milton yn yr Alban.[[cadw]]",
    "Mae ei henw hŷn yn dweud pwy a’i cododd: Pont y Doctor. Richard Griffiths oedd ef, meddyg yng Nghaerdydd a ddaethai o fferm yn y bryniau ger Pontypridd.[[cadw,dwb]] Yn 1809 gosododd dramffordd i lawr cwm Rhondda, aeth â hi dros yr afon yn y fan hon, a chloddio camlas i’w chyfarfod. Ar hyd y ffordd honno yr aeth glo’r Rhondda allan i’r môr gyntaf.[[gw]]",
    "|| Bedydd | 13 Ionawr 1756",
    "|| Cartref | Gellifendigaid, plwyf Llanwynno",
    "|| Gwaith | Meddyg yng Nghaerdydd",
    "|| Y dramffordd, y bont a’r gamlas | 1809",
    "|| Bu farw | 1826, a’i gladdu yn Llanwynno",
    "## Blwyddyn y Bont",
    "Ail fab William ac Elizabeth Griffiths o’r Gellifendigaid oedd ef, a’r trydydd o’u naw plentyn. Bedyddiwyd ef ar 13 Ionawr 1756.[[dwb]] O hen deuluoedd Cymreig y deuai ei dad a’i fam.[[phillips]]",
    "Bu’n flwyddyn dda i bontydd. I lawr wrth afon Taf bu’r saer maen William Edwards yn ceisio ers deng mlynedd gael bwa i sefyll. Mae’r hen brint o’i bont enwog yn rhoi 1756 yn ddyddiad iddi.[[print]]",
    "!! drg-bridge",
    "Roedd gan deulu Griffiths fferm ar ôl fferm o gwmpas y bont honno: Gellifendigaid, Glyn-coch, Gelliwastad, Gelliwion a Thypica.[[gw]] Roeddent ymhlith y teuluoedd cyntaf yn Llanwynno a Phontypridd i sefyll gyda’r Methodistiaid.[[dwb]] Hyd yn oed yn 1800 nid oedd tref Pontypridd yn bod. Roedd yno ychydig fythynnod, tafarn a siop.[[phillips]]",
    "## Malwod ar y Bwrdd",
    "Aeth Richard yn feddyg a gweithio yng Nghaerdydd, nad oedd ond lle bach ei hun y pryd hwnnw. Roedd pawb yno’n ei adnabod.[[gw]] “Chwaraewr triciau hynod ddireidus” oedd ef, meddai R. T. Jenkins, a ysgrifennodd ei hanes i’r Bywgraffiadur Cymreig.[[dwb]]",
    "Roedd straeon amdano’n dal i fynd o gwmpas Pontypridd yn 1924, pan ysgrifennodd David Phillips rai ohonynt i’r Pontypridd Observer. Byddai’r Doctor yn rasio malwod ar draws bwrdd am fet. Cymerai arno bigo’i falwen ei hun â phin, gan ddweud bod gan bawb hawl i sbarduno’i geffyl ei hun. Credodd y dyn arall ef, a phigo’i falwen o ddifrif. Tynnodd honno ei chyrn i mewn ac aros, ac aeth malwen y Doctor yn ei blaen i ennill.[[phillips]]",
    "Dro arall betiodd y gallai ddewis y gwelltyn gwenith hiraf mewn tas, ac fe wnaeth.[[phillips]] Unwaith trefnodd angladd digrif iddo ef ei hun hyd yn oed.[[dwb]]",
    "Edrychodd yr un dyn ar y bryniau y daethai ohonynt a gweld yr hyn na welsai eraill. Nid oedd gan y rhan fwyaf o’r tirfeddianwyr yno syniad beth oedd gwerth eu glo.[[gw]]",
    "## I Fyny’r Rhondda yn 1803",
    "Yn 1803 croesodd teithiwr, Benjamin Heath Malkin, yr afon lle mae’r Rhondda’n llifo i afon Taf, a cherdded i fyny’r cwm. Darlun yw ei lyfr o’r Rhondda isaf fel yr adwaenai’r Doctor hi, cyn y dramffordd.[[malkin]]",
    "!! drg-meet",
    "Cwm cyfyng iawn oedd hwn, “very much confined”, ysgrifennodd Malkin. Roedd lle i ffordd ac ychydig gaeau ar un ochr. Ar yr ochr arall codai’r clogwyni’n syth o’r dŵr, ac ar hyd eu pennau safai rhai o goed gorau Morgannwg. Ymhellach ymlaen daeth at bont uchel o foncyffion wedi eu gosod ynghyd, ag un post yng nghanol yr afon i’w dal i fyny. Daliai’r bobl eogiaid â basged a grogai o bolyn ar draws y rhaeadr.[[malkin]]",
    "Roedd y dŵr mor glir nes iddo sylwi arno. Ni allai neb fynd â cherbyd y ffordd honno. Âi’r ffordd drwy’r afon mewn rhyd, a’r ochr draw roedd bron yn amhosibl ei thramwyo, “almost impassable”. Yng nghanol hyn i gyd nododd un peth arall, wrth fynd heibio. Roedd llwybr ar y lan dde yn mynd at ryw byllau glo gerllaw, “some coal-pits close by”.[[malkin]]",
    "Cyrhaeddai’r coed i lawr hyd at Bontypridd. Ym mis Ionawr 1804 hysbysebodd papur newydd yn Llundain, y Star, werthiant o goed addas i’r llynges. Un o’r lotiau oedd 422 o goed derw yn sefyll ym Mhwllgwaun, ar gwr y dref bresennol.[[maesy]] Bum mlynedd yn ddiweddarach yr oedd ffordd y Doctor i fynd heibio yno.",
    "Felly roedd glo yno, a gwyddai’r bobl hynny. Roedd dynion wedi gyrru twneli bach i’r llethrau lle deuai’r gwythiennau i’r wyneb.[[gw]] Deuai’r ffermwyr â cheffylau pwn a mynd â’r hyn yr oedd ei angen arnynt adref i’r tân.[[dinas]] Gallai ceffyl pwn gario glo i fferm. Ni allai ei gario i Gaerdydd am bris y talai neb amdano.",
    "## Y Gamlas yn Mynd Heibio",
    "Erbyn hynny roedd ffordd i’r môr wrth droed y cwm. Dechreuwyd Camlas Morgannwg yn 1790 i ddod â haearn Merthyr Tudful i lawr i Gaerdydd. Erbyn 1794 gallai cychod fynd yr holl ffordd, pum milltir ar hugain, drwy hanner cant o lociau, a phedair blynedd wedyn aed â’r gamlas ymlaen i Fôr Hafren, fel y gallent gwrdd â’r llongau.[[canal]] Âi heibio yn agos at Drefforest, ychydig filltiroedd o lo’r Rhondda, ac afon Taf a’r coed rhyngddynt.",
    "Dechreuodd y Doctor yn gynnar, ac mae’r hanesion am ei gam cyntaf yn gwahaniaethu. Dywed y Bywgraffiadur Cymreig iddo agor lefel yn y Gyfeillon, yn y Rhondda isaf, yn 1790, a dywed y fersiwn Saesneg iddo gymryd prydles ar yr hawl i’w hagor. Ef, meddai, oedd y cyntaf un i arloesi maes glo Cwm Rhondda.[[dwb]] Twnnel wedi ei yrru’n syth i’r bryn ar hyd y wythïen yw lefel. Dywed llawer o lyfrau lleol mai lefel y Gyfeillon oedd y gyntaf yn y Rhondda. Cofnoda Gareth Harris fod y Doctor ei hun wedi gwadu iddo weithio lefel yno erioed.[[gw]] Ysgrifennodd David Phillips mai lefel y Doctor yn yr Hafod, gerllaw, oedd y gyntaf.[[phillips]] Maent i gyd yn gytûn am y ffordd a wnaeth i’r glo, a dyna oedd ei angen.",
    "Roedd ei chwaer ieuengaf, Catherine, wedi priodi Evan Morgan, a ffermiai’r Hafod Fawr, uwchlaw’r Gyfeillon.[[dwb,gw]] Yn 1798 cymerodd y Doctor brydles ganddo ar yr holl lo dan yr Hafod, a than fferm Llandraw hefyd, am naw deg naw o flynyddoedd. Y rhent oedd £40 y flwyddyn a phedwar cant o lwythi o lo.[[gw]] Yn fuan yr oedd ganddo’r hawl i agor lefel yno hefyd.[[dwb]]",
    "Roedd ganddo bellach lo am ganrif, a dim ffordd o’i gael at gwch.",
    "## Ffordd y Doctor",
    "Yn 1809 gosododd ran o’i lo i’r meistr haearn Syr Jeremiah Homfray ac eraill. Yr un flwyddyn adeiladodd y ffordd i’w gario.[[gw]]",
    "Math cynnar o reilffordd oedd tramffordd. Roedd gan un y Doctor gledrau plât o haearn ar ffurf y llythyren L, fel bod yr ymyl syth yn cadw’r olwynion rhag rhedeg oddi arni. Dramiau oedd enw pobl y cwm ar y wagenni.[[rct]] Nid oedd injan arni. Ffordd i geffylau oedd hi.[[walk]]",
    "Cychwynnai o’r Gyfeillon a chadw at lan orllewinol afon Rhondda. Âi drwy’r lle a elwir heddiw yn Trehopcyn, a dilyn llinell Heol Sardis i Bontypridd. Oddi yno âi i lawr y Broadway i Drefforest.[[gw]] Pum milltir oedd ei hyd i gyd, o’r glofeydd i’r gamlas, yn ôl Cadw.[[cadw]]",
    "Yn Nhrefforest roedd afon Taf ar y ffordd. Talodd y Doctor am bont o dri bwa, â cherrig ar ffurf V ar yr ochr uchaf i hollti’r llifogydd.[[gw,cadw]] Yn un pen roedd ganddo beiriant i bwyso’r glo wrth iddo groesi, a dyna sut y cafodd y bont ei henw arall, Machine Bridge.[[cadw]]",
    "Ar y lan bellaf yr oedd y darn olaf. Roedd wedi torri ei gamlas ei hun, filltir o hyd ac i gyd ar un lefel.[[doccan]] Rhedai i lawr at Gamlas Morgannwg yn Nynea, a 1813 yw’r flwyddyn y cysylltwyd y ddwy yn ôl Cadw.[[tyn,cadw]] Camlas y Doctor oedd hi i’r bobl, a dyna’i henw o hyd.[[doccan]]",
    "!! drg-canal",
    "Yn awr gallai llwyth o lo adael y llethr yn yr Hafod mewn dram, croesi’r afon ar bont y Doctor, mynd i gwch ar gamlas y Doctor, a nofio i lawr i Gaerdydd.[[gw]]",
    "## Glo Coffin",
    "Blwyddyn neu ddwy oed yn unig oedd y ffordd pan ofynnodd dyn arall am gael ymuno â hi. Roedd Walter Coffin, mab i farcer o Ben-y-bont ar Ogwr, wedi prynu fferm Dinas, ymhellach i fyny’r cwm, ac wedi cael glo da yno.[[coffin]] Trafododd y mater gyda’r Doctor. Yn 1811 gosododd ei linell ei hun o Ddinas i lawr i’r Gyfeillon, a’i chysylltu â phen y dramffordd.[[dinas]]",
    "Dyna sut y cafodd Coffin ei ffordd i’r môr. Yn 1812 suddodd bwll dwfn cyntaf y Rhondda, a daeth ei lo’n adnabyddus ymhell o Gymru.[[dinas]] Hyd nes i’r rheilffordd ddod, dros bont y Doctor yr âi i lawr at y gamlas.[[coffin,dinas]] Roedd gan Walter Coffin dram iddo’i hun. Nid oedd fawr mwy na bocs â sedd ynddo.[[dinas]] Agorodd y llinell ganol y cwm hefyd. Bu’r Porth a’r Cymer allan o’r ffordd, ac yn awr roedd ffordd i’r farchnad wrth eu drysau.[[tyn]]",
    "Tynnodd yr arlunydd Henry Gastineau lun y lle yn 1830. Yn ei ddarlun mae afon, creigiau a choed y Rhondda isaf, a’r dramffordd o’r golwg yn y coed, a phont dros y dŵr a ddygai’r glo o lefel yr Hafod Fawr at y llinell.[[rct]]",
    "Yn 1839 cludwyd mwy na 200,000 o dunelli o lo dros y bont yn Nhrefforest yn y flwyddyn.[[cadw]] Tri deg chwech o flynyddoedd ynghynt, rhyd a gafodd Malkin i fyny’r cwm, a llwybr na allai cerbyd ei ddefnyddio.",
    "## Taith Adref o’r Farchnad",
    "Gwnaeth y ffordd rywbeth arall hefyd. Am flynyddoedd hi oedd yr unig ffordd hwylus o’r naill bentref i’r llall yn y Rhondda isaf, a dechreuodd y bobl ei defnyddio drostynt eu hunain.[[gw]]",
    "Hyd hynny Llantrisant fu’r dref farchnad. Roedd honno’n daith hir dros y bryniau, ac yn hwy yn ôl yn y tywyllwch â basged lawn. Yn awr gallai gwragedd y glowyr fynd i lawr i Bontypridd yn lle hynny, a chael eu cludo adref ar y tramiau.[[dinas]] Cyn hir roedd gan Bontypridd ei marchnad ei hun, ac roedd un arall yn Nhrefforest.[[gw]] Âi gwragedd y cymoedd i “Ponty” ar ddiwrnod marchnad cyn bod rheilffordd i fynd â hwy.[[rct]]",
    "Tyfodd y dref gyda’r ffordd. Daeth gweithfeydd nwyddau haearn i Bontypridd, a’r dramffordd a ddeuai â’u glo iddynt.[[rct]] Mae Gareth Harris, a ysgrifennodd hanes y pyllau o gwmpas Pontypridd, yn galw’r Doctor yn un o gymwynaswyr pwysicaf y dref yn ei dyddiau cynnar.[[gw]] Roedd wedi gweld beth a olygai’r gamlas i’r ardal, ac wedi mentro pan oedd eraill yn aros.[[gw]]",
    "Gweithiai plant yn ymyl y llinell hefyd. Roedd Lefel yr Eirw, un o’r mwyngloddiau cynnar ger Trehafod, ar agor yn 1842. Gweithiai pump ar hugain o ddynion a phum bachgen yno. Deg oed oedd un o’r bechgyn, William Evans. Eisteddai yn y tywyllwch wrth ddrws aer, a’i agor pan ddeuai dram.[[walk,rct]]",
    "## Yr Hyn a Ddaeth ar ei Ôl",
    "Bu farw Richard Griffiths yn 1826, ac aed ag ef adref i’r bryniau i’w gladdu. Mae cofeb iddo yn Eglwys Sant Gwynno yn Llanwynno.[[dwb,gw]] Aeth ei lo i deulu’r Thomasiaid, ei neiaint: y Parchedig George Thomas, a Thomas Thomas o Lys Llandaf.[[dwb,maesy]] Roedd mwy na saith deg mlynedd o’r brydles ar ôl.",
    "Aeth y ffordd yn ei blaen hebddo, a’r glo hefyd. Yn 1840 agorwyd Rheilffordd Dyffryn Taf, ac Isambard Kingdom Brunel yn beiriannydd iddi, a gwnaed cangen i mewn i’r Rhondda.[[tvr]] Wedi hynny roedd llai a llai i’r dramffordd ei wneud.[[cadw]]",
    "Ond dan brydlesi’r Doctor roedd llawer mwy o lo nag a gyffyrddodd y lefelau. Gorweddai’n ddwfn, ac roedd angen dynion ag arian ac amynedd i’w gyrraedd. Yn 1841 suddodd John Edmunds o’r Groes-wen bwll ger Pontypridd a dod at lo tai da o fewn hanner can llath.[[maesy]] Yn 1844 dechreuodd John Calvert un arall gerllaw, a chael yr un wythïen ar bum deg pedwar llath.[[phillips,gw]]",
    "Gŵr o Swydd Efrog oedd Calvert. Y Stephensons a’i cynghorodd i gynnig am waith ar y rheilffordd newydd, ac arhosodd yng Nghymru wedi iddi gael ei gorffen.[[gw]] Â’r hyn a enillodd yn ei bwll cyntaf cymerodd fwy na thri chan erw o lo yn y Gyfeillon, a dechrau suddo yno yn 1848. Cymerodd dair blynedd iddo gyrraedd y glo, 149 llath i lawr. Pan agorodd y pwll ym mis Awst 1851 rhostiodd ych cyfan i’w gyfeillion a’i weithwyr, a cherddasant yno o Bontypridd gyda bandiau a baneri.[[gw]]",
    "Yn 1854 cymerodd Rheilffordd y Great Western y pwll hwnnw ar brawf, i wneud golosg i’w hinjans. Yna prynodd ef, ac aeth yn Lofa’r Great Western.[[gw]] Mae tŷ injan ei phwll Hetty yn dal i sefyll ar draws yr afon o’r dramffordd, a’r injan ager o 1875 y tu mewn iddo. Gwirfoddolwyr sy’n gofalu amdano, ac yn ei agor i ymwelwyr ar rai dyddiau.[[rct]]",
    "Yn yr Hafod roedd pwll arall wedi ei suddo yn 1850, ar hen fferm yr Hafod Fawr. Yn 1841 un o’r Morganiaid, Catharine, oedd perchennog y fferm o hyd, ac nid oedd ond tri bwthyn wrth geg y cwm bach. Tyfodd pentref Trehafod o’i gwmpas.[[ggat]] Clerc yng Nglofa’r Great Western oedd John Hughes, a gyfansoddodd y dôn “Cwm Rhondda”. Canwyd hi gyntaf yn 1907 yng Nghapel Rhondda yn Nhrehopcyn, yn agos at yr hen linell.[[rct]]",
    "## Cerdded Ffordd y Doctor",
    "Bu un lofa’n defnyddio’r dramffordd hyd y diwedd. Deuai glo ar hyd-ddi o Bwllgwaun o hyd ym mlynyddoedd cynnar yr ugeinfed ganrif.[[cadw]] Mae clwb rygbi Pontypridd yn chwarae ar safle’r lofa honno heddiw, ar Heol Sardis, a saif dram glo y tu ôl i’r pyst.[[rct]]",
    "Am filltir a hanner, o Drehafod i Heol Sardis, llwybr cyhoeddus yw’r ffordd, o’r enw Llwybr Tramffordd Richard Griffiths. Yn 2009, ddau gan mlynedd wedi iddo’i hadeiladu, cloddiwyd rhai o’i gledrau haearn o’r ddaear yn Barry Sidings, wrth ymyl y llwybr. Yng nghanol Pontypridd y Tumble yw’r enw ar y fan y tu allan i’r orsaf. Un esboniad yw iddo gael ei enwi ar ôl y talpiau glo a gwympai o’r dramiau wrth fynd heibio.[[rct]]",
    "Yn y Rhondda gyfan roedd mwy na hanner cant o lofeydd yn 1913.[[rct]] Gan mlynedd cyn hynny un ffordd gul i’r môr oedd yno, a meddyg o Lanwynno wedi talu amdani. Aeth y glo olaf dros ei bont ers talwm. Mae’r bont yno o hyd yn Nhrefforest, ac yn dal i gario’r ffordd dros afon Taf.",
    "-> town-pontypridd.html | Pontypridd a’i hanes",
])

STORY = dict(id="dr-richard-griffiths-rhondda-coal", era="industrial", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-pontypridd.html", "Pontypridd", "Pontypridd"), ("event-the-glamorganshire-canal-opens.html", "The Glamorganshire Canal", "Camlas Morgannwg"), ("story-llanwonno.html", "Llanwonno: The Church on the Mountain", "Llanwynno: Yr Eglwys ar y Mynydd"), ("story-coal.html", "Coal and the Valleys", "Glo a’r Cymoedd")],
  en=TITLE, cy=TITLE_CY,
  sumEn="He raced snails for bets and held a comic funeral for himself. In 1809 Dr Richard Griffiths of Llanwonno also built a tramroad, a bridge and a canal, and gave the coal of the Rhondda its first road to the sea. His bridge still carries traffic at Treforest.",
  sumCy="Rasiai falwod am fet, a threfnodd angladd digrif iddo’i hun. Yn 1809 adeiladodd Dr Richard Griffiths o Lanwynno dramffordd, pont a chamlas hefyd, a rhoi i lo’r Rhondda ei ffordd gyntaf i’r môr. Mae ei bont yn dal i gario traffig yn Nhrefforest.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"dr-richard-griffiths-rhondda-coal": dict(cy_slug="dr-richard-griffiths-glo-rhondda", picture="c:Glamorganshire Canal, Whitchurch, Cardiff - geograph.org.uk - 2691371.jpg",
    related=[], subjects=["industry"], dwb=[],
    refs=[
      (_O, "R. T. Jenkins", "Griffiths, Richard (1756–1826), colliery pioneer", "Dictionary of Welsh Biography, 1959", "His christening on 13 January 1756, his family, the lease of 1790, and the comic funeral.", "Ei fedydd ar 13 Ionawr 1756, ei deulu, prydles 1790, a’r angladd digrif.", _DWB),
      (_O, "Cadw", "Machine Bridge (also known as Pont y Doctor)", "Listed building 24912, Grade II*", "The bridge of 1809, the tramroad and canal, and the tonnage of 1839.", "Pont 1809, y dramffordd a’r gamlas, a thunelli 1839.", _CADW),
      (_O, "Gareth F. Harris", "Great Western Colliery Disaster", "People’s Collection Wales", "The Hafod lease, the route of the tramroad, his own denial, and John Calvert’s pit.", "Prydles yr Hafod, llwybr y dramffordd, ei wadiad ei hun, a phwll John Calvert.", _GW),
      (_O, "Gareth F. Harris", "The Dinas Colliery Explosions and the Heroics of Daniel Thomas", "Coalopolis Publishing, 2012", "Coffin’s tramroad to Gyfeillon, his own tram, and the women’s lift home.", "Tramffordd Coffin i’r Gyfeillon, ei dram ei hun, a’r daith adref i’r gwragedd.", _DIN),
      (_O, "Gareth F. Harris", "The Tynewydd Colliery Tragedy of 1877", "People’s Collection Wales", "The Doctor’s canal joining the Glamorganshire at Dynea, and what the line did for Porth.", "Camlas y Doctor yn ymuno â Chamlas Morgannwg yn Nynea, a’r hyn a wnaeth y llinell i’r Porth.", _TYN),
      (_O, "David Phillips", "Coalfield Pioneers: The Early Leaders at Pontypridd", "Pontypridd Observer, 8 November 1924; in Gareth Harris, Pontypridd Remembered", "The snails, the stalk of wheat, his parents’ marriage and the Hafod lease.", "Y malwod, y gwelltyn gwenith, priodas ei rieni a phrydles yr Hafod.", _PHI),
      (_O, "Pontypridd Observer", "The History of Maesycoed", "17 May 1952; in Gareth Harris, Pontypridd Remembered", "The oaks of Pwllgwaun in 1804, and the pit of John Edmunds in 1841.", "Coed derw Pwllgwaun yn 1804, a phwll John Edmunds yn 1841.", _PHI),
      (_O, "Rhondda Cynon Taf Council", "Richard Griffiths’ Tramroad Trail", "Leaflet, 2016", "The trail, the plate rails found in 2009, the Tumble, and the market women.", "Y llwybr, y cledrau plât a gafwyd yn 2009, y Tumble, a gwragedd y farchnad.", _RCT),
      (_O, "Rhondda Heritage Park", "The Tramroad Landscape Trail", "Trehafod", "Eirw Level, and William Evans at its door, aged ten.", "Lefel yr Eirw, a William Evans, deg oed, wrth ei drws.", _WALK),
      (_O, "Glamorgan-Gwent Archaeological Trust", "Historic Landscape Characterisation: The Rhondda, 002 Hafod", "Glamorgan-Gwent Archaeological Trust", "Hafod Fawr farm in 1841, and the pit of 1850.", "Fferm Hafod Fawr yn 1841, a phwll 1850.", _GG),
      (_O, "Benjamin Heath Malkin", "The Scenery, Antiquities, and Biography, of South Wales", "London, 1804, pages 183 to 186", "The lower Rhondda on foot in 1803: the cliffs, the timber bridge and the coal pits.", "Rhondda isaf ar droed yn 1803: y clogwyni, y bont goed a’r pyllau glo.", _MAL),
      (_O, "Grace’s Guide to British Industrial History", "Glamorganshire Canal", "Grace’s Guide", "Begun in 1790, open in 1794, with fifty locks.", "Dechrau yn 1790, agor yn 1794, a hanner cant o lociau.", _CAN),
      (_O, "Grace’s Guide to British Industrial History", "Doctor’s Canal", "Grace’s Guide", "One mile long, on one level, built about 1809.", "Milltir o hyd, ar un lefel, a adeiladwyd tua 1809.", _DOC),
      (_O, "R. T. Jenkins", "Coffin, Walter (1784–1867), colliery pioneer", "Dictionary of Welsh Biography, 1959", "How Coffin’s coal reached the canal by way of Gyfeillon.", "Sut y cyrhaeddai glo Coffin y gamlas drwy’r Gyfeillon.", _COF),
      (_O, "Cadw", "Railway bridge, Pontypridd", "Listed building 24889", "The Taff Vale Railway of 1840 and 1841, and Brunel.", "Rheilffordd Dyffryn Taf 1840 ac 1841, a Brunel.", _TVR),
      (_O, "Unknown engraver, about 1760", "A Remarkable Bridge at Pontyprydd in Glamorganshire", "National Library of Wales, on Wikimedia Commons", "The words on the print: built by William Edward, a Welsh mason, in the year 1756.", "Y geiriau ar y print: codwyd gan William Edward, saer maen o Gymro, yn y flwyddyn 1756.", _PRI),
    ])}
