"""The fuller place pages, monuments of Wales, batch 41, part 97 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for two scheduled standing stones below the western end of Cefn Bryn in
Gower: Sampson's Jack (GM133) and the Standing Stone on Ty'r Coed Farm (GM151), both in the community of Llangennith,
Llanmadoc and Cheriton, as Cadw's addresses give it (the Ministry of Works list of 1961 named both under the old parish
of Llanrhidian Lower). Page id "sampsons-jack-and-the-standing-stones-of-west-gower", pinned at Sampson's Jack.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night41.md because Cadw and Coflein are blocked from the cloud) and
printed accounts read on the Internet Archive: 'Swansea Meeting.-Report', Archaeologia Cambrensis, fifth series,
vol. 3 (October 1886), pp. 334-337 (Wednesday 25 August 1886); The Builder, vol. 51 (14 August 1886), p. 225;
Samuel Lewis, A Topographical Dictionary of Wales (1834), vol. 1 'Cheriton' and vol. 2 'Llanrhidian'; S. Baring-Gould
and J. Fisher, The Lives of the British Saints, vol. 2 (1908), pp. 107-112 ('S. Cenydd'); Bertha Whitridge Smith,
Traveller's Tales (1912), p. 138; Ministry of Works, List of Ancient Monuments in England and Wales (HMSO, 1961),
preface and Glamorgan. Site keys reused: m80-lewis-llangenydd, m80-lewis-llanmadock, m80-lewis-reynoldston,
m80-cadw-greyhound, m80-cadw-burrymenhir, m51-cadw-cefnbryn, lp-maenceti-coflein.
Care taken: each Cadw date range is kept to its own stone (GM133 c. 2900-800 BC; GM151 c. 2400-1000 BC); Cadw's
"tallest of a group" stays Cadw's; the 1886 report's "Manselfield Farm" and The Builder's "Manselfold farm" are each
given in their own words; Lewis's Manselfold entrenchment and Cil Ifor are given as his, the builder of Cil Ifor as
what "was supposed"; the 1886 report's Maen Ceti traditions are told as the report tells them; the Life of Cenydd is
told from Baring-Gould and Fisher's summary of John of Tynemouth, without its parentage; no meaning is claimed for the
name Sampson's Jack; no stone is said to be aligned on anything.
Distances from lat/lon (Cadw: Sampson's Jack 51.60746,-4.20129; Ty'r Coed 51.60325,-4.20250; file 80: Lower Greyhound
stones 51.60630,-4.18831, Burry Menhir 51.58857,-4.21858; file 51: Cefn Bryn chamber 51.57811,-4.15514, Sweyne's Howe
51.58528,-4.28015; site places: Maen Ceti 51.594,-4.180; Weobley Castle 51.6128,-4.19928; Penrice Castle 51.5752,
-4.1708; Loughor Castle 51.66221,-4.07711; Swansea Castle 51.6203,-3.9418): Jack to Ty'r Coed 0.3 miles S (190,
about 520 yards); Jack to Weobley 0.4 NNE (13); Jack to Greyhound stones 0.6 E (98); Jack to Maen Ceti 1.3 SE (135);
Jack to Burry Menhir 1.5 SSW (210); Jack to Penrice Castle 2.6 SSE (150); Jack to Cefn Bryn chamber 2.8 SE (136);
Jack to Sweyne's Howe 3.7 WSW (246); Jack to Loughor Castle 6.5 NE (55); Jack to Swansea Castle 11.2 E (85);
Ty'r Coed to Maen Ceti 1.2 ESE (123); Ty'r Coed to Burry Menhir 1.2 SW (214); Ty'r Coed to Greyhound stones 0.6 ENE (71).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights (feet and inches only where an old writer gave them); the site speaks as "I" and never says how "I" feels;
no opening times or prices. New sources have the prefix m97-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_ACBY = ("The journal of the Cambrian Archaeological Association (scan on the Internet Archive)",
         "Cylchgrawn Cymdeithas Hynafiaethau Cymru (sgan ar yr Internet Archive)")
_LEWIS = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")

_SJ = "m97-cadw-sampsonsjack"
_TC = "m97-cadw-tyrcoed"
_AC = "m97-archcamb1886"
_BLD = "m97-builder1886"
_LLR = "m97-lewis-llanrhidian"
_LCH = "m97-lewis-cheriton"
_LBS = "m97-lbs-cenydd"
_BWS = "m97-smith1912"
_MOW = "m97-mow1961"
_LLG = "m80-lewis-llangenydd"
_LLM = "m80-lewis-llanmadock"
_LRE = "m80-lewis-reynoldston"
_GH = "m80-cadw-greyhound"
_BM = "m80-cadw-burrymenhir"
_CB = "m51-cadw-cefnbryn"
_MC = "lp-maenceti-coflein"
_ALL = _SJ + "," + _TC


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_SJ] = src(
    "Cadw: GM133", "Cadw: GM133", "Sampson’s Jack, Llangennith, Llanmadoc and Cheriton, scheduled monument GM133", *_CADW,
    "Cadw’s description: ‘The monument comprises the remains of a standing stone dating to the Bronze Age (c. 2900-800 BC). At 3.2m high, it is the tallest of a group of stones which are located below the western end of the Cefn Bryn ridge. The stone is a local quartz conglomerate with roughly vertical sides rising to a blunt top.’",
    "Disgrifiad Cadw: gweddillion maen hir o’r Oes Efydd (tua 2900–800 CC). Ac yntau’n 3.2 m o uchder, dyma’r talaf o grŵp o feini sydd islaw pen gorllewinol cefnen Cefn Bryn. Cyd-dyrfaen cwarts lleol yw’r maen, â’i ochrau bron yn fertigol yn codi at ben pŵl.",
    url=_AM + "131444-sampsons-jack-llangennith-llanmadoc-and-cheriton")
CITES[_TC] = src(
    "Cadw: GM151", "Cadw: GM151", "Standing Stone on Ty’r Coed Farm, Llangennith, Llanmadoc and Cheriton, scheduled monument GM151", *_CADW,
    "Cadw’s description: ‘The monument comprises the remains of a Bronze Age (c. 2400-1000 BC) standing stone. It is approximately 2.5m high and forms part of a group of stones which are located below the western end of the Cefn Bryn ridge. The stone is a local quartz conglomerate with roughly vertical sides rising to a blunt top.’",
    "Disgrifiad Cadw: gweddillion maen hir o’r Oes Efydd (tua 2400–1000 CC). Mae tua 2.5 m o uchder ac yn rhan o grŵp o feini sydd islaw pen gorllewinol cefnen Cefn Bryn. Cyd-dyrfaen cwarts lleol yw’r maen, â’i ochrau bron yn fertigol yn codi at ben pŵl.",
    url=_AM + "131642-standing-stone-on-tyr-coed-farm-llangennith-llanmadoc-and-cheriton")
CITES[_AC] = src(
    "Arch. Camb., 1886, pp. 334–337", "Arch. Camb., 1886, tt. 334–337",
    "‘Swansea Meeting.—Report’, Wednesday, August 25th, Archaeologia Cambrensis, fifth series, vol. 3 (October 1886), pp. 334–337",
    *_ACBY,
    "‘At 9.30 this morning, a large party, about one hundred in number, including several members of the Swansea Scientific Society, set out for North Gower. Passing through Sketty and over Fairwood Moor, a halt was made at Pen y crick Tumulus’. ‘On the village green are two curious upright stones; one of them a maen hir, which, after lying long on the ground, had been set up by the Vicar about forty years ago’. ‘After the ruins had been carefully examined, the Rev. J. D. Davies read a paper upon the history of the castle’. ‘The party then proceeded to inspect the maenhir on Manselfield Farm, known as “Samson’s Jack”; the material of which is old red sandstone conglomerate, or pudding-stone.’ ‘On the return journey, a section of the party ascended the hill of Cefn Bryn, to inspect the cromlech known as Arthur’s Stone.’",
    "Am 9.30 y bore hwn, cychwynnodd parti mawr, tua chant o bobl, gan gynnwys sawl aelod o Gymdeithas Wyddonol Abertawe, am Ogledd Gŵyr. Gan fynd drwy Sgeti a thros Waun Fairwood, arhoswyd wrth grug Pen y crick. Ar y lawnt yn y pentref mae dau faen unionsyth hynod; un ohonynt yn faen hir a osodwyd ar ei draed gan y ficer tua deugain mlynedd yn ôl, ar ôl gorwedd yn hir ar y ddaear. Wedi archwilio’r adfeilion yn ofalus, darllenodd y Parch. J. D. Davies bapur ar hanes y castell. Yna aeth y parti i weld y maen hir ar fferm Manselfield, a elwir ‘Samson’s Jack’; ei ddefnydd yw cyd-dyrfaen yr hen dywodfaen coch, neu garreg bwdin. Ar y daith yn ôl, dringodd rhan o’r parti fryn Cefn Bryn i weld y gromlech a elwir Maen Arthur.",
    url=_IA + "sim_archaeologia-cambrensis_1886-10_3_12")
CITES[_BLD] = src(
    "The Builder, 14 August 1886, p. 225", "The Builder, 14 Awst 1886, t. 225",
    "‘The Cambrian Archaeological Association’, The Builder, vol. 51, no. 2271 (14 August 1886), p. 225",
    "The Builder (scan on the Internet Archive)", "The Builder (sgan ar yr Internet Archive)",
    "‘The Cambrian Archæological Association, which meets at Swansea on August 23, is not likely to want interest during its five days’ wanderings’. ‘In North Gower are the castles of Webley and Llandymor, the famous cromlech of Arthurs Stone, dominating the country from the summit of Cefn Bryn, the churches of Llanrhidian and Llangenydd, the latter with a peculiar side tower and blocked Romanesque arch, the maenhir of Samson’s Jack on Manselfold farm, and the camp on Harding Down.’",
    "Nid yw Cymdeithas Hynafiaethau Cymru, sy’n cyfarfod yn Abertawe ar 23 Awst, yn debyg o fod yn brin o ddiddordeb yn ystod ei phum diwrnod o grwydro. Yng Ngogledd Gŵyr mae cestyll Weble a Landimôr, cromlech enwog Maen Arthur sy’n tra-arglwyddiaethu ar y wlad o gopa Cefn Bryn, eglwysi Llanrhidian a Llangynydd, a’r olaf â thŵr ar ei hochr a bwa Romanésg wedi’i gau, maen hir Samson’s Jack ar fferm Manselfold, a’r gwersyll ar Harding Down.",
    url=_IA + "sim_building-uk_1886-08-14_51_2271")
CITES[_LLR] = src(
    "Lewis, 1834, ‘Llanrhidian’", "Lewis, 1834, ‘Llanrhidian’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Llanrhidian, or Llanridian’",
    *_LEWIS,
    "‘consisting of a Higher and Lower division, which separately maintain their own poor, and containing 1445 inhabitants, of which number, 1033 are in the Higher, and 412 in the Lower, division.’ ‘The manufacture of woollen cloth is carried on, though upon a very confined scale, employing no more than from six to eight persons.’ ‘On Manselfold farm is a strong intrenchment in a very perfect state, which appears to have been thrown up to defend the passage of two valleys leading up to the castle.’ One entrenchment ‘occupies the summit of a lofty hill just above the village, and is supposed to have been thrown up by Ivor ab Cadivor … about the year 1110, during his wars with the English, from which circumstance it has obtained the name of Cil Ivor, or “Ivor’s Retreat.”’",
    "Rhaniad Uchaf ac Isaf, a gynhaliai eu tlodion ar wahân, â 1,445 o drigolion, 1,033 yn y rhaniad Uchaf a 412 yn yr Isaf. Gwneid brethyn gwlân, ond ar raddfa fach iawn, gan gyflogi dim mwy na chwech i wyth o bobl. Ar fferm Manselfold mae gwersyll cryf mewn cyflwr perffaith iawn, a godwyd, mae’n ymddangos, i amddiffyn y ffordd drwy ddau gwm sy’n arwain at y castell. Mae un gwersyll ar gopa bryn uchel yn union uwchben y pentref, a thybid iddo gael ei godi gan Ifor ap Cadifor tua’r flwyddyn 1110, yn ystod ei ryfeloedd â’r Saeson, ac felly y cafodd yr enw Cil Ifor, ‘encil Ifor’.",
    url=_IA + "topographicaldic12lewi")
CITES[_LCH] = src(
    "Lewis, 1834, ‘Cheriton’", "Lewis, 1834, ‘Cheriton’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Cheriton’ (Glamorgan)",
    *_LEWIS,
    "‘The village is agreeably situated near the confluence of the small river Burry with the Loughor, and is neat and of pleasing appearance.’ ‘The church, dedicated to St. Catwg, is a small but venerable edifice, consisting of a nave and chancel, between which rises a square embattled tower: the churchyard is bounded on one side by the Burry’.",
    "Mae’r pentref mewn lle dymunol ger cymer afon fach Burry a Llwchwr, ac mae’n daclus a dymunol yr olwg. Mae’r eglwys, a gysegrwyd i Sant Catwg, yn adeilad bach ond hybarch, â chorff a changell, a thŵr sgwâr â bylchfuriau yn codi rhyngddynt; mae afon Burry yn ffinio’r fynwent ar un ochr.",
    url=_IA + "topographicaldic11lewi")
CITES[_LBS] = src(
    "Baring-Gould and Fisher, Lives of the British Saints, vol. 2, pp. 107–112", "Baring-Gould a Fisher, Lives of the British Saints, cyf. 2, tt. 107–112",
    "S. Baring-Gould and John Fisher, The Lives of the British Saints, vol. 2 (London, 1908), ‘S. Cenydd (Keneth)’, pp. 107–112",
    "The Honourable Society of Cymmrodorion (scan on the Internet Archive)", "Anrhydeddus Gymdeithas y Cymmrodorion (sgan ar yr Internet Archive)",
    "John of Tynemouth, about 1320, found in Wales ‘a single exemplar of the Life of S. Keneth’; the child ‘was placed in an osier-woven cradle and launched on the stream’, was carried to the Llwchwr and out to sea, and cast up on ‘the isle of Inisweryn’, where seagulls made a bed for him; ‘an angel descended from heaven, bearing a brazen bell’; ‘he built himself a hut of woven osiers and roofed it with reeds’; ‘David, Teilo and Padarn were on their way, summoning the abbots and bishops of Wales to the Council of Llanddewi Brefi, and were hospitably received by Keneth’. ‘Llangenydd occurs in the Book of Llan Dâv as Lann Cinith’. Iolo MSS: ‘There is a church near, called Llanddewi … and that Cenydd erected a church called Llangennydd. A brother of his named Madog erected the church of Llanmadog’.",
    "Cafodd John o Tynemouth, tua 1320, un copi yn unig o Fuchedd Cenydd yng Nghymru; gosodwyd y plentyn mewn crud o wiail a’i ollwng ar y nant; fe’i cariwyd i Lwchwr ac allan i’r môr, a’i fwrw i’r lan ar ynys Inisweryn, lle gwnaeth gwylanod wely iddo; disgynnodd angel o’r nef yn dwyn cloch bres; adeiladodd gwt o wiail plethedig a’i doi â brwyn; roedd Dewi, Teilo a Phadarn ar eu ffordd yn galw abadau ac esgobion Cymru i Senedd Llanddewi Brefi, a chawsant groeso gan Genydd. Mae Llangynydd yn Llyfr Llandaf fel Lann Cinith. Llawysgrifau Iolo: mae eglwys gerllaw o’r enw Llanddewi … a chododd y Cenydd hwnnw eglwys o’r enw Llangennydd; cododd ei frawd Madog eglwys Llanmadog.",
    url=_IA + "livesofbritishsa02bariuoft")
CITES[_BWS] = src(
    "Smith, Traveller’s Tales, 1912, p. 138", "Smith, Traveller’s Tales, 1912, t. 138",
    "Bertha Whitridge Smith, Traveller’s Tales Told in Letters from Belgium, Germany, England, Scotland, France, and Spain (New York and London: G. P. Putnam’s Sons, 1912), p. 138",
    "Bertha Whitridge Smith (scan on the Internet Archive)", "Bertha Whitridge Smith (sgan ar yr Internet Archive)",
    "‘I walked a long distance one day to see one of the most famous of these monoliths, which stands half hidden by a hedge in a field in the parish of Llanridian and goes by the name of “Samson’s Jack,” and there are others near by, though not so large’.",
    "Cerddais bellter mawr un diwrnod i weld un o’r enwocaf o’r meini hyn, sy’n sefyll yn hanner cudd gan wrych mewn cae ym mhlwyf Llanrhidian ac a elwir ‘Samson’s Jack’, ac mae eraill gerllaw, er nad mor fawr.",
    url=_IA + "travellerstales00smitgoog")
CITES[_MOW] = src(
    "Ministry of Works, list of ancient monuments, 1961", "Y Weinyddiaeth Waith, rhestr henebion, 1961",
    "Ministry of Works, List of Ancient Monuments in England and Wales (London: HMSO, 1961), preface and ‘Glamorgan’",
    "The Ministry of Works (scan on the Internet Archive)", "Y Weinyddiaeth Waith (sgan ar yr Internet Archive)",
    "Preface: ‘By the terms of the Ancient Monuments Acts, 1913-53, the Minister of Works … is required to prepare and publish from time to time a list of monuments whose preservation is considered to be of national importance.’ ‘When a monument is included in such a list, the owner and occupier are required by the Acts not to demolish, remove, repair, alter or make additions to the monument without giving three months notice’. Glamorgan: ‘Llanrhidian Lower, Pen-y-Crug round barrow’; ‘Llanrhidian Lower, round cairn W. of Arthur’s Stone’; ‘Llanrhidian Lower, Samson’s Jack’; ‘Llanrhidian Lower, Tyr-coed standing stone’. Elsewhere in the list: ‘Llangeler, Coetan Samson burial chamber’; ‘Mathry, Carreg Samson burial chamber’.",
    "Rhagair: dan Ddeddfau Henebion 1913–53 rhaid i’r Gweinidog Gwaith baratoi a chyhoeddi o bryd i’w gilydd restr o henebion y bernir bod eu cadw o bwys cenedlaethol. Pan roddir heneb ar y rhestr, mae’r Deddfau’n gofyn i’r perchennog a’r deiliad beidio â’i dymchwel, ei symud, ei thrwsio, ei newid nac ychwanegu ati heb roi tri mis o rybudd. Morgannwg: Llanrhidian Isaf, crug crwn Pen-y-Crug; Llanrhidian Isaf, carnedd gron i’r gorllewin o Faen Arthur; Llanrhidian Isaf, Samson’s Jack; Llanrhidian Isaf, maen hir Tyr-coed. Mewn mannau eraill ar y rhestr: Llangeler, siambr gladdu Coetan Samson; Mathri, siambr gladdu Carreg Samson.",
    url=_IA + "in.ernet.dli.2015.129542")


LONG["sampsons-jack-and-the-standing-stones-of-west-gower"] = _page([
    ("Below the western end of Cefn Bryn, the long ridge at the heart of Gower, two tall stones of the Bronze Age stand, and this page tells them together. The taller is Sampson’s Jack, 3.2 metres high; 0.3 miles to its south stands the stone on Ty’r Coed Farm, about 2.5 metres high. Both are of the same local rock, a quartz conglomerate, and Cadw, which protects them both by law, describes them in the same words: stones with roughly vertical sides rising to a blunt top.[[cite:" + _ALL + "]]",
     "Islaw pen gorllewinol Cefn Bryn, y gefnen hir yng nghanol Gŵyr, mae dau faen tal o’r Oes Efydd yn sefyll, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Y talaf yw Sampson’s Jack, 3.2 metr o uchder; 0.3 milltir i’r de ohono saif y maen ar fferm Tŷ’r Coed, tua 2.5 metr o uchder. Mae’r ddau o’r un graig leol, cyd-dyrfaen cwarts, ac mae Cadw, sy’n gwarchod y ddau dan y gyfraith, yn eu disgrifio yn yr un geiriau: meini â’u hochrau bron yn fertigol yn codi at ben pŵl.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the two are short, so I tell them with the country round them as the printed sources describe it: Samuel Lewis, whose Topographical Dictionary of Wales went through the parishes of Gower in 1834; the report of the Cambrian Archaeological Association, whose members came to see Samson’s Jack on 25 August 1886; The Builder, which named the stone among the sights of North Gower that month; Bertha Whitridge Smith, a traveller whose letters were printed in New York and London in 1912; Baring-Gould and Fisher’s Lives of the British Saints, for Saint Cenydd of Llangennith; and the Ministry of Works list of 1961, which named both stones among the monuments of national importance.[[cite:" + _LLR + "," + _AC + "," + _BLD + "," + _BWS + "," + _LBS + "," + _MOW + "]]",
     "Mae cofnodion Cadw am y ddau yn fyr, felly rwy’n eu hadrodd gyda’r wlad o’u cwmpas fel y’i disgrifir yn y ffynonellau printiedig: Samuel Lewis, yr aeth ei Topographical Dictionary of Wales drwy blwyfi Gŵyr yn 1834; adroddiad Cymdeithas Hynafiaethau Cymru, y daeth ei haelodau i weld Samson’s Jack ar 25 Awst 1886; The Builder, a enwodd y maen ymhlith rhyfeddodau Gogledd Gŵyr y mis hwnnw; Bertha Whitridge Smith, teithwraig yr argraffwyd ei llythyrau yn Efrog Newydd a Llundain yn 1912; Lives of the British Saints Baring-Gould a Fisher, am Sant Cenydd o Langynydd; a rhestr y Weinyddiaeth Waith yn 1961, a enwodd y ddau faen ymhlith yr henebion o bwys cenedlaethol.[[cite:" + _LLR + "," + _AC + "," + _BLD + "," + _BWS + "," + _LBS + "," + _MOW + "]]"),
    ("|| Kind | Two standing stones[[cite:" + _ALL + "]]",
     "|| Math | Dau faen hir[[cite:" + _ALL + "]]"),
    ("|| Monuments | Sampson’s Jack (GM133); Standing Stone on Ty’r Coed Farm (GM151)[[cite:" + _ALL + "]]",
     "|| Henebion | Sampson’s Jack (GM133); Maen hir ar fferm Tŷ’r Coed (GM151)[[cite:" + _ALL + "]]"),
    ("|| Where | The community of Llangennith, Llanmadoc and Cheriton, as Cadw gives it; below the western end of Cefn Bryn, 0.3 miles apart[[cite:" + _ALL + "]]",
     "|| Ble | Cymuned Llangynydd, Llanmadog a Cheriton, fel y mae Cadw yn ei rhoi; islaw pen gorllewinol Cefn Bryn, 0.3 milltir oddi wrth ei gilydd[[cite:" + _ALL + "]]"),
    ("|| Date | Bronze Age: Sampson’s Jack c. 2900–800 BC, Ty’r Coed c. 2400–1000 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | Yr Oes Efydd: Sampson’s Jack tua 2900–800 CC, Tŷ’r Coed tua 2400–1000 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Height | Sampson’s Jack 3.2 m; Ty’r Coed about 2.5 m[[cite:" + _ALL + "]]",
     "|| Uchder | Sampson’s Jack 3.2 m; Tŷ’r Coed tua 2.5 m[[cite:" + _ALL + "]]"),
    ("|| Rock | Local quartz conglomerate[[cite:" + _ALL + "]]",
     "|| Craig | Cyd-dyrfaen cwarts lleol[[cite:" + _ALL + "]]"),
    ("|| Evidence | Archaeology: Cadw’s field records; recorded by the Cambrian Archaeological Association, 1886[[cite:" + _ALL + "," + _AC + "]]",
     "|| Tystiolaeth | Archaeoleg: cofnodion maes Cadw; cofnodwyd gan Gymdeithas Hynafiaethau Cymru, 1886[[cite:" + _ALL + "," + _AC + "]]"),
    ("## Where Do the Stones Stand?",
     "## Ble Mae’r Meini’n Sefyll?"),
    ("Cefn Bryn runs east and west across the middle of the peninsula. Lewis, writing of Reynoldston under its southern slope, called it ‘the mountainous ridge called Cevn y Bryn, from the summit of which a most extensive and magnificent view is obtained’, and from it, he wrote, the river Burry ‘forms a conspicuous and interesting object, with the town of Llanelly on the opposite bank’. The two stones stand below the western end of that ridge.[[cite:" + _LRE + "," + _ALL + "]]",
     "Mae Cefn Bryn yn rhedeg o’r dwyrain i’r gorllewin ar draws canol y penrhyn. Wrth ysgrifennu am Reynoldston dan ei lethr deheuol, galwodd Lewis ef yn ‘gefnen fynyddig a elwir Cefn y Bryn’, ac o’i chopa, meddai, ceir golygfa eang a godidog, ac mae afon Burry yn amlwg oddi yno, a thref Llanelli ar y lan gyferbyn. Saif y ddau faen islaw pen gorllewinol y gefnen honno.[[cite:" + _LRE + "," + _ALL + "]]"),
    ("Measured from the coordinates of the records, Weobley Castle stands 0.4 miles north-north-east of Sampson’s Jack, and the two stones by the Lower Greyhound Inn, of the same quartz conglomerate, 0.6 miles to its east. Maen Ceti, Arthur’s Stone, on the ridge of Cefn Bryn, is 1.3 miles to the south-east, and the Burry Menhir 1.5 miles to the south-south-west. From the Ty’r Coed stone, Maen Ceti is 1.2 miles to the east-south-east and the Burry Menhir 1.2 miles to the south-west. Swansea Castle is 11.2 miles to the east.[[cite:" + _ALL + "," + _GH + "," + _BM + "," + _MC + "]]",
     "O’u mesur o gyfesurynnau’r cofnodion, saif Castell Weble 0.4 milltir i’r gogledd-gogledd-ddwyrain o Sampson’s Jack, a’r ddau faen ger y Lower Greyhound, o’r un cyd-dyrfaen cwarts, 0.6 milltir i’r dwyrain ohono. Mae Maen Ceti, Maen Arthur, ar gefnen Cefn Bryn, 1.3 milltir i’r de-ddwyrain, a Maen Hir Burry 1.5 milltir i’r de-dde-orllewin. O faen Tŷ’r Coed, mae Maen Ceti 1.2 milltir i’r dwyrain-de-ddwyrain a Maen Hir Burry 1.2 milltir i’r de-orllewin. Mae Castell Abertawe 11.2 milltir i’r dwyrain.[[cite:" + _ALL + "," + _GH + "," + _BM + "," + _MC + "]]"),
    ("Cadw places both stones in the community of Llangennith, Llanmadoc and Cheriton, the name of the modern community. The older lists put them in the parish of Llanrhidian, in its Lower division: the Ministry of Works list of 1961 has ‘Llanrhidian Lower, Samson’s Jack’ and ‘Llanrhidian Lower, Tyr-coed standing stone’ one after the other, and Bertha Whitridge Smith wrote in 1912 of a field ‘in the parish of Llanridian’.[[cite:" + _ALL + "," + _MOW + "," + _BWS + "]]",
     "Mae Cadw yn gosod y ddau faen yng nghymuned Llangynydd, Llanmadog a Cheriton, enw’r gymuned fodern. Mae’r rhestrau hŷn yn eu rhoi ym mhlwyf Llanrhidian, yn ei raniad Isaf: mae rhestr y Weinyddiaeth Waith yn 1961 yn rhoi ‘Llanrhidian Isaf, Samson’s Jack’ a ‘Llanrhidian Isaf, maen hir Tyr-coed’ y naill ar ôl y llall, ac ysgrifennodd Bertha Whitridge Smith yn 1912 am gae ym mhlwyf Llanrhidian.[[cite:" + _ALL + "," + _MOW + "," + _BWS + "]]"),
    ("## What Is Sampson’s Jack?",
     "## Beth yw Sampson’s Jack?"),
    ("Cadw’s record is short and exact. Sampson’s Jack is ‘the remains of a standing stone dating to the Bronze Age (c. 2900-800 BC)’. It is 3.2 metres high, and Cadw calls it ‘the tallest of a group of stones which are located below the western end of the Cefn Bryn ridge’. Its rock is ‘a local quartz conglomerate with roughly vertical sides rising to a blunt top’.[[cite:" + _SJ + "]]",
     "Mae cofnod Cadw yn fyr ac yn fanwl. Gweddillion maen hir o’r Oes Efydd (tua 2900–800 CC) yw Sampson’s Jack. Mae’n 3.2 metr o uchder, ac mae Cadw yn ei alw’n dalaf o grŵp o feini sydd islaw pen gorllewinol cefnen Cefn Bryn. Ei graig yw cyd-dyrfaen cwarts lleol, â’i ochrau bron yn fertigol yn codi at ben pŵl.[[cite:" + _SJ + "]]"),
    ("The members of the Cambrian Archaeological Association named the same rock in the words of their own day. Their report of 1886 called the stone’s material ‘old red sandstone conglomerate, or pudding-stone’, and in the same paragraph gave the capstone of Arthur’s Stone on Cefn Bryn as ‘of the old red sandstone conglomerate of the district’. Lewis had used the same country word for the rock of Arthur’s Stone in 1834, ‘the common pudding-stone, or millstone grit, of the country’. Pudding-stone is a rock of pebbles set in a bed of finer stone, and the raisers of Sampson’s Jack took it from the country round them.[[cite:" + _AC + "," + _LLR + "," + _SJ + "]]",
     "Enwodd aelodau Cymdeithas Hynafiaethau Cymru yr un graig yng ngeiriau eu hoes eu hunain. Galwodd eu hadroddiad yn 1886 ddefnydd y maen yn ‘gyd-dyrfaen yr hen dywodfaen coch, neu garreg bwdin’, ac yn yr un paragraff dywedodd fod maen capan Maen Arthur ar Gefn Bryn o gyd-dyrfaen yr hen dywodfaen coch sydd yn yr ardal. Roedd Lewis wedi defnyddio’r un gair gwlad am graig Maen Arthur yn 1834: carreg bwdin gyffredin, neu grut melinfaen, y wlad. Craig o gerrig mân wedi’u gosod mewn gwely o garreg feinach yw carreg bwdin, a chymerodd codwyr Sampson’s Jack hi o’r wlad o’u cwmpas.[[cite:" + _AC + "," + _LLR + "," + _SJ + "]]"),
    ("Bertha Whitridge Smith, whose letters were printed in 1912, gave the stone’s setting in her own words. ‘I walked a long distance one day’, she wrote, ‘to see one of the most famous of these monoliths, which stands half hidden by a hedge in a field in the parish of Llanridian and goes by the name of “Samson’s Jack,” and there are others near by, though not so large’. Her ‘others near by’ are the same group that Cadw now records below the western end of Cefn Bryn.[[cite:" + _BWS + "," + _ALL + "]]",
     "Rhoddodd Bertha Whitridge Smith, yr argraffwyd ei llythyrau yn 1912, leoliad y maen yn ei geiriau ei hun. Yn ei geiriau hi, cerddodd bellter mawr un diwrnod i weld un o’r enwocaf o’r meini hyn, sy’n sefyll yn hanner cudd gan wrych mewn cae ym mhlwyf Llanrhidian ac a elwir ‘Samson’s Jack’, ac mae eraill gerllaw, er nad mor fawr. Ei ‘heraill gerllaw’ hi yw’r un grŵp y mae Cadw yn ei gofnodi heddiw islaw pen gorllewinol Cefn Bryn.[[cite:" + _BWS + "," + _ALL + "]]"),
    ("## The Stone on Ty’r Coed Farm",
     "## Y Maen ar Fferm Tŷ’r Coed"),
    ("The second stone stands 0.3 miles south of Sampson’s Jack, about 520 yards, on the farm of Ty’r Coed, a Cymraeg (Welsh) name that means ‘the house of the wood’. Cadw records ‘the remains of a Bronze Age (c. 2400-1000 BC) standing stone’, ‘approximately 2.5m high’, which ‘forms part of a group of stones which are located below the western end of the Cefn Bryn ridge’.[[cite:" + _TC + "]]",
     "Saif yr ail faen 0.3 milltir i’r de o Sampson’s Jack, tua 520 llath, ar fferm Tŷ’r Coed. Mae Cadw yn cofnodi gweddillion maen hir o’r Oes Efydd (tua 2400–1000 CC), tua 2.5 metr o uchder, sy’n rhan o grŵp o feini islaw pen gorllewinol cefnen Cefn Bryn.[[cite:" + _TC + "]]"),
    ("Its rock and its shape are those of its taller neighbour. Cadw gives the same words for both: ‘a local quartz conglomerate with roughly vertical sides rising to a blunt top’. The two records give the Bronze Age in two spans, c. 2900–800 BC for Sampson’s Jack and c. 2400–1000 BC for Ty’r Coed, and I keep each to its own stone.[[cite:" + _ALL + "]]",
     "Craig a siâp ei gymydog talach sydd iddo. Mae Cadw yn rhoi’r un geiriau i’r ddau: cyd-dyrfaen cwarts lleol, â’i ochrau bron yn fertigol yn codi at ben pŵl. Mae’r ddau gofnod yn rhoi’r Oes Efydd mewn dau gyfnod, tua 2900–800 CC i Sampson’s Jack a thua 2400–1000 CC i Dŷ’r Coed, ac rwy’n cadw pob un at ei faen ei hun.[[cite:" + _ALL + "]]"),
    ("The Ministry of Works listed it in 1961 as the ‘Tyr-coed standing stone’, straight after Samson’s Jack. The same entry for Glamorgan named, in the same old parish of Llanrhidian Lower, Arthur’s Stone on Cefn Bryn, the Greyhound Inn standing stones, the round barrow of Pen-y-Crug and a round cairn west of Arthur’s Stone: the old monuments of this one corner of Gower, set down together.[[cite:" + _MOW + "]]",
     "Rhestrodd y Weinyddiaeth Waith ef yn 1961 fel ‘maen hir Tyr-coed’, yn syth ar ôl Samson’s Jack. Enwodd yr un rhan o’r rhestr dan Forgannwg, yn yr un hen blwyf, Llanrhidian Isaf, Faen Arthur ar Gefn Bryn, meini hirion y Greyhound Inn, grug crwn Pen-y-Crug a charnedd gron i’r gorllewin o Faen Arthur: henebion un gornel hon o Ŵyr, wedi’u gosod i lawr gyda’i gilydd.[[cite:" + _MOW + "]]"),
    ("## The Name of Sampson’s Jack",
     "## Enw Sampson’s Jack"),
    ("The name comes down in two spellings. Cadw writes Sampson’s Jack; the report of 1886, The Builder of the same year, Bertha Whitridge Smith in 1912 and the Ministry of Works in 1961 all wrote Samson’s Jack. The 1886 report called it ‘the maenhir … known as “Samson’s Jack”’, putting beside the English name the Cymraeg words maen hir, ‘long stone’, the Cymraeg name for a standing stone.[[cite:" + _SJ + "," + _AC + "," + _BLD + "," + _BWS + "," + _MOW + "]]",
     "Daw’r enw i lawr mewn dau sillafiad. Mae Cadw yn ysgrifennu Sampson’s Jack; ysgrifennodd adroddiad 1886, The Builder yr un flwyddyn, Bertha Whitridge Smith yn 1912 a’r Weinyddiaeth Waith yn 1961 Samson’s Jack. Galwodd adroddiad 1886 ef yn ‘maenhir … a elwir “Samson’s Jack”’, gan osod wrth ymyl yr enw Saesneg y geiriau Cymraeg maen hir, yr enw Cymraeg ar faen unionsyth.[[cite:" + _SJ + "," + _AC + "," + _BLD + "," + _BWS + "," + _MOW + "]]"),
    ("Samson’s name is given to great stones elsewhere in Wales. The same Ministry list of 1961 that named Samson’s Jack named ‘Carreg Samson burial chamber’ at Mathry in Pembrokeshire and ‘Coetan Samson burial chamber’ at Llangeler in Carmarthenshire. The printed sources I have read give no story for the Gower name, and I give none.[[cite:" + _MOW + "]]",
     "Rhoddir enw Samson i feini mawr mewn mannau eraill yng Nghymru. Enwodd yr un rhestr gan y Weinyddiaeth Waith yn 1961 a enwodd Samson’s Jack ‘siambr gladdu Carreg Samson’ ym Mathri yn Sir Benfro a ‘siambr gladdu Coetan Samson’ yn Llangeler yn Sir Gaerfyrddin. Nid yw’r ffynonellau printiedig a ddarllenais yn rhoi stori i’r enw yng Ngŵyr, ac nid wyf yn rhoi un.[[cite:" + _MOW + "]]"),
    ("The 1886 report set the stone on ‘Manselfield Farm’; The Builder, announcing the same visit that August, set it ‘on Manselfold farm’. Manselfold is a farm of Llanrhidian that Lewis named in 1834, and I give both papers in their own words.[[cite:" + _AC + "," + _BLD + "," + _LLR + "]]",
     "Gosododd adroddiad 1886 y maen ar fferm ‘Manselfield’; gosododd The Builder, wrth gyhoeddi’r un ymweliad y mis Awst hwnnw, ef ar fferm ‘Manselfold’. Fferm yn Llanrhidian yw Manselfold a enwodd Lewis yn 1834, ac rwy’n rhoi’r ddau bapur yn eu geiriau eu hunain.[[cite:" + _AC + "," + _BLD + "," + _LLR + "]]"),
    ("## Llanrhidian, Manselfold and Weobley",
     "## Llanrhidian, Manselfold a Weble"),
    ("Lewis described Llanrhidian in 1834 as a parish ‘consisting of a Higher and Lower division, which separately maintain their own poor’, with 1,445 people, ‘1033 are in the Higher, and 412 in the Lower, division’. Woollen cloth was made in the parish, ‘though upon a very confined scale, employing no more than from six to eight persons’.[[cite:" + _LLR + "]]",
     "Disgrifiodd Lewis Lanrhidian yn 1834 fel plwyf mewn rhaniad Uchaf ac Isaf a gynhaliai eu tlodion ar wahân, â 1,445 o bobl, 1,033 yn y rhaniad Uchaf a 412 yn yr Isaf. Gwneid brethyn gwlân yn y plwyf, ond ar raddfa fach iawn, gan gyflogi dim mwy na chwech i wyth o bobl.[[cite:" + _LLR + "]]"),
    ("Near the stones stood the defences of later lords. ‘On Manselfold farm’, Lewis wrote, ‘is a strong intrenchment in a very perfect state, which appears to have been thrown up to defend the passage of two valleys leading up to the castle.’ The castle was Weobley, whose ruins, he noted, occupied ‘an eminence commanding the navigable river Burry’. Of another camp, on ‘the summit of a lofty hill just above the village’, he recorded that it was supposed to have been raised by Ifor ap Cadifor about the year 1110, ‘during his wars with the English, from which circumstance it has obtained the name of Cil Ivor, or “Ivor’s Retreat.”’[[cite:" + _LLR + "]]",
     "Ger y meini safai amddiffynfeydd arglwyddi diweddarach. Ar fferm Manselfold, ysgrifennodd Lewis, mae gwersyll cryf mewn cyflwr perffaith iawn, a godwyd, mae’n ymddangos, i amddiffyn y ffordd drwy ddau gwm sy’n arwain at y castell. Weble oedd y castell, y nododd Lewis fod ei adfeilion ar fryncyn uwchlaw afon fordwyol Burry. Am wersyll arall, ar gopa bryn uchel yn union uwchben y pentref, cofnododd y tybid iddo gael ei godi gan Ifor ap Cadifor tua’r flwyddyn 1110, yn ystod ei ryfeloedd â’r Saeson, ac felly y cafodd yr enw Cil Ifor, ‘encil Ifor’.[[cite:" + _LLR + "]]"),
    ("So the country of Sampson’s Jack holds the long story of Wales in a few square miles: the stones of the Bronze Age, the great tomb of Maen Ceti above them, the camp that keeps the name of Ifor ap Cadifor, and the castle of Weobley on its height above the marsh.[[cite:" + _ALL + "," + _MC + "," + _LLR + "]]",
     "Felly mae gwlad Sampson’s Jack yn dal hanes hir Cymru mewn ychydig filltiroedd sgwâr: meini’r Oes Efydd, siambr fawr Maen Ceti uwch eu pennau, y gwersyll sy’n cadw enw Ifor ap Cadifor, a chastell Weble ar ei fryncyn uwchben y gors.[[cite:" + _ALL + "," + _MC + "," + _LLR + "]]"),
    ("## The Cambrians Come to Samson’s Jack, 1886",
     "## Y Cambriaid yn Dod at Samson’s Jack, 1886"),
    ("In August 1886 the Cambrian Archaeological Association held its yearly meeting at Swansea. The Builder told its readers beforehand that the Association, ‘which meets at Swansea on August 23, is not likely to want interest during its five days’ wanderings’, and listed among the sights of North Gower ‘the maenhir of Samson’s Jack on Manselfold farm’ beside the castles of Weobley and Landimore, Arthur’s Stone and the churches of Llanrhidian and Llangennith.[[cite:" + _BLD + "]]",
     "Yn Awst 1886 cynhaliodd Cymdeithas Hynafiaethau Cymru ei chyfarfod blynyddol yn Abertawe. Dywedodd The Builder wrth ei ddarllenwyr ymlaen llaw nad oedd y Gymdeithas, a oedd yn cyfarfod yn Abertawe ar 23 Awst, yn debyg o fod yn brin o ddiddordeb yn ystod ei phum diwrnod o grwydro, a rhestrodd ymhlith rhyfeddodau Gogledd Gŵyr faen hir Samson’s Jack ar fferm Manselfold, wrth ymyl cestyll Weble a Landimôr, Maen Arthur ac eglwysi Llanrhidian a Llangynydd.[[cite:" + _BLD + "]]"),
    ("The report of the day, Wednesday 25 August, tells the journey. ‘At 9.30 this morning, a large party, about one hundred in number, including several members of the Swansea Scientific Society, set out for North Gower.’ They went through Sketty and over Fairwood Moor and halted at the tumulus of Pen y crick, where the Rev. J. D. Davies, ‘the historian of West Gower’, read a paper to show, from the Book of Llandaff, that an ancient British church called Llan Pencrug once stood at or near the spot.[[cite:" + _AC + "]]",
     "Mae adroddiad y diwrnod, dydd Mercher 25 Awst, yn adrodd y daith. Am 9.30 y bore, cychwynnodd parti mawr, tua chant o bobl, gan gynnwys sawl aelod o Gymdeithas Wyddonol Abertawe, am Ogledd Gŵyr. Aethant drwy Sgeti a thros Waun Fairwood ac aros wrth grug Pen y crick, lle darllenodd y Parch. J. D. Davies, hanesydd Gorllewin Gŵyr, bapur i ddangos, ar sail Llyfr Llandaf, fod hen eglwys Frythonig o’r enw Llan Pencrug wedi sefyll yn y fan honno neu gerllaw.[[cite:" + _AC + "]]"),
    ("At Llanrhidian the party saw a standing stone of the village itself. ‘On the village green are two curious upright stones’, the report says, ‘one of them a maen hir, which, after lying long on the ground, had been set up by the Vicar about forty years ago’; the other had been used within memory as the village pillory. From the church they went on to Weobley Castle, where Davies read a paper on the history of the castle and some of its owners.[[cite:" + _AC + "]]",
     "Yn Llanrhidian gwelodd y parti faen hir y pentref ei hun. Ar y lawnt yn y pentref, medd yr adroddiad, mae dau faen unionsyth hynod, un ohonynt yn faen hir a osodwyd ar ei draed gan y ficer tua deugain mlynedd yn ôl, ar ôl gorwedd yn hir ar y ddaear; defnyddiwyd y llall o fewn cof fel rhigod y pentref. O’r eglwys aethant ymlaen i Gastell Weble, lle darllenodd Davies bapur ar hanes y castell a rhai o’i berchnogion.[[cite:" + _AC + "]]"),
    ("Then came the stone. ‘The party then proceeded to inspect the maenhir on Manselfield Farm, known as “Samson’s Jack”; the material of which is old red sandstone conglomerate, or pudding-stone.’ On the way back, the report goes on, ‘a section of the party ascended the hill of Cefn Bryn, to inspect the cromlech known as Arthur’s Stone’, and went on through Penrice to Penrice Castle.[[cite:" + _AC + "]]",
     "Yna daeth y maen. Aeth y parti wedyn i weld y maen hir ar fferm Manselfield, a elwir ‘Samson’s Jack’; ei ddefnydd yw cyd-dyrfaen yr hen dywodfaen coch, neu garreg bwdin. Ar y daith yn ôl, medd yr adroddiad, dringodd rhan o’r parti fryn Cefn Bryn i weld y gromlech a elwir Maen Arthur, ac aethant ymlaen drwy Ben-rhys i Gastell Pen-rhys.[[cite:" + _AC + "]]"),
    ("## Cefn Bryn and Maen Ceti",
     "## Cefn Bryn a Maen Ceti"),
    ("The report gave the great tomb above the stones in full. ‘The huge capstone, of the old red sandstone conglomerate of the district, is now 13 feet in length by 6 feet 6 inches broad, and 7 feet in thickness, and it weighs about 25 tons’; it was ‘originally sustained by eight uprights, but is now held up by four’. It told the two traditions of the stone: King Arthur, at Llanelli, threw a pebble from his shoe out to Cefn Bryn, and Saint David struck off the broken piece with his sword.[[cite:" + _AC + "]]",
     "Rhoddodd yr adroddiad y siambr fawr uwchben y meini yn llawn. Mae’r maen capan anferth, o gyd-dyrfaen yr hen dywodfaen coch sydd yn yr ardal, yn awr yn 13 troedfedd o hyd, 6 troedfedd 6 modfedd o led a 7 troedfedd o drwch, ac mae’n pwyso tua 25 tunnell; fe’i cynhelid yn wreiddiol gan wyth maen unionsyth, ond pedwar sy’n ei ddal yn awr. Adroddodd ddau draddodiad y maen: taflodd y Brenin Arthur, yn Llanelli, garreg fach o’i esgid allan i Gefn Bryn, a thrawodd Dewi Sant y darn toredig ymaith â’i gleddyf.[[cite:" + _AC + "]]"),
    ("‘Under the name of “Maen Ketti”’, the report went on, ‘it is alluded to in the Triads as one of “the three mighty achievements of the Isle of Britain”’, and from it came the saying for any huge weight, ‘mal llwyth maen keti’, like the load of Maen Ceti. Coflein gives the same triad, the raising of the stone among the ‘three mighty achievements of the isle of Britain’. The stones of Ty’r Coed and Sampson’s Jack stand 1.2 and 1.3 miles from it, in the fields below the ridge.[[cite:" + _AC + "," + _MC + "," + _ALL + "]]",
     "Dan yr enw ‘Maen Ketti’, aeth yr adroddiad yn ei flaen, cyfeirir ato yn y Trioedd fel un o ‘dair gorchest ynys Prydain’, ac ohono y daeth y dywediad am unrhyw bwysau anferth, ‘mal llwyth maen keti’. Mae Coflein yn rhoi’r un triawd, codi’r maen ymhlith tair gorchest ynys Prydain. Saif meini Tŷ’r Coed a Sampson’s Jack 1.2 ac 1.3 milltir ohono, yn y caeau islaw’r gefnen.[[cite:" + _AC + "," + _MC + "," + _ALL + "]]"),
    ("Saint David’s sword brings in the churches near the ridge. The Iolo Manuscripts, as Baring-Gould and Fisher give them, say of Maen Ceti: ‘There is a church near, called Llanddewi, where they say the Saint was confessor, before he was consecrated bishop’, and that when he became a bishop ‘he placed a man named Cenydd ab Aneurin ab y Caw in his stead at Llanddewi, and that Cenydd erected a church called Llangennydd. A brother of his named Madog erected the church of Llanmadog’. Those two churches give their names to the community of the stones.[[cite:" + _LBS + "," + _ALL + "]]",
     "Mae cleddyf Dewi Sant yn dod ag eglwysi ger y gefnen i mewn. Dywed Llawysgrifau Iolo, fel y’u rhydd Baring-Gould a Fisher, am Faen Ceti: mae eglwys gerllaw o’r enw Llanddewi, lle dywedant i’r Sant fod yn gyffeswr cyn ei gysegru’n esgob; a phan ddaeth yn esgob gosododd ŵr o’r enw Cenydd ab Aneurin ab y Caw yn ei le yn Llanddewi, a chododd y Cenydd hwnnw eglwys o’r enw Llangennydd; cododd ei frawd Madog eglwys Llanmadog. Mae’r ddwy eglwys honno’n rhoi eu henwau i gymuned y meini.[[cite:" + _LBS + "," + _ALL + "]]"),
    ("## Saint Cenydd of Llangennith",
     "## Sant Cenydd o Langynydd"),
    ("Lewis wrote that Llangennith ‘derives its name from the dedication of its church to St. Cenydd’, and that ‘the glebe-house is supposed to occupy the site of the ancient residence of St. Cenydd, and is still called the College’. The village lies ‘near the south-western foot of Llanmadoc hill’, with a view over the country ‘through which flows the river Burry’. The Book of Llandaff, Baring-Gould and Fisher noted, has the church as Lann Cinith.[[cite:" + _LLG + "," + _LBS + "]]",
     "Ysgrifennodd Lewis fod Llangynydd yn cael ei henw o gysegru ei heglwys i Sant Cenydd, a thybid bod tŷ’r llan ar safle hen gartref Sant Cenydd, a gelwir ef o hyd y Coleg. Mae’r pentref ger troed de-orllewinol bryn Llanmadog, â golygfa dros y wlad y mae afon Burry yn llifo drwyddi. Mae Llyfr Llandaf, nododd Baring-Gould a Fisher, yn rhoi’r eglwys fel Lann Cinith.[[cite:" + _LLG + "," + _LBS + "]]"),
    ("His Life was found by John of Tynemouth, who about 1320 came across ‘a single exemplar of the Life of S. Keneth’ in Wales. It opens at the court of King Arthur, who kept Christmas in Gower. The child Cenydd ‘was placed in an osier-woven cradle and launched on the stream’; the stream carried him to the Llwchwr and out to sea, and a storm drove the cradle to the island of Inisweryn, which Baring-Gould and Fisher took to be Worm’s Head. There seagulls carried him to the top of a rock and lined a bed for him with their own feathers, and ‘an angel descended from heaven, bearing a brazen bell’, from which the child was fed.[[cite:" + _LBS + "]]",
     "Cafwyd ei Fuchedd gan John o Tynemouth, a ddaeth tua 1320 ar draws un copi yn unig o Fuchedd Cenydd yng Nghymru. Mae’n agor yn llys y Brenin Arthur, a gadwai’r Nadolig yng Ngŵyr. Gosodwyd y plentyn Cenydd mewn crud o wiail a’i ollwng ar y nant; cariodd y nant ef i Lwchwr ac allan i’r môr, a gyrrodd storm y crud i ynys Inisweryn, sef Pen Pyrod yn ôl Baring-Gould a Fisher. Yno cariodd gwylanod ef i ben craig a gwneud gwely iddo o’u plu eu hunain, a disgynnodd angel o’r nef yn dwyn cloch bres, ac ohoni y bwydwyd y plentyn.[[cite:" + _LBS + "]]"),
    ("When he grew up he went to a reedy place about a mile away, where ‘he built himself a hut of woven osiers and roofed it with reeds’. The Life tells that David, Teilo and Padarn, on their way to summon the abbots and bishops of Wales to the synod of Llanddewi Brefi, ‘were hospitably received by Keneth’. The Iolo Manuscripts add that Cenydd founded a Bangor at Llangennith, and that his son Ffili had his church at Rhos Ffili, which Baring-Gould and Fisher took to be Rhossili.[[cite:" + _LBS + "]]",
     "Pan dyfodd yn ddyn aeth i le brwynog tua milltir i ffwrdd, lle adeiladodd gwt o wiail plethedig a’i doi â brwyn. Mae’r Fuchedd yn adrodd i Ddewi, Teilo a Phadarn, ar eu ffordd i alw abadau ac esgobion Cymru i Senedd Llanddewi Brefi, gael croeso gan Genydd. Ychwanega Llawysgrifau Iolo i Genydd sefydlu bangor yn Llangynydd, ac mai yn Rhos Ffili yr oedd eglwys ei fab Ffili, sef Rhosili yn ôl Baring-Gould a Fisher.[[cite:" + _LBS + "]]"),
    ("The third name in the community is Cheriton, on the Burry. Lewis found the village ‘agreeably situated near the confluence of the small river Burry with the Loughor’, with a church ‘dedicated to St. Catwg, … a small but venerable edifice, consisting of a nave and chancel, between which rises a square embattled tower’, its churchyard ‘bounded on one side by the Burry’. At Llanmadoc, he wrote, the church ‘is dedicated to St. Madoc, the son of Gildas, a saint in Gower’. The stones of Sampson’s Jack and Ty’r Coed stand in a community two of whose three names come from the saints of Wales.[[cite:" + _LCH + "," + _LLM + "," + _ALL + "]]",
     "Y trydydd enw yn y gymuned yw Cheriton, ar afon Burry. Cafodd Lewis y pentref mewn lle dymunol ger cymer afon fach Burry a Llwchwr, ag eglwys a gysegrwyd i Sant Catwg, adeilad bach ond hybarch, â chorff a changell, a thŵr sgwâr â bylchfuriau yn codi rhyngddynt, ac afon Burry yn ffinio’r fynwent ar un ochr. Yn Llanmadog, meddai, cysegrwyd yr eglwys i Sant Madog, mab Gildas, sant yng Ngŵyr. Saif meini Sampson’s Jack a Thŷ’r Coed mewn cymuned y daw dau o’i thri enw oddi wrth seintiau Cymru.[[cite:" + _LCH + "," + _LLM + "," + _ALL + "]]"),
    ("## Protected by Law",
     "## Wedi’u Gwarchod gan y Gyfraith"),
    ("By 1961 both stones were on the Ministry of Works list. Its preface explained what that meant: under the Ancient Monuments Acts, 1913–53, the Minister had to publish ‘a list of monuments whose preservation is considered to be of national importance’, and once a monument was on it, the owner and occupier could not ‘demolish, remove, repair, alter or make additions to the monument without giving three months notice’. Cadw now holds the two records, as scheduled monuments GM133 and GM151.[[cite:" + _MOW + "," + _ALL + "]]",
     "Erbyn 1961 roedd y ddau faen ar restr y Weinyddiaeth Waith. Esboniai ei rhagair beth a olygai hynny: dan Ddeddfau Henebion 1913–53 rhaid i’r Gweinidog gyhoeddi rhestr o henebion y bernir bod eu cadw o bwys cenedlaethol, ac unwaith y byddai heneb arni, ni allai’r perchennog na’r deiliad ei dymchwel, ei symud, ei thrwsio, ei newid nac ychwanegu ati heb roi tri mis o rybudd. Cadw sy’n dal y ddau gofnod heddiw, fel henebion cofrestredig GM133 a GM151.[[cite:" + _MOW + "," + _ALL + "]]"),
    ("## The Standing Stones of Gower",
     "## Meini Hirion Gŵyr"),
    ("These two belong to a wider family. The two stones by the Lower Greyhound Inn, 0.6 miles east of Sampson’s Jack, are of the same quartz conglomerate, and so is the Burry Menhir to the south-west; their stories are told on the page for the Burry Stones and Newton henge. On Cefn Bryn, at Penmaen Burrows and at Sweyne’s Howe on Rhossili Down stand the chambered tombs of the Neolithic, told together on their own page: the Cefn Bryn chamber is 2.8 miles south-east of Sampson’s Jack, and Sweyne’s Howe 3.7 miles to its west-south-west.[[cite:" + _GH + "," + _BM + "," + _CB + ",m51-cadw-penmaen,m51-cadw-sweyne," + _ALL + "]]",
     "Mae’r ddau hyn yn perthyn i deulu ehangach. Mae’r ddau faen ger y Lower Greyhound, 0.6 milltir i’r dwyrain o Sampson’s Jack, o’r un cyd-dyrfaen cwarts, ac felly hefyd Maen Hir Burry i’r de-orllewin; adroddir eu hanes ar dudalen Meini Burry a hengor Newton. Ar Gefn Bryn, ar Dywyn Pen-maen ac yn Sweyne’s Howe ar Fryn Rhosili saif siambrau claddu’r Oes Neolithig, a adroddir gyda’i gilydd ar eu tudalen eu hunain: mae siambr Cefn Bryn 2.8 milltir i’r de-ddwyrain o Sampson’s Jack, a Sweyne’s Howe 3.7 milltir i’r gorllewin-de-orllewin ohono.[[cite:" + _GH + "," + _BM + "," + _CB + ",m51-cadw-penmaen,m51-cadw-sweyne," + _ALL + "]]"),
    ("Cadw names Sampson’s Jack, at 3.2 metres, the tallest of the group below the western end of Cefn Bryn. It is the stone the Cambrians went to see in 1886 and the stone a traveller walked a long way to find before 1912.[[cite:" + _SJ + "," + _AC + "," + _BWS + "]]",
     "Mae Cadw yn enwi Sampson’s Jack, yn 3.2 metr, yn dalaf o’r grŵp islaw pen gorllewinol Cefn Bryn. Dyma’r maen yr aeth y Cambriaid i’w weld yn 1886, a’r maen y cerddodd teithwraig bellter mawr i’w gael cyn 1912.[[cite:" + _SJ + "," + _AC + "," + _BWS + "]]"),
    ("## Reading the Stones Together",
     "## Darllen y Meini Gyda’i Gilydd"),
    ("Below the western end of Cefn Bryn, two stones of Gower’s own pudding-stone stand in a country that holds the long story of Wales. The people of the Bronze Age raised them 0.3 miles apart, under the ridge where Maen Ceti lies, the stone of the triad and of Arthur’s pebble and Saint David’s sword. The lords of Weobley and the camp of Ifor ap Cadifor came after them; the church of Saint Cenydd, the boy of the gulls and the bell, gave its name to the community in which they stand. In 1886 a party of about a hundred came to Samson’s Jack, and in 1961 the Ministry set both stones down as monuments of national importance. Cadw now protects them both, and their names, Sampson’s Jack and Ty’r Coed, belong to the people of Gower.[[cite:" + _ALL + "," + _AC + "," + _MC + "," + _LLR + "," + _LBS + "," + _MOW + "]]",
     "Islaw pen gorllewinol Cefn Bryn, saif dau faen o garreg bwdin Gŵyr ei hun mewn gwlad sy’n dal hanes hir Cymru. Cododd pobl yr Oes Efydd hwy 0.3 milltir oddi wrth ei gilydd, dan y gefnen lle gorwedd Maen Ceti, maen y triawd a charreg fach Arthur a chleddyf Dewi Sant. Daeth arglwyddi Weble a gwersyll Ifor ap Cadifor ar eu hôl; rhoddodd eglwys Sant Cenydd, bachgen y gwylanod a’r gloch, ei henw i’r gymuned y safant ynddi. Yn 1886 daeth parti o tua chant at Samson’s Jack, ac yn 1961 gosododd y Weinyddiaeth y ddau faen i lawr fel henebion o bwys cenedlaethol. Mae Cadw yn gwarchod y ddau yn awr, ac mae eu henwau, Sampson’s Jack a Thŷ’r Coed, yn perthyn i bobl Gŵyr.[[cite:" + _ALL + "," + _AC + "," + _MC + "," + _LLR + "," + _LBS + "," + _MOW + "]]"),
    ("-> place-maenceti.html | Maen Ceti, Arthur’s Stone",
     "-> place-maenceti.html | Maen Ceti, Maen Arthur"),
    ("-> place-burry-stones-and-newton-henge-gower.html | The Burry Stones and Newton Henge, Gower",
     "-> place-burry-stones-and-newton-henge-gower.html | Meini Burry a Henge Newton, Gŵyr"),
    ("-> place-tombs-of-gower-cefn-bryn-penmaen-and-sweynes-howe.html | The Tombs of Gower: Cefn Bryn, Penmaen and Sweyne’s Howe",
     "-> place-tombs-of-gower-cefn-bryn-penmaen-and-sweynes-howe.html | Beddrodau Gŵyr: Cefn Bryn, Penmaen a Sweyne’s Howe"),
    ("-> place-weobley-castle.html | Weobley Castle",
     "-> place-weobley-castle.html | Castell Weble"),
    ("-> person-cennydd.html | Saint Cennydd",
     "-> person-cennydd.html | Sant Cennydd"),
    ("-> person-dewi-sant.html | Dewi Sant",
     "-> person-dewi-sant.html | Dewi Sant"),
    ("-> place-carregsamson.html | Carreg Samson",
     "-> place-carregsamson.html | Carreg Samson"),
    ("-> town-rhossili.html | Rhossili",
     "-> town-rhossili.html | Rhosili"),
    ("-> town-swansea.html | Swansea",
     "-> town-swansea.html | Abertawe"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
    ("-> place-early-crosses-of-llangennith-llanmadoc-and-llangyfelach.html | Early Crosses of Llangennith, Llanmadoc and Llangyfelach",
     "-> place-early-crosses-of-llangennith-llanmadoc-and-llangyfelach.html | Croesau Cynnar Llangynydd, Llanmadog a Llangyfelach"),
])

PLACES = [
    ("sampsons-jack-and-the-standing-stones-of-west-gower", "Sampson’s Jack and the Standing Stones of West Gower", "Sampson’s Jack a Meini Hirion Gorllewin Gŵyr", "ancient", 51.60746, -4.20129,
     "Bronze Age", "stone", "",
     "Two Bronze Age standing stones of quartz conglomerate below the western end of Cefn Bryn in Gower: Sampson’s Jack, 3.2 metres high, which the Cambrian Archaeological Association came to see in 1886, and the stone on Ty’r Coed Farm, 0.3 miles to its south.",
     "Dau faen hir o’r Oes Efydd, o gyd-dyrfaen cwarts, islaw pen gorllewinol Cefn Bryn yng Ngŵyr: Sampson’s Jack, 3.2 metr o uchder, y daeth Cymdeithas Hynafiaethau Cymru i’w weld yn 1886, a’r maen ar fferm Tŷ’r Coed, 0.3 milltir i’r de ohono."),
]

PHOTOS = {
 'sampsons-jack-and-the-standing-stones-of-west-gower': ("Samson's Jack standing stone on Gower - geograph.org.uk - 2538017.jpg", "Sampson's Jack, below the western end of Cefn Bryn", "Sampson's Jack, islaw pen gorllewinol Cefn Bryn", 'Jeremy Bolwell, CC BY-SA 2.0'),
}
