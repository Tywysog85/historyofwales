"""Sources for the twelve additions of 27 December 2026 (Ifan: "Yes do it"), one for each page that grew.

The words themselves are woven into the pages' own files; citation keys are shared across the site through src/cites.py,
so the new ones are kept together here. Every source was opened and read. Key prefix: mr-."""
from person_long_common import src

CITES = {}

_JOURNAL = "https://journals.library.wales/view/"
_WHR = ("Welsh History Review", "Cylchgrawn Hanes Cymru")

CITES["mr-wigmore-1281"] = src(
    "Remfry, Wigmore Castle", "Remfry, Castell Wigmor", "Wigmore Castle and the Mortimers",
    "Paul Martin Remfry, Castles99", "Paul Martin Remfry, Castles99",
    "In 1281 Roger Mortimer made a private treaty with Prince Llywelyn ap Gruffudd, whereby they agreed to support one another against all men except the king and his brother, Earl Edmund.",
    "Yn 1281 gwnaeth Roger Mortimer gytundeb preifat â’r Tywysog Llywelyn ap Gruffudd, i gefnogi ei gilydd yn erbyn pawb ond y brenin a’i frawd, yr Iarll Edmund.",
    "http://www.castles99.ukprint.com/Essays/England/Midlands/wigmore.html")

CITES["mr-pen20-1282"] = src(
    "Peniarth MS 20, 1282", "Llsgr. Peniarth 20, 1282", "Brut y Tywysogion, NLW Peniarth MS 20, page 292",
    "Welsh Prose 1300–1425, Cardiff University", "Rhyddiaith Gymraeg 1300–1425, Prifysgol Caerdydd",
    "The chronicle in its old Cymraeg. After the fight at the Menai bridge: ‘ac ena y gwnaethpwyd brat lliwelyn en e clochte en mangor y gan y wyr ef e hvn’; then Llywelyn left Dafydd to guard Gwynedd and went with his host to win Powys and Builth, as far as Llanganten.",
    "Y cronicl yn ei hen Gymraeg. Wedi’r ymladd wrth bont Menai: ‘ac ena y gwnaethpwyd brat lliwelyn en e clochte en mangor y gan y wyr ef e hvn’; yna gadawodd Llywelyn Ddafydd i warchod Gwynedd ac aeth â’i lu i ennill Powys a Buallt, hyd Langanten.",
    "http://www.rhyddiaithganoloesol.caerdydd.ac.uk/en/ms-page.php?ms=Pen20&page=292", lang=None)

CITES["mr-pen20-1331"] = src(
    "Peniarth MS 20, 1331", "Llsgr. Peniarth 20, 1331", "Brut y Tywysogion, NLW Peniarth MS 20, page 301",
    "Welsh Prose 1300–1425, Cardiff University", "Rhyddiaith Gymraeg 1300–1425, Prifysgol Caerdydd",
    "Among the good men of Wales who died in 1331: ‘Madawc ap llywelyn y gwr gorew erioed a vv y Maelor gymraec’, on the eve of the feast of the Apostle Matthias at the end of February, ‘ac y kladpwyd en y eglwys e hvn en gresford’.",
    "Ymhlith gwyrda Cymru a fu farw yn 1331: ‘Madawc ap llywelyn y gwr gorew erioed a vv y Maelor gymraec’, nos ŵyl yr Apostol Mathias ddiwedd Chwefror, ‘ac y kladpwyd en y eglwys e hvn en gresford’.",
    "http://www.rhyddiaithganoloesol.caerdydd.ac.uk/en/ms-page.php?ms=Pen20&page=301", lang=None)

CITES["mr-gresford-effigy"] = src(
    "Williams, Gresford’s monuments", "Williams, cofebion Gresffordd", "Gresford’s Medieval Monuments",
    "Professor Howard M. R. Williams, University of Chester, Archaeodeath, 4 March 2018", "Yr Athro Howard M. R. Williams, Prifysgol Caer, Archaeodeath, 4 Mawrth 2018",
    "Reads the inscription on the effigy, ‘HIC IACET MADOC AP LEWELIN AP GRIF…’, and describes it: head on two cushions, mail coif and hauberk, sword in its scabbard, and a lion rampant on surcoat and shield.",
    "Mae’n darllen yr arysgrif ar y ddelw, ‘HIC IACET MADOC AP LEWELIN AP GRIF…’, ac yn ei disgrifio: y pen ar ddwy glustog, penwisg a llurig o fael, cleddyf yn ei wain, a llew rhempant ar y wisg a’r darian.",
    "https://howardwilliamsblog.wordpress.com/2018/03/04/gresfords-medieval-monuments/")

CITES["mr-wynne-letters"] = src(
    "Wynne, History of Wales", "Wynne, History of Wales", "The History of Wales, pp. 311–313",
    "William Wynne (London, 1697); Internet Archive", "William Wynne (Llundain, 1697); Internet Archive",
    "Prints in Latin the letter of Gruffudd Llwyd to Edward Bruce, ‘most illustrious king of Ireland’, on behalf of the nobles of Wales, and Bruce’s answer.",
    "Mae’n argraffu yn Lladin lythyr Gruffudd Llwyd at Edward Bruce, ‘brenin tra enwog Iwerddon’, ar ran uchelwyr Cymru, ac ateb Bruce.",
    "https://archive.org/details/historyofwalesco00cara")

CITES["mr-smith-llwyd"] = src(
    _WHR[0], _WHR[1], "Edward II and the allegiance of Wales, pp. 155–156",
    "J. Beverley Smith, Welsh History Review 8 (1976); Welsh Journals, National Library of Wales", "J. Beverley Smith, Cylchgrawn Hanes Cymru 8 (1976); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Discusses the letters between Edward Bruce and Gruffudd Llwyd, proposals for an alliance to free both peoples from English oppression: their dates fit the time just before his imprisonment, and the injustices they name are borne out by the evidence of the years up to 1315.",
    "Mae’n trafod y llythyrau rhwng Edward Bruce a Gruffudd Llwyd, cynigion am gynghrair i ryddhau’r ddwy genedl o ormes Lloegr: mae eu dyddiad yn cyd-fynd â’r adeg yn union cyn ei garcharu, a’r camweddau a enwir ynddynt yn cael eu hategu gan dystiolaeth y blynyddoedd hyd 1315.",
    _JOURNAL + "1073091/1076525/167")

CITES["mr-smith-lleucu"] = src(
    _WHR[0], _WHR[1], "Edward II and the allegiance of Wales, p. 157",
    "J. Beverley Smith, Welsh History Review 8 (1976); Welsh Journals, National Library of Wales", "J. Beverley Smith, Cylchgrawn Hanes Cymru 8 (1976); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Lleucu, the widow of Llywelyn Bren, was among Despenser’s opponents in 1321 and the winter after; with her sons she came under the protection of the earl of Hereford, and she ended her days in his lordship of Brecon.",
    "Roedd Lleucu, gweddw Llywelyn Bren, ymhlith gwrthwynebwyr Despenser yn 1321 a’r gaeaf wedyn; daeth hi a’i meibion dan nawdd iarll Henffordd, a diweddodd ei dyddiau yn ei arglwyddiaeth yn Aberhonddu.",
    _JOURNAL + "1073091/1076525/168")

CITES["mr-soldier-glyndwr"] = src(
    "The Medieval Soldier", "The Medieval Soldier", "Soldier profile: Owain Glyn Dŵr",
    "The Soldier in Later Medieval England project, Universities of Reading and Southampton", "Prosiect The Soldier in Later Medieval England, Prifysgolion Reading a Southampton",
    "The muster roll of 1387 (National Archives E101/40/33) names ‘Oweyn Glyndouerdy’ as the eighth esquire in the earl of Arundel’s retinue at sea, with his brother Tudur and Goronwy ap Tudur; in 1388 he stands first of the esquires, but his name is crossed through, as he did not go.",
    "Mae rhestr fwstro 1387 (Archifau Gwladol E101/40/33) yn enwi ‘Oweyn Glyndouerdy’ yn wythfed ysgwïer yng ngosgordd iarll Arundel ar y môr, gyda’i frawd Tudur a Goronwy ap Tudur; yn 1388 ef yw’r cyntaf o’r ysgwieriaid, ond croeswyd ei enw allan, gan nad aeth.",
    "https://medievalsoldier.org/about/soldier-profiles/owain-glyn-dw/")

CITES["mr-gollheim"] = src(
    "Chronographia, 1298", "Chronographia, 1298", "Chronographia Regum Francorum, vol. 1, pp. 79–80",
    "Ed. H. Moranvillé (Paris: Société de l’histoire de France, 1891); Internet Archive", "Gol. H. Moranvillé (Paris: Société de l’histoire de France, 1891); Internet Archive",
    "The battle of 2 July 1298: the king of England had sent English and Welsh soldiers to the duke of Austria, and ‘a certain Welshman’ leapt up behind the king of Germany on his horse and threw him to the ground, where the duke of Brabant took him.",
    "Brwydr 2 Gorffennaf 1298: roedd brenin Lloegr wedi anfon milwyr o Loegr a Chymru at ddug Awstria, a llamodd ‘rhyw Gymro’ i fyny y tu ôl i frenin yr Almaen ar ei geffyl a’i daflu i’r llawr, lle y daliwyd ef gan ddug Brabant.",
    "https://archive.org/details/chronographiareg01mora")

CITES["mr-worcester-1295"] = src(
    "Annals of Worcester", "Blwyddnodau Caerwrangon", "Annales de Wigornia, in Annales Monastici, vol. 4, p. 519",
    "Ed. H. R. Luard (Rolls Series, 1869); Internet Archive", "Gol. H. R. Luard (Rolls Series, 1869); Internet Archive",
    "On 13 February the earl of Hereford, with other nobles and the men of the district, raised the siege of the Welsh around the castle of Abergavenny, and burnt their land.",
    "Ar 13 Chwefror cododd iarll Henffordd, gydag uchelwyr eraill a gwŷr yr ardal, warchae’r Cymry o amgylch castell y Fenni, a llosgi eu tir.",
    "https://archive.org/details/annalesmonastici04luar")

CITES["mr-morris-fortresses"] = src(
    "Morris, Welsh Wars", "Morris, Welsh Wars", "The Welsh Wars of Edward the First, p. 198",
    "J. E. Morris (Oxford: Clarendon Press, 1901); Internet Archive", "J. E. Morris (Rhydychen: Clarendon Press, 1901); Internet Archive",
    "‘Criccieth and Harlech, Dolwyddelan and Bere, were old Welsh fortresses, of which Harlech was largely rebuilt on the Edwardian model.’",
    "Mae’n rhoi Cricieth a Harlech, Dolwyddelan a’r Bere ymhlith yr hen gaerau Cymreig, ac yn dweud i Harlech gael ei hailgodi i raddau helaeth ar batrwm Edward.",
    "https://archive.org/details/welshwarsofedwar00morr")

CITES["mr-walker-bere"] = src(
    _WHR[0], _WHR[1], "William de Valence and the army of west Wales, 1282–1283, pp. 420–421",
    "R. F. Walker, Welsh History Review 18 (1996–97); Welsh Journals, National Library of Wales", "R. F. Walker, Cylchgrawn Hanes Cymru 18 (1996–97); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "From the records of the siege: on 22 April 1283 £80 was promised to the constable, Cynfrig ap Madog, and his garrison if they gave up Castell y Bere within a week; they received 80 marks, and he another £8 1s 5d for the bread, mead, wheat, oats and flour in the castle.",
    "O gofnodion y gwarchae: ar 22 Ebrill 1283 addawyd £80 i’r cwnstabl, Cynfrig ap Madog, a’i garsiwn os rhoddent Gastell y Bere i fyny o fewn wythnos; cawsant 80 marc, ac yntau £8 1s 5c arall am y bara, y medd, y gwenith, y ceirch a’r blawd yn y castell.",
    _JOURNAL + "1073091/1082967/446")

CITES["mr-griffiths-1284"] = src(
    _WHR[0], _WHR[1], "The revolt of Rhys ap Maredudd, 1287–88, p. 126",
    "Ralph A. Griffiths, Welsh History Review 3 (1966); Welsh Journals, National Library of Wales", "Ralph A. Griffiths, Cylchgrawn Hanes Cymru 3 (1966); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "In September and October 1284 Rhys bound a number of Welshmen to his service, taking their possessions as security for their loyalty.",
    "Ym Medi a Hydref 1284 rhwymodd Rhys nifer o Gymry i’w wasanaeth, gan gymryd eu heiddo yn warant am eu teyrngarwch.",
    _JOURNAL + "1073091/1074012/137")

CITES["mr-siddons-hywel"] = src(
    "Siddons, Welsh Equestrian Seals", "Siddons, Welsh Equestrian Seals", "Welsh Equestrian Seals, p. 306",
    "Michael Powell Siddons, National Library of Wales Journal 23 (1984); Welsh Journals, National Library of Wales", "Michael Powell Siddons, Cylchgrawn Llyfrgell Genedlaethol Cymru 23 (1984); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Hywel ap Cadwallon’s charter gives the brothers of Cwmhir land at Dolganeru and Gelliwir (British Library, Additional Charter 26727); its seal showed a rider in armour on a galloping horse.",
    "Mae siarter Hywel ap Cadwallon yn rhoi tir yn Nolganeru a Gelliwir i frodyr Cwm Hir (Llyfrgell Brydeinig, Additional Charter 26727); ar ei sêl roedd marchog arfog ar geffyl yn carlamu.",
    _JOURNAL + "1277425/1287142/99")

CITES["mr-remfry-cwmhir"] = src(
    "Radnorshire Society", "Cymdeithas Sir Faesyfed", "Cadwallon ap Madog Rex de Delvain, 1140–1179, pp. 23–24",
    "Paul Martin Remfry, Radnorshire Society Transactions 65 (1995); Welsh Journals, National Library of Wales", "Paul Martin Remfry, Trafodion Cymdeithas Sir Faesyfed 65 (1995); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "In December 1214 the gifts of Cadwallon, his son Hywel and his grandson Madog ap Maelgwn to Cwmhir were confirmed as the gift of Maredudd ap Maelgwn, then the leading lord of Maelienydd.",
    "Yn Rhagfyr 1214 cadarnhawyd rhoddion Cadwallon, ei fab Hywel a’i ŵyr Madog ap Maelgwn i Gwm Hir fel rhodd Maredudd ap Maelgwn, prif arglwydd Maelienydd ar y pryd.",
    _JOURNAL + "1191402/1197434/24")
