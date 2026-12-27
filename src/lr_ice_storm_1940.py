"""The great ice storm of January 1940 in Wales: a long read (story-ice-storm-1940.html). For 27 January.

Every source cited here was opened and read on 26 December 2026. No Wikipedia. The coldest night (21 January, Rhayader) has its own page and gets one line.
- The date: the freeze began on the night of Saturday 27 January (Post Office engineers' journal) and was at its height on the 28th (Harley). 27 January 1940 was a Saturday.
- The Post Office's "Welsh and Border Counties Region" takes in the English border counties, so its figures are not for Wales alone; the page says so.
- "More poles broken than in the other three regions together": 1,500 against 600 (Home Counties), 700 (South-Western), 170 (Midland), the four regions the article counts.
- The lost exchanges were cut off, not destroyed. The birds and animals are from the same article, written by the engineers of that region.
- The belt "from Aberystwyth across mid Wales ... to Winchester" is in both Forestry Commission histories (Kerry, Radnor). Harley's outline of the glaze does not take in Wales; the Forestry Commission,
  the Post Office and Philip Eden all do, and they are followed.
- The ponies: Woodward and Penn, The Wrong Kind of Snow (2007), as quoted by Julie Summers; the page names them as the source.
- Harley's figure of a sheath of ice 300 mm across on a wire is not used: the engineers measured three and a half inches at Worcester.
- Mr Morrison's answer of 10 April speaks of "the storm at the end of February"; the question was about the mid-winter storms, and the page says only "that winter's storms".
- Llantrisant's history dates it "1939-40"; one Kerry note in 1949 writes 1941 by mistake for 1940.
Refused or did not answer, and left alone: Welsh Newspapers Online, Papers Past, Trove, British Birds, Nature, Netweather, TheWeatherOutlook, Inkl; the paper on the trees by Sanzen-Baker and Nimmo
(Forestry, 1941) is behind a paywall and is not cited.
"""
from lrkit import SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-ice-")
_H = "https://api.parliament.uk/historic-hansard/"
_F = "https://cdn.forestresearch.gov.uk/"

FIGS = {
    "ice-kerry": fig("Stone Circle, Kerry Ridgeway - geograph.org.uk - 3382272.jpg", "Chris Andrews", SA2,
        "The stone circle on Kerry Hill, by the Kerry Ridgeway. The plantations of Kerry Forest, on these hills, were among the worst hit in north Wales",
        "Y cylch cerrig ar Fryniau Ceri, ger Cefnffordd Ceri. Roedd planhigfeydd Coedwig Ceri, ar y bryniau hyn, ymhlith y rhai a drawyd waethaf yng ngogledd Cymru", 1000, 625),
    "ice-presteigne": fig("Presteigne.jpg", "Richard Webb", SA2,
        "Presteigne, one of the towns nearest to Radnor Forest, where the old larches were smashed",
        "Llanandras, un o’r trefi agosaf at Goedwig Maesyfed, lle malwyd yr hen goed llarwydd", 640, 480),
    "ice-llantrisant": fig("Llantrisant gateway to the Rhondda Valley.jpg", "Mick Lobb", SA2,
        "Llantrisant on its hill. In the forest to the west of the town the ice on the trees was four inches thick",
        "Llantrisant ar ei bryn. Yn y goedwig i’r gorllewin o’r dref roedd yr iâ ar y coed yn bedair modfedd o drwch", 640, 480),
}

_ROWS = [
    ("po", "Post Office engineers, 1940", "Peirianwyr Swyddfa’r Post, 1940", "Storm Damage, January, 1940", "The Post Office Electrical Engineers’ Journal, vol. 33, part 1, April 1940, pp. 33–38", "The Post Office Electrical Engineers’ Journal, cyf. 33, rhan 1, Ebrill 1940, tt. 33–38",
     "The poles, the wires and the lost exchanges, region by region, with photographs; the birds and the animals.", "Y polion, y gwifrau a’r cyfnewidfeydd a gollwyd, fesul rhanbarth, gyda ffotograffau; yr adar a’r anifeiliaid.", "https://www.worldradiohistory.com/UK/POEEJ/40s/Post-Office-Electrical-Engineers-Journal-1940-04.pdf"),
    ("rug", "Rugby radio station, 1940", "Gorsaf radio Rugby, 1940", "Storm Damage to the Main Aerial System at Rugby Radio Station", "The Post Office Electrical Engineers’ Journal, vol. 33, October 1940", "The Post Office Electrical Engineers’ Journal, cyf. 33, Hydref 1940",
     "The great aerial brought down by the ice, and the mist that hid it.", "Yr erial fawr a ddaeth i lawr dan yr iâ, a’r niwl a’i cuddiodd.", "https://www.worldradiohistory.com/UK/POEEJ/40s/Post-Office-Electrical-Engineers-Journal-1940-10.pdf"),
    ("ker", "Kerry Forest, 1952", "Coedwig Ceri, 1952", "History of Kerry Forest", "Forestry Commission, North (Wales) Conservancy, 1952", "Y Comisiwn Coedwigaeth, Gwarchodaeth Gogledd Cymru, 1952",
     "The belt of the storm from Aberystwyth to Winchester, and what it did above Newtown.", "Llain y storm o Aberystwyth i Winchester, a’r hyn a wnaeth uwchlaw’r Drenewydd.", _F + "1952/04/fcfh069.pdf"),
    ("rad", "Radnor Forest, 1952", "Coedwig Maesyfed, 1952", "History of Radnor Forest, 1924–1951", "Forestry Commission, North (Wales) Conservancy", "Y Comisiwn Coedwigaeth, Gwarchodaeth Gogledd Cymru",
     "The old larches smashed, the experiments broken, and forty-two acres felled.", "Yr hen goed llarwydd a falwyd, yr arbrofion a dorrwyd, a phedwar deg dwy o erwau a gwympwyd.", _F + "1952/04/fcfh048.pdf"),
    ("shaw", "D. L. Shaw, 1949", "D. L. Shaw, 1949", "Observations on Ice-Damaged Douglas Fir at Kerry Forest", "Journal of the Forestry Commission, no. 20, 1949, p. 154", "Journal of the Forestry Commission, rhif 20, 1949, t. 154",
     "A foreman counts the broken trees, six years later.", "Fforman yn cyfrif y coed a dorrwyd, chwe blynedd yn ddiweddarach.", _F + "1949/04/fcjo020.pdf"),
    ("exp", "Forestry Commission, 1951", "Y Comisiwn Coedwigaeth, 1951", "Radnor Forest, the experimental plots", "Journal of the Forestry Commission, no. 22, 1951", "Journal of the Forestry Commission, rhif 22, 1951",
     "The largest trees suffered most, and the Norway spruce hardly at all.", "Y coed mwyaf a ddioddefodd fwyaf, a’r sbriws Norwy brin ddim.", _F + "1951/04/fcjo022.pdf"),
    ("llan", "Llantrisant Forest, 1951", "Coedwig Llantrisant, 1951", "History of Llantrisant Forest", "Forestry Commission, South (Wales) Conservancy, 1951", "Y Comisiwn Coedwigaeth, Gwarchodaeth De Cymru, 1951",
     "Ice four inches thick, and the beeches that got better.", "Iâ bedair modfedd o drwch, a’r ffawydd a wellodd.", _F + "1951/01/fcfh039.pdf"),
    ("cloc", "Clocaenog Forest, 1952", "Coedwig Clocaenog, 1952", "History of Clocaenog Forest, 1930–1952", "Forestry Commission, North (Wales) Conservancy", "Y Comisiwn Coedwigaeth, Gwarchodaeth Gogledd Cymru",
     "The young trees that came through unhurt.", "Y coed ifanc a ddaeth drwyddi’n ddianaf.", _F + "1952/06/fcfh024.pdf"),
    ("rev", "Forestry Commission, 1919–1944", "Y Comisiwn Coedwigaeth, 1919–1944", "Forestry Commission review of the first twenty-five years", "Forestry Commission, 1945", "Y Comisiwn Coedwigaeth, 1945",
     "Which trees broke, and how many acres had to be planted again.", "Pa goed a dorrodd, a faint o erwau y bu’n rhaid eu hailblannu.", _F + "1945/03/fcar_1919-1944.pdf"),
    ("har", "Trevor Harley, 1940", "Trevor Harley, 1940", "The weather of 1940", "Trevor Harley, British weather pages", "Trevor Harley, tudalennau tywydd Prydain",
     "The coldest month since 1895, and the days of the storm.", "Y mis oeraf er 1895, a dyddiau’r storm.", "https://www.trevorharley.com/1940.html"),
    ("mo", "Met Office, freezing rain", "Y Swyddfa Dywydd, glaw rhewllyd", "Freezing rain", "Met Office", "Y Swyddfa Dywydd",
     "How rain can fall below freezing and turn to ice where it lands.", "Sut y gall glaw ddisgyn o dan y rhewbwynt a throi’n iâ lle y glania.", "https://www.metoffice.gov.uk/weather/learn-about/weather/types-of-weather/rain/freezing-rain"),
    ("eden", "Philip Eden, in the Rudsdale diaries", "Philip Eden, yn nyddiaduron Rudsdale", "The Ice Storm, January 1940", "Blog of E. J. Rudsdale’s wartime diaries, from an article by Philip Eden, 1998", "Blog dyddiaduron rhyfel E. J. Rudsdale, o erthygl gan Philip Eden, 1998",
     "From the south coast to north Wales, and six weeks of silence in the papers.", "O arfordir y de i ogledd Cymru, a chwe wythnos o ddistawrwydd yn y papurau.", "https://wwar2homefront.blogspot.com/2010/01/ice-storm-january-1940.html"),
    ("sum", "Julie Summers, 2017", "Julie Summers, 2017", "Baby, it’s cold outside", "The History Girls, 28 January 2017, quoting Antony Woodward and Robert Penn, The Wrong Kind of Snow (2007)", "The History Girls, 28 Ionawr 2017, yn dyfynnu Antony Woodward a Robert Penn, The Wrong Kind of Snow (2007)",
     "The ponies on the mountains of Wales, and Virginia Woolf’s diary.", "Y merlod ar fynyddoedd Cymru, a dyddiadur Virginia Woolf.", "https://the-history-girls.blogspot.com/2017/01/baby-its-cold-outside-by-julie-summers.html"),
    ("feb7", "Hansard, 7 February 1940", "Hansard, 7 Chwefror 1940", "Telephone Service (Storm Damage)", "House of Commons, 7 February 1940", "Tŷ’r Cyffredin, 7 Chwefror 1940",
     "Lord Apsley’s question on the silver thaw, and Major Tryon’s answer.", "Cwestiwn yr Arglwydd Apsley am y dadmer arian, ac ateb yr Uwchgapten Tryon.", _H + "commons/1940/feb/07/telephone-service-storm-damage"),
    ("feb21", "Hansard, 21 February 1940", "Hansard, 21 Chwefror 1940", "Telephone Subscribers (Rebates)", "House of Commons, vol 357 c1338", "Tŷ’r Cyffredin, cyf. 357 c1338",
     "No general refund for the silent telephones.", "Dim ad-daliad cyffredinol am y ffonau mud.", _H + "commons/1940/feb/21/telephone-subscribers-rebates"),
    ("apr", "Hansard, 10 April 1940", "Hansard, 10 Ebrill 1940", "Telephone Services (Interruption)", "House of Commons, vol 359 cc580-1", "Tŷ’r Cyffredin, cyf. 359 cc580-1",
     "Sixty thousand lines out of order, and 448 left to mend.", "Chwe deg mil o linellau wedi torri, a 448 ar ôl i’w trwsio.", _H + "commons/1940/apr/10/telephone-services-interruption"),
]
CITES = dict(_src(k, a, b, t, c, d, e, f, u) for k, a, b, t, c, d, e, f, u in _ROWS)

TITLE = "The Ice Storm of 1940: When Birds Froze in the Trees of Wales"
TITLE_CY = "Storm Iâ 1940: Pan Rewodd Adar yng Nghoed Cymru"

_T = [
 ("When the men of the Post Office went out to mend the telephone lines of Wales and its borders at the end of January 1940, they found birds frozen to death in the trees. They found animals shut up completely in ice.[[po]]",
  "Pan aeth dynion Swyddfa’r Post allan i drwsio llinellau ffôn Cymru a’r gororau ddiwedd Ionawr 1940, cawsant adar wedi rhewi i farwolaeth yn y coed. Cawsant anifeiliaid wedi eu cau’n llwyr mewn iâ.[[po]]"),
 ("The wires they had come to mend were lying on the road, and could not be picked up. They were frozen fast to it.[[po]]",
  "Gorweddai’r gwifrau yr oeddent wedi dod i’w trwsio ar y ffordd, ac ni ellid eu codi. Roeddent wedi rhewi’n sownd wrthi.[[po]]"),
 ("It had not been a blizzard, or a gale. It had been rain. It began on the night of Saturday 27 January, and it turned to ice on everything it touched.[[po,har]]",
  "Nid storm eira a fu, na gwynt mawr. Glaw a fu. Dechreuodd ar nos Sadwrn 27 Ionawr, a throdd yn iâ ar bopeth a gyffyrddodd.[[po,har]]"),
 ("|| When | From the night of 27 January 1940; at its height on the 28th", "|| Pryd | O nos 27 Ionawr 1940; ar ei hanterth ar yr 28ain"),
 ("|| Where in Wales | A belt from Aberystwyth across mid Wales, and as far south as Cardiff", "|| Ble yng Nghymru | Llain o Aberystwyth ar draws y canolbarth, ac mor bell i’r de â Chaerdydd"),
 ("|| Telephone exchanges cut off | 190, in Wales and the border counties", "|| Cyfnewidfeydd ffôn a ynyswyd | 190, yng Nghymru a’r gororau"),
 ("|| Poles broken | 1,500, with 15,000 more pushed over", "|| Polion a dorrwyd | 1,500, a 15,000 arall wedi eu gwthio o’u lle"),
 ("|| Worst-hit forests | Kerry, Radnor and Llantrisant", "|| Y coedwigoedd a drawyd waethaf | Ceri, Maesyfed a Llantrisant"),
 ("|| Other names | Glazed frost, silver thaw", "|| Enwau eraill | Rhew gloyw, dadmer arian"),
 ("## Rain below Freezing", "## Glaw o dan y Rhewbwynt"),
 ("January 1940 was the coldest month that Britain had known since 1895. It had been clear and bitter for weeks, with the wind in the east, and there was a severe blizzard on the 16th.[[har]] On the 21st the thermometer at Rhayader had gone down to the lowest point ever reached in Wales.[[har]]",
  "Ionawr 1940 oedd y mis oeraf a welsai Prydain er 1895. Bu’n glir ac yn chwerw ers wythnosau, a’r gwynt o’r dwyrain, a bu storm eira enbyd ar yr 16eg.[[har]] Ar yr 21ain aethai’r thermomedr yn Rhaeadr Gwy i lawr i’r man isaf a gyrhaeddwyd erioed yng Nghymru.[[har]]"),
 ("-> story-rhayader-coldest-night-1940.html | The coldest night ever recorded in Wales", "-> story-rhayader-coldest-night-1940.html | Y noson oeraf a gofnodwyd yng Nghymru"),
 ("Then the mild air came back from the Atlantic. It pushed in from the south-west, and met the cold air that had come all the way from Russia and would not move.[[har]] Warm air is lighter than cold, so it rode up over the top. High above the hills it was warm enough to melt snow into rain. Down on the ground everything was still frozen hard.[[mo,har]]",
  "Yna daeth yr awyr fwyn yn ôl o Fôr Iwerydd. Gwthiodd i mewn o’r de-orllewin, a chwrdd â’r awyr oer a ddaethai’r holl ffordd o Rwsia ac a wrthodai symud.[[har]] Mae awyr gynnes yn ysgafnach nag awyr oer, ac felly dringodd dros ei phen. Yn uchel uwchlaw’r bryniau roedd hi’n ddigon cynnes i ddadmer eira’n law. I lawr ar y ddaear roedd popeth yn dal wedi rhewi’n galed.[[mo,har]]"),
 ("A drop of rain that falls through freezing air does not always freeze on the way. It can go on falling as water, though it is below freezing, until it hits something. Then it spreads out a little, and in the same moment it sets. It makes a skin of clear ice.[[mo]] The next drop does the same on top of the first.",
  "Nid yw diferyn o law sy’n disgyn drwy awyr rewllyd bob amser yn rhewi ar y ffordd. Gall ddal i ddisgyn yn ddŵr, er ei fod o dan y rhewbwynt, nes taro rhywbeth. Yna mae’n lledu ychydig, ac yn yr un eiliad mae’n caledu. Mae’n gwneud croen o iâ clir.[[mo]] Mae’r diferyn nesaf yn gwneud yr un peth ar ben y cyntaf."),
 ("It is a rare thing in Britain. In America they call it an ice storm.[[mo]] Here the foresters called it a glazed frost, and in the House of Commons Lord Apsley had another name for it, a silver thaw.[[rev,feb7]]",
  "Peth prin yw hyn ym Mhrydain. Storm iâ yw’r enw arno yn America.[[mo]] Rhew gloyw oedd enw’r coedwigwyr arno yma, ac yn Nhŷ’r Cyffredin roedd gan yr Arglwydd Apsley enw arall arno, dadmer arian.[[rev,feb7]]"),
 ("On the Sunday, 28 January, Virginia Woolf wrote in her diary that every blade of grass had a rim of pure glass, and that the gates had a shiny green varnish of ice. Walking, she said, was like treading on stubble.[[sum]] That was in the south of England.",
  "Ar y Sul, 28 Ionawr, ysgrifennodd Virginia Woolf yn ei dyddiadur fod ymyl o wydr pur ar bob blewyn o laswellt, a farnais gwyrdd, gloyw o iâ ar y gatiau. Roedd cerdded, meddai, fel sathru ar sofl.[[sum]] Yn ne Lloegr yr oedd hynny."),
 ("## From Aberystwyth to Winchester", "## O Aberystwyth i Winchester"),
 ("The Forestry Commission had plantations all over the country, and afterwards its men set down where the trees had been broken. The storm, they wrote, had come in a narrow belt. It ran from Aberystwyth across mid Wales, and then on over the south of England as far as Winchester.[[ker,rad]]",
  "Roedd gan y Comisiwn Coedwigaeth blanhigfeydd ledled y wlad, ac wedyn nododd ei ddynion ymhle y torrwyd y coed. Mewn llain gul, ysgrifenasant, y daeth y storm. Rhedai o Aberystwyth ar draws canolbarth Cymru, ac yna ymlaen dros dde Lloegr hyd Winchester.[[ker,rad]]"),
 ("Outside the belt there was damage too. The meteorologist Philip Eden put the whole of the storm between the south coast and north Wales, with heavy snow over the rest of the country.[[eden]] The engineers’ journal printed a photograph of Cyncoed, in Cardiff. There is a street of tidy houses with snow on the roofs, and one person walking. Along the pavement stand the tall telegraph poles, tipped half over, and from the top of the nearest a whole curtain of wires hangs down to the ground.[[po]]",
  "Bu difrod y tu allan i’r llain hefyd. Gosododd y meteorolegydd Philip Eden y storm gyfan rhwng arfordir y de a gogledd Cymru, ac eira trwm dros weddill y wlad.[[eden]] Argraffodd cylchgrawn y peirianwyr ffotograff o Gyncoed, yng Nghaerdydd. Mae yno stryd o dai taclus ac eira ar y toeau, ac un person yn cerdded. Ar hyd y palmant saif y polion telegraff tal, wedi gwyro hanner ffordd i lawr, ac o ben yr agosaf mae llen gyfan o wifrau’n hongian hyd y llawr.[[po]]"),
 ("There was no gale. That was the strange part of it, and the engineers remarked on it more than once. There was practically no wind. The poles came down under the weight of the ice alone.[[po]]",
  "Nid oedd gwynt. Dyna oedd yn rhyfedd, a soniodd y peirianwyr am hynny fwy nag unwaith. Nid oedd fawr ddim gwynt o gwbl. Dan bwysau’r iâ yn unig y daeth y polion i lawr.[[po]]"),
 ("## Three Pounds to the Foot", "## Tri Phwys i’r Droedfedd"),
 ("A telephone wire is a thin thing. At Worcester, on the far side of the border hills, the engineers found single wires lying in the middle of a rod of ice three and a half inches thick. Every foot of it weighed three pounds.[[po]] A pole in a busy street carried its wires by the dozen, on one crossbar above another.[[po]]",
  "Peth main yw gwifren ffôn. Yng Nghaerwrangon, yr ochr draw i fryniau’r ffin, cafodd y peirianwyr wifrau unigol yn gorwedd yng nghanol rhoden o iâ dair modfedd a hanner o drwch. Tri phwys oedd pwysau pob troedfedd ohoni.[[po]] Cariai polyn mewn stryd brysur ei wifrau wrth y dwsin, ar y naill drawst uwchben y llall.[[po]]"),
 ("Some poles snapped. More of them were dragged over and stood at an angle. The Post Office counted the damage in four parts of Britain. In the one that took in Wales and the border counties 1,500 poles were broken, and that was more than in the other three together. At least 15,000 more had been pulled out of the straight.[[po]]",
  "Torrodd rhai polion yn eu hanner. Llusgwyd rhagor ohonynt o’u lle a’u gadael ar ogwydd. Cyfrifodd Swyddfa’r Post y difrod mewn pedair rhan o Brydain. Yn yr un a gynhwysai Gymru a’r gororau torrwyd 1,500 o bolion, ac roedd hynny’n fwy nag yn y tair arall gyda’i gilydd. Gwyrwyd o leiaf 15,000 arall o’r unionsyth.[[po]]"),
 ("In that same region 190 telephone exchanges were cut off, and the lines of 17,000 customers were affected.[[po]] In the south-west of England it was 109, and in the Home Counties 110.[[po]] There were not so many telephones in Wales to lose. In the Post Office’s two Welsh districts, north and south, there had been about 181,000 at the end of 1939, and Greater London alone had more than a million.[[po]]",
  "Yn yr un rhanbarth ynyswyd 190 o gyfnewidfeydd ffôn, ac effeithiwyd ar linellau 17,000 o gwsmeriaid.[[po]] Yn ne-orllewin Lloegr 109 oedd y nifer, ac yn y siroedd o gwmpas Llundain 110.[[po]] Nid oedd cymaint o ffonau yng Nghymru i’w colli. Yn nwy ardal Gymreig Swyddfa’r Post, y gogledd a’r de, roedd tua 181,000 ar ddiwedd 1939, ac roedd gan Lundain Fwyaf ei hun fwy na miliwn.[[po]]"),
 ("The electricity went as well. The overhead lines of the power companies came down like the rest, so that some exchanges which still had their wires had nothing to work them with, and had to be kept alive with emergency sets.[[po]]",
  "Aeth y trydan hefyd. Daeth llinellau’r cwmnïau trydan i lawr fel y lleill, ac felly roedd rhai cyfnewidfeydd â’u gwifrau’n gyfan heb ddim i’w gweithio, a bu’n rhaid eu cadw’n fyw â pheiriannau argyfwng.[[po]]"),
 ("## The Birds and the Ponies", "## Yr Adar a’r Merlod"),
 ("The rain that froze on the wires froze on feathers too.[[eden]] The engineers in Wales were writing for a journal of electrical engineering, and it was not their habit to put in birds. They put these in to give their readers, they said, some idea of the severity of the weather.[[po]]",
  "Rhewodd y glaw a rewai ar y gwifrau ar blu hefyd.[[eden]] Ysgrifennu i gylchgrawn peirianneg drydanol yr oedd peirianwyr Cymru, ac nid oedd yn arfer ganddynt gynnwys adar. Cynhwysasant y rhain, meddent, i roi rhyw syniad i’w darllenwyr o erwinder y tywydd.[[po]]"),
 ("Many animals died the same way, when their coats were cased in ice.[[eden]] Antony Woodward and Robert Penn, who wrote a book about three and a half centuries of British weather, tell of the wild ponies on the mountains of Wales, entombed in it.[[sum]]",
  "Bu farw llawer o anifeiliaid yr un modd, pan gaewyd eu cotiau mewn iâ.[[eden]] Mae Antony Woodward a Robert Penn, a ysgrifennodd lyfr am dair canrif a hanner o dywydd Prydain, yn sôn am y merlod gwyllt ar fynyddoedd Cymru, wedi eu claddu ynddo.[[sum]]"),
 ("## Kerry Hill", "## Bryniau Ceri"),
 ("Just south of Newtown the Kerry hills go up to more than fifteen hundred feet.[[ker]] An estate had covered them with pine and spruce and larch in the time of Queen Victoria. Nearly all of that was cut down during the First World War or just after it, and the Forestry Commission took over what it could and planted again.[[ker]] By 1940 some of the new firs were sixteen years old.[[shaw]]",
  "Ychydig i’r de o’r Drenewydd mae bryniau Ceri’n codi i fwy na phymtheg cant o droedfeddi.[[ker]] Roedd ystad wedi eu gorchuddio â phinwydd, sbriws a llarwydd yn oes Victoria. Torrwyd bron y cyfan i lawr yn ystod y Rhyfel Byd Cyntaf neu’n union wedyn, a chymerodd y Comisiwn Coedwigaeth yr hyn a allai a phlannu o’r newydd.[[ker]] Erbyn 1940 roedd rhai o’r ffynidwydd newydd yn un ar bymtheg oed.[[shaw]]"),
 ("!! ice-kerry", "!! ice-kerry"),
 ("Kerry suffered as much as any forest in north Wales, and the higher the trees stood the worse it was. The Douglas firs were broken wholesale.[[ker]] The spruces stood up to it better, although a great many of those were bent or broken too.[[ker]]",
  "Dioddefodd Ceri gymaint ag unrhyw goedwig yng ngogledd Cymru, a pho uchaf y safai’r coed, gwaethaf oll yr oedd. Torrwyd y ffynidwydd Douglas drwyddi draw.[[ker]] Daliodd y sbriws yn well, er i lawer iawn o’r rheini gael eu plygu neu eu torri hefyd.[[ker]]"),
 ("Two of the old Victorian woods were still standing, Cwmgolog and Glanmeheli. They were hurt so badly that they had to be felled.[[ker]] Strips of trees were left along the edges for shelter. The wind soon spoiled those, and in 1946 they went too.[[ker]]",
  "Roedd dau o’r hen goedydd Fictoraidd yn dal ar eu traed, Cwmgolog a Glanmeheli. Gwnaed cymaint o niwed iddynt fel y bu’n rhaid eu cwympo.[[ker]] Gadawyd lleiniau o goed ar hyd yr ymylon yn gysgod. Buan y difethodd y gwynt y rheini, ac yn 1946 aethant hwythau.[[ker]]"),
 ("In that same year a foreman called D. L. Shaw went up into the firs above Sarn, on a steep slope facing north-east, to mark the trees that were to be thinned. He counted as he went. In some places one tree in four showed where the ice had broken it, and in others one in fifteen. Over the whole of it he made it one in six.[[shaw]]",
  "Yn yr un flwyddyn aeth fforman o’r enw D. L. Shaw i fyny i’r ffynidwydd uwchlaw’r Sarn, ar lethr serth yn wynebu’r gogledd-ddwyrain, i farcio’r coed a oedd i’w teneuo. Cyfrifodd wrth fynd. Mewn rhai mannau dangosai un goeden o bob pedair lle’r oedd yr iâ wedi ei thorri, ac mewn mannau eraill un o bob pymtheg. Drwyddi draw, un o bob chwech oedd ei gyfrif.[[shaw]]"),
 ("They had gone on growing. A tree that has lost its top will turn a side branch upwards and make a new one, and some of these had made several.[[shaw]] Shaw saw that it was the tallest and strongest that had been broken. The smaller ones had been standing underneath them.[[shaw]]",
  "Roeddent wedi dal i dyfu. Bydd coeden a gollodd ei phen yn troi cangen ochr i fyny ac yn gwneud pen newydd, ac roedd rhai o’r rhain wedi gwneud sawl un.[[shaw]] Gwelodd Shaw mai’r rhai talaf a chryfaf a dorrwyd. Oddi tanynt hwy y safai’r rhai llai.[[shaw]]"),
 ("## Radnor Forest", "## Coedwig Maesyfed"),
 ("It was the same story over the county boundary. On the high ground between Presteigne and New Radnor there were some shelter belts of larch, spruce and pine left from an older time, up at fifteen hundred feet. Nobody had looked after them. They had been battered by every wind for years, and had grown to be timber all the same. The storm smashed them.[[rad]]",
  "Yr un oedd yr hanes dros ffin y sir. Ar y tir uchel rhwng Llanandras a Maesyfed roedd lleiniau cysgodi o larwydd, sbriws a phinwydd ar ôl o oes hŷn, i fyny ar bymtheg cant o droedfeddi. Nid oedd neb wedi gofalu amdanynt. Bu pob gwynt yn eu curo ers blynyddoedd, a thyfasant yn goed llawn faint yr un fath. Malodd y storm hwy.[[rad]]"),
 ("!! ice-presteigne", "!! ice-presteigne"),
 ("The foresters had an experiment going on in Radnor Forest. They were raising the same kinds of tree from the seed of different countries, from British Columbia and Oregon and California, and from Austria and the Alps, to see which would do best on a Welsh hill.[[rad]] In some of the plots more than sixty trees in every hundred were hurt.[[rad]]",
  "Roedd gan y coedwigwyr arbrawf ar waith yng Nghoedwig Maesyfed. Roeddent yn magu’r un mathau o goed o had gwahanol wledydd, o British Columbia ac Oregon a California, ac o Awstria a’r Alpau, i weld pa rai a wnâi orau ar fryn yng Nghymru.[[rad]] Mewn rhai o’r plotiau niweidiwyd mwy na chwe deg o goed ym mhob cant.[[rad]]"),
 ("It spoiled some of the lessons and taught another. The trees from Crater Forest in Oregon, more than four thousand feet up, came out of the ice with little harm.[[rad]] The Norway spruce hardly suffered at all.[[exp]] The ones that broke were the biggest, so that the storm took the best trees and left the poorer ones.[[exp,rad]] Some forty-two acres had to be cleared and begun again.[[rad]]",
  "Difethodd hynny rai o’r gwersi a dysgu un arall. Daeth y coed o Crater Forest yn Oregon, mwy na phedair mil o droedfeddi i fyny, allan o’r iâ heb fawr o niwed.[[rad]] Prin y dioddefodd sbriws Norwy o gwbl.[[exp]] Y rhai mwyaf a dorrodd, ac felly cymerodd y storm y coed gorau a gadael y rhai salach.[[exp,rad]] Bu’n rhaid clirio rhyw bedwar deg dwy o erwau a dechrau eto.[[rad]]"),
 ("## Four Inches at Llantrisant", "## Pedair Modfedd yn Llantrisant"),
 ("In the south the ice was thickest on Mynydd Garth Maelwg, the hill to the west of Llantrisant. The trees there were sheathed in it, and the foresters judged it to be four inches thick on some of them, or more. A great many of the trees lost their tops, and grew up afterwards forked, with two heads.[[llan]]",
  "Yn y de, ar Fynydd Garth Maelwg, y bryn i’r gorllewin o Lantrisant, y bu’r iâ drymaf. Roedd y coed yno wedi eu gwisgo ynddo, a barnai’r coedwigwyr ei fod yn bedair modfedd o drwch ar rai ohonynt, neu fwy. Collodd llawer iawn o’r coed eu pennau, a thyfu wedyn yn fforchog, â dau ben.[[llan]]"),
 ("!! ice-llantrisant", "!! ice-llantrisant"),
 ("What suffered most at Llantrisant was the beech, planted in rows two deep along the edges of the forest for the look of the thing. Ten years later the beeches were tall and healthy, and very few had died.[[llan]]",
  "Y ffawydd a ddioddefodd fwyaf yn Llantrisant, wedi eu plannu’n ddwy res ar hyd ymylon y goedwig er mwyn yr olwg. Ddeng mlynedd yn ddiweddarach roedd y ffawydd yn dal ac yn iach, ac ychydig iawn a fuasai farw.[[llan]]"),
 ("It was not only the conifers. When the Forestry Commission put together what its men had seen up and down England and Wales, the worst damage of all was among the big old broad-leaved trees that stood by themselves, and among young woods planted very close or lately thinned. Of all the broad-leaved trees the poplar was hit hardest, and birch and sycamore, ash, alder and beech were severely smashed.[[rev]]",
  "Nid y conwydd yn unig a ddioddefodd. Pan gasglodd y Comisiwn Coedwigaeth yr hyn a welsai ei ddynion ledled Cymru a Lloegr, ymhlith yr hen goed llydanddail mawr a safai ar eu pennau eu hunain y bu’r difrod gwaethaf, ac mewn coedydd ifanc a blannwyd yn agos iawn at ei gilydd neu a oedd newydd eu teneuo. O’r holl goed llydanddail y boplysen a drawyd galetaf, a malwyd bedw a sycamorwydd, ynn, gwern a ffawydd yn enbyd.[[rev]]"),
 ("Clocaenog, in the hills west of Ruthin, got off almost free. Its trees were too young to be worth the storm’s trouble.[[cloc]] A tree under eight feet high was hardly ever hurt.[[rev]] Over the whole of England and Wales the Forestry Commission had to plant more than five hundred acres again, and fifteen hundred more were badly damaged.[[rev]] A frost like that one, it wrote, was extremely rare, and that was fortunate for British forestry.[[rev]]",
  "Daeth Clocaenog, yn y bryniau i’r gorllewin o Ruthun, drwyddi bron yn ddianaf. Roedd ei choed yn rhy ifanc i’r storm gael gafael arnynt.[[cloc]] Prin y niweidiwyd coeden o dan wyth troedfedd o uchder.[[rev]] Dros Gymru a Lloegr gyfan bu’n rhaid i’r Comisiwn Coedwigaeth ailblannu mwy na phum cant o erwau, a gwnaed niwed mawr i bymtheg cant arall.[[rev]] Peth eithriadol o brin oedd rhew fel hwnnw, ysgrifennodd, ac roedd hynny’n ffodus i goedwigaeth Prydain.[[rev]]"),
 ("## Fire Pots under the Poles", "## Tân o dan y Polion"),
 ("In Wales the thaw did not come for about ten days.[[po]] The men went out in the meantime, but there was not much they could do except clear the roads. A wire that has been cut down is usually coiled up and taken away. These would not coil, because the ice would not come off them.[[po]]",
  "Ni ddaeth y dadmer yng Nghymru am ryw ddeng niwrnod.[[po]] Aeth y dynion allan yn y cyfamser, ond nid oedd fawr ddim y gallent ei wneud ond clirio’r ffyrdd. Fel arfer caiff gwifren a dorrwyd i lawr ei thorchi a’i chludo ymaith. Ni ellid torchi’r rhain, am na ddôi’r iâ oddi arnynt.[[po]]"),
 ("They lit fires. They carried fire pots and braziers out to the poles, to melt the ice off the insulators.[[po]] In places the snow had drifted across the road and frozen over so hard that they could not break the crust. There were exchanges that no car or van could get within ten miles of.[[po]]",
  "Cyneuasant danau. Cludasant botiau tân a brasierau allan at y polion, i ddadmer yr iâ oddi ar yr ynysyddion.[[po]] Mewn mannau roedd yr eira wedi lluwchio ar draws y ffordd a rhewi mor galed fel na allent dorri’r wyneb. Roedd cyfnewidfeydd na allai car na fan fynd o fewn deng milltir iddynt.[[po]]"),
 ("Then there were the clouds. A good deal of Wales is above six hundred feet, and at that height the cloud came down and lay on the hills. Wires which had been mended gathered new ice out of the mist, and were lost again.[[po]]",
  "Yna roedd y cymylau. Mae rhan helaeth o Gymru uwchlaw chwe chan troedfedd, ac ar yr uchder hwnnw deuai’r cwmwl i lawr a gorwedd ar y bryniau. Casglai gwifrau a oedd wedi eu trwsio iâ newydd o’r niwl, a’u colli drachefn.[[po]]"),
 ("When the thaw did come it made things worse. The frozen ground had been holding up the leaning poles. As soon as it went soft, down they came.[[po]] Branches that had borne the ice for days dropped as it slid off them.[[po]]",
  "Pan ddaeth y dadmer, gwnaeth bethau’n waeth. Y ddaear rewedig a fu’n dal y polion gogwydd. Cyn gynted ag y meddalodd, i lawr â hwy.[[po]] Disgynnai canghennau a fu’n dal yr iâ am ddyddiau wrth iddo lithro oddi arnynt.[[po]]"),
 ("Everybody was called out. Gangs came from other regions, casual men were taken on, and the army sent troops.[[po]] Some far-off customers were put to share a single line, so that each of them had a telephone of a sort.[[po]] The writer in the engineers’ journal said that every one of them, without exception, had shown more than ordinary initiative.[[po]]",
  "Galwyd pawb allan. Daeth criwiau o ranbarthau eraill, cyflogwyd dynion dros dro, ac anfonodd y fyddin filwyr.[[po]] Rhoddwyd rhai cwsmeriaid pellennig i rannu un llinell, fel bod gan bob un ohonynt ryw fath o ffôn.[[po]] Dywedodd yr awdur yng nghylchgrawn y peirianwyr fod pob un ohonynt, yn ddieithriad, wedi dangos mwy na’r cyffredin o fenter.[[po]]"),
 ("## Not a Word", "## Dim Gair"),
 ("The weather was a secret of the war, and the newspapers did not say how bad the storm had been until six weeks later. The enemy was not to know that Britain had been brought to a standstill.[[eden]]",
  "Un o gyfrinachau’r rhyfel oedd y tywydd, ac ni ddywedodd y papurau newydd mor ddrwg y bu’r storm tan chwe wythnos yn ddiweddarach. Nid oedd y gelyn i wybod bod Prydain wedi dod i stop.[[eden]]"),
 ("It had very nearly silenced more than the villages. At Rugby, in the middle of England, stood the masts of the Post Office’s great radio station. The ice brought down its main aerial. Then a mist settled, and for two or three days the engineers stood at the bottom and could not see what had happened at the top.[[rug]]",
  "Bu bron iddi dewi mwy na’r pentrefi. Yn Rugby, yng nghanol Lloegr, safai mastiau gorsaf radio fawr Swyddfa’r Post. Daeth yr iâ â’i phrif erial i lawr. Yna disgynnodd niwl, ac am ddau neu dri diwrnod safai’r peirianwyr yn y gwaelod heb allu gweld beth oedd wedi digwydd yn y pen.[[rug]]"),
 ("In Parliament it could be spoken of a little. On 7 February Lord Apsley asked if the wires might not be put underground. More than nine-tenths of them were already there, the Postmaster-General told him.[[feb7]] The lines that suffered, Lord Apsley had said, were the ones on exposed upland country, or under trees. He wondered if men who were out of work might be taken on for the mending, so that soldiers need not be called away from their training.[[feb7]] On the 21st he was asked if people whose telephones had been dead would have some of their rent back. The rent was about one shilling and sixpence a week, he answered, and left nothing over for that, but he would look at any special case.[[feb21]]",
  "Yn y Senedd gellid sôn ychydig amdani. Ar 7 Chwefror gofynnodd yr Arglwydd Apsley oni ellid rhoi’r gwifrau o dan y ddaear. Roedd mwy na naw rhan o ddeg ohonynt yno eisoes, meddai’r Postfeistr Cyffredinol wrtho.[[feb7]] Y llinellau a ddioddefai, yn ôl yr Arglwydd Apsley, oedd y rhai ar dir uchel, agored, neu o dan goed. Holodd a ellid cyflogi dynion di-waith at y trwsio, fel na fyddai raid galw milwyr oddi wrth eu hyfforddiant.[[feb7]] Ar yr 21ain gofynnwyd iddo a gâi pobl y bu eu ffonau’n fud ran o’u rhent yn ôl. Tua swllt a chwe cheiniog yr wythnos oedd y rhent, atebodd, ac nid oedd dim dros ben at hynny, ond byddai’n edrych ar unrhyw achos arbennig.[[feb21]]"),
 ("By 10 April the work was almost done. That winter’s storms had put sixty thousand lines out of order, a new Postmaster-General told the House, and only 448 of them were still waiting. He paid a tribute to the men.[[apr]]",
  "Erbyn 10 Ebrill roedd y gwaith bron ar ben. Roedd stormydd y gaeaf hwnnw wedi torri chwe deg mil o linellau, meddai Postfeistr Cyffredinol newydd wrth y Tŷ, a dim ond 448 ohonynt oedd yn dal i aros. Talodd deyrnged i’r dynion.[[apr]]"),
 ("## Written in the Trees", "## Y Cofnod yn y Coed"),
 ("The ice melted and the poles were set up again. For years the best record of the storm in Wales was in its trees, and one man came back to them again and again. R. L. Robinson had come to the Kerry hills before the First World War, to measure how fast trees would grow there, and had spent about six weeks on it.[[ker]] In the Second he was chairman of the Forestry Commission.[[ker]]",
  "Dadmerodd yr iâ a chodwyd y polion drachefn. Am flynyddoedd yn ei choed yr oedd y cofnod gorau o’r storm yng Nghymru, a daeth un dyn yn ôl atynt dro ar ôl tro. Daethai R. L. Robinson i fryniau Ceri cyn y Rhyfel Byd Cyntaf, i fesur pa mor gyflym y tyfai coed yno, a threuliodd ryw chwe wythnos wrth y gwaith.[[ker]] Yn ystod yr Ail Ryfel Byd ef oedd cadeirydd y Comisiwn Coedwigaeth.[[ker]]"),
 ("In 1942 he walked through the spruces at Kerry and looked at the broken tops. He decided that there were enough good trees left to make a wood of it, if such a thing did not come again.[[ker]] He was back in 1944, and most of them had made new leaders. In 1946 the branches had closed overhead and it was getting hard to tell which trees had been hurt. In 1949 he walked through once more, and remarked how well they had recovered from the ice of 1940.[[ker]]",
  "Yn 1942 cerddodd drwy’r sbriws yng Ngheri ac edrych ar y pennau toredig. Penderfynodd fod digon o goed da ar ôl i wneud coedwig ohoni, os na ddôi’r fath beth eto.[[ker]] Roedd yn ôl yn 1944, ac roedd y rhan fwyaf wedi gwneud blaenau newydd. Yn 1946 roedd y canghennau wedi cau uwchben ac roedd yn mynd yn anodd dweud pa goed a niweidiwyd. Yn 1949 cerddodd drwyddi unwaith eto, a sylwi mor dda yr oeddent wedi gwella o iâ 1940.[[ker]]"),
]

P_EN = _own([a for a, b in _T])
P_CY = _own([b for a, b in _T])

STORY = dict(id="ice-storm-1940", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-rhayader-coldest-night-1940.html", "Rhayader, 1940: the coldest night", "Rhaeadr Gwy, 1940: y noson oeraf"), ("town-newtown.html", "Newtown", "Y Drenewydd"),
         ("town-presteigne.html", "Presteigne", "Llanandras"), ("town-llantrisant.html", "Llantrisant", "Llantrisant")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On the night of 27 January 1940 rain fell on frozen Wales and turned to ice on everything it touched. Birds froze in the trees, 1,500 telephone poles broke, and a belt of forest from Aberystwyth eastward was smashed. In wartime the papers could not say so.",
  sumCy="Ar noson 27 Ionawr 1940 disgynnodd glaw ar Gymru rewllyd a throi’n iâ ar bopeth a gyffyrddodd. Rhewodd adar yn y coed, torrodd 1,500 o bolion ffôn, a malwyd llain o goedwig o Aberystwyth tua’r dwyrain. Yn ystod rhyfel ni châi’r papurau ddweud hynny.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"ice-storm-1940": dict(cy_slug="storm-ia-1940", picture="c:Stone Circle, Kerry Ridgeway - geograph.org.uk - 3382272.jpg",
    related=["rhayader-coldest-night-1940"], subjects=["modern"], dwb=[],
    refs=[(_O if k in ("po", "rug", "ker", "rad", "shaw", "exp", "llan", "cloc", "rev", "feb7", "feb21", "apr") else _W, c, t, a, e, f, u) for k, a, b, t, c, d, e, f, u in _ROWS])}
