"""When Did Wales Become a Country?, a ten-minute long read (story-when-did-wales-become-a-country.html,
/en/long-reads/when-did-wales-become-a-country, /cy/erthyglau/pryd-daeth-cymru-yn-wlad). 12 December 2026, written to
answer a question readers search for: "when was Wales made a country?".

Read for this page (no Wikipedia): J. E. Lloyd, A History of Wales, vol. I (1911), pp. 163-164, 191-192 (the name
Cymry), 198-200 (Offa's Dyke), 324 (Rhodri Mawr), 339 (Hywel); vol. II, p. 364 (Gruffudd ap Llywelyn), 723-724 (the
title Prince of Wales, 1258), 739-740 (the Treaty of Montgomery); A Welsh Classical Dictionary (Cadwallon, Moliant
Cadwallawn, Dewi and Armes Prydein); Dictionary of Welsh Biography (Hywel Dda, Gruffudd ap Llywelyn, Owain Glyndwr);
Owain Glyndwr Society (1404 timeline, parliaments); Llangollen Museum (16 September 1400); the Pennal Letter
(Canolfan Owain Glyndwr translation); Hansard, 20 December 1955 (Cardiff); Senedd Cymru, History of devolution.
House rules (EDITORIAL.md): proud middle way; voice "I", no feelings; kings are kings; Llywelyn's death told as
betrayal, no killer named; Laws in Wales Acts 1535 and 1542; 'north Wales' / 'south Wales' lower case.
"""
_B, _W = "b", "w"  # same as refs.B, W (no import: refs imports this module)

_LLOYD1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_LLOYD2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_WCD = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"
_SENEDD = "https://senedd.wales/how-we-work/history-of-devolution"

_K = "lr-country-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_LBY = ("J. E. Lloyd, London: Longmans, Green, 1911 (in my own words)", "J. E. Lloyd, Llundain: Longmans, Green, 1911 (yn fy ngeiriau fy hun)")

CITES = dict([
    _src("name", "Lloyd, History of Wales, pp. 163–164, 191–192", "Lloyd, Hanes Cymru, tt. 163–164, 191–192",
         "A History of Wales, vol. I, pp. 163–164 and the note on the name ‘Cymry’, pp. 191–192", *_LBY,
         "The long struggle of the Britons with the English, until the middle of the seventh century, created the national name of Cymry; until then the people between the Severn and the Forth had been ‘Britons’ (Brython); they came to recognise only the common name of ‘Combroges’, ‘fellow-countrymen’, fighting for freedom under one gwledig; the name still lives in Cumberland, ‘the land of the Cymry’; ‘Cymro’, ‘Cymraes’ and ‘Cymry’ are fairly common in the Welsh Laws, where the Cymro is the man with land or the right to it, and Lloyd suggests that this use may have prepared the way for the name’s adoption ‘as a badge of national union’.",
         "Y frwydr hir rhwng y Brythoniaid a’r Saeson, hyd ganol y seithfed ganrif, a greodd yr enw cenedlaethol Cymry; hyd hynny ‘Brython’ oedd y bobl rhwng Hafren a Forth; daethant i arddel yr enw cyffredin ‘Combroges’, ‘cyd-wladwyr’, yn ymladd dros ryddid dan un gwledig; mae’r enw’n fyw o hyd yn Cumberland, ‘gwlad y Cymry’; mae ‘Cymro’, ‘Cymraes’ a ‘Cymry’ yn weddol gyffredin yng Nghyfraith Hywel, lle mae’r Cymro’n ŵr â thir neu hawl i dir, a thybia Lloyd y gallai’r defnydd hwnnw fod wedi paratoi’r ffordd i’r enw gael ei arddel ‘yn arwydd o undod cenedlaethol’.",
         _LLOYD1),
    _src("armes", "A Welsh Classical Dictionary: Dewi", "A Welsh Classical Dictionary: Dewi",
         "A Welsh Classical Dictionary, entry Dewi, on the poem Armes Prydein", "P. C. Bartrum, National Library of Wales, 1993",
         "P. C. Bartrum, Llyfrgell Genedlaethol Cymru, 1993",
         "Dewi is named five times in the early tenth-century poem Armes Prydein in the Book of Taliesin; its writer, probably from south Wales, held him to be the chief of the saints of the Cymry (Ifor Williams, Armes Prydein, Cardiff, 1955).",
         "Enwir Dewi bum gwaith yn y gerdd Armes Prydein o ddechrau’r ddegfed ganrif yn Llyfr Taliesin; daliai ei hawdur, o dde Cymru yn ôl pob tebyg, mai ef oedd pennaf seintiau’r Cymry (Ifor Williams, Armes Prydein, Caerdydd, 1955).",
         _WCD),
    _src("offa", "Lloyd, History of Wales, pp. 198–200", "Lloyd, Hanes Cymru, tt. 198–200",
         "A History of Wales, vol. I, pp. 198–200: Offa’s Dyke", *_LBY,
         "Asser writes that a king named Offa ordered a great rampart to be made between Britain (his usual name for Wales) and Mercia from sea to sea; English and Welsh tradition alike have given Offa the credit for ten centuries; the dyke can be followed from near Treuddyn through Adwy’r Clawdd, Ruabon, Chirk Castle Park, Selatyn, Llanymynech and Llandysilio to the Severn; near Wrexham, Chirk and Oswestry it still forms the dividing line between the two peoples, as it does in the Welshman’s phrase for England, ‘y tu draw i Glawdd Offa’, the other side of Offa’s Dyke.",
         "Ysgrifenna Asser i frenin o’r enw Offa orchymyn codi clawdd mawr rhwng Prydain (ei enw arferol ar Gymru) a Mersia o fôr i fôr; rhoddodd traddodiad Cymru a Lloegr fel ei gilydd y clod i Offa ers deg canrif; gellir dilyn y clawdd o ymyl Treuddyn drwy Adwy’r Clawdd, Rhiwabon, Parc Castell y Waun, Selatyn, Llanymynech a Llandysilio at Hafren; ger Wrecsam, y Waun a Chroesoswallt mae’n dal yn ffin rhwng y ddwy bobl, fel y mae yn ymadrodd y Cymro am Loegr, ‘y tu draw i Glawdd Offa’.",
         _LLOYD1),
    _src("rhodri", "Lloyd, History of Wales, p. 324", "Lloyd, Hanes Cymru, t. 324",
         "A History of Wales, vol. I, pp. 323–324: Rhodri the Great", *_LBY,
         "Merfyn handed his power to his son Rhodri, called the Great, on his death in 844; Rhodri earned the title by his resistance to the northern raiders and even more by uniting the greater part of Wales in a single realm, which set before later princes a goal to strive for; to be of the blood of Rhodri Mawr was henceforth the first qualification for rule in Gwynedd and Deheubarth; he gained Powys after Cyngen, the last of its old line, died a pilgrim at Rome in 855.",
         "Trosglwyddodd Merfyn ei rym i’w fab Rhodri, a elwir y Mawr, pan fu farw yn 844; enillodd Rhodri’r teitl drwy wrthsefyll y llychlynwyr ac yn fwy fyth drwy uno’r rhan fwyaf o Gymru’n un deyrnas, gan osod nod i dywysogion diweddarach; o hynny ymlaen bod o waed Rhodri Mawr oedd y cymhwyster cyntaf i reoli yng Ngwynedd a Deheubarth; enillodd Bowys wedi i Gyngen, olaf ei hen linach, farw’n bererin yn Rhufain yn 855.",
         _LLOYD1),
    _src("hywel", "Lloyd, History of Wales, p. 339", "Lloyd, Hanes Cymru, t. 339",
         "A History of Wales, vol. I, p. 339: Hywel the Good and the making of the law", *_LBY,
         "Hywel waited many years, but at last ‘the whole of Wales lay at his feet’; by the prefaces of every version of the law, his first step was to call an assembly with six men from each cantref to his hunting lodge of Y Tŷ Gwyn ar Daf, now Whitland in Carmarthenshire.",
         "Bu’n rhaid i Hywel aros am flynyddoedd, ond yn y diwedd ‘roedd Cymru gyfan wrth ei draed’; yn ôl rhagymadroddion pob fersiwn o’r gyfraith, ei gam cyntaf oedd galw cynulliad, chwe gŵr o bob cantref, i’w helfdy yn y Tŷ Gwyn ar Daf, Hendy-gwyn heddiw yn Sir Gaerfyrddin.",
         _LLOYD1),
    _src("gruffudd", "Lloyd, History of Wales, pp. 364–366", "Lloyd, Hanes Cymru, tt. 364–366",
         "A History of Wales, vol. II, pp. 364–366: the height of Gruffudd ap Llywelyn’s reign", *_LBY,
         "The culminating period of Gruffudd’s reign, during which he was master of the whole of Wales as well as of much that had until then been English soil; in 1055 he overcame his rival Gruffudd ap Rhydderch and added Deheubarth once more to his lands; thus Gruffudd ruled from sea to sea, king of the four realms of Gwynedd, Powys, Deheubarth and Morgannwg.",
         "Penllanw teyrnasiad Gruffudd, pan oedd yn feistr ar Gymru gyfan yn ogystal ag ar lawer a fu hyd hynny’n dir Seisnig; yn 1055 trechodd ei wrthwynebydd Gruffudd ap Rhydderch ac ychwanegu Deheubarth unwaith eto at ei diroedd; felly rheolai Gruffudd o fôr i fôr, yn frenin pedair teyrnas Gwynedd, Powys, Deheubarth a Morgannwg.",
         _LLOYD2),
    _src("title", "Lloyd, History of Wales, pp. 723–724", "Lloyd, Hanes Cymru, tt. 723–724",
         "A History of Wales, vol. II, pp. 723–724: Llywelyn takes the title Prince of Wales, 1258", *_LBY,
         "Early in 1258 every Welsh prince but Gruffudd ap Gwenwynwyn was on Llywelyn’s side; at an assembly of the magnates of all Wales he received the homage and fealty of the lesser lords and began to style himself ‘prince of Wales’; he meant this sovereignty of all Wales to be no mere form; on 18 March 1258 the Scottish lords bound themselves to the Welsh in an alliance, the earliest dated use of the title.",
         "Yn gynnar yn 1258 roedd pob tywysog o Gymro ond Gruffudd ap Gwenwynwyn o blaid Llywelyn; mewn cynulliad o uchelwyr Cymru gyfan derbyniodd wrogaeth a llw’r arglwyddi llai a dechrau ei alw ei hun yn ‘dywysog Cymru’; ni fwriadai i’r arglwyddiaeth hon dros Gymru gyfan fod yn ffurf yn unig; ar 18 Mawrth 1258 rhwymodd arglwyddi’r Alban eu hunain mewn cynghrair â’r Cymry, y defnydd cynharaf o’r teitl y gellir ei ddyddio.",
         _LLOYD2),
    _src("montgomery", "Lloyd, History of Wales, pp. 739–740", "Lloyd, Hanes Cymru, tt. 739–740",
         "A History of Wales, vol. II, pp. 739–740: the Treaty of Montgomery, 1267", *_LBY,
         "Henry III and the legate Ottobon agreed at Shrewsbury on 25 September 1267 to terms which met Llywelyn’s wishes; on the 29th the prince of Wales did homage at Rhyd Chwima, the ford of Montgomery; the treaty was a remarkable triumph; its foremost concession was the crown’s acknowledgment of Llywelyn’s right to bear the title of prince of Wales, confirmed to him and to his heirs, with overlordship over the other Welsh lords (all but Maredudd ap Rhys); the four cantrefs of the Perfeddwlad were his.",
         "Cytunodd Harri III a’r llysgennad Ottobon yn Amwythig ar 25 Medi 1267 ar delerau a roddai i Lywelyn yr hyn a geisiai; ar y 29ain talodd tywysog Cymru wrogaeth yn Rhyd Chwima, rhyd Trefaldwyn; buddugoliaeth ryfeddol oedd y cytundeb; ei brif gonsesiwn oedd i’r goron gydnabod hawl Llywelyn i ddwyn y teitl tywysog Cymru, wedi’i gadarnhau iddo ef a’i etifeddion, gydag arglwyddiaeth ar arglwyddi eraill Cymru (pawb ond Maredudd ap Rhys); eiddo Llywelyn oedd pedwar cantref y Berfeddwlad.",
         _LLOYD2),
    _src("senedd", "Senedd Cymru, History of devolution", "Senedd Cymru, Hanes datganoli",
         "History of devolution", "Senedd Cymru / Welsh Parliament, online", "Senedd Cymru, ar-lein",
         "In 1881 the Sunday Closing Act became the first Welsh-specific law passed by the UK Parliament; after the 1964 election came a Secretary of State for Wales, and the Welsh Office in 1965; a referendum on St David’s Day 1979 rejected devolution; a second referendum, in 1997, passed by 6,721 votes and led to the National Assembly for Wales; the Government of Wales Act 1998 gave it its legal frame; the Senedd building was opened on St David’s Day 2006; Members gained powers to make primary law in 2007; a third referendum in 2011 gave full law-making powers in devolved areas; the Wales Act 2014 brought tax and borrowing powers; in 2020 the Assembly became Senedd Cymru / Welsh Parliament, and 16- and 17-year-olds gained the vote; the Senedd Cymru (Members and Elections) Act 2024 brought a new voting system from the 2026 election.",
         "Yn 1881 Deddf Cau ar y Sul oedd y gyfraith gyntaf i Gymru’n unig a basiwyd gan Senedd y DU; wedi etholiad 1964 daeth Ysgrifennydd Gwladol Cymru, a’r Swyddfa Gymreig yn 1965; gwrthododd refferendwm ar Ddydd Gŵyl Dewi 1979 ddatganoli; pasiodd ail refferendwm, yn 1997, o 6,721 o bleidleisiau gan arwain at Gynulliad Cenedlaethol Cymru; rhoddodd Deddf Llywodraeth Cymru 1998 ei sail gyfreithiol iddo; agorwyd adeilad y Senedd ar Ddydd Gŵyl Dewi 2006; cafodd yr Aelodau bwerau i lunio deddfau sylfaenol yn 2007; rhoddodd trydydd refferendwm yn 2011 bwerau deddfu llawn mewn meysydd datganoledig; daeth pwerau trethu a benthyca gyda Deddf Cymru 2014; yn 2020 daeth y Cynulliad yn Senedd Cymru, a chafodd pobl ifanc 16 ac 17 oed y bleidlais; daeth Deddf Senedd Cymru (Aelodau ac Etholiadau) 2024 â threfn bleidleisio newydd o etholiad 2026.",
         _SENEDD),
    _src("comyn", "People of Medieval Scotland: the 1258 pact", "People of Medieval Scotland: cytundeb 1258",
         "The Welsh–Scottish pact of 18 March 1258", "People of Medieval Scotland database, from Foedera, vol. i, p. 370",
         "Cronfa People of Medieval Scotland, o Foedera, cyf. i, t. 370",
         "On 18 March 1258 Llywelyn ap Gruffudd and the Welsh magnates with him made a pact with a group of Scottish nobles led by Walter Comyn, Earl of Menteith; in it Llywelyn is styled prince of Wales, the earliest dated record of the title.",
         "Ar 18 Mawrth 1258 gwnaeth Llywelyn ap Gruffudd a’r uchelwyr Cymreig gydag ef gytundeb â grŵp o uchelwyr Albanaidd dan arweiniad Walter Comyn, Iarll Menteith; ynddo gelwir Llywelyn yn dywysog Cymru, y cofnod cynharaf o’r teitl y gellir ei ddyddio.",
         "https://poms.ac.uk/record/source/4288"),
    _src("aberconwy", "Cadw, Princes of Gwynedd", "Cadw, Tywysogion Gwynedd",
         "Interpretation plan for the Princes of Gwynedd: the Treaty of Aberconwy, 1277", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
         "After the war of 1277 the Treaty of Aberconwy left Llywelyn the title Prince of Wales but took from him much of the land and the overlordship recognised at Montgomery, including the Perfeddwlad east of the Conwy.",
         "Wedi rhyfel 1277 gadawodd Cytundeb Aberconwy y teitl Tywysog Cymru i Lywelyn ond cymerodd oddi arno lawer o’r tir a’r arglwyddiaeth a gydnabuwyd yn Nhrefaldwyn, gan gynnwys y Berfeddwlad i’r dwyrain o Gonwy.",
         "https://cadw.gov.wales/sites/default/files/2019-04/InterpplanPrincesGwynedd_EN_0.pdf"),
    _src("rhuddlan", "Cadw, Rhuddlan Castle", "Cadw, Castell Rhuddlan",
         "More about Rhuddlan Castle: the Statute of Rhuddlan, 1284", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
         "At Rhuddlan in 1284 Edward I issued the Statute of Rhuddlan, which set out how the lands of the former principality would be governed under the English crown, with new shires and English officers.",
         "Yn Rhuddlan yn 1284 cyhoeddodd Edward I Statud Rhuddlan, a osododd sut y byddai tiroedd yr hen dywysogaeth yn cael eu llywodraethu dan goron Lloegr, gyda siroedd newydd a swyddogion Seisnig.",
         "https://cadw.gov.wales/more-about-castell-rhuddlan"),
    _src("pennal", "National Library of Wales, the Pennal Letter", "Llyfrgell Genedlaethol Cymru, Llythyr Pennal",
         "The Pennal Letter", "National Library of Wales, online", "Llyfrgell Genedlaethol Cymru, ar-lein",
         "Written at Pennal on 31 March 1406 to Charles VI of France, seeking his support; Owain offered to recognise Benedict XIII of Avignon as pope, and asked for an archbishopric at St Davids, clergy who knew Cymraeg, and two universities, one in north Wales and one in south Wales.",
         "Ysgrifennwyd ym Mhennal ar 31 Mawrth 1406 at Siarl VI o Ffrainc, yn ceisio’i gefnogaeth; cynigiodd Owain gydnabod Bened XIII o Avignon yn bab, a gofynnodd am archesgobaeth yn Nhyddewi, clerigwyr a fedrai’r Gymraeg, a dwy brifysgol, un yng ngogledd Cymru ac un yn ne Cymru.",
         "https://www.library.wales/discover-learn/digital-exhibitions/manuscripts/the-middle-ages/pennal-letter"),
    _src("acts", "legislation.gov.uk: 1746, 1881, 1967, 1978", "legislation.gov.uk: 1746, 1881, 1967, 1978",
         "Sunday Closing (Wales) Act 1881; Welsh Language Act 1967, section 4; Interpretation Act 1978, schedule 3", "The National Archives, legislation.gov.uk",
         "Yr Archifau Cenedlaethol, legislation.gov.uk",
         "The Wales and Berwick Act 1746 laid down that ‘England’ in an Act of Parliament included Wales and Berwick-upon-Tweed; the Sunday Closing (Wales) Act 1881 closed public houses on Sundays in Wales, Monmouthshire not included; section 4 of the Welsh Language Act 1967 ended that rule for Acts passed after it; the Interpretation Act 1978 repealed the 1746 Act, keeping its effect on older Acts.",
         "Gosododd Deddf Cymru a Berwick 1746 fod ‘Lloegr’ mewn Deddf Seneddol yn cynnwys Cymru a Berwick-upon-Tweed; caeodd Deddf Cau ar y Sul (Cymru) 1881 dafarnau ar y Sul yng Nghymru, heb gynnwys Sir Fynwy; daeth adran 4 o Ddeddf yr Iaith Gymraeg 1967 â’r rheol honno i ben ar gyfer Deddfau a basiwyd wedyn; diddymodd Deddf Dehongli 1978 Ddeddf 1746, gan gadw ei heffaith ar Ddeddfau hŷn.",
         "https://www.legislation.gov.uk/ukpga/1967/66/section/4/enacted"),
    _src("laws", "Senedd Research, Making laws in Wales", "Ymchwil y Senedd, Deddfu yng Nghymru",
         "Making laws in Wales: from executive devolution to a reserved powers model", "Senedd Research, online", "Ymchwil y Senedd, ar-lein",
         "From 2007 the Assembly could pass Measures on specified matters; after the 2011 referendum it could pass Acts in twenty devolved subjects; the Wales Act 2017 brought a reserved powers model from April 2018; on 6 May 2020 the Assembly became Senedd Cymru / the Welsh Parliament, and 16- and 17-year-olds first voted at the Senedd election of 2021.",
         "O 2007 gallai’r Cynulliad basio Mesurau ar faterion penodol; wedi refferendwm 2011 gallai basio Deddfau mewn ugain maes datganoledig; daeth Deddf Cymru 2017 â model cadw pwerau o Ebrill 2018; ar 6 Mai 2020 daeth y Cynulliad yn Senedd Cymru, a phleidleisiodd pobl ifanc 16 ac 17 oed am y tro cyntaf yn etholiad y Senedd yn 2021.",
         "https://research.senedd.wales/research-articles/making-laws-in-wales-from-executive-devolution-to-a-reserved-powers-model/"),
])

TITLE = "When Did Wales Become a Country?"
TITLE_CY = "Pryd Daeth Cymru’n Wlad?"

# shared cite keys already in cites.S
_CADW = "[[cite:g64-wcd-cadwallon]]"
_MOL = "[[cite:b3a-wcd-moliant]]"
_BRUT_OFFA = "[[cite:cn-brut-offa]]"
_HYWEL = "[[cite:k3-hywel-dwb]]"
_GRUF = "[[cite:dwb-gruffudd-ap-llywelyn]]"
_SNOW = "[[cite:senedd-peckham-1282,b3g-lloyd-1282]]"
_OWAIN1400 = "[[cite:gdw-llmuseum,g1a-dwb-owain]]"
_OWAIN1404 = "[[cite:gl-ogs-1404,g1a-dwb-owain]]"
_CROWN = "[[cite:g02-bbc-wales-ch10]]"
_PARL = "[[cite:g1a-ogs-parliaments]]"
_PEN = "[[cite:wi-canolfan-pennal2]]"
_UNION = "[[cite:bk-long-road-to-the-senedd-senedd]]"
_CAP = "[[cite:g08-hansard-capital]]"
_BIG = "[[cite:tx-big-sen]]"
_RHODRI = "[[cite:pk-rhodri-dwb]]"


def c(*k):
    return "[[cite:" + ",".join(_K + x for x in k) + "]]"


P_EN = [
    "When was Wales made a country? There is no single day to point to, no charter signed on one morning that turned a land into a nation. Wales was not made by a king of another country or by an act of a foreign parliament. It grew, step by step, over more than a thousand years, and at every step the Cymry (the Welsh) made it themselves.",
    "First came a people with one name, in the wars of the seventh century. Then came a border, when a king of Mercia drew a great dyke from sea to sea and the land to the west of it was Wales. Then came one law for every part of the country, made under Hywel Dda in the tenth century. Then came one king over all of it, Gruffudd ap Llywelyn, from 1055. In 1267 the crown of England recognised Llywelyn ap Gruffudd as Prince of Wales by treaty. In 1404 Owain Glyndŵr called a parliament of Wales at Machynlleth. And in our own time the people of Wales have voted for a parliament of their own again, the Senedd. This page follows those steps in order.",
    "|| The question | When did Wales become a country?",
    "|| The short answer | Step by step: a people called the Cymry by the seventh century, a border in Offa’s Dyke in the eighth, one law under Hywel Dda in the tenth, one king of all Wales in 1055, a Prince of Wales recognised by treaty in 1267, and its own parliament again from 1999",
    "|| The name | Cymry, ‘fellow-countrymen’, born in the wars of the early seventh century; the land is Cymru",
    "|| The great dates | Hywel’s law, about 945; Gruffudd ap Llywelyn, king of all Wales, 1055–1063; the Treaty of Montgomery, 29 September 1267; Glyndŵr’s parliament, 1404; Cardiff the capital, 1955; the Senedd, 1999 and 2020",
    "|| How we know | Recorded: the early chronicles, the Welsh law books, the treaty of 1267, the letters of Owain Glyndŵr, and the acts and votes of modern times",
    "## A People With One Name",
    "In the time of Rome and for long after it, the people of this island called themselves Britons, Brython. They held the land from the Channel to the Forth. Then the English kingdoms pushed west, and through the hard wars of the late sixth and early seventh centuries the Britons of Wales and the North came to share a new name. J. E. Lloyd, the great historian of medieval Wales, wrote that this long struggle, carried on until the middle of the seventh century, created the national name of Cymry. It comes from the old word Combroges, ‘fellow-countrymen’: the people who stood together, under one leader, for their freedom." + c("name"),
    "The name reached as far north as the Britons who fought beside them. It still lives in Cumberland, ‘the land of the Cymry’." + c("name") + " From the name of the people came the name of the land, Cymru.",
    "The greatest leader of those years was Cadwallon ap Cadfan, king of Gwynedd. In 633, with Penda of Mercia as his ally, he defeated and killed Edwin of Northumbria, the most powerful English king of his day, at the battle the Historia Brittonum calls Meigen and Bede places at Hatfield." + _CADW + " A praise poem to him survives, Moliant Cadwallon, which the scholar Ifor Williams held could date from Cadwallon’s own time, at the height of his career, about 634." + _MOL,
    "-> person-cadwallon.html | Cadwallon",
    "Three centuries later the name rings out in Armes Prydein, ‘The Prophecy of Britain’, a poem of the early tenth century kept in the Book of Taliesin. Its poet names Dewi five times and holds him to be the chief of the saints of the Cymry." + c("armes") + " By then the Cymry knew who they were: one people, with one saint, one language and one memory of a free Britain.",
    "## A Border Drawn: Offa’s Dyke",
    "A country needs a border, and Wales had one in the eighth century. Asser, the Welsh monk of St Davids who wrote the life of King Alfred, records that a king named Offa ordered a great rampart to be made ‘between Britain and Mercia, from sea to sea’. Britain was Asser’s usual name for Wales. Welsh and English tradition alike have given the work to Offa for more than ten centuries." + c("offa"),
    "The Welsh chronicle Brut y Tywysogion remembers Offa’s raids on the Britons in summer time, and records his death in its year 796, the same year as a battle at Rhuddlan." + _BRUT_OFFA + " The dyke he built can still be followed for mile after mile: from near Treuddyn through Adwy’r Clawdd, ‘the gap in the dyke’, past Ruabon, through Chirk Castle Park, by Selatyn, Llanymynech and Llandysilio to the River Severn." + c("offa"),
    "!! place-offasdyke",
    "Lloyd noted that near Wrexham, Chirk and Oswestry the dyke still formed the dividing line between the two peoples in his own day. For more than a thousand years the Cymry have spoken of England as the land ‘y tu draw i Glawdd Offa’, the other side of Offa’s Dyke." + c("offa") + " The border of Wales today still runs close to the line of the dyke for long stretches.",
    "-> place-offasdyke.html | Offa’s Dyke",
    "## Rhodri Mawr Brings the Kingdoms Together",
    "Inside that border Wales was still a land of kingdoms: Gwynedd, Powys, Dyfed, Ceredigion, Brycheiniog, Gwent, Glywysing and more. Each had its own royal line. The first king to bring several of them under one rule was Rhodri ap Merfyn, Rhodri Mawr, Rhodri the Great, who followed his father Merfyn in Gwynedd in 844." + c("rhodri"),
    "Rhodri gained Powys after Cyngen, the last of its old royal line, died a pilgrim at Rome in 855. In 872, when Gwgon, king of Seisyllwg and brother of Rhodri’s wife Angharad, died, Seisyllwg, the land of Ceredigion and Ystrad Tywi, came to Rhodri as well, so that he ruled Gwynedd, Powys and Seisyllwg." + _RHODRI + " He fought the Viking raiders hard, and he won the title ‘the Great’, Lloyd wrote, above all by uniting the greater part of Wales in a single realm. That realm did not hold together long after him, but it set a goal before every ambitious prince who came after. From then on, to be of the blood of Rhodri Mawr was the first claim to rule, in Gwynedd and in Deheubarth alike." + c("rhodri"),
    "-> person-rhodri-mawr.html | Rhodri Mawr",
    "## One Law for All Wales: Hywel Dda",
    "Rhodri’s grandson Hywel ap Cadell, Hywel Dda, Hywel the Good, did what no king of Wales had done before him: he gave the whole country one law. Hywel inherited Seisyllwg from his father Cadell and gained Dyfed through his marriage to Elen. After the death of Idwal Foel in 942 he held most of Wales. In 928 he had gone on pilgrimage to Rome." + _HYWEL,
    "Lloyd wrote that at last ‘the whole of Wales lay at his feet’. Then, by the account of every version of the law books, Hywel called an assembly: six men from every cantref, to his hunting lodge of Y Tŷ Gwyn ar Daf, now Whitland in Carmarthenshire, for the six weeks of Lent." + c("hywel") + "[[cite:bk3-lloyd-laws]]" + " The customs of every part of Wales were gathered, weighed and set down, probably about 945. The Dictionary of Welsh Biography holds that Hywel’s law helped to build a sense of national unity among the Welsh of the Middle Ages." + _HYWEL,
    "!! trea-laws-hywel",
    "That law ran from Anglesey to Gwent, and it was written down in Cymraeg (Welsh), the language of the people. It used the name of the nation as a word of law. In the law books a Cymro was a free man of Wales with land or the right to land, set apart from the stranger who held none. Lloyd thought this use of the word may have prepared the way for the name Cymry to become ‘a badge of national union’." + c("name"),
    "-> person-hywel-dda.html | Hywel Dda",
    "-> laws.html | The Laws of Hywel Dda",
    "## One King of All Wales: Gruffudd ap Llywelyn",
    "In the eleventh century one king ruled the whole of Wales. Gruffudd ap Llywelyn became king of Gwynedd and Powys in 1039, and in that first year he won a great victory over the English of Mercia at Rhyd-y-groes, the ford of the cross, on the Severn." + _GRUF + " In 1055 he overcame his rival Gruffudd ap Rhydderch and added Deheubarth to his lands. In the same year, with Ælfgar of Mercia as his ally, he attacked Hereford." + _GRUF,
    "!! person-gruffudd-ap-llywelyn",
    "From 1055 to 1063 Gruffudd was, in Lloyd’s words, master of the whole of Wales, as well as of much that had until then been English soil." + c("gruffudd") + " He was the first and only king to rule every part of the country, king of Gwynedd, Powys, Deheubarth and Morgannwg, from sea to sea." + c("gruffudd"),
    "He fell in 1063, betrayed, the chronicle says, by the treachery of his own men. Brut y Tywysogion mourned him as ‘the head and shield and defender of the Britons’." + _GRUF + " His kingdom of all Wales did not outlive him, but no one who came after forgot that it had been done.",
    "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn",
    "## Prince of Wales by Treaty, 1267",
    "After the Norman conquest of England in 1066, Norman lords pushed into Wales, and for two hundred years the princes of Wales fought to keep their country free. In the thirteenth century the princes of Gwynedd raised Wales almost to a single state again. Llywelyn ap Gruffudd, grandson of Llywelyn Fawr, went furthest of all.",
    "Early in 1258 every Welsh prince but one was on his side. At an assembly of the leading men of all Wales he received the homage and fealty of the lesser lords, and from then he called himself ‘prince of Wales’. Lloyd wrote that he did not mean this lordship of all Wales to be a mere form. On 18 March 1258 Llywelyn and his Welsh supporters made an alliance with a group of Scottish nobles led by Walter Comyn, Earl of Menteith, and in it the new title appears for the first time that can be dated." + c("title", "comyn"),
    "!! trea-llywelyn-seal",
    "Nine years later England itself recognised it. In September 1267 Henry III and the papal legate Ottobon met at Shrewsbury, and on 25 September they agreed to terms which met Llywelyn’s wishes. On 29 September Llywelyn did homage to Henry at Rhyd Chwima, the ford of Montgomery. The Treaty of Montgomery was, in Lloyd’s words, a remarkable triumph. Its foremost grant was the crown’s acknowledgment of Llywelyn’s right to bear the title Prince of Wales, confirmed to him and to his heirs, with the right to the homage of the other Welsh lords, all but Maredudd ap Rhys." + c("montgomery"),
    "This is the nearest Wales has to a single day when another kingdom put its name to the fact. A Prince of Wales, a Welshman, ruling a principality of Wales, was recognised by treaty by the King of England.",
    "-> event-treaty-of-montgomery.html | The Treaty of Montgomery",
    "Edward I would not keep that peace. After the war of 1277 the Treaty of Aberconwy left Llywelyn the title Prince of Wales but took from him much of the land won at Montgomery." + c("aberconwy") + " In 1282 Wales rose again, and Archbishop Pecham came to Eryri with an offer for Llywelyn to give up his land. The people of Eryri gave their own answer: even if their prince wished to hand them to the king, they themselves would do homage to no stranger, ‘of whose language, customs and laws they are utterly ignorant’." + _SNOW + " On 11 December 1282 Llywelyn was drawn into a trap near Builth, betrayed by promises of help, and killed. The principality was lost, and in 1284 the Statute of Rhuddlan set out how its lands would be governed under the English crown." + c("rhuddlan") + " The nation that had spoken through the men of Eryri was not lost.",
    "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
    "## Owain Glyndŵr and the Parliament of Wales",
    "On 16 September 1400 Owain Glyndŵr’s followers proclaimed him Prince of Wales at Glyndyfrdwy, by tradition on the mound between Llangollen and Corwen that still bears his name." + _OWAIN1400 + " Within four years he held most of the country. In 1404 he took Aberystwyth and Harlech and was master of west Wales from sea to sea." + _OWAIN1404,
    "!! place-machynlleth",
    "In June 1404 Owain held his first parliament, at Machynlleth. On 14 July his envoys, Gruffudd Yonge and John Hanmer, sealed a treaty of alliance with Charles VI of France in Paris." + _OWAIN1404 + " Tradition holds that at Machynlleth he was crowned Prince of Wales before envoys from France, Scotland and Castile." + _CROWN + " A second parliament met at Harlech in 1405, with four men called from every commote of Wales, as Hywel Dda had once called men from every cantref. Those gatherings declared that Wales was a nation and Owain its prince." + _PARL,
    "-> place-machynlleth.html | Machynlleth",
    "On 31 March 1406, at Pennal, Owain set out in a letter to Charles VI of France, whose support he sought, the country he meant to build. As part of that alliance he offered to recognise Benedict XIII of Avignon as pope." + c("pennal") + " St Davids would be the archbishopric of Wales. Its bishops and clergy would be men ‘who know our language’. And Wales would have ‘two universities or places of general study, namely, one in north Wales and the other in south Wales’." + _PEN + " The letter is dated ‘in the sixth year of our rule’: Owain counted his reign as the reign of a prince of a free Wales." + _PEN,
    "-> story-pennal-letter.html | The Pennal Letter",
    "## A Nation Without a State",
    "After Owain, Wales had no prince and no parliament of its own for nearly six hundred years. The Laws in Wales Acts of 1535 and 1542 annexed Wales to England, and the Wales and Berwick Act 1746 laid down that ‘England’ in an Act of Parliament included Wales." + _UNION + c("acts") + " Yet the country did not fade. Its language, its chapels, its eisteddfodau and its own sense of itself carried it through.",
    "Step by step, Wales was named again in law. The Sunday Closing (Wales) Act 1881 was a landmark law made for Wales alone: it closed the public houses on Sundays, though Monmouthshire was left out of it." + c("senedd", "acts") + " On 20 December 1955 the government recognised Cardiff as the capital of Wales, after a great call from across Wales, and said that no formal measures were needed." + _CAP + " After the 1964 election came a Secretary of State for Wales, and in 1965 the Welsh Office." + c("senedd") + " Section 4 of the Welsh Language Act 1967 ended the rule that ‘England’ included Wales for every Act passed after it, and the Interpretation Act 1978 repealed the 1746 Act." + c("acts"),
    "## The Senedd",
    "On St David’s Day 1979 a referendum turned down a Welsh assembly. The people of Wales were asked again in 1997, and this time they said yes, by 6,721 votes. The Government of Wales Act 1998 gave the new National Assembly for Wales its legal frame, and it first met in 1999." + c("senedd"),
    "!! place-senedd",
    "The new Senedd building in Cardiff Bay was opened on St David’s Day 2006. From 2007 the Assembly could pass Measures, its own laws on named matters, and after a third referendum, in 2011, it could pass Acts across twenty devolved subjects. The Wales Act 2014 brought powers over tax and borrowing, and the Wales Act 2017 gave the Senedd every power not kept back for Westminster, from April 2018. On 6 May 2020 the Assembly became Senedd Cymru, the Welsh Parliament, and at the Senedd election of 2021 young people of 16 and 17 voted for the first time." + c("senedd", "laws") + " In 2024 the Senedd voted for a new way of electing its Members, by 43 votes to 16, and the first Senedd chosen that way was elected in 2026." + _BIG,
    "So, six centuries after the parliaments at Machynlleth and Harlech, the Cymry again make their own laws, in their own parliament, in both of their languages.",
    "-> story-long-road-to-the-senedd.html | The Long Road to the Senedd",
    "## The Answer",
    "When did Wales become a country? The Cymry were a people with their own name in the seventh century, and that name meant ‘fellow-countrymen’. Their land had a border in Offa’s Dyke by the end of the eighth century. Rhodri Mawr brought Gwynedd, Powys and Seisyllwg under one king in the ninth. Hywel Dda gave all of it one law in the tenth. Gruffudd ap Llywelyn ruled every part of it from 1055 to 1063. The King of England recognised its Prince of Wales by the Treaty of Montgomery in 1267, and Owain Glyndŵr gave it a parliament in 1404.",
    "So Wales was a country long before most of the states of Europe had their present borders. It lost its princes, but it never lost its name, its language or its people. The Senedd that meets in Cardiff Bay today stands at the end of that long road, and the road begins with a people who chose, fourteen centuries ago, to call one another Cymry.",
    "## Further Reading",
    "J. E. Lloyd’s A History of Wales (1911) tells the story of the name Cymry, Offa’s Dyke, Rhodri Mawr, Hywel Dda, Gruffudd ap Llywelyn and the Treaty of Montgomery in full, and both volumes are free on the Internet Archive. The Dictionary of Welsh Biography has lives of Hywel Dda, Gruffudd ap Llywelyn and Owain Glyndŵr. The Owain Glyndŵr Society tells the story of the parliaments of 1404 and 1405, and the Senedd’s own history of devolution follows the road from 1881 to today.",
]

P_CY = [
    "Pryd y gwnaed Cymru’n wlad? Nid oes un diwrnod i bwyntio ato, dim siarter a lofnodwyd un bore i droi tir yn genedl. Ni wnaed Cymru gan frenin gwlad arall na chan ddeddf senedd estron. Tyfodd, gam wrth gam, dros fwy na mil o flynyddoedd, ac ar bob cam y Cymry eu hunain a’i lluniodd.",
    "Yn gyntaf daeth pobl ag un enw, yn rhyfeloedd y seithfed ganrif. Yna daeth ffin, pan dynnodd brenin Mersia glawdd mawr o fôr i fôr, a Chymru oedd y tir i’r gorllewin iddo. Yna daeth un gyfraith i bob rhan o’r wlad, a luniwyd dan Hywel Dda yn y ddegfed ganrif. Yna daeth un brenin dros y cyfan, Gruffudd ap Llywelyn, o 1055. Yn 1267 cydnabu coron Lloegr Lywelyn ap Gruffudd yn Dywysog Cymru drwy gytundeb. Yn 1404 galwodd Owain Glyndŵr senedd Cymru ym Machynlleth. Ac yn ein hoes ni mae pobl Cymru wedi pleidleisio dros senedd eu hunain unwaith eto, y Senedd. Mae’r dudalen hon yn dilyn y camau hynny yn eu trefn.",
    "|| Y cwestiwn | Pryd daeth Cymru’n wlad?",
    "|| Yr ateb byr | Gam wrth gam: pobl o’r enw Cymry erbyn y seithfed ganrif, ffin yng Nghlawdd Offa yn yr wythfed, un gyfraith dan Hywel Dda yn y ddegfed, un brenin ar Gymru gyfan yn 1055, Tywysog Cymru wedi’i gydnabod drwy gytundeb yn 1267, a’i senedd ei hun unwaith eto o 1999",
    "|| Yr enw | Cymry, ‘cyd-wladwyr’, a anwyd yn rhyfeloedd dechrau’r seithfed ganrif; Cymru yw’r wlad",
    "|| Y dyddiadau mawr | Cyfraith Hywel, tua 945; Gruffudd ap Llywelyn, brenin Cymru gyfan, 1055–1063; Cytundeb Trefaldwyn, 29 Medi 1267; senedd Glyndŵr, 1404; Caerdydd yn brifddinas, 1955; y Senedd, 1999 a 2020",
    "|| Sut y gwyddom | Wedi’i gofnodi: y croniclau cynnar, llyfrau cyfraith Cymru, cytundeb 1267, llythyrau Owain Glyndŵr, a deddfau a phleidleisiau’r oes fodern",
    "## Pobl ag Un Enw",
    "Yn oes Rhufain ac am amser maith wedyn, Brythoniaid, Brython, y galwai pobl yr ynys hon eu hunain. Daliai’r tir o’r Môr Udd hyd Forth. Yna gwthiodd teyrnasoedd y Saeson tua’r gorllewin, a thrwy ryfeloedd caled diwedd y chweched ganrif a dechrau’r seithfed daeth Brythoniaid Cymru a’r Gogledd i rannu enw newydd. Ysgrifennodd J. E. Lloyd, hanesydd mawr Cymru’r Oesoedd Canol, mai’r frwydr hir hon, a barhaodd hyd ganol y seithfed ganrif, a greodd yr enw cenedlaethol Cymry. Daw o’r hen air Combroges, ‘cyd-wladwyr’: y bobl a safodd gyda’i gilydd, dan un arweinydd, dros eu rhyddid." + c("name"),
    "Cyrhaeddodd yr enw mor bell i’r gogledd â’r Brythoniaid a ymladdodd wrth eu hochr. Mae’n fyw o hyd yn Cumberland, ‘gwlad y Cymry’." + c("name") + " O enw’r bobl y daeth enw’r wlad, Cymru.",
    "Arweinydd mwyaf y blynyddoedd hynny oedd Cadwallon ap Cadfan, brenin Gwynedd. Yn 633, gyda Penda o Fersia’n gynghreiriad, trechodd a lladdodd Edwin o Northumbria, brenin Seisnig cryfaf ei ddydd, yn y frwydr a eilw’r Historia Brittonum yn Meigen ac a leola Beda yn Hatfield." + _CADW + " Mae cerdd foliant iddo wedi goroesi, Moliant Cadwallon, y daliai’r ysgolhaig Ifor Williams y gallai ddyddio o oes Cadwallon ei hun, ar anterth ei yrfa, tua 634." + _MOL,
    "-> person-cadwallon.html | Cadwallon",
    "Dair canrif yn ddiweddarach mae’r enw’n atseinio yn Armes Prydein, cerdd o ddechrau’r ddegfed ganrif a gedwir yn Llyfr Taliesin. Mae ei bardd yn enwi Dewi bum gwaith ac yn ei ddal yn bennaf seintiau’r Cymry." + c("armes") + " Erbyn hynny gwyddai’r Cymry pwy oeddent: un bobl, ag un sant, un iaith ac un cof am Brydain rydd.",
    "## Tynnu Ffin: Clawdd Offa",
    "Mae ar wlad angen ffin, ac roedd gan Gymru un yn yr wythfed ganrif. Mae Asser, y mynach o Dyddewi a ysgrifennodd fuchedd y Brenin Alfred, yn cofnodi i frenin o’r enw Offa orchymyn codi clawdd mawr ‘rhwng Prydain a Mersia, o fôr i fôr’. Prydain oedd enw arferol Asser ar Gymru. Mae traddodiad Cymru a Lloegr fel ei gilydd wedi rhoi’r gwaith i Offa ers dros ddeg canrif." + c("offa"),
    "Mae Brut y Tywysogion yn cofio cyrchoedd Offa ar y Brythoniaid yn yr haf, ac yn cofnodi ei farw yn ei flwyddyn 796, yr un flwyddyn â brwydr yn Rhuddlan." + _BRUT_OFFA + " Gellir dilyn y clawdd a gododd am filltir ar ôl milltir o hyd: o ymyl Treuddyn drwy Adwy’r Clawdd, heibio i Riwabon, drwy Barc Castell y Waun, heibio i Selatyn, Llanymynech a Llandysilio at afon Hafren." + c("offa"),
    "!! place-offasdyke",
    "Nododd Lloyd fod y clawdd ger Wrecsam, y Waun a Chroesoswallt yn dal yn ffin rhwng y ddwy bobl yn ei ddydd ef. Ers dros fil o flynyddoedd mae’r Cymry wedi sôn am Loegr fel y wlad ‘y tu draw i Glawdd Offa’." + c("offa") + " Mae ffin Cymru heddiw’n dal i redeg yn agos at lwybr y clawdd am ddarnau hir.",
    "-> place-offasdyke.html | Clawdd Offa",
    "## Rhodri Mawr yn Uno’r Teyrnasoedd",
    "O fewn y ffin honno roedd Cymru o hyd yn wlad o deyrnasoedd: Gwynedd, Powys, Dyfed, Ceredigion, Brycheiniog, Gwent, Glywysing a rhagor. Roedd gan bob un ei llinach frenhinol ei hun. Y brenin cyntaf i ddod â sawl un ohonynt dan un rheolwr oedd Rhodri ap Merfyn, Rhodri Mawr, a ddilynodd ei dad Merfyn yng Ngwynedd yn 844." + c("rhodri"),
    "Enillodd Rhodri Bowys wedi i Gyngen, olaf ei hen linach frenhinol, farw’n bererin yn Rhufain yn 855. Yn 872, pan fu farw Gwgon, brenin Seisyllwg a brawd Angharad, gwraig Rhodri, daeth Seisyllwg, gwlad Ceredigion ac Ystrad Tywi, i Rodri hefyd, fel ei fod yn rheoli Gwynedd, Powys a Seisyllwg." + _RHODRI + " Ymladdodd yn galed yn erbyn y llychlynwyr, ac enillodd y teitl ‘Mawr’, meddai Lloyd, yn anad dim drwy uno’r rhan fwyaf o Gymru’n un deyrnas. Ni pharodd y deyrnas honno’n hir ar ei ôl, ond gosododd nod o flaen pob tywysog uchelgeisiol a ddaeth wedyn. O hynny ymlaen, bod o waed Rhodri Mawr oedd yr hawl gyntaf i reoli, yng Ngwynedd a Deheubarth fel ei gilydd." + c("rhodri"),
    "-> person-rhodri-mawr.html | Rhodri Mawr",
    "## Un Gyfraith i Gymru Gyfan: Hywel Dda",
    "Gwnaeth ŵyr Rhodri, Hywel ap Cadell, Hywel Dda, yr hyn na wnaeth yr un brenin yng Nghymru o’i flaen: rhoddodd un gyfraith i’r wlad gyfan. Etifeddodd Hywel Seisyllwg gan ei dad Cadell ac ennill Dyfed drwy ei briodas ag Elen. Wedi marw Idwal Foel yn 942 daliai’r rhan fwyaf o Gymru. Yn 928 aethai ar bererindod i Rufain." + _HYWEL,
    "Ysgrifennodd Lloyd fod ‘Cymru gyfan wrth ei draed’ yn y diwedd. Yna, yn ôl pob fersiwn o’r llyfrau cyfraith, galwodd Hywel gynulliad: chwe gŵr o bob cantref, i’w helfdy yn y Tŷ Gwyn ar Daf, Hendy-gwyn heddiw yn Sir Gaerfyrddin, am chwe wythnos y Grawys." + c("hywel") + "[[cite:bk3-lloyd-laws]]" + " Casglwyd, pwyswyd a chofnodwyd arferion pob rhan o Gymru, tua 945 yn ôl pob tebyg. Mae’r Bywgraffiadur Cymreig yn dal i gyfraith Hywel helpu i greu ymdeimlad o undod cenedlaethol ymhlith Cymry’r Oesoedd Canol." + _HYWEL,
    "!! trea-laws-hywel",
    "Rhedai’r gyfraith honno o Fôn i Went, ac fe’i cofnodwyd yn Gymraeg, iaith y bobl. Defnyddiai enw’r genedl yn air cyfreithiol. Yn y llyfrau cyfraith gŵr rhydd o Gymru â thir neu hawl i dir oedd Cymro, ar wahân i’r alltud nad oedd ganddo ddim. Tybiai Lloyd y gallai’r defnydd hwn o’r gair fod wedi paratoi’r ffordd i’r enw Cymry ddod ‘yn arwydd o undod cenedlaethol’." + c("name"),
    "-> person-hywel-dda.html | Hywel Dda",
    "-> laws.html | Cyfreithiau Hywel Dda",
    "## Un Brenin ar Gymru Gyfan: Gruffudd ap Llywelyn",
    "Yn yr unfed ganrif ar ddeg rheolodd un brenin Gymru gyfan. Daeth Gruffudd ap Llywelyn yn frenin Gwynedd a Phowys yn 1039, ac yn y flwyddyn gyntaf honno enillodd fuddugoliaeth fawr dros Saeson Mersia yn Rhyd-y-groes ar Hafren." + _GRUF + " Yn 1055 trechodd ei wrthwynebydd Gruffudd ap Rhydderch ac ychwanegu Deheubarth at ei diroedd. Yr un flwyddyn, gydag Ælfgar o Fersia’n gynghreiriad, ymosododd ar Henffordd." + _GRUF,
    "!! person-gruffudd-ap-llywelyn",
    "O 1055 hyd 1063 roedd Gruffudd, yng ngeiriau Lloyd, yn feistr ar Gymru gyfan, yn ogystal ag ar lawer a fu hyd hynny’n dir Seisnig." + c("gruffudd") + " Ef oedd y brenin cyntaf a’r unig un i reoli pob rhan o’r wlad, yn frenin Gwynedd, Powys, Deheubarth a Morgannwg, o fôr i fôr." + c("gruffudd"),
    "Syrthiodd yn 1063, wedi’i fradychu, medd y cronicl, drwy dwyll ei wŷr ei hun. Galarodd Brut y Tywysogion amdano fel ‘pen a tharian ac amddiffynnwr y Brytaniaid’." + _GRUF + " Ni oroesodd ei deyrnas o Gymru gyfan ar ei ôl, ond nid anghofiodd neb a ddaeth wedyn iddi gael ei gwneud.",
    "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn",
    "## Tywysog Cymru drwy Gytundeb, 1267",
    "Wedi i’r Normaniaid oresgyn Lloegr yn 1066, gwthiodd arglwyddi Normanaidd i Gymru, ac am ddau gan mlynedd ymladdodd tywysogion Cymru i gadw eu gwlad yn rhydd. Yn y drydedd ganrif ar ddeg cododd tywysogion Gwynedd Gymru bron yn un wladwriaeth eto. Llywelyn ap Gruffudd, ŵyr Llywelyn Fawr, a aeth bellaf o’r cyfan.",
    "Yn gynnar yn 1258 roedd pob tywysog o Gymro ond un o’i blaid. Mewn cynulliad o wŷr blaenaf Cymru gyfan derbyniodd wrogaeth a llw’r arglwyddi llai, ac o hynny ymlaen galwodd ei hun yn ‘dywysog Cymru’. Ysgrifennodd Lloyd na fwriadai i’r arglwyddiaeth hon dros Gymru gyfan fod yn ffurf yn unig. Ar 18 Mawrth 1258 gwnaeth Llywelyn a’i gefnogwyr Cymreig gynghrair â grŵp o uchelwyr Albanaidd dan arweiniad Walter Comyn, Iarll Menteith, ac ynddo mae’r teitl newydd yn ymddangos am y tro cyntaf y gellir ei ddyddio." + c("title", "comyn"),
    "!! trea-llywelyn-seal",
    "Naw mlynedd yn ddiweddarach cydnabu Lloegr ei hun y teitl. Ym Medi 1267 cyfarfu Harri III a llysgennad y Pab, Ottobon, yn Amwythig, ac ar 25 Medi cytunwyd ar delerau a roddai i Lywelyn yr hyn a geisiai. Ar 29 Medi talodd Llywelyn wrogaeth i Harri yn Rhyd Chwima, rhyd Trefaldwyn. Roedd Cytundeb Trefaldwyn, yng ngeiriau Lloyd, yn fuddugoliaeth ryfeddol. Ei brif rodd oedd i’r goron gydnabod hawl Llywelyn i ddwyn y teitl Tywysog Cymru, wedi’i gadarnhau iddo ef a’i etifeddion, gyda’r hawl i wrogaeth arglwyddi eraill Cymru, pawb ond Maredudd ap Rhys." + c("montgomery"),
    "Dyma’r agosaf sydd gan Gymru at un diwrnod pan roddodd teyrnas arall ei henw wrth y ffaith. Cydnabu Brenin Lloegr drwy gytundeb Dywysog Cymru, Cymro, yn rheoli tywysogaeth Cymru.",
    "-> event-treaty-of-montgomery.html | Cytundeb Trefaldwyn",
    "Ni chadwai Edward I yr heddwch hwnnw. Wedi rhyfel 1277 gadawodd Cytundeb Aberconwy y teitl Tywysog Cymru i Lywelyn ond cymerodd oddi arno lawer o’r tir a enillwyd yn Nhrefaldwyn." + c("aberconwy") + " Yn 1282 cododd Cymru eto, a daeth yr Archesgob Pecham i Eryri gyda chynnig i Lywelyn roi ei dir i fyny. Rhoddodd gwŷr Eryri eu hateb eu hunain: hyd yn oed pe mynnai eu tywysog eu trosglwyddo i’r brenin, ni fyddent hwy eu hunain yn gwneud gwrogaeth i unrhyw ddieithryn ‘nad ydynt yn gwybod dim am ei iaith, ei arferion na’i gyfreithiau’." + _SNOW + " Ar 11 Rhagfyr 1282 denwyd Llywelyn i fagl ger Llanfair-ym-Muallt, wedi’i fradychu gan addewidion o gymorth, a’i ladd. Collwyd y dywysogaeth, ac yn 1284 gosododd Statud Rhuddlan sut y byddai ei thiroedd yn cael eu llywodraethu dan goron Lloegr." + c("rhuddlan") + " Ni chollwyd y genedl a lefarodd drwy wŷr Eryri.",
    "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
    "## Owain Glyndŵr a Senedd Cymru",
    "Ar 16 Medi 1400 cyhoeddodd dilynwyr Owain Glyndŵr ef yn Dywysog Cymru yng Nglyndyfrdwy, yn ôl traddodiad ar y twmpath rhwng Llangollen a Chorwen sy’n dal i ddwyn ei enw." + _OWAIN1400 + " O fewn pedair blynedd daliai’r rhan fwyaf o’r wlad. Yn 1404 cipiodd Aberystwyth a Harlech ac roedd yn feistr ar orllewin Cymru o fôr i fôr." + _OWAIN1404,
    "!! place-machynlleth",
    "Ym Mehefin 1404 cynhaliodd Owain ei senedd gyntaf, ym Machynlleth. Ar 14 Gorffennaf seliodd ei genhadon, Gruffudd Yonge a John Hanmer, gytundeb cynghrair â Siarl VI o Ffrainc ym Mharis." + _OWAIN1404 + " Yn ôl traddodiad fe’i coronwyd yn Dywysog Cymru ym Machynlleth gerbron cenhadon o Ffrainc, yr Alban a Chastilia." + _CROWN + " Cyfarfu ail senedd yn Harlech yn 1405, gyda phedwar gŵr wedi’u galw o bob cwmwd yng Nghymru, fel y galwodd Hywel Dda wŷr o bob cantref gynt. Datganodd y cynulliadau hynny fod Cymru’n genedl ac Owain yn dywysog arni." + _PARL,
    "-> place-machynlleth.html | Machynlleth",
    "Ar 31 Mawrth 1406, ym Mhennal, gosododd Owain allan mewn llythyr at Siarl VI o Ffrainc, y ceisiai ei gefnogaeth, y wlad a fwriadai ei chodi. Fel rhan o’r gynghrair honno cynigiodd gydnabod Bened XIII o Avignon yn bab." + c("pennal") + " Tyddewi fyddai archesgobaeth Cymru. Byddai ei hesgobion a’i chlerigwyr yn wŷr ‘sy’n gwybod ein hiaith’. A byddai gan Gymru ‘ddwy brifysgol neu fan astudio cyffredinol, sef un yng ngogledd Cymru a’r llall yn ne Cymru’." + _PEN + " Mae’r llythyr wedi’i ddyddio ‘yn chweched flwyddyn ein teyrnasiad’: cyfrifai Owain ei deyrnasiad yn deyrnasiad tywysog Cymru rydd." + _PEN,
    "-> story-pennal-letter.html | Llythyr Pennal",
    "## Cenedl Heb Wladwriaeth",
    "Wedi Owain nid oedd gan Gymru dywysog na senedd ei hun am bron i chwe chan mlynedd. Cyfeddiannodd Deddfau Cyfreithiau yng Nghymru 1535 a 1542 Gymru i Loegr, a gosododd Deddf Cymru a Berwick 1746 fod ‘Lloegr’ mewn Deddf Seneddol yn cynnwys Cymru." + _UNION + c("acts") + " Eto ni phylodd y wlad. Cariwyd hi drwy’r cyfan gan ei hiaith, ei chapeli, ei heisteddfodau a’i hymdeimlad ohoni ei hun.",
    "Gam wrth gam, enwyd Cymru eto yn y gyfraith. Roedd Deddf Cau ar y Sul (Cymru) 1881 yn garreg filltir, yn gyfraith i Gymru’n unig: caeodd y tafarnau ar y Sul, er i Sir Fynwy gael ei gadael allan ohoni." + c("senedd", "acts") + " Ar 20 Rhagfyr 1955 cydnabu’r llywodraeth Gaerdydd yn brifddinas Cymru, wedi galwad fawr o bob rhan o Gymru, gan ddweud nad oedd angen unrhyw fesurau ffurfiol." + _CAP + " Wedi etholiad 1964 daeth Ysgrifennydd Gwladol Cymru, ac yn 1965 y Swyddfa Gymreig." + c("senedd") + " Daeth adran 4 o Ddeddf yr Iaith Gymraeg 1967 â’r rheol fod ‘Lloegr’ yn cynnwys Cymru i ben ar gyfer pob Deddf a basiwyd wedyn, a diddymodd Deddf Dehongli 1978 Ddeddf 1746." + c("acts"),
    "## Y Senedd",
    "Ar Ddydd Gŵyl Dewi 1979 gwrthododd refferendwm gynulliad i Gymru. Gofynnwyd i bobl Cymru eto yn 1997, a’r tro hwn dywedasant ie, o 6,721 o bleidleisiau. Rhoddodd Deddf Llywodraeth Cymru 1998 ei sail gyfreithiol i Gynulliad Cenedlaethol Cymru, a chyfarfu gyntaf yn 1999." + c("senedd"),
    "!! place-senedd",
    "Agorwyd adeilad newydd y Senedd ym Mae Caerdydd ar Ddydd Gŵyl Dewi 2006. O 2007 gallai’r Cynulliad basio Mesurau, ei gyfreithiau ei hun ar faterion penodol, ac wedi trydydd refferendwm, yn 2011, gallai basio Deddfau mewn ugain maes datganoledig. Daeth pwerau dros drethi a benthyca gyda Deddf Cymru 2014, a rhoddodd Deddf Cymru 2017 bob pŵer nas cadwyd yn ôl i San Steffan i’r Senedd, o Ebrill 2018. Ar 6 Mai 2020 daeth y Cynulliad yn Senedd Cymru, ac yn etholiad y Senedd yn 2021 pleidleisiodd pobl ifanc 16 ac 17 oed am y tro cyntaf." + c("senedd", "laws") + " Yn 2024 pleidleisiodd y Senedd dros ffordd newydd o ethol ei Haelodau, o 43 pleidlais i 16, ac etholwyd y Senedd gyntaf felly yn 2026." + _BIG,
    "Felly, chwe chanrif wedi seneddau Machynlleth a Harlech, mae’r Cymry eto’n llunio eu cyfreithiau eu hunain, yn eu senedd eu hunain, yn eu dwy iaith.",
    "-> story-long-road-to-the-senedd.html | Y Ffordd Hir i’r Senedd",
    "## Yr Ateb",
    "Pryd daeth Cymru’n wlad? Roedd y Cymry’n bobl â’u henw eu hunain yn y seithfed ganrif, a’r enw hwnnw’n golygu ‘cyd-wladwyr’. Roedd gan eu tir ffin yng Nghlawdd Offa erbyn diwedd yr wythfed ganrif. Daeth Rhodri Mawr â Gwynedd, Powys a Seisyllwg dan un brenin yn y nawfed. Rhoddodd Hywel Dda un gyfraith i’r cyfan yn y ddegfed. Rheolodd Gruffudd ap Llywelyn bob rhan ohono o 1055 hyd 1063. Cydnabu Brenin Lloegr ei Dywysog Cymru drwy Gytundeb Trefaldwyn yn 1267, a rhoddodd Owain Glyndŵr senedd iddo yn 1404.",
    "Felly roedd Cymru’n wlad ymhell cyn i’r rhan fwyaf o wladwriaethau Ewrop gael eu ffiniau presennol. Collodd ei thywysogion, ond ni chollodd erioed ei henw, ei hiaith na’i phobl. Saif y Senedd sy’n cyfarfod ym Mae Caerdydd heddiw ar ben draw’r ffordd hir honno, ac mae’r ffordd yn dechrau gyda phobl a ddewisodd, bedair canrif ar ddeg yn ôl, alw ei gilydd yn Gymry.",
    "## Darllen Pellach",
    "Mae A History of Wales J. E. Lloyd (1911) yn adrodd hanes yr enw Cymry, Clawdd Offa, Rhodri Mawr, Hywel Dda, Gruffudd ap Llywelyn a Chytundeb Trefaldwyn yn llawn, ac mae’r ddwy gyfrol am ddim ar yr Internet Archive. Mae gan y Bywgraffiadur Cymreig fywgraffiadau Hywel Dda, Gruffudd ap Llywelyn ac Owain Glyndŵr. Mae Cymdeithas Owain Glyndŵr yn adrodd hanes seneddau 1404 a 1405, ac mae hanes datganoli’r Senedd ei hun yn dilyn y ffordd o 1881 hyd heddiw.",
]

STORY = dict(id="when-did-wales-become-a-country", era="kings", art="castle", mins=12, figs={},
  people=["cadwallon", "rhodri-mawr", "hywel-dda", "gruffudd-ap-llywelyn", "llywelyn-ap-gruffudd", "owain-glyndwr"],
  places=["offasdyke", "machynlleth", "senedd"],
  links=[("kings.html", "Kings and Princes of Wales", "Brenhinoedd a Thywysogion Cymru"),
         ("person-gruffudd-ap-llywelyn.html", "Gruffudd ap Llywelyn", "Gruffudd ap Llywelyn"),
         ("person-hywel-dda.html", "Hywel Dda", "Hywel Dda"),
         ("person-rhodri-mawr.html", "Rhodri Mawr", "Rhodri Mawr"),
         ("person-llywelyn-ap-gruffudd.html", "Llywelyn ap Gruffudd", "Llywelyn ap Gruffudd"),
         ("person-owain-glyndwr.html", "Owain Glyndŵr", "Owain Glyndŵr"),
         ("place-offasdyke.html", "Offa’s Dyke", "Clawdd Offa"),
         ("event-treaty-of-montgomery.html", "The Treaty of Montgomery", "Cytundeb Trefaldwyn"),
         ("story-pennal-letter.html", "The Pennal Letter", "Llythyr Pennal"),
         ("story-long-road-to-the-senedd.html", "The Long Road to the Senedd", "Y Ffordd Hir i’r Senedd")],
  en=TITLE, cy=TITLE_CY,
  sumEn="When was Wales made a country? Step by step, by the Cymry themselves: the name Cymry in the seventh century, the border of Offa’s Dyke, Rhodri Mawr, one law under Hywel Dda, Gruffudd ap Llywelyn king of all Wales 1055–1063, the Treaty of Montgomery in 1267, Owain Glyndŵr’s parliament of 1404, and the Senedd.",
  sumCy="Pryd y gwnaed Cymru’n wlad? Gam wrth gam, gan y Cymry eu hunain: yr enw Cymry yn y seithfed ganrif, ffin Clawdd Offa, Rhodri Mawr, un gyfraith dan Hywel Dda, Gruffudd ap Llywelyn yn frenin Cymru gyfan 1055–1063, Cytundeb Trefaldwyn yn 1267, senedd Owain Glyndŵr yn 1404, a’r Senedd.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "when-did-wales-become-a-country": dict(cy_slug="pryd-daeth-cymru-yn-wlad", picture="g:place-offasdyke",
        related=["long-road-to-the-senedd", "pennal-letter", "hywel"],
        subjects=["kings"], dwb=[],
        refs=[(_B, "J. E. Lloyd", "A History of Wales from the Earliest Times to the Edwardian Conquest, 2 vols", "Longmans, Green, London, 1911",
               "The name Cymry, Offa’s Dyke, Rhodri Mawr, Hywel Dda, Gruffudd ap Llywelyn and the Treaty of Montgomery, told in full.",
               "Yr enw Cymry, Clawdd Offa, Rhodri Mawr, Hywel Dda, Gruffudd ap Llywelyn a Chytundeb Trefaldwyn, yn llawn.", "https://archive.org/details/historyofwalesfr01lloyuoft"),
              (_B, "P. C. Bartrum", "A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000", "National Library of Wales, Aberystwyth, 1993",
               "Cadwallon, the poem Moliant Cadwallon, and Dewi in Armes Prydein.", "Cadwallon, y gerdd Moliant Cadwallon, a Dewi yn Armes Prydein.", _WCD),
              (_W, "Dictionary of Welsh Biography", "Hywel Dda; Gruffudd ap Llywelyn; Owain Glyndŵr", "National Library of Wales",
               "The king who gave Wales one law, the king of all Wales, and the prince of the parliaments.",
               "Y brenin a roddodd un gyfraith i Gymru, brenin Cymru gyfan, a thywysog y seneddau.", "https://biography.wales/"),
              (_W, "Owain Glyndŵr Society", "Glyndŵr’s parliaments; 1404", "online",
               "The parliaments at Machynlleth (1404) and Harlech (1405) and the treaty with France.",
               "Seneddau Machynlleth (1404) a Harlech (1405) a’r cytundeb â Ffrainc.", "https://owain-glyndwr.wales/parliaments.html"),
              (_W, "Senedd Cymru", "History of devolution", "online",
               "From the Sunday Closing Act of 1881 to the National Assembly of 1999 and the Senedd of 2020.",
               "O Ddeddf Cau ar y Sul 1881 hyd Gynulliad Cenedlaethol 1999 a Senedd 2020.", _SENEDD)]),
}
