"""Llanbedrgoch, Anglesey: the walled trading and power centre of the kings of Gwynedd in the Viking age; the ten-minute
page (Ifan, 6 December 2026: "All the homes and palaces of the Kings and princes need pages", then "Write 1 royal homes
page, such as Llys Nefyn"). Same format as src/place_long_palace_llys_nefyn.py; the place id is "llanbedrgoch", so the
page is place-llanbedrgoch.html.

New sources, prefix lbg-, each opened and read on 7 December 2026: Chris Catling, "Llanbedrgoch: exploring a unique early
medieval trading centre on Anglesey", Current Archaeology 435 (May 2026), the full feature on the-past.com, written from
Mark Redknap's excavation report of 2026; Amgueddfa Cymru, "Science brings to life the witnesses to the Viking-age in
North Wales" (2007); HeritageDaily, 26 October 2012, the National Museum's press release on the 2012 season; J. E. Lloyd,
A History of Wales (1911), vol. I, the Internet Archive text (pp. 323–327, 330–331, 351–352); Samuel Lewis, A
Topographical Dictionary of Wales (1834), vol. II, "Llanbedr-goch" (Internet Archive text).
Left out for want of a source that could be opened here: Coflein (refused the fetch), British History Online (asked for a
captcha), and Redknap's 2026 Oxbow report itself, known here only through Current Archaeology.
House rules (EDITORIAL.md): proud of the kings of Gwynedd; no Viking kingdom took root in Wales; the Cymry, Cymraeg;
English place names on English pages; miles, not km; "AD" before 1000.
"""
from person_long_common import src

LONG, CITES = {}, {}

_LLOYD_T = "A History of Wales from the Earliest Times to the Edwardian Conquest"
_LLOYD_BY = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_V1 = "https://archive.org/details/historyofwalesfr01lloyuoft"


def _l(key, pages, note_en, note_cy):
    CITES[key] = src("Lloyd, History of Wales", "Lloyd, History of Wales", f"{_LLOYD_T}, vol. I, {pages}", _LLOYD_BY[0], _LLOYD_BY[1],
                     note_en, note_cy, url=_V1)


CITES["lbg-ca"] = src(
    "Current Archaeology 435", "Current Archaeology 435",
    "Llanbedrgoch: exploring a unique early medieval trading centre on Anglesey",
    "Chris Catling, Current Archaeology, issue 435 (May 2026), from Mark Redknap, From Farm to Viking-Age Trading Centre (Oxbow, 2026)",
    "Chris Catling, Current Archaeology, rhifyn 435 (Mai 2026), o lyfr Mark Redknap, From Farm to Viking-Age Trading Centre (Oxbow, 2026)",
    "Metal-detector finds of 9th-century Carolingian coins led the National Museum to send Mark Redknap, who led ten seasons "
    "from 1994 to 2012 at the farm of Y Glyn, about 0.6 miles from the sea; a hoard of complete silver arm-rings found "
    "1887–1894 about a mile north-east is linked with Ingimund, expelled from Dublin in AD 902; the small enclosure dates "
    "from the AD 540s to 650s, the larger one, with a rampart 2–2.2 m wide faced with clay-bonded stone and enclosing about "
    "2 acres, from the 650s to the 990s; a spring with a stone-lined cistern 4 m square and steps; Building 1, a hall with "
    "a central hearth, benching, a paved south end with quern fragments and a sunken north end, out of use by about AD 970; "
    "a bakehouse oven by the spring (AD 656–775, upper fill AD 772–901); the larger site five times bigger than early "
    "princely sites in north-west Wales, an estate centre rearing cattle; coins: a penny of Cynethryth, a small hoard from Cae "
    "Howel of eight Carolingian coins of Melle with a penny of Archbishop Wulfred, lost about AD 850, two Northumbrian "
    "stycas, three fragments of dirhams, two mid-10th-century pennies (one of Eadmund I); hacksilver of 6.7 g to 0.3 g with "
    "test nicks; the largest group of lead weights from any early medieval site in Wales, one with an enamelled cross, one "
    "with a gilt brooch terminal; iron, gold, silver, copper alloy, lead and tin worked; all stages of textile making; "
    "antler and leather; querns made on site; goods from England, Wales, Scotland, Ireland and Scandinavia; the larger "
    "enclosure perhaps a response to Edwin of Northumbria’s invasion of AD 629; Dublin founded as a longphort in AD 841, "
    "80 miles to the west, a day’s sail; trade inside the enclosure suggests tolls on ships and cargo, with a watch on Red "
    "Wharf Bay and Benllech Sands; ‘arguably the rulers of the kingdom of Gwynedd, from their royal court in Aberffraw, "
    "some 25 miles away’, gained income and access to Atlantic trade; conflicts from AD 854; no clear sign of burning; five "
    "10th-century burials outside the enclosure, not local by isotopes; Ingimund held Osmeliaun and was driven off by "
    "Cadell son of Rhodri; decline from about 950; the rampart stones reused in field walls; 17th-century field names Cae "
    "yr Myrddyn Llwyd and Cae yr Merddyn Mawr; the farmhouse of 1613 with plasterwork and the Bold family motto ‘Duw a "
    "digon’; a Thor’s hammer pendant reduced to hacksilver.",
    "Arweiniodd darganfyddiadau chwilwyr metel o geiniogau Carolingaidd o’r nawfed ganrif yr Amgueddfa Genedlaethol i anfon "
    "Mark Redknap, a arweiniodd ddeg tymor o 1994 hyd 2012 ar fferm Y Glyn, tua hanner milltir o’r môr; cysylltir celc o "
    "freichledau arian cyfan a gafwyd 1887–1894 tua milltir i’r gogledd-ddwyrain ag Ingimund, a yrrwyd o Ddulyn yn 902 OC; "
    "mae’r lloc bach yn perthyn i’r 540au–650au OC, a’r un mwy, gyda rhagfur 2–2.2 m o led ag wyneb o gerrig a chlai yn "
    "amgáu tua dwy erw, i’r 650au–990au; ffynnon a chistern carreg 4 m wrth 4 m a grisiau; Adeilad 1, neuadd ag aelwyd "
    "ganol, meinciau, pen deheuol palmantog â darnau o freuanau a phen gogleddol suddedig, allan o ddefnydd erbyn tua 970 "
    "OC; popty wrth y ffynnon (656–775 OC, llenwad uchaf 772–901 OC); y safle mwy bum gwaith yn fwy na safleoedd tywysogaidd "
    "cynnar y gogledd-orllewin, canolfan ystad yn magu gwartheg; ceiniogau: ceiniog Cynethryth, celc bach o Gae Howel o wyth "
    "ceiniog Carolingaidd o Melle gyda cheiniog yr Archesgob Wulfred, a gollwyd tua 850 OC, dwy styca o Northumbria, tri "
    "darn o ddirhamau, dwy geiniog o ganol y ddegfed ganrif (un o eiddo Eadmund I); arian darn o 6.7 g i 0.3 g â rhiciau "
    "prawf; y casgliad mwyaf o bwysau plwm o unrhyw safle canoloesol cynnar yng Nghymru, un â chroes enamel, un â therfyn "
    "tlws goreurog; gweithid haearn, aur, arian, aloi copr, plwm a thun; pob cam o wneud tecstilau; corn carw a lledr; "
    "gwneid breuanau yno; nwyddau o Loegr, Cymru, yr Alban, Iwerddon a Sgandinafia; efallai mai ymateb i ymosodiad Edwin o "
    "Northumbria yn 629 OC oedd y lloc mwy; sefydlwyd Dulyn yn longphort yn 841 OC, 80 milltir i’r gorllewin, diwrnod o "
    "hwylio; mae masnachu y tu mewn i’r lloc yn awgrymu tollau ar longau a llwythi, gyda gwylio dros Draeth Coch a Thraeth "
    "Benllech; cafodd rheolwyr teyrnas Gwynedd, o’u llys yn Aberffraw tua 25 milltir i ffwrdd, incwm a mynediad i fasnach "
    "yr Iwerydd; gwrthdaro o 854 OC; dim arwydd clir o losgi; pum claddiad o’r ddegfed ganrif y tu allan i’r lloc, nid yn "
    "lleol yn ôl yr isotopau; daliodd Ingimund Osmeliaun a’i yrru ymaith gan Gadell fab Rhodri; dirywiad o tua 950; "
    "ailddefnyddio cerrig y rhagfur mewn waliau caeau; enwau caeau o’r ail ganrif ar bymtheg, Cae yr Myrddyn Llwyd a Chae yr "
    "Merddyn Mawr; ffermdy 1613 â gwaith plastr ac arwyddair teulu Bold, ‘Duw a digon’; crogdlws morthwyl Thor a droed yn "
    "arian darn.",
    url="https://the-past.com/current-archaeology/435/feature/llanbedrgoch-exploring-a-unique-early-medieval-trading-centre-on-anglesey/")
CITES["lbg-amg"] = src(
    "Amgueddfa Cymru, 2007", "Amgueddfa Cymru, 2007",
    "Science brings to life the witnesses to the Viking-age in North Wales",
    "Amgueddfa Cymru – Museum Wales, 1 May 2007", "Amgueddfa Cymru, 1 Mai 2007",
    "Excavations by the National Museum have unlocked details of life in 9th- and 10th-century Wales at a high-status site; in "
    "1998 five skeletons were found in the upper fill of a ditch just outside the defensive wall on the west side, aligned "
    "north or south, in shallow graves, some covered by stones from the collapsing wall, so buried shortly before the site "
    "was abandoned; they date to the second half of the 10th century, ‘a period when Vikings on the Isle of Man effectively "
    "controlled Gwynedd, and may have had bases on Anglesey’; perhaps victims of raiding, ‘perhaps in the form of hostages "
    "or slaves’; similar features of the skulls suggest the people were related; four faces were recreated and cast in brass.",
    "Mae cloddiadau’r Amgueddfa Genedlaethol wedi datgloi manylion bywyd yng Nghymru’r nawfed a’r ddegfed ganrif ar safle o "
    "statws uchel; yn 1998 cafwyd pum ysgerbwd yn llenwad uchaf ffos yn union y tu allan i’r mur amddiffynnol ar yr ochr "
    "orllewinol, yn gorwedd i’r gogledd neu’r de, mewn beddau bas, rhai dan gerrig o’r mur a oedd yn dymchwel, felly fe’u "
    "claddwyd ychydig cyn gadael y safle; maent yn perthyn i ail hanner y ddegfed ganrif, pan oedd Llychlynwyr Ynys Manaw i "
    "bob pwrpas yn rheoli Gwynedd ac efallai â chanolfannau ym Môn; efallai mai dioddefwyr ymosodiadau oeddent, ‘fel "
    "gwystlon neu gaethion efallai’; mae nodweddion tebyg y penglogau’n awgrymu eu bod yn perthyn; ail-grëwyd pedwar wyneb "
    "a’u castio mewn pres.",
    url="https://museum.wales/articles/1346/Science-brings-to-life-the-witnesses-to-the-Viking-age-in-North-Wales")
CITES["lbg-hd"] = src(
    "HeritageDaily, 2012", "HeritageDaily, 2012",
    "New skeleton discovery at Llanbedrgoch, Anglesey sheds further light on the Vikings in Wales",
    "HeritageDaily, 26 October 2012, reproduced from Amgueddfa Cymru – National Museum Wales",
    "HeritageDaily, 26 Hydref 2012, o ddatganiad Amgueddfa Cymru",
    "A new burial in a shallow grave added to the group of five (two adolescents, two adult males and one woman) found in "
    "1998–99; ‘originally thought to be victims of Viking raiding … this interpretation is now being revised’: isotope "
    "analysis by Dr Katie Hemer of Sheffield University shows the males were not local and may have spent their early years "
    "in north-west Scotland or Scandinavia; 7th-century silver and bronze sword and scabbard fittings suggest a warrior elite; "
    "Edwin of Northumbria subjugated Anglesey and Man until Cadwallon, with Penda, killed him in AD 633; ten summer seasons; "
    "found in 1994 from detector finds: a penny of Cynethryth (AD 787–792), a penny of Wulfred of Canterbury (about AD 810), "
    "deniers of Louis the Pious and Charles the Bald, and three lead weights of Viking type; a 2.2 m stone rampart; "
    "semi-worked silver, casting waste and a fragment of an Islamic silver coin confirm a place for making and trading goods "
    "in the 10th century.",
    "Claddiad newydd mewn bedd bas yn ychwanegu at y grŵp o bump (dau lanc, dau ddyn ac un wraig) a gafwyd yn 1998–99; credid "
    "ar y dechrau mai dioddefwyr ymosodiadau’r Llychlynwyr oeddent, ond mae’r dehongliad yn cael ei adolygu: dengys "
    "dadansoddiad isotopau gan Dr Katie Hemer o Brifysgol Sheffield nad oedd y dynion yn lleol ac efallai iddynt dreulio’u "
    "blynyddoedd cynnar yng ngogledd-orllewin yr Alban neu Sgandinafia; mae ffitiadau cleddyf a gwain o arian ac efydd o’r "
    "seithfed ganrif yn awgrymu dosbarth o ryfelwyr; darostyngodd Edwin o Northumbria Fôn a Manaw nes i Gadwallon, gyda "
    "Penda, ei ladd yn 633 OC; deg tymor haf; darganfuwyd yn 1994 o ganfyddiadau datgelwyr: ceiniog Cynethryth (787–792 OC), "
    "ceiniog Wulfred o Gaergaint (tua 810 OC), deniers Louis Dduwiol a Siarl Foel, a thri phwysyn plwm o fath Llychlynnaidd; "
    "rhagfur carreg 2.2 m; mae arian hanner-gweithiedig, gwastraff castio a darn o geiniog arian Islamaidd yn cadarnhau lle i "
    "wneud a masnachu nwyddau yn y ddegfed ganrif.",
    url="https://www.heritagedaily.com/2012/10/new-skeleton-discovery-at-llanbedrgoch-anglesey-sheds-further-light-on-the-vikings-in-wales-2/61198")
CITES["lbg-lewis"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "A Topographical Dictionary of Wales, vol. II, ‘Llanbedr-goch’",
    "Samuel Lewis (London: S. Lewis and Co., 1834); Internet Archive", "Samuel Lewis (Llundain: S. Lewis and Co., 1834); Internet Archive",
    "A parish in the hundred of Tyndaethwy, 7 miles west-north-west of Beaumaris, with 437 inhabitants; in old writings "
    "called Llanbedr Mathavarn Eithav; the Irish Sea forms its northern boundary and makes within the parish ‘a safe and "
    "commodious bay, or harbour, called Traeth Coch, or Red Wharf bay, in which large sloops may ride in perfect security "
    "during the severest gales’; limestone quarried on a large scale and shipped to England, Wales and Ireland; the church of "
    "St Peter ‘a small but beautiful cruciform structure, with a handsome east window, situated on a rocky eminence’.",
    "Plwyf yng nghwmwd Tyndaethwy, 7 milltir i’r gorllewin-ogledd-orllewin o Fiwmares, â 437 o drigolion; mewn hen ysgrifau "
    "fe’i gelwir yn Llanbedr Mathafarn Eithaf; Môr Iwerddon yw ei ffin ogleddol, ac mae’n gwneud o fewn y plwyf ‘fae neu "
    "harbwr diogel a hwylus o’r enw Traeth Coch’, lle gall slwpiau mawr orwedd yn gwbl ddiogel yn y stormydd gwaethaf; "
    "cloddid calchfaen ar raddfa fawr a’i allforio i Loegr, Cymru ac Iwerddon; eglwys Sant Pedr yn ‘adeilad croesffurf bach "
    "ond hardd, â ffenestr ddwyreiniol hardd, ar godiad creigiog’.",
    url="https://archive.org/details/topographicaldic12lewi")

_l("lbg-lloyd-anglesey", "p. 323",
   "In the ninth century the corn lands of Anglesey, so open to attack by sea, were exposed to continual inroads of the "
   "Northmen; the crisis brought to the front a new dynasty, which from then on swayed both North and South until the end of "
   "native rule.",
   "Yn y nawfed ganrif roedd tiroedd ŷd Môn, mor agored i ymosodiad o’r môr, yn wynebu cyrchoedd cyson gan y Gogleddwyr; "
   "dygodd yr argyfwng linach newydd i’r blaen, a fu wedyn yn llywio’r Gogledd a’r De hyd ddiwedd rheolaeth frodorol.")
_l("lbg-lloyd-merfyn", "pp. 323–324",
   "On the death of Hywel ap Rhodri Molwynog in 825 Merfyn Frych took the throne of Gwynedd and the royal seat of Aberffraw; "
   "descended from Llywarch Hen, his mother of the line of Cynan ap Rhodri; he came, in bardic tradition, ‘from the land of "
   "Manaw’; he married Nest of the royal house of Powys and for nineteen years held his power against all rivals and against "
   "the Danish irruptions, handing it on at his death in 844 to his son Rhodri the Great, who earned his title by resistance "
   "to the northern marauders and by uniting the greater part of Wales.",
   "Pan fu farw Hywel ap Rhodri Molwynog yn 825 cipiodd Merfyn Frych orsedd Gwynedd a llys brenhinol Aberffraw; disgynnai o "
   "Lywarch Hen, a’i fam o linach Cynan ap Rhodri; daeth, yn ôl traddodiad y beirdd, ‘o dir Manaw’; priododd Nest o dŷ "
   "brenhinol Powys ac am bedair blynedd ar bymtheg daliodd ei rym yn erbyn pob cystadleuydd ac yn erbyn rhuthradau’r "
   "Daniaid, gan ei drosglwyddo wrth farw yn 844 i’w fab Rhodri Mawr, a enillodd ei deitl drwy wrthsefyll y gwŷr o’r "
   "gogledd a thrwy uno’r rhan fwyaf o Gymru.")
_l("lbg-lloyd-rhodri", "pp. 326–327",
   "Anglesey was ravaged in 853 (or 854) by the Dubhgaill; in 856 Rhodri avenged it by killing their leader Horm; the "
   "‘Sunday’s fight’ in Anglesey in 877 was against a heathen foe, and the Irish chronicles say Rhodri sought safety in "
   "Ireland that year; in 878 he fell to the English, and a later rout of the English was hailed as ‘God’s vengeance for "
   "the slaughter of Rhodri’; Anarawd, the eldest son, took Anglesey and the nearby parts of Gwynedd.",
   "Anrheithiwyd Môn yn 853 (neu 854) gan y Dubhgaill; yn 856 dialodd Rhodri drwy ladd eu harweinydd Horm; roedd ‘gwaith "
   "Dyw Sul’ ym Môn yn 877 yn erbyn gelyn paganaidd, a dywed croniclau Iwerddon i Rodri geisio lloches yn Iwerddon y "
   "flwyddyn honno; yn 878 syrthiodd i’r Saeson, a chyfarchwyd trechu’r Saeson wedyn fel ‘dial Duw am ladd Rhodri’; "
   "cymerodd Anarawd, y mab hynaf, Fôn a’r rhannau o Wynedd gerllaw.")
_l("lbg-lloyd-ingimund", "pp. 330–331",
   "In 902 Dublin was cleared of its heathen folk, and many of them under Ingimund made their way to Anglesey, ‘intending, "
   "no doubt, to found a new settlement in the island’; the Welsh annal reads ‘Igmunt in insula mon uenit et tenuit maes "
   "osmeliavn’; ‘They were stoutly resisted by the inhabitants and forced to look elsewhere for a foothold’, which they "
   "found near Chester, where Æthelflæd held out against them.",
   "Yn 902 cliriwyd Dulyn o’i phaganiaid, ac aeth llawer ohonynt dan Ingimund i Fôn, gan fwriadu, mae’n siŵr, sefydlu "
   "gwladfa newydd yn yr ynys; dywed y cronicl Cymreig ‘Igmunt in insula mon uenit et tenuit maes osmeliavn’; "
   "gwrthwynebwyd hwy’n gadarn gan y trigolion a bu raid iddynt chwilio am droedle yn rhywle arall, a’i gael ger Caer, "
   "lle daliodd Æthelflæd ei thir yn eu herbyn.")
_l("lbg-lloyd-950", "pp. 351–352",
   "Between 950 and 1000 seldom more than five years passed without a recorded Danish attack on Wales; Anglesey and Llŷn "
   "suffered especially; the sack of Aberffraw, the royal seat of Gwynedd, in 968 stands alone, the other raids falling on "
   "churches: Holyhead 961, Penmon 971 and Clynnog 978; much of the plunder was captives for sale; Godfrey son of Harold "
   "ravaged Anglesey in 972, joined an attack on it in 980, and in 987 carried off two thousand captives; in 989 Maredudd "
   "ab Owain redeemed very many of his people from thraldom at a penny a head.",
   "Rhwng 950 a 1000 anaml yr âi mwy na phum mlynedd heb ymosodiad Danaidd ar Gymru a gofnodwyd; dioddefodd Môn a Llŷn yn "
   "arbennig; saif anrheithio Aberffraw, llys brenhinol Gwynedd, yn 968 ar ei ben ei hun, gan i’r cyrchoedd eraill daro "
   "eglwysi: Caergybi 961, Penmon 971 a Chlynnog 978; caethion i’w gwerthu oedd llawer o’r ysbail; anrheithiodd Godfrey fab "
   "Harold Fôn yn 972, ymunodd ag ymosodiad arni yn 980, ac yn 987 cariodd ymaith ddwy fil o gaethion; yn 989 prynodd "
   "Maredudd ab Owain lawer iawn o’i bobl yn rhydd o gaethiwed am geiniog y pen.")


LONG["llanbedrgoch"] = dict(
    en=[
        "On the east side of Anglesey, where the land slopes down to the wide red sands of Red Wharf Bay, there is a quiet "
        "field beside an old farm called Y Glyn. Nothing in it catches the eye. Yet under the grass lay one of the richest "
        "places of early medieval Wales: a walled enclosure where, in the ninth and tenth centuries, the people of Gwynedd "
        "made iron and silver, wove cloth, baked bread for a crowd, and weighed out silver with the merchants of the Irish "
        "Sea.[[cite:lbg-ca,lbg-hd]] Those who held it were, in the judgement of its excavator’s report, most likely the kings "
        "of Gwynedd themselves, ruling from their court at Aberffraw on the other side of the island.[[cite:lbg-ca]] This "
        "is the story of Llanbedrgoch, the place where the Cymry traded with the sea-kings and stood against them.",
        "|| The site | A walled enclosure of about 2 acres beside the farm of Y Glyn, Llanbedrgoch[[cite:lbg-ca]]",
        "|| In use | The great enclosure from the AD 650s until the 990s[[cite:lbg-ca]]",
        "|| Excavated | Ten seasons, 1994 to 2012, by Amgueddfa Cymru, led by Mark Redknap[[cite:lbg-ca,lbg-hd]]",
        "|| Kingdom | Gwynedd, whose chief court was at Aberffraw, 25 miles away[[cite:lbg-ca]]",
        "## Found by a Queen’s Penny",
        "The story of the modern discovery begins with a handful of metal. In the early 1990s people with metal detectors "
        "began bringing finds from a field at Llanbedrgoch to the National Museum in Cardiff to be named. They were not the "
        "kind of thing anyone expected on a farm in Anglesey. There was a silver penny of Cynethryth, the queen of Offa of "
        "Mercia, struck between AD 787 and 792. There was a penny of Wulfred, Archbishop of Canterbury, from about AD 810. "
        "There were silver deniers of the Frankish emperors Louis the Pious and Charles the Bald, and three lead weights of "
        "the kind used by Viking traders.[[cite:lbg-hd]]",
        "The museum sent Mark Redknap, its curator of medieval archaeology, to look. In 1994 he and his team opened the "
        "first trench, and they came back for ten summer seasons, the last in 2012, with students and volunteers working "
        "beside the museum’s staff.[[cite:lbg-ca,lbg-hd]] What they uncovered, in Redknap’s words as reported in Current "
        "Archaeology, was a settlement ‘with a form unparalleled in Wales’. The full report came out in 2026, and it has "
        "changed the whole picture of Wales in the Viking age.[[cite:lbg-ca]]",
        "## The Haven of Traeth Coch",
        "To understand why such a place grew here, look at the sea. Red Wharf Bay, Traeth Coch in Cymraeg, is a broad, "
        "sandy bay on the north-east coast of the island. Samuel Lewis, writing in 1834, called it ‘a safe and commodious "
        "bay, or harbour … in which large sloops may ride in perfect security during the severest gales’.[[cite:lbg-lewis]] "
        "A thousand years earlier it offered the same shelter to the ships that crossed the Irish Sea.",
        "Dublin lay about 80 miles to the west, a single day’s sailing away, and the Isle of Man about two days. From the "
        "bay a traveller could go inland across Anglesey, or cross the Menai Strait to the mainland of Wales, or sail on "
        "up and down the western coast of Britain.[[cite:lbg-ca]] The enclosure stood a little inland, just over half a "
        "mile from the sea, on well-drained ground above the landing place, with a clear view of the boats coming into "
        "Red Wharf Bay and onto Benllech Sands to the north.[[cite:lbg-ca]]",
        "The people of this coast already knew that the sea brought silver. Between 1887 and 1894 men quarrying limestone "
        "about a mile to the north-east of the farm found a hoard of silver arm-rings, made in the style of the Norse "
        "settlers of Ireland. Unlike most silver of the time they had not been cut up, and they have been linked with the "
        "followers of Ingimund, who came to Anglesey after being driven out of Dublin in AD 902.[[cite:lbg-ca]]",
        "-> place-penmon.html | Penmon, the old church on the same coast",
        "## From Farm to Royal Centre",
        "Llanbedrgoch did not begin as a trading place. Under the later walls lay a small farm of the late Roman age, "
        "ringed by a ditch, much like the many small farms of Anglesey and north-west Wales in every period back to the "
        "Iron Age.[[cite:lbg-ca]] Its people were less tied to the Roman army and state than those of the south, and they "
        "carried on their lives when Roman rule came to an end.",
        "Then, in the middle of the seventh century, everything changed. The old ditch was filled in and a new and much "
        "larger one dug, with a strong rampart behind it, two to two and a quarter metres wide and faced with walls of "
        "stone bedded in clay. The new defences took in about 2 acres, three times the space of the old farm, and they "
        "closed round a natural spring that still gives fresh water today. The spring was turned into a great "
        "stone-lined cistern, 4 metres square, with steps down one side to reach the water.[[cite:lbg-ca]]",
        "Why build such a wall? The report links it with the troubles of the age. In AD 629 Edwin, king of Northumbria, "
        "invaded Gwynedd, and the island suffered. The museum’s account of 2012 adds that Edwin held Anglesey and Man until "
        "Cadwallon of Gwynedd, in alliance with Penda of Mercia, struck back and killed him in AD 633.[[cite:lbg-ca,lbg-hd]] "
        "In those same years someone of rank lived at Llanbedrgoch: silver and bronze fittings from swords and scabbards "
        "of the seventh century show that a company of warriors was there.[[cite:lbg-hd]]",
        "The new place was big. It was five times the size of some early princely sites in north-west Wales and as large "
        "as the centres of royal estates elsewhere in Britain. Its rubbish heaps, full of charcoal and animal bone, show "
        "a busy estate that raised cattle above all, and sent out its surplus animals, raw materials and finished goods.[[cite:lbg-ca]] "
        "This is the kind of place the old Welsh laws describe: a centre where the produce of the land was gathered for "
        "its lord.",
        "-> person-cadwallon.html | Cadwallon ap Cadfan, the king who struck back",
        "## The Hall by the Hearth",
        "Centuries of ploughing had scraped away much of what stood inside the wall, but the team found enough to bring "
        "some of the buildings back. In the earlier centuries the houses were rectangular, with their posts set straight "
        "into the ground. From the ninth century the builders set the timber walls on sills of wood or low walls of "
        "stone, which kept them from rotting.[[cite:lbg-ca]]",
        "The best preserved was a hall, called Building 1. In its middle burned a rectangular hearth, ringed with stones "
        "cracked by long use and mended more than once. Around three sides were clear spaces where low wooden benches must "
        "have stood, for sitting by day and sleeping at night. The south end, by the gable door, was paved with slabs of "
        "limestone, among them broken quernstones. The north end, nearest the fire, was dug half a metre down into the "
        "rock, making a warm, sunken floor. The hearth was last lit about AD 970.[[cite:lbg-ca]] The roof was most likely "
        "of thatch, straw, reed or rush, or of heather and turf, and the walls of wattle coated with clay, perhaps painted.",
        "Beside the spring stood a bakehouse with a large, purpose-built oven of limestone set in clay, its dome made of "
        "clay pressed by hand. Its charcoal shows it was first used between AD 656 and 775 and again between AD 772 and "
        "901.[[cite:lbg-ca]] A household that needed its own bakehouse was feeding a great many mouths: workers, "
        "warriors, traders and guests.",
        "## The Kings of Gwynedd",
        "Who held this place? No charter names its lord, but the report points to the kings of Gwynedd, ruling from "
        "Aberffraw about 25 miles away on the south-west coast of the island. Whoever controlled Llanbedrgoch had a "
        "rich income and a door into the trade of the whole Atlantic seaboard.[[cite:lbg-ca]]",
        "The ninth century, when the trading place was at its height, was the age of a new royal house in Gwynedd. In "
        "825 the old line of Maelgwn Gwynedd came to an end, and Merfyn Frych, Merfyn the Freckled, took the throne and "
        "the royal seat of Aberffraw. He was descended from Llywarch Hen, and the bards said he came ‘from the land of "
        "Manaw’. For nineteen years he held his kingdom against every rival and against the raids of the Danes, and when "
        "he died in 844 he handed it to his son Rhodri.[[cite:lbg-lloyd-merfyn]]",
        "Rhodri earned the name Mawr, the Great. J. E. Lloyd wrote that no one would contest his right to the title, "
        "won ‘not only by strenuous and gallant resistance to the northern marauders, but even more by his success in "
        "uniting the greater part of Wales’.[[cite:lbg-lloyd-merfyn]] Anglesey was raided in 853 or 854 by the Dubhgaill, "
        "the ‘dark foreigners’ newly come into Irish waters. In 856 Rhodri took his revenge and killed their leader, "
        "Horm.[[cite:lbg-lloyd-rhodri]] The fame of that victory reached far beyond Wales.",
        "He fought them to the end of his life. In 877 came the ‘Sunday’s fight’ in Anglesey, and that year Rhodri crossed "
        "for a time to Ireland. He was back in 878, only to fall in battle with the English, and when the men of Gwynedd "
        "later routed an English army they hailed it as ‘God’s vengeance for the slaughter of Rhodri’. His eldest son, "
        "Anarawd, took Anglesey and the lands of Gwynedd near it.[[cite:lbg-lloyd-rhodri]]",
        "Llanbedrgoch was the kind of place such kings needed. The sea brought danger, but it also brought silver, and a "
        "king who could guard a safe harbour, keep the peace of its market and take a toll on every cargo could reward "
        "his warriors and keep his court. The report notes that the trading at Llanbedrgoch seems to have been done inside "
        "the walls rather than on the open beach, which suggests that ships and goods paid their dues there.[[cite:lbg-ca]]",
        "-> place-aberffraw.html | Aberffraw, the chief court of Gwynedd",
        "-> person-merfyn-frych.html | Merfyn Frych, founder of the royal house",
        "-> person-rhodri-mawr.html | Rhodri Mawr, Rhodri the Great",
        "-> event-rhodri-mawr-defeats-the-vikings.html | Rhodri Mawr defeats the Vikings, AD 856",
        "## Silver, Coins and Weights",
        "The finds from Llanbedrgoch tell of a busy market. The oldest coin is the penny of Queen Cynethryth. Just to the "
        "west, in a field called Cae Howel, a small purse of coins had been lost or hidden about AD 850: eight silver "
        "pennies of the Franks, struck at Melle in western France, with a penny of Archbishop Wulfred. Inside the "
        "enclosure were two Northumbrian stycas of the ninth century, three scraps of Islamic silver dirhams of the tenth, "
        "and two silver pennies of the mid-tenth century, one of them of the English king Eadmund.[[cite:lbg-ca]] A "
        "fragment of an Islamic coin, carried along the trade roads from central Asia to Scandinavia and on to the west, "
        "turned up again in the last season of 2012.[[cite:lbg-hd]]",
        "Coins were only part of it. Much of the trade of the Viking age was paid in silver by weight, and the team found "
        "hacksilver, silver cut up for use as money: pieces of ingots, of arm-rings, of sheet silver, weighing from 6.7 "
        "grams down to a third of a gram. Many carry little nicks and scratches. Those were tests, made by a careful buyer "
        "to be sure that a piece was solid silver and not a plated fake.[[cite:lbg-ca]]",
        "To weigh the silver, traders used lead weights, and Llanbedrgoch has given up more of them than any other early "
        "medieval site in Wales. They were spread all over the enclosure and did not come from one set. Two are "
        "beautiful: one bears a square cross once filled with red and yellow enamel, and another has set into it the end "
        "of a gilded brooch carved with an interlace knot.[[cite:lbg-ca]] Weights like these are known from the Viking "
        "winter camps of England and from the towns of York, Dublin and Waterford, which shows how far the merchants who "
        "came to Traeth Coch had travelled.[[cite:lbg-ca]]",
        "One small find sums up the place. It is a silver Thor’s hammer, a charm that a Norse traveller once wore round "
        "the neck. At Llanbedrgoch its loop and shaft had been cut off, and it had become simply a piece of silver to be "
        "weighed and spent.[[cite:lbg-ca]] In this market of the Cymry, the visitors’ silver went into the scales like "
        "anyone else’s.",
        "## The Craftsmen of the Enclosure",
        "Llanbedrgoch was a workshop as well as a market. Slag from smithing lay thick in parts of the site, and the smiths "
        "worked not only iron but gold, silver, copper alloy, lead and tin. One rare find is a scrap of lead sheet of the "
        "kind used as a cushion between hammer and die, when a raised pattern was pressed into soft gold or silver.[[cite:lbg-ca]]",
        "Every stage of making cloth went on here, from preparing the fibres and dyeing them, through spinning and weaving, "
        "to finishing, cutting and sewing. Craftsmen cut red-deer and roe-deer antler for combs and handles, and worked "
        "leather with iron awls. Quernstones for grinding grain were shaped on the spot, and there were sinkers for "
        "fishing nets.[[cite:lbg-ca]]",
        "The people who lived here dressed well. The team found brooches and pins for cloaks and hair, rings, hooked tags "
        "for purses, buckles of metal and bone, some with animal designs and enamel, strap ends, beads of glass and stone, "
        "and small cross-shaped pendants that may have been worn as a sign of faith. There were little bells, perhaps "
        "from horse harness or hawking gear, parts of combs, knives and whetstones, and eight fine mounts, one shaped like "
        "a bird, that once decorated drinking bowls.[[cite:lbg-ca]] Things came from England, Wales, Scotland, Ireland and "
        "Scandinavia, and the same kinds of objects are found at Meols on the Wirral, at Chester, York and Dublin.[[cite:lbg-ca]]",
        "## Standing Against the Sea-Kings",
        "The same sea that brought trade brought war. J. E. Lloyd wrote that ‘the corn lands of Anglesey, so open to "
        "attack by sea’, were ‘exposed to continual inroads’ through the ninth century.[[cite:lbg-lloyd-anglesey]] The "
        "annals of Wales and Ireland record the struggle between Gwynedd and the lords of Dublin and Man from AD 854, as "
        "each side sought to master the trade of these waters.[[cite:lbg-ca]]",
        "The greatest test came in AD 902. That year the Irish drove the Norse out of Dublin, and a large company under a "
        "leader named Ingimund made for Anglesey, meaning to settle there. The Welsh annal says that Ingimund came to the "
        "island and held a place called Maes Osmeliaun. But, in Lloyd’s words, ‘they were stoutly resisted by the "
        "inhabitants and forced to look elsewhere for a foothold’.[[cite:lbg-lloyd-ingimund]] An Irish account names the "
        "man who drove them out: Cadell, son of Rhodri Mawr.[[cite:lbg-ca]] Ingimund sailed on to the Wirral, near "
        "Chester. Anglesey stayed in the hands of the Cymry, and no Viking kingdom ever took root in Wales.",
        "In the later tenth century the raids came thick and fast. Between 950 and 1000, Lloyd counted, seldom more than "
        "five years went by without a Danish attack on some part of Wales. Holyhead was plundered in 961, the royal seat "
        "of Aberffraw itself in 968, Penmon in 971. Godfrey son of Harold, of the line that ruled Man, ravaged Anglesey in "
        "972 and again in 980, and in 987 he carried off two thousand captives from the island.[[cite:lbg-lloyd-950]] Two "
        "years later King Maredudd ab Owain paid to free very many of his people from slavery, "
        "a penny a head.[[cite:lbg-lloyd-950]] It was a king’s answer to the slave market of the sea-kings.",
        "Llanbedrgoch shows no clear sign of having been burned or stormed.[[cite:lbg-ca]] But the raids broke the trade "
        "on which it lived, and from about 950 it seems to have begun to fail.",
        "-> event-the-vikings-driven-from-mon.html | The Vikings driven from Anglesey, AD 902",
        "-> person-cadell-ap-rhodri.html | Cadell ap Rhodri",
        "-> battle-gothfriths-raid-on-mon.html | Gothfrith’s raid on Anglesey, 987",
        "-> person-maredudd-ab-owain.html | Maredudd ab Owain, who bought his people back",
        "## The Graves Outside the Wall",
        "In 1998 the diggers made a find that no one had expected. On the west side of the settlement, in the top of the "
        "filled-in ditch just outside the wall, lay five skeletons. They had not been buried in the Christian way, facing "
        "east, but lay north or south, in shallow graves. In one grave a young man lay on top of a child. Some were covered "
        "by stones fallen from the wall, which shows they were buried not long before the place was given up, in the "
        "second half of the tenth century.[[cite:lbg-amg]]",
        "At first they were thought to be victims of the raids, perhaps hostages or slaves, from a time when the Norse of "
        "Man held a hard grip on Gwynedd.[[cite:lbg-amg]] The likeness of their skulls suggested they were kin. Four of "
        "their faces were rebuilt from the skulls, and the faces were cast in brass, "
        "so that visitors could look into the eyes of people who walked at Llanbedrgoch a thousand years ago.[[cite:lbg-amg]]",
        "Later science changed the picture. Tests of the chemistry of their teeth, by Dr Katie Hemer of Sheffield "
        "University, showed that the men were not from Anglesey at all. They seem to have spent their childhood in "
        "north-west Scotland or in Scandinavia.[[cite:lbg-hd]] In 2012 a sixth grave was found, again shallow and again "
        "not laid in the Christian way.[[cite:lbg-hd]] Who these strangers were, and why they died outside the walls of a "
        "Welsh king’s market, may never be known for certain. They are a reminder that this was a meeting place of "
        "peoples, where trade and danger came in on the same tide.",
        "## The End of the Enclosure",
        "By the end of the tenth century Llanbedrgoch was abandoned. The great hall had gone cold about AD 970, and by "
        "the 990s the enclosure had fallen out of use.[[cite:lbg-ca]] The land went back to farming. Later farmers took "
        "the stones of the rampart to build their field walls, and the place was forgotten.[[cite:lbg-ca]]",
        "Not quite forgotten, though. In the seventeenth century two of the fields here were called Cae yr Myrddyn Llwyd, "
        "the field of the grey ruin, and Cae yr Merddyn Mawr, the field of the great ruin, which suggests that parts of "
        "the old wall still stood above the grass.[[cite:lbg-ca]] Beside them the Bold family built the farmhouse of Y "
        "Glyn in 1613, with fine plaster friezes inside and their family motto, ‘Duw a digon’, God and enough.[[cite:lbg-ca]]",
        "Mark Redknap called Llanbedrgoch a ‘non-place’: a site with no name in any record, known only from what was found "
        "in the ground. It does not fit the usual labels of port, market town or emporium. It was its own kind of place, "
        "a centre of a kingdom’s wealth on the shore of the Irish Sea.[[cite:lbg-ca]] There may be others like it still "
        "waiting to be found.",
        "## Llanbedrgoch Today",
        "The village of Llanbedrgoch lies a few miles north of Pentraeth, on the road to Benllech. Its parish church of "
        "St Peter, which Lewis in 1834 called ‘a small but beautiful cruciform structure … situated on a rocky "
        "eminence’, still stands apart from the village.[[cite:lbg-lewis]] The field of the enclosure is farmland, and "
        "nothing of the walls can be seen; the story of the site is kept by Amgueddfa Cymru, whose archaeologists dug it.[[cite:lbg-ca]]",
        "Stand on the shore of Red Wharf Bay at low tide and look out at the long sands. Here the ships of Dublin and Man "
        "came in, and here the people of Gwynedd met them, with silver in the scales and spears behind the wall. The kings "
        "of Aberffraw kept their island through two hundred years of storms, and Llanbedrgoch, buried in its quiet field, "
        "is the proof of how they did it: by trade when they could, and by strength when they had to.",
        "## Read More",
        "-> royal-palaces.html | The royal palaces and courts of Wales",
        "-> kings-gwynedd.html | The kings of Gwynedd",
        "-> place-llysrhosyr.html | Llys Rhosyr, the court in Anglesey you can walk through",
        "-> place-dinlligwy.html | Din Lligwy, the walled homestead of Anglesey",
        "-> person-anarawd.html | Anarawd ap Rhodri",
        "-> battle-mon-laid-waste.html | Anglesey laid waste, 853",
    ],
    cy=[
        "Ar ochr ddwyreiniol Môn, lle mae’r tir yn disgyn at dywod coch llydan Traeth Coch, mae cae tawel wrth hen fferm o’r "
        "enw Y Glyn. Does dim ynddo i dynnu’r llygad. Ond dan y glaswellt gorweddai un o leoedd cyfoethocaf Cymru’r Oesoedd "
        "Canol cynnar: lloc caerog lle, yn y nawfed a’r ddegfed ganrif, y bu pobl Gwynedd yn gweithio haearn ac arian, yn "
        "gwehyddu brethyn, yn pobi bara i dyrfa, ac yn pwyso arian gyda masnachwyr Môr Iwerddon.[[cite:lbg-ca,lbg-hd]] Y "
        "rhai a’i daliai, ym marn adroddiad y cloddiwr, oedd brenhinoedd Gwynedd eu hunain yn ôl pob tebyg, yn teyrnasu o’u "
        "llys yn Aberffraw ar ochr arall yr ynys.[[cite:lbg-ca]] Dyma hanes Llanbedr-goch, y lle y bu’r Cymry’n masnachu â "
        "brenhinoedd y môr ac yn sefyll yn eu herbyn.",
        "|| Y safle | Lloc caerog o tua dwy erw wrth fferm Y Glyn, Llanbedr-goch[[cite:lbg-ca]]",
        "|| Mewn defnydd | Y lloc mawr o’r 650au OC hyd y 990au[[cite:lbg-ca]]",
        "|| Cloddio | Deg tymor, 1994 hyd 2012, gan Amgueddfa Cymru, dan arweiniad Mark Redknap[[cite:lbg-ca,lbg-hd]]",
        "|| Teyrnas | Gwynedd, a’i phrif lys yn Aberffraw, 25 milltir i ffwrdd[[cite:lbg-ca]]",
        "## Ceiniog Brenhines a’i Datgelodd",
        "Mae hanes y darganfod yn dechrau â llond llaw o fetel. Ar ddechrau’r 1990au dechreuodd pobl â datgelyddion metel "
        "ddod â darganfyddiadau o gae yn Llanbedr-goch i’r Amgueddfa Genedlaethol yng Nghaerdydd i’w henwi. Nid dyma’r math "
        "o beth y byddai neb yn ei ddisgwyl ar fferm ym Môn. Roedd yno geiniog arian Cynethryth, brenhines Offa o Fersia, a "
        "fathwyd rhwng 787 a 792 OC. Roedd ceiniog Wulfred, Archesgob Caergaint, o tua 810 OC. Roedd deniers arian "
        "ymerawdwyr y Ffranciaid, Louis Dduwiol a Siarl Foel, a thri phwysyn plwm o’r math a ddefnyddiai masnachwyr y "
        "Llychlynwyr.[[cite:lbg-hd]]",
        "Anfonodd yr amgueddfa Mark Redknap, ei churadur archaeoleg ganoloesol, i edrych. Yn 1994 agorodd ef a’i dîm y ffos "
        "gyntaf, a daethant yn ôl am ddeg tymor haf, yr olaf yn 2012, gyda myfyrwyr a gwirfoddolwyr yn gweithio wrth ochr "
        "staff yr amgueddfa.[[cite:lbg-ca,lbg-hd]] Yr hyn a ddatgelwyd, yng ngeiriau Redknap fel yr adroddir yn Current "
        "Archaeology, oedd anheddiad ‘ar ffurf nas gwelwyd mo’i thebyg yng Nghymru’. Cyhoeddwyd yr adroddiad llawn yn 2026, "
        "ac mae wedi newid y darlun cyfan o Gymru yn oes y Llychlynwyr.[[cite:lbg-ca]]",
        "## Hafan Traeth Coch",
        "I ddeall pam y tyfodd y fath le yma, edrychwch ar y môr. Bae llydan, tywodlyd ar arfordir gogledd-ddwyrain yr ynys "
        "yw Traeth Coch. Galwodd Samuel Lewis, yn 1834, ef yn fae neu harbwr ‘diogel a hwylus … lle gall slwpiau mawr "
        "orwedd yn gwbl ddiogel yn y stormydd gwaethaf’.[[cite:lbg-lewis]] Fil o flynyddoedd ynghynt rhoddai’r un cysgod i’r "
        "llongau a groesai Fôr Iwerddon.",
        "Roedd Dulyn tua 80 milltir i’r gorllewin, diwrnod o hwylio, ac Ynys Manaw tua deuddydd. O’r bae gallai teithiwr "
        "fynd i mewn i’r tir ar draws Môn, neu groesi’r Fenai i dir mawr Cymru, neu hwylio ymlaen i fyny ac i lawr arfordir "
        "gorllewinol Prydain.[[cite:lbg-ca]] Safai’r lloc ychydig i mewn i’r tir, ychydig dros hanner milltir o’r môr, ar "
        "dir sych uwchben y lanfa, gyda golwg glir ar y cychod yn dod i mewn i Draeth Coch ac at Draeth Benllech i’r "
        "gogledd.[[cite:lbg-ca]]",
        "Gwyddai pobl yr arfordir hwn eisoes fod y môr yn dod ag arian. Rhwng 1887 a 1894 cafodd dynion a oedd yn cloddio "
        "calchfaen tua milltir i’r gogledd-ddwyrain o’r fferm gelc o freichledau arian, wedi’u gwneud yn null ymsefydlwyr "
        "Norsaidd Iwerddon. Yn wahanol i’r rhan fwyaf o arian y cyfnod, nid oeddent wedi’u torri’n ddarnau, ac fe’u "
        "cysylltwyd â dilynwyr Ingimund, a ddaeth i Fôn wedi iddynt gael eu gyrru o Ddulyn yn 902 OC.[[cite:lbg-ca]]",
        "-> place-penmon.html | Penmon, yr hen eglwys ar yr un arfordir",
        "## O Fferm i Ganolfan Frenhinol",
        "Nid fel lle masnach y dechreuodd Llanbedr-goch. Dan y muriau diweddarach roedd fferm fach o ddiwedd oes Rhufain, "
        "a ffos o’i chwmpas, yn debyg iawn i’r llu o ffermydd bach ym Môn a gogledd-orllewin Cymru ym mhob cyfnod yn ôl i "
        "Oes yr Haearn.[[cite:lbg-ca]] Roedd ei phobl yn llai dibynnol ar fyddin a gwladwriaeth Rhufain na phobl y de, ac "
        "aethant ymlaen â’u bywyd pan ddaeth rheolaeth Rhufain i ben.",
        "Yna, ganol y seithfed ganrif, newidiodd popeth. Llanwyd yr hen ffos a chloddiwyd un newydd a llawer mwy, gyda "
        "rhagfur cadarn y tu ôl iddi, dau fetr i ddau fetr a chwarter o led ac wyneb o furiau cerrig wedi’u gosod mewn "
        "clai. Amgylchynai’r amddiffynfeydd newydd tua dwy erw, deirgwaith maint yr hen fferm, a chaeent am ffynnon naturiol "
        "sy’n dal i roi dŵr croyw heddiw. Troed y ffynnon yn gistern fawr wedi’i leinio â cherrig, 4 metr wrth 4 metr, gyda "
        "grisiau i lawr un ochr at y dŵr.[[cite:lbg-ca]]",
        "Pam codi’r fath fur? Mae’r adroddiad yn ei gysylltu â helyntion yr oes. Yn 629 OC ymosododd Edwin, brenin "
        "Northumbria, ar Wynedd, a dioddefodd yr ynys. Ychwanega adroddiad yr amgueddfa yn 2012 i Edwin ddal Môn a Manaw nes "
        "i Gadwallon o Wynedd, mewn cynghrair â Penda o Fersia, daro’n ôl a’i ladd yn 633 OC.[[cite:lbg-ca,lbg-hd]] Yn yr "
        "un blynyddoedd roedd rhywun o fri yn byw yn Llanbedr-goch: dengys ffitiadau arian ac efydd o gleddyfau a gweiniau "
        "o’r seithfed ganrif fod mintai o ryfelwyr yno.[[cite:lbg-hd]]",
        "Roedd y lle newydd yn fawr. Roedd bum gwaith maint rhai o safleoedd tywysogaidd cynnar gogledd-orllewin Cymru, cyn "
        "fwyed â chanolfannau ystadau brenhinol mewn rhannau eraill o Brydain. Mae ei domenni sbwriel, yn llawn golosg ac "
        "esgyrn anifeiliaid, yn dangos ystad brysur a fagai wartheg yn bennaf, ac a anfonai allan ei hanifeiliaid dros ben, "
        "ei deunyddiau crai a’i nwyddau gorffenedig.[[cite:lbg-ca]] Dyma’r math o le a ddisgrifir yn hen gyfreithiau "
        "Cymru: canolfan lle y casglid cynnyrch y tir i’w arglwydd.",
        "-> person-cadwallon.html | Cadwallon ap Cadfan, y brenin a drawodd yn ôl",
        "## Y Neuadd wrth yr Aelwyd",
        "Roedd canrifoedd o aredig wedi crafu ymaith lawer o’r hyn a safai o fewn y mur, ond cafodd y tîm ddigon i ddod â "
        "rhai o’r adeiladau’n ôl. Yn y canrifoedd cynharaf roedd y tai’n hirsgwar, a’u pyst wedi’u gosod yn syth yn y "
        "ddaear. O’r nawfed ganrif gosodai’r adeiladwyr y muriau pren ar siliau o bren neu ar furiau isel o gerrig, a’u "
        "cadwai rhag pydru.[[cite:lbg-ca]]",
        "Yr adeilad gorau ei gyflwr oedd neuadd, a elwir Adeilad 1. Yn ei chanol llosgai aelwyd hirsgwar, a cherrig o’i "
        "chwmpas wedi cracio dan hir ddefnydd ac wedi’u trwsio fwy nag unwaith. O gwmpas tair ochr roedd mannau clir lle "
        "mae’n rhaid bod meinciau pren isel, i eistedd arnynt liw dydd a chysgu arnynt liw nos. Roedd y pen deheuol, wrth "
        "ddrws y talcen, wedi’i balmantu â slabiau calchfaen, a darnau o freuanau yn eu plith. Roedd y pen gogleddol, "
        "agosaf at y tân, wedi’i gloddio hanner metr i lawr i’r graig, gan wneud llawr suddedig cynnes. Cyneuwyd yr aelwyd "
        "am y tro olaf tua 970 OC.[[cite:lbg-ca]] To gwellt oedd ar y to yn ôl pob tebyg, gwellt, cyrs neu frwyn, neu "
        "rug a thywyrch, a’r muriau o blethwaith wedi’i orchuddio â chlai, a’u peintio efallai.",
        "Wrth y ffynnon safai popty mawr pwrpasol o galchfaen wedi’i osod mewn clai, a’i gromen o glai wedi’i wasgu â llaw. "
        "Dengys ei olosg iddo gael ei ddefnyddio gyntaf rhwng 656 a 775 OC ac eto rhwng 772 a 901 OC.[[cite:lbg-ca]] Roedd "
        "aelwyd a oedd angen ei phopty ei hun yn bwydo llawer iawn o bobl: gweithwyr, rhyfelwyr, masnachwyr a gwesteion.",
        "## Brenhinoedd Gwynedd",
        "Pwy a ddaliai’r lle hwn? Nid oes siarter yn enwi ei arglwydd, ond mae’r adroddiad yn cyfeirio at frenhinoedd "
        "Gwynedd, yn teyrnasu o Aberffraw tua 25 milltir i ffwrdd ar arfordir de-orllewin yr ynys. Roedd gan bwy bynnag a "
        "reolai Llanbedr-goch incwm cyfoethog a drws i fasnach holl arfordir yr Iwerydd.[[cite:lbg-ca]]",
        "Y nawfed ganrif, pan oedd y lle masnach ar ei anterth, oedd oes tŷ brenhinol newydd yng Ngwynedd. Yn 825 daeth hen "
        "linach Maelgwn Gwynedd i ben, a chymerodd Merfyn Frych yr orsedd a llys brenhinol Aberffraw. Disgynnai o Lywarch "
        "Hen, a dywedai’r beirdd iddo ddod ‘o dir Manaw’. Am bedair blynedd ar bymtheg daliodd ei deyrnas yn erbyn pob "
        "cystadleuydd ac yn erbyn cyrchoedd y Daniaid, a phan fu farw yn 844 rhoddodd hi i’w fab Rhodri.[[cite:lbg-lloyd-merfyn]]",
        "Enillodd Rhodri yr enw Mawr. Ysgrifennodd J. E. Lloyd na fyddai neb yn gwadu ei hawl i’r teitl, a enillodd nid yn "
        "unig drwy wrthsefyll gwŷr y gogledd yn ddygn a dewr, ond yn fwy fyth drwy uno’r rhan fwyaf o Gymru.[[cite:lbg-lloyd-merfyn]] "
        "Anrheithiwyd Môn yn 853 neu 854 gan y Dubhgaill, yr ‘estroniaid tywyll’ a oedd newydd ddod i ddyfroedd Iwerddon. "
        "Yn 856 dialodd Rhodri a lladd eu harweinydd, Horm.[[cite:lbg-lloyd-rhodri]] Aeth sôn am y fuddugoliaeth honno ymhell "
        "y tu hwnt i Gymru.",
        "Ymladdodd yn eu herbyn hyd ddiwedd ei oes. Yn 877 daeth ‘gwaith Dyw Sul’ ym Môn, a’r flwyddyn honno croesodd Rhodri "
        "am dro i Iwerddon. Roedd yn ôl yn 878, dim ond i syrthio mewn brwydr â’r Saeson, a phan drechodd gwŷr Gwynedd fyddin "
        "Seisnig wedyn fe’i galwyd yn ‘ddial Duw am ladd Rhodri’. Cymerodd ei fab hynaf, Anarawd, Fôn a thiroedd Gwynedd "
        "gerllaw.[[cite:lbg-lloyd-rhodri]]",
        "Llanbedr-goch oedd y math o le yr oedd ar frenhinoedd o’r fath ei angen. Deuai’r môr â pherygl, ond deuai ag arian "
        "hefyd, a gallai brenin a warchodai harbwr diogel, a gadw heddwch ei farchnad a chodi toll ar bob llwyth wobrwyo ei "
        "ryfelwyr a chynnal ei lys. Noda’r adroddiad mai y tu mewn i’r muriau, nid ar y traeth agored, y gwneid y masnachu yn "
        "Llanbedr-goch yn ôl pob golwg, sy’n awgrymu bod llongau a nwyddau’n talu eu dyledion yno.[[cite:lbg-ca]]",
        "-> place-aberffraw.html | Aberffraw, prif lys Gwynedd",
        "-> person-merfyn-frych.html | Merfyn Frych, sylfaenydd y tŷ brenhinol",
        "-> person-rhodri-mawr.html | Rhodri Mawr",
        "-> event-rhodri-mawr-defeats-the-vikings.html | Rhodri Mawr yn trechu’r Llychlynwyr, 856 OC",
        "## Arian, Ceiniogau a Phwysau",
        "Mae’r darganfyddiadau o Lanbedr-goch yn sôn am farchnad brysur. Y geiniog hynaf yw un y Frenhines Cynethryth. Ychydig "
        "i’r gorllewin, mewn cae o’r enw Cae Howel, collwyd neu cuddiwyd pwrs bach o geiniogau tua 850 OC: wyth ceiniog arian "
        "y Ffranciaid, a fathwyd ym Melle yng ngorllewin Ffrainc, gyda cheiniog yr Archesgob Wulfred. O fewn y lloc roedd dwy "
        "styca o Northumbria o’r nawfed ganrif, tri darn o ddirhamau arian Islamaidd o’r ddegfed, a dwy geiniog arian o ganol "
        "y ddegfed ganrif, un ohonynt o eiddo’r brenin Seisnig Eadmund.[[cite:lbg-ca]] Daeth darn o geiniog Islamaidd, a "
        "gariwyd ar hyd ffyrdd masnach o ganolbarth Asia i Sgandinafia ac ymlaen i’r gorllewin, i’r golwg eto yn nhymor olaf "
        "2012.[[cite:lbg-hd]]",
        "Dim ond rhan o’r stori oedd ceiniogau. Telid llawer o fasnach oes y Llychlynwyr ag arian wrth ei bwysau, a chafodd y "
        "tîm arian darn, arian wedi’i dorri i’w ddefnyddio fel arian parod: darnau o ingotau, o freichledau, o arian dalen, yn "
        "pwyso o 6.7 gram i lawr i draean gram. Mae rhiciau a chrafiadau bach ar lawer ohonynt. Profion oedd y rheini, gan "
        "brynwr gofalus a fynnai sicrhau bod darn yn arian solet ac nid yn ffug wedi’i blatio.[[cite:lbg-ca]]",
        "I bwyso’r arian defnyddiai masnachwyr bwysau plwm, ac mae Llanbedr-goch wedi rhoi mwy ohonynt nag unrhyw safle arall "
        "o’r Oesoedd Canol cynnar yng Nghymru. Roeddent ar wasgar dros y lloc i gyd ac nid o un set y daethant. Mae dau yn "
        "hardd: mae croes sgwâr ar un a fu unwaith yn llawn enamel coch a melyn, ac yn y llall gosodwyd pen tlws goreurog "
        "wedi’i gerfio â chwlwm plethog.[[cite:lbg-ca]] Mae pwysau fel hyn yn hysbys o wersylloedd gaeaf y Llychlynwyr yn "
        "Lloegr ac o drefi Efrog, Dulyn a Waterford, sy’n dangos pa mor bell y teithiodd y masnachwyr a ddeuai i Draeth "
        "Coch.[[cite:lbg-ca]]",
        "Mae un darganfyddiad bach yn crynhoi’r lle. Morthwyl Thor o arian ydyw, swyn a wisgai teithiwr Norsaidd unwaith am "
        "ei wddf. Yn Llanbedr-goch torrwyd ei ddolen a’i goes ymaith, ac aeth yn ddim ond darn o arian i’w bwyso a’i "
        "wario.[[cite:lbg-ca]] Ym marchnad y Cymry, âi arian yr ymwelwyr i’r glorian fel arian pawb arall.",
        "## Crefftwyr y Lloc",
        "Roedd Llanbedr-goch yn weithdy yn ogystal â marchnad. Gorweddai slag gofaint yn drwch mewn rhannau o’r safle, a "
        "gweithiai’r gofaint nid yn unig haearn ond aur, arian, aloi copr, plwm a thun. Un darganfyddiad prin yw darn o "
        "ddalen blwm o’r math a ddefnyddid fel clustog rhwng morthwyl a marw, wrth wasgu patrwm boglynnog i aur neu arian "
        "meddal.[[cite:lbg-ca]]",
        "Âi pob cam o wneud brethyn ymlaen yma, o baratoi’r ffibrau a’u lliwio, drwy nyddu a gwehyddu, hyd at orffen, torri "
        "a gwnïo. Torrai crefftwyr gyrn carw coch ac iwrch yn gribau a dolenni, a gweithient ledr â mynawydau haearn. "
        "Lluniwyd breuanau i falu grawn yn y fan a’r lle, ac roedd sincwyr ar gyfer rhwydi pysgota.[[cite:lbg-ca]]",
        "Gwisgai’r bobl a fu’n byw yma’n dda. Cafodd y tîm dlysau a phinnau i fentyll a gwallt, modrwyau, tagiau bachog i "
        "byrsiau, byclau o fetel ac asgwrn, rhai â chynlluniau anifeiliaid ac enamel, pennau strapiau, gleiniau gwydr a "
        "charreg, a chrogdlysau bach ar ffurf croes a wisgid efallai fel arwydd ffydd. Roedd clychau bach, o harnais ceffyl "
        "neu offer hebogyddiaeth efallai, darnau o gribau, cyllyll a hogalau, ac wyth addurn cain, un ar ffurf aderyn, a fu "
        "unwaith ar bowlenni yfed.[[cite:lbg-ca]] Daeth pethau o Loegr, Cymru, yr Alban, Iwerddon a Sgandinafia, a cheir yr "
        "un math o wrthrychau ym Meols ar Gilgwri, yng Nghaer, Efrog a Dulyn.[[cite:lbg-ca]]",
        "## Sefyll yn Erbyn Brenhinoedd y Môr",
        "Deuai’r un môr a ddygai fasnach â rhyfel hefyd. Ysgrifennodd J. E. Lloyd fod tiroedd ŷd Môn, ‘mor agored i ymosodiad "
        "o’r môr’, yn wynebu cyrchoedd cyson drwy’r nawfed ganrif.[[cite:lbg-lloyd-anglesey]] Mae cronicl Cymru ac Iwerddon yn "
        "cofnodi’r frwydr rhwng Gwynedd ac arglwyddi Dulyn a Manaw o 854 OC, wrth i’r naill ochr a’r llall geisio meistroli "
        "masnach y dyfroedd hyn.[[cite:lbg-ca]]",
        "Daeth y prawf mwyaf yn 902 OC. Y flwyddyn honno gyrrodd y Gwyddelod y Norsmyn o Ddulyn, ac aeth mintai fawr dan "
        "arweinydd o’r enw Ingimund am Fôn, gan fwriadu ymsefydlu yno. Dywed y cronicl Cymreig i Ingimund ddod i’r ynys a "
        "dal lle o’r enw Maes Osmeliaun. Ond, yng ngeiriau Lloyd, gwrthwynebwyd hwy’n gadarn gan y trigolion a bu raid "
        "iddynt chwilio am droedle yn rhywle arall.[[cite:lbg-lloyd-ingimund]] Mae hanes Gwyddelig yn enwi’r gŵr a’u gyrrodd "
        "ymaith: Cadell, mab Rhodri Mawr.[[cite:lbg-ca]] Hwyliodd Ingimund ymlaen i Gilgwri, ger Caer. Arhosodd Môn yn nwylo’r "
        "Cymry, ac ni chymerodd yr un deyrnas Lychlynnaidd wreiddiau yng Nghymru erioed.",
        "Yn niwedd y ddegfed ganrif daeth y cyrchoedd yn aml ac yn drwm. Rhwng 950 a 1000, cyfrifodd Lloyd, anaml yr âi mwy "
        "na phum mlynedd heibio heb ymosodiad Danaidd ar ryw ran o Gymru. Anrheithiwyd Caergybi yn 961, llys brenhinol "
        "Aberffraw ei hun yn 968, a Phenmon yn 971. Anrheithiodd Godfrey fab Harold, o’r llinach a reolai Fanaw, Fôn yn 972 "
        "ac eto yn 980, ac yn 987 cariodd ddwy fil o gaethion o’r ynys.[[cite:lbg-lloyd-950]] Ddwy flynedd yn ddiweddarach "
        "talodd y Brenin Maredudd ab Owain i ryddhau llawer iawn o’i bobl o gaethiwed, ceiniog y "
        "pen.[[cite:lbg-lloyd-950]] Dyna ateb brenin i farchnad gaethion brenhinoedd y môr.",
        "Nid oes arwydd clir i Lanbedr-goch gael ei llosgi na’i chipio.[[cite:lbg-ca]] Ond torrodd y cyrchoedd y fasnach yr "
        "oedd yn byw arni, ac o tua 950 mae’n debyg iddi ddechrau dirywio.",
        "-> event-the-vikings-driven-from-mon.html | Gyrru’r Llychlynwyr o Fôn, 902 OC",
        "-> person-cadell-ap-rhodri.html | Cadell ap Rhodri",
        "-> battle-gothfriths-raid-on-mon.html | Cyrch Gothfrith ar Fôn, 987",
        "-> person-maredudd-ab-owain.html | Maredudd ab Owain, a brynodd ei bobl yn ôl",
        "## Y Beddau y Tu Allan i’r Mur",
        "Yn 1998 cafodd y cloddwyr rywbeth nad oedd neb wedi’i ddisgwyl. Ar ochr orllewinol yr anheddiad, ym mhen uchaf y "
        "ffos wedi’i llenwi yn union y tu allan i’r mur, gorweddai pum ysgerbwd. Nid oeddent wedi’u claddu yn y dull "
        "Cristnogol, yn wynebu’r dwyrain, ond yn gorwedd i’r gogledd neu’r de, mewn beddau bas. Mewn un bedd gorweddai dyn "
        "ifanc ar ben plentyn. Roedd rhai dan gerrig a syrthiodd o’r mur, sy’n dangos iddynt gael eu claddu ychydig cyn "
        "gadael y lle, yn ail hanner y ddegfed ganrif.[[cite:lbg-amg]]",
        "Ar y dechrau credid mai dioddefwyr y cyrchoedd oeddent, gwystlon neu gaethion efallai, o gyfnod pan oedd gan Norsmyn "
        "Manaw afael galed ar Wynedd.[[cite:lbg-amg]] Awgrymai tebygrwydd eu penglogau eu bod yn perthyn. Ail-luniwyd "
        "pedwar o’u hwynebau o’r penglogau, a chastiwyd yr wynebau mewn pres, fel y gallai "
        "ymwelwyr edrych i lygaid pobl a gerddodd yn Llanbedr-goch fil o flynyddoedd yn ôl.[[cite:lbg-amg]]",
        "Newidiodd gwyddoniaeth ddiweddarach y darlun. Dangosodd profion ar gemeg eu dannedd, gan Dr Katie Hemer o Brifysgol "
        "Sheffield, nad o Fôn y daeth y dynion o gwbl. Mae’n ymddangos iddynt dreulio’u plentyndod yng ngogledd-orllewin yr "
        "Alban neu yn Sgandinafia.[[cite:lbg-hd]] Yn 2012 cafwyd chweched bedd, eto’n fas ac eto heb ei osod yn y dull "
        "Cristnogol.[[cite:lbg-hd]] Pwy oedd y dieithriaid hyn, a pham y buont farw y tu allan i furiau marchnad brenin o "
        "Gymro, efallai na wyddys byth i sicrwydd. Maent yn ein hatgoffa mai man cyfarfod pobloedd oedd hwn, lle deuai "
        "masnach a pherygl i mewn ar yr un llanw.",
        "## Diwedd y Lloc",
        "Erbyn diwedd y ddegfed ganrif roedd Llanbedr-goch wedi’i gadael. Oerodd y neuadd fawr tua 970 OC, ac erbyn y 990au "
        "roedd y lloc wedi peidio â bod yn ei ddefnydd.[[cite:lbg-ca]] Aeth y tir yn ôl i ffermio. Cymerodd ffermwyr "
        "diweddarach gerrig y rhagfur i godi waliau eu caeau, ac anghofiwyd y lle.[[cite:lbg-ca]]",
        "Nid yn llwyr, chwaith. Yn yr ail ganrif ar bymtheg gelwid dau o’r caeau yma yn Cae yr Myrddyn Llwyd a Chae yr "
        "Merddyn Mawr, sy’n awgrymu bod rhannau o’r hen fur yn dal i sefyll uwch y glaswellt.[[cite:lbg-ca]] Wrth eu hymyl "
        "cododd teulu Bold ffermdy’r Glyn yn 1613, gyda ffrisiau plastr cain y tu mewn ac arwyddair y teulu, ‘Duw a "
        "digon’.[[cite:lbg-ca]]",
        "Galwodd Mark Redknap Lanbedr-goch yn ‘ddi-le’: safle heb enw mewn unrhyw gofnod, yn hysbys yn unig o’r hyn a gafwyd "
        "yn y ddaear. Nid yw’n ffitio’r labeli arferol, porthladd, tref farchnad nac emporiwm. Roedd yn fath o le ar ei ben "
        "ei hun, canolfan cyfoeth teyrnas ar lan Môr Iwerddon.[[cite:lbg-ca]] Efallai fod eraill tebyg iddo yn dal i aros "
        "i’w darganfod.",
        "## Llanbedr-goch Heddiw",
        "Mae pentref Llanbedr-goch ychydig filltiroedd i’r gogledd o Bentraeth, ar y ffordd i Benllech. Mae ei eglwys blwyf, "
        "Sant Pedr, a alwodd Lewis yn 1834 yn ‘adeilad croesffurf bach ond hardd … ar godiad creigiog’, yn dal i sefyll ar "
        "wahân i’r pentref.[[cite:lbg-lewis]] Tir fferm yw cae’r lloc, ac ni ellir gweld dim o’r muriau; cedwir hanes y "
        "safle gan Amgueddfa Cymru, y bu ei harchaeolegwyr yn ei gloddio.[[cite:lbg-ca]]",
        "Safwch ar lan Traeth Coch pan fo’r llanw allan ac edrych ar draws y tywod hir. Yma y daeth llongau Dulyn a Manaw i "
        "mewn, ac yma y cyfarfu pobl Gwynedd â hwy, ag arian yn y glorian a gwaywffyn y tu ôl i’r mur. Cadwodd brenhinoedd "
        "Aberffraw eu hynys drwy ddau gan mlynedd o stormydd, a Llanbedr-goch, wedi’i chladdu yn ei chae tawel, yw’r prawf "
        "sut y gwnaethant hynny: drwy fasnach pan allent, a thrwy nerth pan oedd raid.",
        "## Rhagor i’w Ddarllen",
        "-> royal-palaces.html | Palasau a llysoedd brenhinol Cymru",
        "-> kings-gwynedd.html | Brenhinoedd Gwynedd",
        "-> place-llysrhosyr.html | Llys Rhosyr, y llys ym Môn y gallwch gerdded drwyddo",
        "-> place-dinlligwy.html | Din Lligwy, y tyddyn caerog ym Môn",
        "-> person-anarawd.html | Anarawd ap Rhodri",
        "-> battle-mon-laid-waste.html | Anrheithio Môn, 853",
    ],
)
