"""Pen Dinas (Pendinas), Aberystwyth, Ceredigion: the largest hillfort in Ceredigion, on the coastal hill above
Penparcau where the Rheidol and the Ystwyth meet the sea, crowned since the 1850s by the Wellington Monument. One of
the ten-minute hillfort pages (Ifan said yes on 1 Dec 2026 to a 10+ minute page for each fort in the hillforts list).
Same format as src/place_long_hillfort_mynydd_y_gaer.py; the place id is "pen-dinas", so the page is
place-pen-dinas.html.

Sources read 14 Dec 2026 (prefix pdn-): Coflein (RCAHMW) records 92236 Pen Dinas Hillfort (T. Driver 2016, updated
2024, with the 2021-24 work), 32637 the Wellington Monument (with text from Discovering Pendinas Hillfort, 2023-24),
301242 the sling stone finds and 300249 the sword find, read in the browser on Ifan's PC (the cloud is blocked);
Murphy, Jenkins, Shobbrook, Murphy and Shiner, Excavation and survey at Pendinas hillfort, 2021 and 2023,
Archaeologia Cambrensis 174 (2025), abstract on Cardiff University's ORCA; Current Archaeology 383 (2021) on the
2021 dig; J. E. Lloyd, A History of Wales (1911), vol. I p. 258 (Penweddig, Pendinas or Dinas Maelor) and vol. II
pp. 426-7 and 434-5 (the first castle of Aberystwyth at Tanycastell, 1110, and the attack of 1116), Internet Archive
text; Baring-Gould and Fisher, Lives of the British Saints, vol. IV (1913), on Samson's flail.
House rules (EDITORIAL.md): the Britons, never Celts; no doubt words; old stories told in their own words; miles and
feet; voice "I" with no feelings and no visits."""
from person_long_common import src

LONG, CITES = {}, {}

_COF = "https://coflein.gov.uk/en/site/"
_LLOYD1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_LLOYD2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"

CITES["pdn-coflein-fort"] = src(
    "Coflein 92236", "Coflein 92236", "Pen Dinas Hillfort, Aberystwyth (NPRN 92236)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW); T. Driver, 2016, updated 2024",
    "Comisiwn Brenhinol Henebion Cymru (CBHC); T. Driver, 2016, diweddarwyd 2024",
    "The largest Iron Age hillfort in Ceredigion, on a coastal hill at the meeting of the Rheidol and the Ystwyth, with "
    "two summits joined by a saddle called the isthmus. Forde’s digs of 1933-7 found four phases: a rubble rampart on "
    "the north summit; about 400-300 BC a stone-walled fort with elaborate gates on the south summit; ruin, burning and "
    "repair; and last the isthmus ramparts and a new main gate as high as a two-storey building, crossed by a wooden "
    "bridge on four great posts. About a dozen house platforms cut into the rock; finds of a stamped jar made after 100 "
    "BC, a yellow glass bead with three spirals, beads, spindle whorls, loom weights and over a hundred sling pebbles; a "
    "Neolithic axe, a Bronze Age palstave and an arrowhead; a coin of Maximian struck in London in AD 307, found in a "
    "molehill in 1930. Community digs by the Dyfed Archaeological Trust in 2021 and 2023, the first since 1937.",
    "Bryngaer fwyaf Oes yr Haearn yng Ngheredigion, ar fryn ar y glannau lle mae’r Rheidol a’r Ystwyth yn cwrdd, â dau "
    "gopa wedi’u huno gan gyfrwy a elwir yr isthmws. Cafodd cloddio Forde yn 1933-7 bedwar cyfnod: rhagfur rwbel ar y "
    "copa gogleddol; tua 400-300 CC caer â mur cerrig a phyrth cywrain ar y copa deheuol; adfeilio, llosgi ac atgyweirio; "
    "ac yn olaf ragfuriau’r isthmws a phorth mawr newydd mor uchel ag adeilad deulawr, â phont bren ar bedwar postyn "
    "mawr. Tua dwsin o lwyfannau tai wedi’u torri i’r graig; darganfuwyd llestr â phatrwm wedi’i stampio a wnaed ar ôl "
    "100 CC, glain gwydr melyn â thri throell, gleiniau, troellenni, pwysau gwŷdd a thros gant o gerrig tafl; bwyell "
    "Neolithig, palstaf o Oes yr Efydd a phen saeth; darn arian Maximian a fathwyd yn Llundain yn 307 OC, a gafwyd mewn "
    "twmpath gwadd yn 1930. Cloddio cymunedol gan Ymddiriedolaeth Archaeolegol Dyfed yn 2021 a 2023, y cyntaf ers 1937.",
    url=_COF + "92236")

CITES["pdn-coflein-wellington"] = src(
    "Coflein 32637", "Coflein 32637", "The Wellington Monument on Pendinas (NPRN 32637)",
    "RCAHMW: T. Driver, 2008, updated 2025, with text from Driver and Murphy, Discovering Pendinas Hillfort (2024)",
    "CBHC: T. Driver, 2008, diweddarwyd 2025, gyda thestun o Driver a Murphy, Discovering Pendinas Hillfort (2024)",
    "An 18-metre (59-foot) stone column on the summit of the south fort, begun in 1853 soon after the Duke of "
    "Wellington’s death and finished by 1858; Colonel W. E. Richards raised the money by public subscription; it has the "
    "form of an upturned cannon, and a planned statue for its top was never made; Grade II listed. Lightning blew stones "
    "off its top in 1997 and it was repaired with a slate made at Blaenau Ffestiniog; struck again at Christmas 2023. "
    "Names, initials and hearts carved on its base over 160 years; a bracken fire in 1999 turned up a medieval jug "
    "handle, old pottery, marbles and a 1967 sixpence, now in Ceredigion Museum.",
    "Colofn gerrig 18 metr (59 troedfedd) ar gopa’r gaer ddeheuol, a ddechreuwyd yn 1853 yn fuan wedi marw Dug Wellington "
    "ac a orffennwyd erbyn 1858; casglodd y Cyrnol W. E. Richards yr arian drwy danysgrifiad cyhoeddus; mae ar ffurf "
    "magnel â’i phen i fyny, ac ni wnaed y cerflun a fwriadwyd i’w phen; adeilad rhestredig Gradd II. Chwythodd mellten "
    "gerrig oddi ar ei phen yn 1997 a’i hatgyweirio â llechen a wnaed ym Mlaenau Ffestiniog; fe’i trawyd eto Nadolig 2023. "
    "Enwau, llythrennau a chalonnau wedi’u naddu ar ei gwaelod dros 160 mlynedd; daeth tân rhedyn yn 1999 â choes jwg "
    "ganoloesol, hen grochenwaith, marblis a chwecheiniog 1967 i’r golwg, sydd bellach yn Amgueddfa Ceredigion.",
    url=_COF + "32637")

CITES["pdn-coflein-finds"] = src(
    "Coflein 301242, 300249", "Coflein 301242, 300249", "Pendinas sling stone finds (NPRN 301242) and sword find (NPRN 300249)",
    "RCAHMW, 2000 and later", "CBHC, 2000 ac wedi hynny",
    "Seven more probable Iron Age sling stones, small rounded beach pebbles, found at different times on the summit and "
    "kept at Ceredigion Museum, in addition to the cache of 100 found in 1933-7 and since lost; a sword fragment found on "
    "Pendinas in 1965-7 by Donald Lucas, perhaps medieval, sent to the National Museum, its present whereabouts unknown.",
    "Saith carreg dafl arall o Oes yr Haearn, cerrig crwn bach o’r traeth, a gafwyd ar wahanol adegau ar y copa ac a "
    "gedwir yn Amgueddfa Ceredigion, yn ogystal â’r cant a gafwyd yn 1933-7 ac a gollwyd ers hynny; darn o gleddyf a "
    "gafwyd ar Bendinas yn 1965-7 gan Donald Lucas, canoloesol efallai, a anfonwyd i’r Amgueddfa Genedlaethol, ac nid oes "
    "neb yn gwybod ble mae heddiw.",
    url=_COF + "301242")

CITES["pdn-murphy-2025"] = src(
    "Murphy et al., Arch. Camb. 2025", "Murphy et al., Arch. Camb. 2025",
    "Excavation and survey at Pendinas hillfort, Penparcau, Aberystwyth, 2021 and 2023",
    "Ken Murphy, Luke Jenkins, Andrew Shobbrook, Frances Murphy and Marion Shiner, Archaeologia Cambrensis 174 (2025), "
    "pp. 257-302 (abstract, Cardiff University ORCA)",
    "Ken Murphy, Luke Jenkins, Andrew Shobbrook, Frances Murphy a Marion Shiner, Archaeologia Cambrensis 174 (2025), "
    "tt. 257-302 (crynodeb, ORCA Prifysgol Caerdydd)",
    "Pendinas is the largest hillfort on the Cardigan Bay coast and in Ceredigion; Forde dug the gateways and several "
    "rock-cut platforms in 1933-37 but had too few finds for dates; radiocarbon dating shows the defences were enlarged "
    "and remodelled about 400-160 BC; two rock-cut platforms, house sites, were lived in about 390-170 BC; geophysical "
    "survey found further lines of defence outside the fort and a more complex approach; no evidence of Roman or "
    "post-Roman reuse.",
    "Pendinas yw’r fryngaer fwyaf ar arfordir Bae Ceredigion ac yng Ngheredigion; cloddiodd Forde y pyrth a sawl llwyfan "
    "wedi’i dorri i’r graig yn 1933-37 ond roedd ganddo rhy ychydig o ddarganfyddiadau i’w dyddio; dengys dyddio "
    "radiocarbon i’r amddiffynfeydd gael eu helaethu a’u hailwampio tua 400-160 CC; bu pobl yn byw ar ddau lwyfan, safleoedd "
    "tai, tua 390-170 CC; cafodd arolwg geoffisegol linellau amddiffyn eraill y tu allan i’r gaer a ffordd fwy cymhleth "
    "ati; dim tystiolaeth o ailddefnyddio yn oes Rhufain nac wedi hynny.",
    url="https://orca.cardiff.ac.uk/id/eprint/186992/")

CITES["pdn-ca-2021"] = src(
    "Current Archaeology 383", "Current Archaeology 383", "New discoveries at Pen Dinas Iron Age hillfort",
    "Current Archaeology, issue 383 (December 2021)", "Current Archaeology, rhifyn 383 (Rhagfyr 2021)",
    "A 3.6-hectare fort, the largest in Ceredigion and among the largest in Wales; a community dig by the Dyfed "
    "Archaeological Trust with 60 volunteers, funded by Cadw, from September 2021, to test Forde’s phases; at the south "
    "entrance two rock-cut hut platforms with floors, pits and stone-lined drains, a metalled road into the fort and two "
    "phases of defences; a stone spindle whorl and beads of stone, bone and amber, the amber probably from the Baltic "
    "(Luke Jenkins); geophysics found outer defences not recorded before.",
    "Caer 3.6 hectar, y fwyaf yng Ngheredigion ac ymhlith y mwyaf yng Nghymru; cloddio cymunedol gan Ymddiriedolaeth "
    "Archaeolegol Dyfed gyda 60 o wirfoddolwyr, wedi’i ariannu gan Cadw, o fis Medi 2021, i brofi cyfnodau Forde; wrth y "
    "fynedfa ddeheuol ddau lwyfan cwt wedi’u torri i’r graig â lloriau, pydewau a draeniau â leinin cerrig, ffordd o gerrig "
    "i mewn i’r gaer a dau gyfnod o amddiffynfeydd; troellen garreg a gleiniau o garreg, asgwrn ac ambr, yr ambr o’r "
    "Baltig mae’n debyg (Luke Jenkins); cafodd geoffiseg amddiffynfeydd allanol na chofnodwyd o’r blaen.",
    url="https://the-past.com/current-archaeology/383/news/new-discoveries-at-pen-dinas-iron-age-hillfort/")

CITES["pdn-lloyd-penweddig"] = src(
    "Lloyd, History of Wales, 1911, I", "Lloyd, History of Wales, 1911, I",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, p. 258 and note 169",
    "J. E. Lloyd, Longmans, Green and Co., 1911; Internet Archive text",
    "J. E. Lloyd, Longmans, Green and Co., 1911; testun yr Internet Archive",
    "Penweddig held the commotes of Geneu’r Glyn, Perfedd between the Clarach and the Rheidol, and Creuddyn between the "
    "Rheidol and the Ystwyth; among the most notable of its forts was ‘the hill-fortress of Pendinas, anciently known as "
    "Dinas Maelor’, also known in Welsh story as Rhiw Faelor; the harbour of Aberystwyth was not yet formed, and the "
    "Ystwyth and the Rheidol fell into the sea a mile or so apart; nearby was the clas of Llanbadarn Fawr, founded by "
    "Padarn.",
    "Roedd Penweddig yn dal cymydau Geneu’r Glyn, Perfedd rhwng y Clarach a’r Rheidol, a Chreuddyn rhwng y Rheidol a’r "
    "Ystwyth; ymhlith ei gaerau enwocaf roedd ‘caer fryn Pendinas, a elwid gynt yn Ddinas Maelor’, a elwid hefyd yn "
    "Rhiw Faelor yn y storïau Cymraeg; nid oedd harbwr Aberystwyth wedi’i ffurfio eto, ac roedd yr Ystwyth a’r Rheidol yn "
    "cyrraedd y môr ryw filltir ar wahân; gerllaw roedd clas Llanbadarn Fawr, a sefydlwyd gan Badarn.",
    url=_LLOYD1)

CITES["pdn-lloyd-castle"] = src(
    "Lloyd, History of Wales, 1911, II", "Lloyd, History of Wales, 1911, II",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 426-7 and 434-5",
    "J. E. Lloyd, Longmans, Green and Co., 1911; Internet Archive text",
    "J. E. Lloyd, Longmans, Green and Co., 1911; testun yr Internet Archive",
    "In 1110 Gilbert fitz Richard built a castle ‘over against Llanbadarn, near the mouth of the river called the "
    "Ystwyth’; this first castle of Aberystwyth stood not in the town but on the slight height behind the farm of "
    "Tanycastell, in the Ystwyth valley a mile and a half south of the town, as the Llanbadarn chronicler’s account of "
    "the attack of 1116 shows; in 1116 Gruffudd ap Rhys and his host stormed the fortress of Razo, the castellan, in "
    "Ystrad Peithyll and then turned on Aberystwyth itself.",
    "Yn 1110 cododd Gilbert fitz Richard gastell ‘gyferbyn â Llanbadarn, ger aber yr afon a elwir Ystwyth’; nid yn y dref "
    "y safai’r castell cyntaf hwn yn Aberystwyth, ond ar y bryncyn y tu ôl i fferm Tanycastell, yn nyffryn Ystwyth filltir "
    "a hanner i’r de o’r dref, fel y dengys hanes croniclwr Llanbadarn am ymosodiad 1116; yn 1116 ymosododd Gruffudd ap "
    "Rhys a’i lu ar gaer Razo, y cwnstabl, yn Ystrad Peithyll ac yna troi ar Aberystwyth ei hun.",
    url=_LLOYD2)

CITES["pdn-bg-samson"] = src(
    "Lives of the British Saints, IV", "Lives of the British Saints, IV",
    "The Lives of the British Saints, vol. IV: S. Samson",
    "S. Baring-Gould and John Fisher, Honourable Society of Cymmrodorion, London, 1913; Internet Archive text",
    "S. Baring-Gould a John Fisher, Anrhydeddus Gymdeithas y Cymmrodorion, Llundain, 1913; testun yr Internet Archive",
    "Samson, a disciple of Padarn at Llanbadarn, is remembered by Carreg Samson near the entrance to Llanbadarn church, a "
    "tall thin cross of grey granite about eight feet high, one of two crosses by the porch; the other, about four feet "
    "high, is of local stone; the two together are said to have been Samson’s flail, which broke as he threshed corn on "
    "Pendinas across the valley, the granite part flying towards the church and Samson sending the other after it.",
    "Cofir Samson, disgybl i Badarn yn Llanbadarn, gan Garreg Samson wrth fynedfa eglwys Llanbadarn, croes dal fain o "
    "wenithfaen llwyd tua wyth troedfedd o uchder, un o ddwy groes wrth y porth; mae’r llall, tua phedair troedfedd, o "
    "garreg leol; dywedir mai’r ddwy gyda’i gilydd oedd ffust Samson, a dorrodd wrth iddo ddyrnu ŷd ar Bendinas ar draws "
    "y cwm, y darn gwenithfaen yn hedfan tua’r eglwys a Samson yn anfon y llall ar ei ôl.",
    url="https://archive.org/stream/livesofbritishsa04bariuoft/livesofbritishsa04bariuoft_djvu.txt")

LONG["pen-dinas"] = dict(
    en=[
        "Pen Dinas, the head of the fort, is the hill that stands over Aberystwyth on its southern side, between the town "
        "and the sea, where the Rheidol and the Ystwyth come down to Cardigan Bay. On its crown lies the largest Iron Age "
        "hillfort in Ceredigion, and the largest on the whole coast of Cardigan Bay.[[cite:pdn-coflein-fort,pdn-murphy-2025]] "
        "Since the 1850s a tall stone column to the Duke of Wellington has stood on its highest point, so that nobody who "
        "has come into Aberystwyth by road, rail or sea can have missed it.[[cite:pdn-coflein-wellington]] Beneath that "
        "column are the walls, gates and houses of a hill town of the Britons more than two thousand years old, and on "
        "this page I set out what the diggers of the 1930s and of our own day have found there.",
        "|| Where | The coastal hill above Penparcau, south of Aberystwyth, Ceredigion[[cite:pdn-coflein-fort]]",
        "|| The fort | Two summits joined by a saddle, the isthmus; about 9 acres inside[[cite:pdn-coflein-fort,pdn-ca-2021]]",
        "|| Old name | Dinas Maelor, and in Welsh story Rhiw Faelor[[cite:pdn-lloyd-penweddig]]",
        "|| Dug | By C. Daryll Forde, 1933–37; by the Dyfed Archaeological Trust, 2021 and 2023[[cite:pdn-coflein-fort]]",
        "|| Dates | Defences enlarged and remodelled about 400–160 BC; houses lived in about 390–170 BC[[cite:pdn-murphy-2025]]",
        "|| On the top | The Wellington Monument, 59 feet high, begun in 1853[[cite:pdn-coflein-wellington]]",
        "## A Hill Made for a Fort",
        "Few hills on the coast of Wales were better made for a stronghold. On the seaward, western side and along the "
        "south the slopes of Pen Dinas fall away steeply, and only from the east and north-east, across a lower saddle of "
        "ground, can it be climbed with any ease. It stands towards the western end of a long ridge, and it sits where two "
        "rivers reach the sea, so that the people who lived on it had everything they needed within easy reach: fish from "
        "the sea and the rivers, seaweed from the shore, good grazing for their cattle and sheep, and soils fit for "
        "growing corn. The geographer H. J. Fleure made that very point about the hill in 1922.[[cite:pdn-coflein-fort]]",
        "The hill has two tops. The northern one is lower and broader; the southern one is higher and narrower, and it "
        "is on the southern one that the Wellington Monument stands. Between them runs a dip of lower ground that the "
        "archaeologists call the isthmus, as if the two summits were two islands joined by a neck of land.[[cite:pdn-coflein-fort]] "
        "The whole story of the fort is the story of how its builders took first one summit, then the other, and at last "
        "bound the two together into one great fortress.",
        "In the days when the fort was young, the land below it looked different from today. J. E. Lloyd, the historian "
        "of early Wales, pointed out that the harbour of Aberystwyth had not yet been formed, and that the Ystwyth and "
        "the Rheidol ran into the sea a mile or so apart.[[cite:pdn-lloyd-penweddig]] The hill stood between two river "
        "mouths, watching over both.",
        "## Who Dug Pen Dinas?",
        "The first person to dig on Pen Dinas with care was C. Daryll Forde, professor at Aberystwyth, between 1933 and "
        "1937. His trenches were narrow and widely spaced, and he looked at only limited parts of the fort, but from them "
        "he worked out four main stages in its life.[[cite:pdn-coflein-fort,pdn-murphy-2025]] He was proud of his hill and "
        "made sure the world heard of it: he wrote about it in the local and national papers, and on 15 March 1934 he "
        "lectured on ‘Pen Dinas and Hill Forts in Wales’ to the Edinburgh League of Prehistorians.[[cite:pdn-coflein-fort]] "
        "The full report of his work, written up with W. E. Griffiths, A. H. A. Hogg and C. H. Houlder, came out in "
        "Archaeologia Cambrensis in 1963.[[cite:pdn-coflein-fort]]",
        "Forde’s great difficulty was that the fort gave up so few finds that he could not put firm dates on his four "
        "stages. That is common on the hillforts of Wales, where the soil is acid and the people left little behind.[[cite:pdn-murphy-2025]] "
        "For more than eighty years nobody dug there again. Then, in September 2021, the Dyfed Archaeological Trust "
        "opened a new trench with sixty volunteers from the community, paid for by Cadw, to test Forde’s story with the "
        "methods of today.[[cite:pdn-ca-2021,pdn-coflein-fort]]",
        "## The Four Stages of the Fort",
        "In Forde’s account the fort began as a simple defended place on the northern summit, closed in by a rampart of "
        "packed rubble with a ditch outside it. That was the first stage. Some years later, after the first fort had been "
        "left, perhaps around 400 to 300 BC, a new fort was built on the higher southern summit, with elaborate gates and "
        "a strong stone-walled rampart and an outer ditch. That was the second.[[cite:pdn-coflein-fort]]",
        "In time this southern fort fell partly into ruin, and parts of it were burnt. Its fine southern gateway collapsed "
        "and was forgotten under the grass. Then the people came back: they built new defences on the southern summit and "
        "repaired the old ones thoroughly. That was the third stage. In the fourth and last, they built further ramparts "
        "across the isthmus, joining the two summits into one fort, and gave it a new main gate.[[cite:pdn-coflein-fort]]",
        "At its height, in the last decades before Christ, Pen Dinas was a masterpiece of Iron Age building and "
        "engineering. The stone-walled gate on the isthmus stood as high as a two-storey house, and it was crossed by a "
        "wooden bridge carried on four massive timber posts.[[cite:pdn-coflein-fort]] Anyone who came up the hill to that "
        "gate would have seen at once the strength and the skill of the people who held it.",
        "Building on that scale took a great deal more than stone. The archaeologist W. H. Manning worked out how much "
        "timber a fort of this kind consumed, with its wooden posts and tie-beams set into the ramparts, and reckoned that "
        "a fort the size of Pen Dinas might have needed some 4,680 trees over its lifetime, taken from about 188 acres of "
        "woodland.[[cite:pdn-coflein-fort]] Behind the stone faces of the walls lay the work of whole communities, felling, "
        "hauling and building over many generations.",
        "## What the New Digging Found",
        "The trench of 2021 was opened just inside the south gate of the southern fort, where Forde’s men had worked in "
        "the 1930s, and beside it two of the house platforms. Part of the inner walling of the gate’s northern end "
        "still stood intact, though much of the rest had been dug away in Forde’s day.[[cite:pdn-coflein-fort]] The "
        "diggers found a metalled road running into the fort, and two phases of defences.[[cite:pdn-ca-2021]]",
        "The two house platforms had been cut deep into the shale bedrock to make level floors on the slope. Each had "
        "covered drains in its floor to carry away ground water, and each showed several phases of wall-trenches and post "
        "holes, the marks of round houses built, rebuilt and built again on the same spot.[[cite:pdn-coflein-fort,pdn-ca-2021]] "
        "On the floors lay a stone spindle whorl, used for spinning wool, and beads of stone, of bone and of amber. Luke "
        "Jenkins of the Trust said that the amber bead probably came from the Baltic, and that hillforts were places of "
        "trade and of links with the wider world.[[cite:pdn-ca-2021]] A bead from the far shores of the Baltic Sea, worn "
        "on a hill above Cardigan Bay, says a good deal about the reach of the people of Pen Dinas.",
        "The work went on in 2023 as the Pendinas Hillfort Project, paid for by the National Lottery Heritage Fund and "
        "Cadw. That April the diggers opened the area of the isthmus gate, and in September another house platform in the "
        "southern fort, while the Royal Commission flew its drone over the hill to make a new model of it. In 2024 the "
        "bracken was cleared from the southern fort, a new geophysical survey and a new survey of the ground were made, "
        "and Will Foster of Wessex Archaeology drew a new picture of the fort as it once stood.[[cite:pdn-coflein-fort]]",
        "The results were published in Archaeologia Cambrensis in 2025, and at last they gave the dates that Forde had "
        "lacked. Radiocarbon dating shows that the defences were enlarged and remodelled in the years from about 400 to "
        "160 BC, and that the two excavated houses were lived in from about 390 to 170 BC, the same years in which the "
        "walls were being rebuilt. The geophysical survey found further lines of defence outside the fort, invisible on "
        "the surface, and showed that the way up to the fort was more elaborate than anyone had known.[[cite:pdn-murphy-2025,pdn-ca-2021]] "
        "The Trust found no sign that people lived in the fort again in Roman times or after.[[cite:pdn-murphy-2025]]",
        "## The Houses on the Hill",
        "The southern fort was ploughed in later centuries, but the places of about a dozen round houses can still be "
        "seen. They are circular or D-shaped hollows cut into the rock to give a level platform for building, and several "
        "of them cluster in the southern half of the southern fort, around the south gate.[[cite:pdn-coflein-fort]] Each "
        "one was once a home, with a wall of stone or timber, a roof of thatch rising to a point, and a fire in the "
        "middle.",
        "The finds of the 1930s tell us about the people who lived in them. The best dated were pieces of an Iron Age "
        "jar with a stamped pattern round its rim, made after 100 BC and still in use in the first century AD, like the "
        "pots made in the Malvern Hills and found along the border of Wales. Near the north gate of the southern fort the "
        "diggers found a fine glass bead, pale yellow and clear, decorated with three spirals of opaque yellow glass "
        "thread. There were a stone bead, two spindle whorls and two loom weights for weaving, pieces of iron and bronze, "
        "and a store of more than a hundred pebbles from the beach or the river, gathered as sling shot to defend the "
        "walls.[[cite:pdn-coflein-fort]] That store has since been lost, but seven more sling stones picked up on the summit "
        "over the years are kept in Ceredigion Museum.[[cite:pdn-coflein-finds]]",
        "Some finds are far older than the fort. A Neolithic stone axe, a Bronze Age palstave and a barbed and tanged "
        "arrowhead show that people came to this hill long before the first rampart was raised.[[cite:pdn-coflein-fort]] "
        "Others are later. In 1930 a coin of the emperor Maximian, struck in London in AD 307, turned up in a molehill in "
        "the southern fort, and it is now in the National Museum.[[cite:pdn-coflein-fort]] Between 1965 and 1967 Donald "
        "Lucas found part of a sword on Pen Dinas that may be medieval; it was sent to the National Museum, and nobody "
        "now knows where it is.[[cite:pdn-coflein-finds]]",
        "## Dinas Maelor",
        "The hill has an older name. Lloyd tells us that Pendinas was known of old as Dinas Maelor, and in the Welsh "
        "stories as Rhiw Faelor. In the Middle Ages it stood in Penweddig, the northernmost cantref of Ceredigion, in the "
        "commote of Creuddyn, which lay between the Rheidol and the Ystwyth, and Lloyd counted it among the most notable "
        "of the forts of that border land between north and south Wales.[[cite:pdn-lloyd-penweddig]]",
        "Across the valley from it stood one of the great churches of early Wales, the clas of Llanbadarn Fawr, founded by "
        "Padarn, once the seat of a bishop and the mother church of all Penweddig.[[cite:pdn-lloyd-penweddig]] Pen Dinas "
        "and Llanbadarn look at each other across the Rheidol, and the people of the district have long bound the two "
        "together in a story.",
        "## Samson’s Flail",
        "It is told in Ceredigion that Saint Samson, a disciple of Padarn at Llanbadarn, was threshing corn one day on "
        "Pendinas when his flail broke. The granite part flew across the valley towards the church, and Samson in his "
        "anger sent the other part after it. The two pieces are the two old crosses now displayed in the south transept of St Padarn’s Church, "
        "Llanbadarn Fawr: the tall, thin one of grey granite, about eight feet high and carved with panels of "
        "interlacing, which is called Carreg Samson, and the shorter one, about four feet high, of local stone.[[cite:pdn-bg-samson]] "
        "So the people of Llanbadarn tied their saint to the great hill across the river, and the crosses that once stood in their "
        "churchyard to the fort on its summit.",
        "## The Castle Below the Hill",
        "When the Normans came into Ceredigion, the hill again stood over a fortress. In 1110 Gilbert fitz Richard took "
        "possession of the land and built a castle, in the words of the Llanbadarn chronicler, ‘over against Llanbadarn, "
        "near the mouth of the river called the Ystwyth’. Lloyd showed that this first castle of Aberystwyth did not "
        "stand in the town at all, but on a low height behind the farm of Tanycastell, in the Ystwyth valley a mile and "
        "a half south of the town.[[cite:pdn-lloyd-castle]] The name Aberystwyth belongs to that river mouth below Pen "
        "Dinas, and the town kept it when the castle moved north to the Rheidol.",
        "In 1116 the Cymry rose under Gruffudd ap Rhys, and his host came north into Penweddig. They stormed the fortress "
        "that Razo, the castellan of Aberystwyth, had built for himself in Ystrad Peithyll, and then they turned against "
        "Aberystwyth itself.[[cite:pdn-lloyd-castle]] The Llanbadarn chronicler’s close account of that attack is the "
        "reason the site of the first castle can be found today.[[cite:pdn-lloyd-castle]]",
        "## The Wellington Monument",
        "The column on the summit was begun in 1853, soon after the death of the Duke of Wellington, and finished by "
        "1858. Colonel W. E. Richards of Bryneithin raised the money for it by public subscription. It is built of local "
        "rubble on a square base and tapers as it rises, in the shape of a cannon standing on its end, 18 metres or 59 feet "
        "high. A statue of the Duke was meant to stand on top, but it was never made. Today it is a Grade II listed "
        "building.[[cite:pdn-coflein-wellington]]",
        "Its height has made it a target for lightning. In the summer of 1997 a strike blew stones from its top, and it "
        "was mended with a slate specially made at the quarry in Blaenau Ffestiniog and fully restored in 1999. It was "
        "struck again over Christmas in 2023, and the Royal Commission flew its drone over the top to record the damage "
        "for Ceredigion County Council.[[cite:pdn-coflein-wellington]]",
        "By the early twentieth century the monument had become a favourite walk from the town, and the slate base is "
        "covered with names, initials and hearts carved over more than 160 years. When a bracken fire swept the southern "
        "fort and the slopes above the sea in 1999, it uncovered part of a medieval jug, pottery of the eighteenth or "
        "nineteenth century, two marbles, a piece of clay pipe and a sixpence of 1967, the small losses of generations of "
        "walkers and picnickers. They are on show in Ceredigion Museum.[[cite:pdn-coflein-wellington,pdn-coflein-fort]]",
        "## Pen Dinas Today",
        "The fort stands above Penparcau, and the path up from the village climbs to the isthmus and on to the two "
        "summits. From the top the view runs across the harbour and the town to Constitution Hill, along the coast of "
        "Cardigan Bay, and inland up the valleys of the Rheidol and the Ystwyth. The house platforms around the south gate "
        "and the lines of the ramparts can still be traced on the ground, and the Royal Commission has put a model of "
        "the hill online from its drone survey of 2023.[[cite:pdn-coflein-fort]]",
        "The people who built Pen Dinas were the Britons of this coast, farmers, weavers and traders who could raise a "
        "gate as high as a house and bring amber from the Baltic. Their fort grew over two and a half centuries and more, "
        "from a rubble bank on the northern summit to one of the great fortresses of Wales. Later ages gave the hill a "
        "saint’s story, a Norman castle at its foot and a monument on its crown, but the walls of the Britons are still "
        "the hill’s greatest work, and the best reason to climb it.",
        "-> town-aberystwyth.html | Aberystwyth: the town below the hill",
        "-> place-aberystwyth-castle.html | Aberystwyth Castle",
        "-> place-llanbadarn.html | Llanbadarn Fawr, Padarn’s church across the valley",
        "-> place-carregsamson.html | Carreg Samson",
        "-> person-samson.html | Saint Samson",
        "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys",
        "-> story-hillforts.html | The hill forts of Wales",
    ],
    cy=[
        "Pen Dinas yw’r bryn sy’n sefyll uwchben Aberystwyth ar ei hochr ddeheuol, rhwng y dref a’r môr, lle mae’r Rheidol a’r "
        "Ystwyth yn dod i lawr i Fae Ceredigion. Ar ei gopa mae bryngaer fwyaf Oes yr Haearn yng Ngheredigion, a’r fwyaf ar "
        "holl arfordir Bae Ceredigion.[[cite:pdn-coflein-fort,pdn-murphy-2025]] Ers y 1850au mae colofn gerrig dal i Ddug "
        "Wellington wedi sefyll ar ei phwynt uchaf, fel na all neb a ddaeth i Aberystwyth ar y ffordd, ar y trên neu dros y "
        "môr fod wedi’i methu.[[cite:pdn-coflein-wellington]] O dan y golofn honno mae muriau, pyrth a thai tref fryn y "
        "Brythoniaid sydd dros ddwy fil o flynyddoedd oed, ac ar y dudalen hon rwy’n gosod allan yr hyn a gafodd cloddwyr y "
        "1930au a’n dyddiau ni yno.",
        "|| Ble | Y bryn ar y glannau uwchben Penparcau, i’r de o Aberystwyth, Ceredigion[[cite:pdn-coflein-fort]]",
        "|| Y gaer | Dau gopa wedi’u huno gan gyfrwy, yr isthmws; tua 9 erw y tu mewn[[cite:pdn-coflein-fort,pdn-ca-2021]]",
        "|| Hen enw | Dinas Maelor, ac yn y storïau Cymraeg Rhiw Faelor[[cite:pdn-lloyd-penweddig]]",
        "|| Cloddio | Gan C. Daryll Forde, 1933–37; gan Ymddiriedolaeth Archaeolegol Dyfed, 2021 a 2023[[cite:pdn-coflein-fort]]",
        "|| Dyddiadau | Helaethu ac ailwampio’r amddiffynfeydd tua 400–160 CC; byw yn y tai tua 390–170 CC[[cite:pdn-murphy-2025]]",
        "|| Ar y copa | Cofeb Wellington, 59 troedfedd o uchder, a ddechreuwyd yn 1853[[cite:pdn-coflein-wellington]]",
        "## Bryn a Wnaed i Gaer",
        "Ychydig o fryniau ar arfordir Cymru a oedd yn well i gadarnle. Ar yr ochr orllewinol tua’r môr ac ar hyd y de mae "
        "llethrau Pen Dinas yn disgyn yn serth, a dim ond o’r dwyrain a’r gogledd-ddwyrain, ar draws cyfrwy is o dir, y gellir "
        "ei ddringo’n weddol rwydd. Saif tua phen gorllewinol cefnen hir, ac mae lle mae dwy afon yn cyrraedd y môr, fel bod "
        "gan y bobl a oedd yn byw arno bopeth yr oedd ei angen arnynt o fewn cyrraedd hawdd: pysgod o’r môr a’r afonydd, "
        "gwymon o’r traeth, porfa dda i’w gwartheg a’u defaid, a phridd addas i dyfu ŷd. Gwnaeth y daearyddwr H. J. Fleure yr "
        "union bwynt hwnnw am y bryn yn 1922.[[cite:pdn-coflein-fort]]",
        "Mae gan y bryn ddau gopa. Mae’r un gogleddol yn is ac yn lletach; mae’r un deheuol yn uwch ac yn gulach, ac ar yr un "
        "deheuol y saif Cofeb Wellington. Rhyngddynt mae pant o dir is y mae’r archaeolegwyr yn ei alw’n isthmws, fel petai’r "
        "ddau gopa’n ddwy ynys wedi’u huno gan wddf o dir.[[cite:pdn-coflein-fort]] Holl hanes y gaer yw hanes sut y cymerodd "
        "ei hadeiladwyr un copa yn gyntaf, wedyn y llall, ac o’r diwedd rwymo’r ddau ynghyd yn un gaer fawr.",
        "Yn nyddiau cynnar y gaer, roedd y tir oddi tani yn edrych yn wahanol i heddiw. Nododd J. E. Lloyd, hanesydd Cymru "
        "gynnar, nad oedd harbwr Aberystwyth wedi’i ffurfio eto, a bod yr Ystwyth a’r Rheidol yn rhedeg i’r môr ryw filltir "
        "ar wahân.[[cite:pdn-lloyd-penweddig]] Safai’r bryn rhwng dwy aber, yn gwylio dros y ddwy.",
        "## Pwy a Gloddiodd Ben Dinas?",
        "Y person cyntaf i gloddio’n ofalus ar Ben Dinas oedd C. Daryll Forde, athro yn Aberystwyth, rhwng 1933 a 1937. Roedd "
        "ei ffosydd yn gul ac ymhell oddi wrth ei gilydd, ac edrychodd ar rannau cyfyngedig o’r gaer yn unig, ond ohonynt "
        "gweithiodd allan bedwar prif gam yn ei bywyd.[[cite:pdn-coflein-fort,pdn-murphy-2025]] Roedd yn falch o’i fryn a "
        "gwnaeth yn siŵr fod y byd yn clywed amdano: ysgrifennodd amdano yn y papurau lleol a chenedlaethol, ac ar 15 Mawrth "
        "1934 traddododd ddarlith ar ‘Pen Dinas and Hill Forts in Wales’ i Gynghrair Cynhanesyddwyr Caeredin.[[cite:pdn-coflein-fort]] "
        "Daeth adroddiad llawn ei waith, a luniwyd gyda W. E. Griffiths, A. H. A. Hogg a C. H. Houlder, allan yn "
        "Archaeologia Cambrensis yn 1963.[[cite:pdn-coflein-fort]]",
        "Anhawster mawr Forde oedd mai cyn lleied o ddarganfyddiadau a roddodd y gaer fel na allai roi dyddiadau cadarn i’w "
        "bedwar cam. Mae hynny’n gyffredin ar fryngaerau Cymru, lle mae’r pridd yn asidig a’r bobl wedi gadael ychydig ar eu "
        "hôl.[[cite:pdn-murphy-2025]] Am dros wyth deg o flynyddoedd ni chloddiodd neb yno eto. Yna, ym mis Medi 2021, agorodd "
        "Ymddiriedolaeth Archaeolegol Dyfed ffos newydd gyda thrigain o wirfoddolwyr o’r gymuned, wedi’i hariannu gan Cadw, i "
        "brofi stori Forde â dulliau heddiw.[[cite:pdn-ca-2021,pdn-coflein-fort]]",
        "## Pedwar Cam y Gaer",
        "Yn ôl Forde dechreuodd y gaer fel lle syml wedi’i amddiffyn ar y copa gogleddol, wedi’i gau gan ragfur o rwbel "
        "wedi’i bacio â ffos y tu allan iddo. Dyna’r cam cyntaf. Rai blynyddoedd yn ddiweddarach, ar ôl gadael y gaer gyntaf, "
        "tua 400 i 300 CC efallai, codwyd caer newydd ar y copa deheuol uwch, â phyrth cywrain a rhagfur cryf â mur cerrig a "
        "ffos allanol. Dyna’r ail.[[cite:pdn-coflein-fort]]",
        "Ymhen amser aeth y gaer ddeheuol hon yn rhannol yn adfail, a llosgwyd rhannau ohoni. Syrthiodd ei phorth deheuol "
        "gwych a chafodd ei anghofio o dan y glaswellt. Yna daeth y bobl yn ôl: codasant amddiffynfeydd newydd ar y copa "
        "deheuol ac atgyweirio’r hen rai’n drylwyr. Dyna’r trydydd cam. Yn y pedwerydd a’r olaf, codasant ragfuriau eraill ar "
        "draws yr isthmws, gan uno’r ddau gopa’n un gaer, a rhoi porth mawr newydd iddi.[[cite:pdn-coflein-fort]]",
        "Ar ei hanterth, yn negawdau olaf y cyfnod cyn Crist, roedd Pen Dinas yn gampwaith o adeiladu a pheirianneg Oes yr "
        "Haearn. Safai’r porth â mur cerrig ar yr isthmws mor uchel â thŷ deulawr, ac roedd pont bren yn ei groesi ar bedwar "
        "postyn pren anferth.[[cite:pdn-coflein-fort]] Byddai unrhyw un a ddeuai i fyny’r bryn at y porth hwnnw wedi gweld ar "
        "unwaith gryfder a medr y bobl a’i daliai.",
        "Roedd adeiladu ar y raddfa honno’n gofyn am lawer mwy na cherrig. Gweithiodd yr archaeolegydd W. H. Manning allan faint "
        "o bren a ddefnyddiai caer o’r math hwn, â’i physt pren a’i thrawstiau clymu wedi’u gosod yn y rhagfuriau, a "
        "chyfrifodd y gallai caer o faint Pen Dinas fod wedi gofyn am ryw 4,680 o goed yn ystod ei hoes, wedi’u cymryd o tua "
        "188 erw o goetir.[[cite:pdn-coflein-fort]] Y tu ôl i wynebau cerrig y muriau roedd gwaith cymunedau cyfan, yn torri, "
        "yn llusgo ac yn adeiladu dros lawer cenhedlaeth.",
        "## Yr Hyn a Gafodd y Cloddio Newydd",
        "Agorwyd ffos 2021 ychydig y tu mewn i borth deheuol y gaer ddeheuol, lle bu dynion Forde yn gweithio yn y 1930au, ac "
        "wrth ei hymyl ddau o’r llwyfannau tai. Roedd rhan o fur mewnol pen gogleddol y porth yn dal yn gyfan, er bod llawer "
        "o’r gweddill wedi’i gloddio i ffwrdd yn nyddiau Forde.[[cite:pdn-coflein-fort]] Cafodd y cloddwyr ffordd o gerrig yn "
        "rhedeg i mewn i’r gaer, a dau gyfnod o amddiffynfeydd.[[cite:pdn-ca-2021]]",
        "Roedd y ddau lwyfan tŷ wedi’u torri’n ddwfn i’r graig siâl i wneud lloriau gwastad ar y llethr. Roedd draeniau dan "
        "orchudd yn llawr pob un i gludo dŵr daear i ffwrdd, a dangosai pob un sawl cyfnod o ffosydd muriau a thyllau pyst, "
        "olion tai crwn a godwyd, a ailgodwyd ac a godwyd eto ar yr un fan.[[cite:pdn-coflein-fort,pdn-ca-2021]] Ar y lloriau "
        "roedd troellen garreg, a ddefnyddid i nyddu gwlân, a gleiniau o garreg, o asgwrn ac o ambr. Dywedodd Luke Jenkins o’r "
        "Ymddiriedolaeth mai o’r Baltig y daeth y glain ambr mae’n debyg, a bod bryngaerau’n lleoedd masnach a chysylltiadau "
        "â’r byd ehangach.[[cite:pdn-ca-2021]] Mae glain o lannau pell Môr y Baltig, a wisgwyd ar fryn uwchben Bae Ceredigion, "
        "yn dweud llawer am gyrhaeddiad pobl Pen Dinas.",
        "Aeth y gwaith ymlaen yn 2023 fel Prosiect Bryngaer Pendinas, wedi’i ariannu gan Gronfa Dreftadaeth y Loteri "
        "Genedlaethol a Cadw. Y mis Ebrill hwnnw agorodd y cloddwyr ardal porth yr isthmws, ac ym mis Medi lwyfan tŷ arall yn "
        "y gaer ddeheuol, tra hedfanodd y Comisiwn Brenhinol ei ddrôn dros y bryn i wneud model newydd ohono. Yn 2024 cliriwyd "
        "y rhedyn o’r gaer ddeheuol, gwnaed arolwg geoffisegol newydd ac arolwg newydd o’r tir, a thynnodd Will Foster o Wessex "
        "Archaeology lun newydd o’r gaer fel y safai unwaith.[[cite:pdn-coflein-fort]]",
        "Cyhoeddwyd y canlyniadau yn Archaeologia Cambrensis yn 2025, ac o’r diwedd rhoesant y dyddiadau a fu’n eisiau i Forde. "
        "Dengys dyddio radiocarbon i’r amddiffynfeydd gael eu helaethu a’u hailwampio yn y blynyddoedd o tua 400 i 160 CC, ac i "
        "bobl fyw yn y ddau dŷ a gloddiwyd o tua 390 i 170 CC, yr un blynyddoedd ag yr oedd y muriau’n cael eu hailgodi. Cafodd "
        "yr arolwg geoffisegol linellau amddiffyn eraill y tu allan i’r gaer, na ellir eu gweld ar yr wyneb, a dangosodd fod y "
        "ffordd i fyny at y gaer yn fwy cywrain nag a wyddai neb.[[cite:pdn-murphy-2025,pdn-ca-2021]] Ni chafodd yr "
        "Ymddiriedolaeth unrhyw arwydd i bobl fyw yn y gaer eto yn oes Rhufain nac wedi hynny.[[cite:pdn-murphy-2025]]",
        "## Y Tai ar y Bryn",
        "Cafodd y gaer ddeheuol ei haredig mewn canrifoedd diweddarach, ond gellir gweld safleoedd tua dwsin o dai crwn o hyd. "
        "Pantiau crwn neu siâp D ydynt, wedi’u torri i’r graig i roi llwyfan gwastad i adeiladu arno, ac mae sawl un yn "
        "clystyru yn hanner deheuol y gaer ddeheuol, o gwmpas y porth deheuol.[[cite:pdn-coflein-fort]] Bu pob un unwaith yn "
        "gartref, â mur o gerrig neu bren, to gwellt yn codi i bwynt, a thân yn y canol.",
        "Mae darganfyddiadau’r 1930au yn dweud wrthym am y bobl a oedd yn byw ynddynt. Y rhai a ddyddiwyd orau oedd darnau o "
        "lestr o Oes yr Haearn â phatrwm wedi’i stampio o gwmpas ei ymyl, a wnaed ar ôl 100 CC ac a oedd yn dal i gael ei "
        "ddefnyddio yn y ganrif gyntaf OC, fel y potiau a wnaed ym Mryniau Malvern ac a gafwyd ar hyd ffin Cymru. Ger porth "
        "gogleddol y gaer ddeheuol cafodd y cloddwyr lain gwydr hardd, melyn golau a chlir, wedi’i addurno â thri throell o "
        "edau wydr felen ddidraidd. Roedd glain carreg, dwy droellen a dau bwysau gwŷdd ar gyfer gwehyddu, darnau o haearn ac "
        "efydd, a stôr o dros gant o gerrig mân o’r traeth neu’r afon, a gasglwyd fel cerrig tafl i amddiffyn y muriau.[[cite:pdn-coflein-fort]] "
        "Collwyd y stôr honno ers hynny, ond cedwir saith carreg dafl arall a godwyd ar y copa dros y blynyddoedd yn Amgueddfa "
        "Ceredigion.[[cite:pdn-coflein-finds]]",
        "Mae rhai darganfyddiadau’n llawer hŷn na’r gaer. Dengys bwyell garreg Neolithig, palstaf o Oes yr Efydd a phen saeth "
        "â bachau a choes i bobl ddod i’r bryn hwn ymhell cyn codi’r rhagfur cyntaf.[[cite:pdn-coflein-fort]] Mae eraill yn "
        "ddiweddarach. Yn 1930 daeth darn arian yr ymerawdwr Maximian, a fathwyd yn Llundain yn 307 OC, i’r golwg mewn twmpath "
        "gwadd yn y gaer ddeheuol, ac mae bellach yn yr Amgueddfa Genedlaethol.[[cite:pdn-coflein-fort]] Rhwng 1965 a 1967 "
        "cafodd Donald Lucas ran o gleddyf ar Ben Dinas a all fod yn ganoloesol; fe’i hanfonwyd i’r Amgueddfa Genedlaethol, ac "
        "nid oes neb yn gwybod ble mae heddiw.[[cite:pdn-coflein-finds]]",
        "## Dinas Maelor",
        "Mae gan y bryn enw hŷn. Dywed Lloyd wrthym y gelwid Pendinas gynt yn Ddinas Maelor, ac yn y storïau Cymraeg yn Rhiw "
        "Faelor. Yn yr Oesoedd Canol safai ym Mhenweddig, cantref mwyaf gogleddol Ceredigion, yng nghwmwd Creuddyn, a oedd "
        "rhwng y Rheidol a’r Ystwyth, a chyfrifai Lloyd hi ymhlith enwocaf caerau’r gororau hynny rhwng y gogledd a’r "
        "de.[[cite:pdn-lloyd-penweddig]]",
        "Ar draws y cwm ohono safai un o eglwysi mawr Cymru gynnar, clas Llanbadarn Fawr, a sefydlwyd gan Badarn, a fu unwaith "
        "yn sedd esgob ac yn fam eglwys holl Benweddig.[[cite:pdn-lloyd-penweddig]] Mae Pen Dinas a Llanbadarn yn edrych ar ei "
        "gilydd ar draws y Rheidol, ac mae pobl yr ardal ers amser maith wedi rhwymo’r ddau ynghyd mewn stori.",
        "## Ffust Samson",
        "Adroddir yng Ngheredigion fod Sant Samson, disgybl i Badarn yn Llanbadarn, yn dyrnu ŷd un diwrnod ar Bendinas pan "
        "dorrodd ei ffust. Hedfanodd y darn gwenithfaen ar draws y cwm tua’r eglwys, ac anfonodd Samson yn ei ddicter y darn "
        "arall ar ei ôl. Y ddau ddarn yw’r ddwy hen groes sydd bellach yn nhransept deheuol Eglwys Sant Padarn, Llanbadarn Fawr: yr un dal, fain o "
        "wenithfaen llwyd, tua wyth troedfedd o uchder ac wedi’i cherfio â phaneli o waith plethedig, a elwir Carreg Samson, "
        "a’r un fyrrach, tua phedair troedfedd, o garreg leol.[[cite:pdn-bg-samson]] Felly y clymodd pobl Llanbadarn eu sant "
        "wrth y bryn mawr ar draws yr afon, a’r croesau a safai gynt yn eu mynwent wrth y gaer ar ei gopa.",
        "## Y Castell o Dan y Bryn",
        "Pan ddaeth y Normaniaid i Geredigion, safai’r bryn eto uwchben caer. Yn 1110 cymerodd Gilbert fitz Richard feddiant o’r "
        "wlad a chodi castell, yng ngeiriau croniclwr Llanbadarn, ‘gyferbyn â Llanbadarn, ger aber yr afon a elwir Ystwyth’. "
        "Dangosodd Lloyd nad yn y dref o gwbl y safai’r castell cyntaf hwn yn Aberystwyth, ond ar fryncyn isel y tu ôl i fferm "
        "Tanycastell, yn nyffryn Ystwyth filltir a hanner i’r de o’r dref.[[cite:pdn-lloyd-castle]] I’r aber honno o dan Ben "
        "Dinas y perthyn yr enw Aberystwyth, a chadwodd y dref ef pan symudodd y castell tua’r gogledd at y Rheidol.",
        "Yn 1116 cododd y Cymry dan Ruffudd ap Rhys, a daeth ei lu i’r gogledd i Benweddig. Ymosodasant ar y gaer a gododd Razo, "
        "cwnstabl Aberystwyth, iddo’i hun yn Ystrad Peithyll, ac yna troesant yn erbyn Aberystwyth ei hun.[[cite:pdn-lloyd-castle]] "
        "Hanes manwl croniclwr Llanbadarn am yr ymosodiad hwnnw yw’r rheswm y gellir dod o hyd i safle’r castell cyntaf "
        "heddiw.[[cite:pdn-lloyd-castle]]",
        "## Cofeb Wellington",
        "Dechreuwyd y golofn ar y copa yn 1853, yn fuan wedi marw Dug Wellington, a’i gorffen erbyn 1858. Casglodd y Cyrnol W. E. "
        "Richards o Fryneithin yr arian ati drwy danysgrifiad cyhoeddus. Fe’i codwyd o rwbel lleol ar sylfaen sgwâr ac mae’n "
        "meinhau wrth godi, ar ffurf magnel yn sefyll ar ei phen, 18 metr neu 59 troedfedd o uchder. Bwriadwyd i gerflun o’r Dug "
        "sefyll ar ei phen, ond ni chafodd ei wneud erioed. Heddiw mae’n adeilad rhestredig Gradd II.[[cite:pdn-coflein-wellington]]",
        "Mae ei huchder wedi’i gwneud yn darged i fellt. Yn haf 1997 chwythodd mellten gerrig o’i phen, a’i hatgyweirio â "
        "llechen a wnaed yn arbennig yn y chwarel ym Mlaenau Ffestiniog a’i hadfer yn llawn yn 1999. Fe’i trawyd eto dros y "
        "Nadolig yn 2023, a hedfanodd y Comisiwn Brenhinol ei ddrôn dros y pen i gofnodi’r difrod i Gyngor Sir "
        "Ceredigion.[[cite:pdn-coflein-wellington]]",
        "Erbyn dechrau’r ugeinfed ganrif roedd y gofeb wedi dod yn hoff dro o’r dref, ac mae’r sylfaen lechen wedi’i gorchuddio "
        "ag enwau, llythrennau a chalonnau a naddwyd dros fwy na 160 mlynedd. Pan ysgubodd tân rhedyn dros y gaer ddeheuol a’r "
        "llethrau uwchben y môr yn 1999, daeth â rhan o jwg ganoloesol i’r golwg, crochenwaith o’r ddeunawfed neu’r "
        "bedwaredd ganrif ar bymtheg, dau farblen, darn o getyn clai a chwecheiniog 1967, colledion bach cenedlaethau o "
        "gerddwyr a phobl yn cael picnic. Maent i’w gweld yn Amgueddfa Ceredigion.[[cite:pdn-coflein-wellington,pdn-coflein-fort]]",
        "## Pen Dinas Heddiw",
        "Saif y gaer uwchben Penparcau, ac mae’r llwybr i fyny o’r pentref yn dringo at yr isthmws ac ymlaen at y ddau gopa. "
        "O’r copa mae’r olygfa’n rhedeg ar draws yr harbwr a’r dref at Graig Glais, ar hyd arfordir Bae Ceredigion, ac i mewn i’r "
        "tir i fyny dyffrynnoedd y Rheidol a’r Ystwyth. Gellir olrhain y llwyfannau tai o gwmpas y porth deheuol a llinellau’r "
        "rhagfuriau ar y tir o hyd, ac mae’r Comisiwn Brenhinol wedi rhoi model o’r bryn ar-lein o’i arolwg drôn yn "
        "2023.[[cite:pdn-coflein-fort]]",
        "Y bobl a gododd Ben Dinas oedd Brythoniaid yr arfordir hwn, ffermwyr, gwehyddion a masnachwyr a allai godi porth mor "
        "uchel â thŷ a dod ag ambr o’r Baltig. Tyfodd eu caer dros ddwy ganrif a hanner a mwy, o glawdd rwbel ar y copa "
        "gogleddol i un o gaerau mawr Cymru. Rhoddodd oesoedd diweddarach stori sant i’r bryn, castell Normanaidd wrth ei droed "
        "a chofeb ar ei gopa, ond muriau’r Brythoniaid yw gwaith mwyaf y bryn o hyd, a’r rheswm gorau dros ei ddringo.",
        "-> town-aberystwyth.html | Aberystwyth: y dref o dan y bryn",
        "-> place-aberystwyth-castle.html | Castell Aberystwyth",
        "-> place-llanbadarn.html | Llanbadarn Fawr, eglwys Padarn ar draws y cwm",
        "-> place-carregsamson.html | Carreg Samson",
        "-> person-samson.html | Sant Samson",
        "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
