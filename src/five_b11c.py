"""Five-minute top-ups, batch b11c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_PENNANT = ("Thomas Pennant, Tours in Wales, ed. John Rhys (Caernarvon, 1883), vol. II",
            "Thomas Pennant, Tours in Wales, gol. John Rhys (Caernarfon, 1883), cyf. II")
_CADW = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_COFLEIN = ("Coflein, Royal Commission on the Ancient and Historical Monuments of Wales",
            "Coflein, Comisiwn Brenhinol Henebion Cymru")

_c("f11c-bbc-review2021", ("BBC Cymru Wales", "BBC Cymru Wales"), "BBC Cymru Wales Management Review 2020/21",
   ("BBC Cymru Wales", "BBC Cymru Wales"),
   ("The relocation of BBC Wales to Central Square in the heart of Cardiff took place in September 2020; that year the news and current affairs team moved to its new home at Central Square, and Newyddion and Wales Today began broadcasting in HD from there.",
    "Symudodd BBC Cymru i’r Sgwâr Canolog yng nghanol Caerdydd ym mis Medi 2020; y flwyddyn honno symudodd y tîm newyddion a materion cyfoes i’w gartref newydd yn y Sgwâr Canolog, a dechreuodd Newyddion a Wales Today ddarlledu mewn HD oddi yno."),
   "https://downloads.bbc.co.uk/aboutthebbc/wales/Management-Review-2020-21.pdf")

# ---------------------------------------------------------------- sources: Coedpoeth
_c("f11c-coflein-adwy", ("Coflein", "Coflein"), "Adwy’r Clawdd, Coedpoeth", _COFLEIN,
   ("Adwy’r Clawdd, on the north-east side of Coedpoeth, means ‘the gap in the dyke’ and was named after a gap in "
    "Offa’s Dyke; merchants passed through the gap, and cattle drovers, some going as far as London, paid at the toll "
    "gates to pass through the Dyke.",
    "Ystyr Adwy’r Clawdd, ar ochr ogledd-ddwyreiniol Coedpoeth, yw ‘y bwlch yn y clawdd’, ac fe’i henwyd ar ôl bwlch "
    "yng Nghlawdd Offa; âi masnachwyr drwy’r bwlch, a thalai porthmyn, rhai’n mynd cyn belled â Llundain, wrth y "
    "tollbyrth i fynd drwy’r Clawdd."),
   "https://coflein.gov.uk/en/site/423824")
_c("f11c-coflein-adwychapel", ("Coflein", "Coflein"), "Adwy’r Clawdd Methodist Chapel, Coedpoeth (NPRN 7474)", _COFLEIN,
   ("The chapel at Adwy’r Clawdd was built in 1750, rebuilt in 1815 and rebuilt again in 1860.",
    "Codwyd y capel yn Adwy’r Clawdd yn 1750, fe’i hailgodwyd yn 1815 ac eto yn 1860."),
   "https://coflein.gov.uk/en/site/7474")
_c("f11c-coflein-rehoboth", ("Coflein", "Coflein"), "Rehoboth Methodist Chapel, the Smelt, and Coedpoeth Calvinistic "
   "Methodist Chapel, High Street, Pen-y-gelli (NPRN 7484, 7476)", _COFLEIN,
   ("Rehoboth chapel on the Smelt, Coedpoeth, was first built in 1843 and rebuilt in 1858 and 1866, and was still a "
    "chapel in 1998; the Calvinistic Methodist chapel in High Street, Pen-y-gelli, dates from 1875.",
    "Codwyd capel Rehoboth ar y Smelt, Coedpoeth, gyntaf yn 1843 a’i ailgodi yn 1858 ac 1866, ac roedd yn gapel o hyd "
    "yn 1998; mae capel y Methodistiaid Calfinaidd yn y Stryd Fawr, Pen-y-gelli, yn dyddio o 1875."),
   "https://coflein.gov.uk/en/site/7484")
_c("f11c-ccc-history", ("Coedpoeth Community Council", "Cyngor Cymuned Coedpoeth"), "About Coedpoeth",
   ("Coedpoeth Community Council", "Cyngor Cymuned Coedpoeth"),
   ("In 1411 the land was described as a ‘waste’, and later as a common, probably wooded, with common rights, in the "
    "upper part of the township of Bersham; by the early 1800s the common lay within Minera, and under the inclosure "
    "act for the township of Minera in July 1809 the ‘common called Coed Poeth’ was divided into eleven parcels; as "
    "late as 1832 there was no village as there is today, only four small hamlets.",
    "Yn 1411 disgrifiwyd y tir fel ‘diffeithdir’, ac yn ddiweddarach fel comin, coediog mae’n debyg, â hawliau comin, "
    "yn rhan uchaf trefgordd Bers; erbyn dechrau’r 1800au roedd y comin ym Mwynglawdd, a than ddeddf cau tiroedd "
    "trefgordd Mwynglawdd ym mis Gorffennaf 1809 rhannwyd y ‘common called Coed Poeth’ yn un darn ar ddeg; mor "
    "ddiweddar ag 1832 nid oedd pentref fel sydd heddiw, dim ond pedwar pentrefan bach."),
   "https://coedpoethcommunitycouncil.gov.wales/?p=2")
_c("f11c-wrexham-minera", ("Wrexham Heritage", "Treftadaeth Wrecsam"), "Minera Lead Mines and Country Park",
   ("Wrexham County Borough Council, Wrexham Heritage", "Cyngor Bwrdeistref Sirol Wrecsam, Treftadaeth Wrecsam"),
   ("The Minera Mining Company was set up in 1845 by John Taylor and Sons; the mines closed in 1914; the Meadow Shaft "
    "(City Shaft) engine house is the site of the visitor centre, and the old workings are now a country park.",
    "Sefydlwyd Cwmni Mwyngloddio Mwynglawdd yn 1845 gan John Taylor a’i Feibion; caeodd y mwynfeydd yn 1914; mae "
    "tŷ injan Siafft y Ddôl (City Shaft) yn safle’r ganolfan ymwelwyr, a’r hen weithfeydd bellach yn barc gwledig."),
   "https://web.archive.org/web/20260812023712/https://www.wrexhamheritage.wales/minera-lead-mines/")
_c("f11c-coflein-meadow", ("Coflein", "Coflein"), "Meadow Shaft Engine House, Minera Lead Mines (NPRN 33679)", _COFLEIN,
   ("The Cornish pumping engine house at Meadow Shaft was built in 1857 for a 42-inch pumping engine; the engine was "
    "scrapped in 1910, and the building is now part of the country park.",
    "Codwyd tŷ’r injan bwmpio Gernywaidd yn Siafft y Ddôl yn 1857 ar gyfer injan bwmpio 42 modfedd; sgrapiwyd yr injan "
    "yn 1910, ac mae’r adeilad bellach yn rhan o’r parc gwledig."),
   "https://coflein.gov.uk/en/site/33679")
_c("f11c-cpat-minera", ("Heneb (CPAT)", "Heneb (CPAT)"), "Clwyd Metal Mines Survey: Minera",
   ("Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys"),
   ("Taylor’s Shaft was the main centre of mining at Minera from the mid-19th century; the foundations of its engine "
    "house and boiler house were partly uncovered in a reclamation programme in 1993.",
    "Siafft Taylor oedd prif ganolfan y mwyngloddio ym Mwynglawdd o ganol y 19eg ganrif; dadorchuddiwyd sylfeini ei "
    "thŷ injan a’i thŷ boeler yn rhannol mewn cynllun adfer tir yn 1993."),
   "https://www.cpat.org.uk/projects/longer/mines/100042.htm")

ADD["town:town-coedpoeth"] = dict(
    en=[
        "## The Gap in the Dyke",
        "Harold Tudor’s village was never one place but several, and the oldest of its names is older than the village "
        "itself. Adwy’r Clawdd, on the north-eastern side of Coedpoeth, means ‘the gap in the dyke’: it was named after "
        "a gap in Offa’s Dyke, the great bank that runs along these hills.[[cite:f11c-coflein-adwy]] For centuries the "
        "road through that gap was busy. Merchants came through it, and so did the cattle drovers of Wales, some of whom "
        "walked their herds all the way to London, paying at the toll gates to pass through the Dyke.[[cite:f11c-coflein-adwy]]",
        "It was beside this old road that the people of the hills built one of their first chapels. The chapel at "
        "Adwy’r Clawdd was raised in 1750, and it was rebuilt in 1815 and again in 1860, each time on a bigger scale "
        "than the old one could give.[[cite:f11c-coflein-adwychapel]]",
        "## From Common to Village",
        "The name Coedpoeth itself belonged at first to open land, not to houses. In 1411 the place was set down as a "
        "‘waste’, ground that no one ploughed, and later as a common, probably wooded, where the people had common "
        "rights, in the upper part of the township of Bersham.[[cite:f11c-ccc-history]] By the early 1800s the common "
        "lay within Minera, and in July 1809, under the inclosure act for the township of Minera, the ‘common called "
        "Coed Poeth’ was cut up into eleven parcels of land.[[cite:f11c-ccc-history]]",
        "Even then there was no village here of the kind there is today. As late as 1832 Coedpoeth was four small "
        "hamlets scattered over the hillside.[[cite:f11c-ccc-history]] It was the coal, iron and lead of these hills, the "
        "work that Samuel Lewis saw at Brymbo and Minera in the 1840s, that drew the hamlets together into one "
        "village.[[cite:g24-lewis-brymbo,g24-lewis-minera]]",
        "## Chapels of the Hamlets",
        "As the people came, so did the chapels. On the Smelt, one of the old hamlets of Coedpoeth, Rehoboth chapel was "
        "first built in 1843, then rebuilt in 1858 and again in 1866, and it was still a place of worship at the end of "
        "the twentieth century. In 1875 the Calvinistic Methodists built another chapel in the High Street at "
        "Pen-y-gelli.[[cite:f11c-coflein-rehoboth]] These were the chapels of the preaching festivals, the world in which "
        "the young Tegla Davies heard his call to the ministry and to which he came back, at the end of his working "
        "life, as minister of Coedpoeth.[[cite:t3a-dwb-tegla]]",
        "## The Minera Lead Mines",
        "Up the hill to the west, the lead mines that had drowned in Samuel Lewis’s day were won back. In 1845 the "
        "mining firm of John Taylor and Sons set up the Minera Mining Company,[[cite:f11c-wrexham-minera]] and from the "
        "middle of the century Taylor’s Shaft was the main centre of the work.[[cite:f11c-cpat-minera]] In 1857 an engine "
        "house was built at Meadow Shaft for a great Cornish pumping engine with a 42-inch cylinder, to lift out the "
        "water that had stopped the older workings.[[cite:f11c-coflein-meadow,g24-lewis-minera]]",
        "That water had been the old enemy. Samuel Lewis wrote that the lead mines of Minera had been stopped by the "
        "water flowing in, even though seven steam engines and a mill had been set to clear them, and that a branch of "
        "the Chester and Shrewsbury railway had reached Minera in the summer of 1847.[[cite:g24-lewis-minera]] Even the "
        "name of the place spoke of its work: its old name was Mwyn-Glawdd, ‘the mine upon the dyke’, after the same "
        "Offa’s Dyke that gave Adwy’r Clawdd its name.[[cite:g24-lewis-minera]] The heart of the later workings can "
        "still be traced: in 1993, when the old ground was reclaimed, the foundations of the engine house and boiler "
        "house at Taylor’s Shaft were partly uncovered.[[cite:f11c-cpat-minera]]",
        "The mines worked on until 1914. The engine was scrapped in 1910, but its engine house still stands, and the "
        "old workings are now a country park with a visitor centre, where the story of the miners of these hills is "
        "told.[[cite:f11c-coflein-meadow,f11c-wrexham-minera]] From the gap in the dyke and the burnt wood of the old "
        "common to the miners’ chapels and the choirs of Llangollen, Coedpoeth grew out of the work and the songs of "
        "its own people.",
    ],
    cy=[
        "## Y bwlch yn y clawdd",
        "Nid un lle fu pentref Harold Tudor erioed ond sawl un, ac mae’r hynaf o’i enwau yn hŷn na’r pentref ei hun. "
        "Ystyr Adwy’r Clawdd, ar ochr ogledd-ddwyreiniol Coedpoeth, yw ‘y bwlch yn y clawdd’: cafodd ei enwi ar ôl bwlch "
        "yng Nghlawdd Offa, y clawdd mawr sy’n rhedeg ar hyd y bryniau hyn.[[cite:f11c-coflein-adwy]] Am ganrifoedd bu’r "
        "ffordd drwy’r bwlch yn brysur. Deuai masnachwyr drwyddo, a phorthmyn Cymru hefyd, rhai ohonynt yn cerdded eu "
        "gwartheg yr holl ffordd i Lundain, gan dalu wrth y tollbyrth i fynd drwy’r Clawdd.[[cite:f11c-coflein-adwy]]",
        "Wrth yr hen ffordd hon y cododd pobl y bryniau un o’u capeli cyntaf. Codwyd y capel yn Adwy’r Clawdd yn 1750, "
        "a’i ailgodi yn 1815 ac eto yn 1860, bob tro yn fwy nag y gallai’r hen un ei roi.[[cite:f11c-coflein-adwychapel]]",
        "## O gomin i bentref",
        "I dir agored, nid i dai, y perthynai’r enw Coedpoeth ei hun ar y dechrau. Yn 1411 fe’i cofnodwyd fel "
        "‘diffeithdir’, tir nad oedd neb yn ei aredig, ac yn ddiweddarach fel comin, coediog mae’n debyg, lle roedd gan "
        "y bobl hawliau comin, yn rhan uchaf trefgordd Bers.[[cite:f11c-ccc-history]] Erbyn dechrau’r 1800au roedd y "
        "comin ym Mwynglawdd, ac ym mis Gorffennaf 1809, dan ddeddf cau tiroedd trefgordd Mwynglawdd, rhannwyd y "
        "‘common called Coed Poeth’ yn un darn ar ddeg o dir.[[cite:f11c-ccc-history]]",
        "Hyd yn oed bryd hynny nid oedd yma bentref o’r math sydd heddiw. Mor ddiweddar ag 1832 pedwar pentrefan bach "
        "ar wasgar ar draws y llethr oedd Coedpoeth.[[cite:f11c-ccc-history]] Glo, haearn a phlwm y bryniau hyn, y gwaith "
        "a welodd Samuel Lewis ym Mrymbo a Mwynglawdd yn y 1840au, a dynnodd y pentrefannau ynghyd yn un "
        "pentref.[[cite:g24-lewis-brymbo,g24-lewis-minera]]",
        "## Capeli’r pentrefannau",
        "Fel y deuai’r bobl, felly hefyd y capeli. Ar y Smelt, un o hen bentrefannau Coedpoeth, codwyd capel Rehoboth "
        "gyntaf yn 1843, a’i ailgodi yn 1858 ac eto yn 1866, ac roedd yn dal yn addoldy ar ddiwedd yr ugeinfed ganrif. "
        "Yn 1875 cododd y Methodistiaid Calfinaidd gapel arall yn y Stryd Fawr ym "
        "Mhen-y-gelli.[[cite:f11c-coflein-rehoboth]] Dyma gapeli’r cymanfaoedd pregethu, y byd lle clywodd Tegla Davies "
        "ifanc ei alwad i’r weinidogaeth, a’r byd y daeth yn ôl iddo, ar ddiwedd ei oes waith, yn weinidog "
        "Coedpoeth.[[cite:t3a-dwb-tegla]]",
        "## Mwynfeydd plwm Mwynglawdd",
        "I fyny’r bryn i’r gorllewin, enillwyd yn ôl y mwynfeydd plwm a foddwyd yn nyddiau Samuel Lewis. Yn 1845 "
        "sefydlodd cwmni mwyngloddio John Taylor a’i Feibion Gwmni Mwyngloddio Mwynglawdd,[[cite:f11c-wrexham-minera]] ac "
        "o ganol y ganrif Siafft Taylor oedd prif ganolfan y gwaith.[[cite:f11c-cpat-minera]] Yn 1857 codwyd tŷ injan yn "
        "Siafft y Ddôl ar gyfer injan bwmpio Gernywaidd fawr â silindr 42 modfedd, i godi’r dŵr a oedd wedi atal yr hen "
        "weithfeydd.[[cite:f11c-coflein-meadow,g24-lewis-minera]]",
        "Y dŵr hwnnw fu’r hen elyn. Ysgrifennodd Samuel Lewis fod mwynfeydd plwm Mwynglawdd wedi’u hatal gan y dŵr a "
        "lifai i mewn, er gosod saith peiriant ager a melin i’w clirio, a bod cangen o reilffordd Caer ac Amwythig "
        "wedi cyrraedd Mwynglawdd yn haf 1847.[[cite:g24-lewis-minera]] Roedd hyd yn oed enw’r lle yn sôn am ei waith: "
        "ei hen enw oedd Mwyn-Glawdd, ‘y mwyn ar y clawdd’, ar ôl yr un Clawdd Offa a roddodd ei enw i Adwy’r "
        "Clawdd.[[cite:g24-lewis-minera]] Gellir olrhain calon y gweithfeydd diweddarach o hyd: yn 1993, pan adferwyd yr "
        "hen dir, dadorchuddiwyd yn rhannol sylfeini’r tŷ injan a’r tŷ boeler yn Siafft Taylor.[[cite:f11c-cpat-minera]]",
        "Gweithiodd y mwynfeydd hyd 1914. Sgrapiwyd yr injan yn 1910, ond mae ei thŷ injan yn sefyll o hyd, a’r hen "
        "weithfeydd bellach yn barc gwledig â chanolfan ymwelwyr, lle mae hanes mwynwyr y bryniau hyn yn cael ei "
        "adrodd.[[cite:f11c-coflein-meadow,f11c-wrexham-minera]] O’r bwlch yn y clawdd a choed llosg yr hen gomin i "
        "gapeli’r mwynwyr a chorau Llangollen, tyfodd Coedpoeth o waith a chân ei phobl ei hun.",
    ],
)

# ---------------------------------------------------------------- sources: Dyffryn Ardudwy
_c("f11c-lewis-llanenddwyn", ("Lewis 1849", "Lewis 1849"), "Llanenddwyn (Llan-Enddwyn)", _LEWIS,
   ("Llanenddwyn, 5 miles north-north-west of Barmouth on the road to Harlech, had 940 people, partly making webs, "
    "partly working manganese mines and partly farming; an act of 1810 enclosed the waste, allotting 2,307 acres, much "
    "of it since well cultivated, and many cottages had lately been built; the church is dedicated to St Enddwyn; there "
    "were chapels of the Independents and Calvinistic and Wesleyan Methodists; a Church school was built in 1810 on "
    "half an acre given by Sir Thomas Mostyn, after a bequest of Ellen Humphreys in 1801 for teaching the poor children "
    "of the parish and of Llanddwywe; four Sunday schools; near the high road is a great stone called Coeten Arthur, "
    "‘Arthur’s quoit’; the waters of St Enddwyn’s Well were thought good for rheumatism; Archdeacon Prys was for some "
    "years rector.",
    "Roedd gan Lanenddwyn, 5 milltir i’r gogledd-ogledd-orllewin o’r Bermo ar y ffordd i Harlech, 940 o bobl, rhai’n "
    "gwneud gwe, rhai’n gweithio mwynfeydd manganîs a rhai’n ffermio; caeodd deddf 1810 y tir diffaith, gan rannu "
    "2,307 erw, llawer ohono wedi’i drin yn dda ers hynny, a chodwyd llawer o fythynnod yn ddiweddar; cysegrwyd yr "
    "eglwys i Sant Enddwyn; roedd capeli gan yr Annibynwyr a’r Methodistiaid Calfinaidd a Wesleaidd; codwyd ysgol "
    "Eglwys yn 1810 ar hanner erw a roddwyd gan Syr Thomas Mostyn, wedi cymynrodd Ellen Humphreys yn 1801 i ddysgu "
    "plant tlawd y plwyf a Llanddwywe; pedair ysgol Sul; ger y briffordd mae carreg fawr o’r enw Coeten Arthur; "
    "credid bod dŵr Ffynnon Enddwyn yn llesol at y gwynegon; bu’r Archddiacon Prys yn rheithor am rai blynyddoedd."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp14-24")
_c("f11c-pennant-ardudwy", ("Pennant", "Pennant"), "Tours in Wales: Corsygedol, Drws Ardudwy and Sarn Badrig", _PENNANT,
   ("Pennant was entertained at Corsygedol, ‘the antient seat of the Vaughans’, by William Vaughan ‘for some days, in "
    "the style of an antient baron’; the west winds had shorn the tops of the woods quite even; ‘There are few places "
    "which abound more in British antiquities, than the environs of Corsygedol’; Craig y Ddinas has a ruined wall with "
    "a regular facing and an oblique entrance faced with stone; Llyn Bodlyn, under a lofty precipice, is well stocked "
    "with char; one cromlech in the great carneddau had become a shepherd’s retreat, with stone seats and a chimney "
    "through the stones; Drws Ardudwy, ‘the door of Ardudwy’, a pass formed by nature through the mountains, its sides "
    "rent into a thousand precipices, with shelves the country people likened to a dovecot and called Carreg y "
    "Clommenod, a narrow horse-path along the bottom, and the remains of a wall across the pass; from the heights at low "
    "water he saw Sarn Badrig, the ‘Ship-breaking Causeway’, a range of sand and gravel running twenty-two miles into "
    "the sea; it is dry at the ebb of spring tides and marked in storms by great breakers, and tradition says the sea "
    "there had been a lowland hundred, Cantref Gwaelod, overwhelmed about the year 500 in the time of Gwyddno Garanhir; "
    "near Corsygedol, at Bryn-y-Foel, he measured a cromlech sixteen feet four inches long, seven feet four broad and "
    "twenty inches thick, lying low and level on small stones inside a circle of loose stones.",
    "Croesawyd Pennant i Gors-y-gedol, ‘hen gartref y Fychaniaid’, gan William Vaughan ‘am rai dyddiau, yn null hen "
    "farwn’; roedd gwyntoedd y gorllewin wedi cneifio brig y coed yn wastad; ychydig leoedd sy’n gyfoethocach mewn "
    "hynafiaethau Brythonig na chyffiniau Cors-y-gedol; mae mur adfeiliedig â wyneb rheolaidd a mynedfa letraws ag "
    "wyneb carreg ar Graig y Ddinas; mae Llyn Bodlyn, dan glogwyn uchel, yn llawn torgochiaid; roedd un gromlech yn y "
    "carneddau mawr yn lloches i fugail, â seddau cerrig a simnai drwy’r cerrig; Drws Ardudwy, bwlch a naddwyd gan "
    "natur drwy’r mynyddoedd, a’i ochrau wedi’u rhwygo’n fil o glogwyni, â silffoedd a gymharai’r werin i golomendy "
    "gan eu galw’n Garreg y Clommenod, llwybr ceffyl cul ar hyd y gwaelod, ac olion mur ar draws y bwlch; o’r "
    "uchelderau ar drai gwelodd Sarn Badrig, ‘y sarn sy’n dryllio llongau’, rhes o dywod a graean yn rhedeg dwy "
    "filltir ar hugain i’r môr; mae’n sych ar drai’r gorllanw ac wedi’i nodi mewn stormydd gan donnau mawr, a dywed "
    "traddodiad fod y môr yno wedi bod yn gantref isel, Cantre’r Gwaelod, a foddwyd tua’r flwyddyn 500 yn amser Gwyddno "
    "Garanhir; ger Cors-y-gedol, ym Mryn-y-Foel, mesurodd gromlech un droedfedd ar bymtheg a phedair modfedd o hyd, "
    "saith troedfedd a phedair o led ac ugain modfedd o drwch, yn gorwedd yn isel ac yn wastad ar gerrig bach o fewn "
    "cylch o gerrig rhydd."),
   "https://archive.org/details/toursinwales02penn")

ADD["town:town-dyffryn-ardudwy"] = dict(
    en=[
        "## Llanenddwyn",
        "Dwywe’s church at Llanddwywe has a neighbour, for the village of Dyffryn Ardudwy grew up in the old parish of "
        "Llanenddwyn, whose church is dedicated to St Enddwyn. In 1849 Samuel Lewis counted 940 people (from the census of 1841) in the parish. "
        "Some wove webs of cloth, some worked the manganese found in its hills, and the rest farmed the land.[[cite:f11c-lewis-llanenddwyn]] "
        "An act of Parliament of 1810 had enclosed the waste, 2,307 acres of it, and much of that ground had since been "
        "brought into good heart, while a great number of new cottages had gone up.[[cite:f11c-lewis-llanenddwyn]]",
        "The parish cared for its children. Ellen Humphreys left money in 1801 for teaching the poor children of "
        "Llanenddwyn and Llanddwywe, and in 1810 a Church school was built on half an acre of ground given by Sir Thomas "
        "Mostyn. There were chapels of the Independents and of the Calvinistic and Wesleyan Methodists, and four Sunday "
        "schools were held. The learned Archdeacon Prys was for some years rector here.[[cite:f11c-lewis-llanenddwyn]]",
        "Lewis noted two treasures of the parish. Near the high road lay a great stone called Coeten Arthur, Arthur’s "
        "quoit, and the waters of St Enddwyn’s Well were held to ease the pains of rheumatism.[[cite:f11c-lewis-llanenddwyn]]",
        "## Pennant at Corsygedol",
        "Some sixty years before Lewis, the traveller Thomas Pennant came up from the coast to Corsygedol, ‘the antient "
        "seat of the Vaughans’, where William Vaughan entertained him for some days ‘in the style of an antient "
        "baron’.[[cite:f11c-pennant-ardudwy]] He noticed how the west wind had shorn the woods round the house so evenly "
        "that their tops looked like one close and almost impenetrable surface. ‘There are few places,’ he wrote, ‘which "
        "abound more in British antiquities, than the environs of Corsygedol.’[[cite:f11c-pennant-ardudwy]]",
        "He climbed Craig y Ddinas, where the ruined wall still kept a regular facing in places, with an oblique "
        "entrance faced with stone on both sides, and walked on past Llyn Bodlyn, a small lake under a high precipice, "
        "well stocked with char. Among the great cairns he found that a shepherd had made one of the old cromlechs his "
        "home, with stone seats inside and a chimney built up through the loose stones above.[[cite:f11c-pennant-ardudwy]] "
        "The cromlechs of these parts were of great size. At a holding called Bryn-y-Foel he measured one capstone "
        "sixteen feet four inches long, seven feet four inches broad and twenty inches thick. Like most of the tombs "
        "here, it lay low and level, raised only on small stones, inside a ring of loose stones.[[cite:f11c-pennant-ardudwy]]",
        "## The Door of Ardudwy",
        "From Corsygedol Pennant rode into the mountains to see the pass called Drws Ardudwy, the door of Ardudwy, cut "
        "by nature through the bare hills that part the districts. Its sides seemed to him rent into a thousand "
        "precipices, with rows of shelves at the top that the country people likened to the ledges of a dovecot, "
        "calling the place Carreg y Clommenod, the rock of the pigeons.[[cite:f11c-pennant-ardudwy]] A narrow horse-path "
        "ran along the bottom over the fallen stones, and in one place he found the remains of a wall built across the "
        "pass, where the door that gave it its name may once have stood.[[cite:f11c-pennant-ardudwy]]",
        "## Sarn Badrig",
        "On his way home, from the heights above the shore, Pennant looked down at low water on Sarn Badrig, the long "
        "ridge of sand and gravel that runs twenty-two miles out into Cardigan Bay, the ‘Ship-breaking Causeway’, as he "
        "rendered its name.[[cite:f11c-pennant-ardudwy]] At the ebb of the spring tides it lies dry, and in storms "
        "great breakers mark its line. Tradition held that all this part of the sea had once been a lowland hundred, "
        "Cantre’r Gwaelod, drowned by the sea about AD 500 in the time of Gwyddno Garanhir.[[cite:f11c-pennant-ardudwy]] "
        "Mountain pass and hill fort, cairns and causeway: the whole "
        "story of Ardudwy, from the hills down to the sea, lies round the two old tombs beside the village school.",
    ],
    cy=[
        "## Llanenddwyn",
        "Mae gan eglwys Dwywe yn Llanddwywe gymydog, oherwydd tyfodd pentref Dyffryn Ardudwy yn hen blwyf Llanenddwyn, "
        "y mae ei eglwys wedi’i chysegru i Sant Enddwyn. Yn 1849 cyfrifodd Samuel Lewis 940 o bobl (yn ôl cyfrifiad 1841) yn y plwyf. Roedd rhai’n "
        "gwehyddu gwe, rhai’n gweithio’r manganîs a geid yn ei fryniau, a’r lleill yn ffermio’r tir.[[cite:f11c-lewis-llanenddwyn]] "
        "Roedd deddf Seneddol yn 1810 wedi cau’r tir diffaith, 2,307 erw ohono, a llawer o’r tir hwnnw wedi’i wella’n dda "
        "ers hynny, tra codwyd nifer fawr o fythynnod newydd.[[cite:f11c-lewis-llanenddwyn]]",
        "Gofalai’r plwyf am ei blant. Gadawodd Ellen Humphreys arian yn 1801 i ddysgu plant tlawd Llanenddwyn a "
        "Llanddwywe, ac yn 1810 codwyd ysgol Eglwys ar hanner erw o dir a roddwyd gan Syr Thomas Mostyn. Roedd capeli gan "
        "yr Annibynwyr a chan y Methodistiaid Calfinaidd a Wesleaidd, a chynhelid pedair ysgol Sul. Bu’r Archddiacon Prys "
        "dysgedig yn rheithor yma am rai blynyddoedd.[[cite:f11c-lewis-llanenddwyn]]",
        "Nododd Lewis ddau o drysorau’r plwyf. Ger y briffordd gorweddai carreg fawr o’r enw Coeten Arthur, a chredid bod "
        "dŵr Ffynnon Enddwyn yn esmwytho poenau’r gwynegon.[[cite:f11c-lewis-llanenddwyn]]",
        "## Pennant yng Nghors-y-gedol",
        "Tua thrigain mlynedd cyn Lewis, daeth y teithiwr Thomas Pennant i fyny o’r arfordir i Gors-y-gedol, hen "
        "gartref y Fychaniaid, lle bu William Vaughan yn ei groesawu am rai dyddiau ‘yn null hen farwn’.[[cite:f11c-pennant-ardudwy]] "
        "Sylwodd fel roedd gwynt y gorllewin wedi cneifio’r coed o gwmpas y tŷ mor wastad nes bod eu brigau’n edrych fel un "
        "wyneb clòs, bron yn amhosib ei dreiddio. Ychydig leoedd, meddai, sy’n gyfoethocach mewn hynafiaethau Brythonig na "
        "chyffiniau Cors-y-gedol.[[cite:f11c-pennant-ardudwy]]",
        "Dringodd Graig y Ddinas, lle cadwai’r mur adfeiliedig wyneb rheolaidd mewn mannau, â mynedfa letraws ag wyneb "
        "carreg o boptu iddi, a cherddodd ymlaen heibio i Lyn Bodlyn, llyn bach dan glogwyn uchel, yn llawn torgochiaid. "
        "Ymhlith y carneddau mawr gwelodd fod bugail wedi gwneud un o’r hen gromlechi’n gartref iddo, â seddau cerrig y tu "
        "mewn a simnai wedi’i chodi drwy’r cerrig rhydd uwchben.[[cite:f11c-pennant-ardudwy]] "
        "Roedd cromlechi’r parthau hyn yn fawr iawn. Mewn tyddyn o’r enw Bryn-y-Foel mesurodd un maen capan un "
        "droedfedd ar bymtheg a phedair modfedd o hyd, saith troedfedd a phedair modfedd o led ac ugain modfedd o drwch. "
        "Fel y rhan fwyaf o’r beddrodau yma, gorweddai’n isel ac yn wastad, wedi’i godi ar gerrig bach yn unig, o fewn "
        "cylch o gerrig rhydd.[[cite:f11c-pennant-ardudwy]]",
        "## Drws Ardudwy",
        "O Gors-y-gedol marchogodd Pennant i’r mynyddoedd i weld y bwlch a elwir Drws Ardudwy, a naddwyd gan natur drwy’r "
        "bryniau moel sy’n gwahanu’r ardaloedd. Roedd ei ochrau’n ymddangos iddo wedi’u rhwygo’n fil o glogwyni, â rhesi o "
        "silffoedd ar y brig a gymharai’r werin i silffoedd colomendy, gan alw’r lle’n Garreg y Clommenod, craig y "
        "colomennod.[[cite:f11c-pennant-ardudwy]] Rhedai llwybr ceffyl cul ar hyd y gwaelod dros y cerrig a syrthiodd, ac "
        "mewn un man cafodd olion mur a godwyd ar draws y bwlch, lle bu’r drws a roddodd ei enw iddo efallai’n "
        "sefyll.[[cite:f11c-pennant-ardudwy]]",
        "## Sarn Badrig",
        "Ar ei ffordd adref, o’r uchelderau uwchben y traeth, edrychodd Pennant i lawr ar drai ar Sarn Badrig, y grib hir "
        "o dywod a graean sy’n rhedeg dwy filltir ar hugain allan i Fae Ceredigion, ‘y sarn sy’n dryllio llongau’, fel y "
        "trosodd ei henw.[[cite:f11c-pennant-ardudwy]] Ar drai’r gorllanw mae’n gorwedd yn sych, ac mewn stormydd "
        "mae tonnau mawr yn dangos ei llinell. Daliai traddodiad fod yr holl ran hon o’r môr wedi bod unwaith yn gantref "
        "isel, Cantre’r Gwaelod, a foddwyd gan y môr tua 500 OC yn amser Gwyddno Garanhir.[[cite:f11c-pennant-ardudwy]] "
        "Bwlch mynydd a bryngaer, carneddau a sarn: mae holl hanes Ardudwy, "
        "o’r bryniau i lawr i’r môr, o gwmpas y ddwy hen siambr gladdu wrth ysgol y pentref.",
    ],
)

# ---------------------------------------------------------------- sources: Treharris
_c("f11c-lewis-llanfabon", ("Lewis 1849", "Lewis 1849"), "Llanvabon", _LEWIS,
   ("Llanfabon parish, bounded west by the Taf and east by the Rhymney, had 1,449 people; the surface mountainous and "
    "the scenery picturesque; coal-mines not worked to any great extent, used only by the neighbourhood; its villages "
    "included Quakers’ Yard and Nelson; on the Glamorganshire canal within the parish stood the Navigation-House, where "
    "the Aberdare canal joined it and barges were loaded with coal and iron for the port of Cardiff; the Taff Vale "
    "railway passed by Quakers’ Yard and the Navigation-House.",
    "Roedd gan blwyf Llanfabon, a’r Taf yn ffin iddo i’r gorllewin a’r Rhymni i’r dwyrain, 1,449 o bobl; y tir yn "
    "fynyddig a’r golygfeydd yn hardd; nid oedd y pyllau glo’n cael eu gweithio i raddau mawr, dim ond at ddefnydd yr "
    "ardal; ymhlith ei bentrefi roedd Mynwent y Crynwyr a Nelson; ar gamlas Morgannwg yn y plwyf safai’r "
    "Navigation-House, lle ymunai camlas Aberdâr â hi a lle llwythid badau â glo a haearn i borthladd Caerdydd; âi "
    "rheilffordd Cwm Taf heibio i Fynwent y Crynwyr a’r Navigation-House."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp98-111")
_c("f11c-mtcbc-treharris", ("Merthyr Tydfil Council", "Cyngor Merthyr Tudful"), "Treharris Conservation Area Character Appraisal",
   ("Merthyr Tydfil County Borough Council", "Cyngor Bwrdeistref Sirol Merthyr Tudful"),
   ("Treharris lies on a south-facing mountainside above the meeting of the Taff and Taf Bargoed at Quakers’ Yard; the "
    "town was built soon after coal was first raised from No. 2 pit in 1879, giving 250 to 300 homes and replacing an "
    "earlier settlement of 32 wooden huts; by 1900 it had Welsh and English Baptist chapels, the Tabernacle, Calvinistic "
    "and Wesleyan Methodist chapels and an Anglican church, two hotels, a Board School, a police station and the Public "
    "Hall and Institute, with many shops round the Square, a planned development meant to make the town self-reliant; "
    "its rigid street grid and consistent architecture make it stand out from other local towns.",
    "Saif Treharris ar lethr mynydd sy’n wynebu’r de uwchben cymer y Taf a Thaf Bargoed ym Mynwent y Crynwyr; codwyd y "
    "dref yn fuan wedi i lo gael ei godi gyntaf o bwll Rhif 2 yn 1879, gan roi 250 i 300 o gartrefi yn lle anheddiad "
    "cynharach o 32 caban pren; erbyn 1900 roedd ganddi gapeli’r Bedyddwyr Cymraeg a Saesneg, y Tabernacl, capeli’r "
    "Methodistiaid Calfinaidd a Wesleaidd ac eglwys Anglicanaidd, dau westy, Ysgol y Bwrdd, gorsaf heddlu a’r Neuadd "
    "Gyhoeddus a’r Sefydliad, gyda llawer o siopau o gwmpas y Sgwâr, datblygiad wedi’i gynllunio i wneud y dref yn "
    "hunangynhaliol; mae ei grid strydoedd caeth a’i phensaernïaeth gyson yn ei gwneud yn wahanol i drefi eraill yr ardal."),
   "https://www.merthyr.gov.uk/media/1147/treharriscacalowres.pdf")
_c("f11c-cadw-treharrislib", ("Cadw", "Cadw"), "Treharris Public Library (80909)", _CADW,
   ("Public library of 1909 by W. Dowdeswell in Edwardian free style, opened October 1909; red brick and Bath stone; "
    "Palladian windows with Ionic columns and coloured leaded glass; parapet lettered Treharris, with Free and Library "
    "incised either side of a motto with oak leaves over a shield; a very large iron clock projecting from the hood over "
    "the door, a 1914–18 war memorial; the recess has a mosaic floor with CL in a wreath, for Carnegie Library; an Art "
    "Nouveau plaque records the opening; listed grade II.",
    "Llyfrgell gyhoeddus o 1909 gan W. Dowdeswell yn null rhydd Edwardaidd, a agorwyd ym mis Hydref 1909; brics coch a "
    "charreg Caerfaddon; ffenestri Palladaidd â cholofnau Ïonig a gwydr plwm lliw; parapet â’r gair Treharris arno, a "
    "Free a Library wedi’u naddu o boptu arwyddair â dail derw dros darian; cloc haearn mawr iawn yn ymestyn o’r cwfl "
    "uwchben y drws, cofeb rhyfel 1914–18; llawr mosaig â CL mewn torch, am Carnegie Library; plac Art Nouveau yn "
    "cofnodi’r agoriad; rhestredig gradd II."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=80909")

ADD["town:town-treharris"] = dict(
    en=[
        "## Before the Town",
        "A hundred years of coal began on a quiet hillside. Treharris stands on a south-facing slope above the place "
        "where the Taf and the Taf Bargoed meet at Quakers’ Yard,[[cite:f11c-mtcbc-treharris]] and before the pit came "
        "this was farming country. In 1849 Samuel Lewis described the neighbouring parish of Llanfabon, between the Taf "
        "and the Rhymney, as mountainous and picturesque, with coal-pits worked only for the needs of the neighbourhood. "
        "Its villages were Quakers’ Yard and Nelson, and the whole parish held 1,449 people.[[cite:f11c-lewis-llanfabon]]",
        "Down by the river the modern world had already arrived. At the Navigation House the Glamorganshire Canal was "
        "joined by the Aberdare Canal, and barges were loaded there with coal and iron for the port of Cardiff, while "
        "the Taff Vale Railway ran past Quakers’ Yard.[[cite:f11c-lewis-llanfabon]] It was this valley of canal and rail "
        "that the sinkers of Harris’s Navigation came to in the 1870s.",
        "## A Planned Town",
        "The town was built soon after coal was first raised from the No. 2 pit in 1879. Between 250 and 300 homes "
        "went up, and they took the place of an earlier settlement of thirty-two wooden huts where the first families "
        "had lived.[[cite:f11c-mtcbc-treharris]] Treharris was a planned town. Its streets were laid out on a strict grid "
        "and built in one consistent style, and that still sets it apart from the other towns of the valleys around "
        "it.[[cite:f11c-mtcbc-treharris]]",
        "By 1900 the new town had everything it needed to stand on its own feet: Welsh and English Baptist chapels, "
        "the Tabernacle, Calvinistic and Wesleyan Methodist chapels and an Anglican church, two hotels, a Board School, "
        "a police station, and the Public Hall and Institute, with shops all round the Square.[[cite:f11c-mtcbc-treharris]]",
        "## The Free Library",
        "In October 1909 the people of Treharris opened their Free Library in Perrott Street, built with the help of "
        "a Carnegie grant. It was designed by W. Dowdeswell in an Edwardian free style, of red brick and Bath stone, "
        "with fine Palladian windows on Ionic columns, glazed with coloured leaded glass.[[cite:f11c-cadw-treharrislib]] "
        "The name Treharris is lettered on the parapet, with the words Free and Library cut either side of a shield "
        "wreathed in oak leaves, and in the mosaic floor of the doorway are the letters CL in a wreath, for Carnegie "
        "Library.[[cite:f11c-cadw-treharrislib]]",
        "Over the door hangs a great iron clock. It is the town’s memorial to the men of the war of 1914–18, and the "
        "library itself is listed by Cadw for its special interest.[[cite:f11c-cadw-treharrislib]]",
        "## The Mighty Atom",
        "The town’s most famous son, Jimmy Wilde, was born at Quakers’ Yard on 12 May 1892, and moved with his family "
        "to Tylorstown in the Rhondda when he was four. In the colliery there he worked with Dai Davies, an old "
        "mountain fighter, who taught him to box in the attic of his home.[[cite:pm-jwil-dwb]] The booth owner Jack "
        "Scarrott, who gave him his first chance, doubted the future of a lad only five feet two and a half inches tall "
        "and under six stone, yet in some 864 contests Wilde never weighed more than seven stone ten.[[cite:pm-jwil-dwb]]",
        "In 1911 he left the pit for the professional ring, and late in 1916 he beat Young Zulu Kid of America in the "
        "eleventh round to become flyweight champion of the world. Before that he had beaten Joe Symonds for the British "
        "flyweight title, and in January 1920 he toured the United States and beat every man put in front of him. He put "
        "the power of his two small fists down to good boxing, perfect timing and plenty of self-belief. They called him the Mighty Atom and the Tylorstown "
        "Terror, and in 1938 he told his own story in Fighting Was My Business.[[cite:pm-jwil-dwb]] The deepest pit in "
        "the coalfield and the smallest champion in the world: both belong to this corner of the valleys.",
    ],
    cy=[
        "## Cyn y dref",
        "Dechreuodd canrif o lo ar lethr tawel. Saif Treharris ar lethr sy’n wynebu’r de uwchben y man lle mae’r Taf a "
        "Thaf Bargoed yn cwrdd ym Mynwent y Crynwyr,[[cite:f11c-mtcbc-treharris]] a chyn i’r pwll ddod gwlad ffermio oedd "
        "hon. Yn 1849 disgrifiodd Samuel Lewis blwyf cyfagos Llanfabon, rhwng y Taf a’r Rhymni, fel plwyf mynyddig a hardd, "
        "a’i byllau glo’n cael eu gweithio at anghenion yr ardal yn unig. Mynwent y Crynwyr a Nelson oedd ei bentrefi, ac "
        "1,449 o bobl oedd yn y plwyf i gyd.[[cite:f11c-lewis-llanfabon]]",
        "I lawr wrth yr afon roedd y byd modern eisoes wedi cyrraedd. Wrth y Navigation House ymunai camlas Aberdâr â "
        "chamlas Morgannwg, a llwythid badau yno â glo a haearn i borthladd Caerdydd, tra rhedai rheilffordd Cwm Taf heibio "
        "i Fynwent y Crynwyr.[[cite:f11c-lewis-llanfabon]] I’r cwm hwn o gamlas a rheilffordd y daeth suddwyr Harris’s "
        "Navigation yn y 1870au.",
        "## Tref wedi’i chynllunio",
        "Codwyd y dref yn fuan wedi i lo gael ei godi gyntaf o bwll Rhif 2 yn 1879. Codwyd rhwng 250 a 300 o gartrefi, a "
        "daethant yn lle anheddiad cynharach o ddeuddeg ar hugain o gabanau pren lle bu’r teuluoedd cyntaf yn "
        "byw.[[cite:f11c-mtcbc-treharris]] Tref wedi’i chynllunio oedd Treharris. Gosodwyd ei strydoedd ar grid caeth a’u "
        "codi mewn un arddull gyson, ac mae hynny’n dal i’w gwneud yn wahanol i drefi eraill y cymoedd o’i "
        "chwmpas.[[cite:f11c-mtcbc-treharris]]",
        "Erbyn 1900 roedd gan y dref newydd bopeth oedd ei angen i sefyll ar ei thraed ei hun: capeli’r Bedyddwyr Cymraeg a "
        "Saesneg, y Tabernacl, capeli’r Methodistiaid Calfinaidd a Wesleaidd ac eglwys Anglicanaidd, dau westy, Ysgol y "
        "Bwrdd, gorsaf heddlu, a’r Neuadd Gyhoeddus a’r Sefydliad, gyda siopau o amgylch y Sgwâr.[[cite:f11c-mtcbc-treharris]]",
        "## Y Llyfrgell Rydd",
        "Ym mis Hydref 1909 agorodd pobl Treharris eu Llyfrgell Rydd yn Stryd Perrott, a godwyd gyda chymorth grant "
        "Carnegie. Fe’i cynlluniwyd gan W. Dowdeswell mewn arddull rydd Edwardaidd, o frics coch a charreg Caerfaddon, â "
        "ffenestri Palladaidd cain ar golofnau Ïonig, a gwydr plwm lliw ynddynt.[[cite:f11c-cadw-treharrislib]] Mae’r enw "
        "Treharris ar y parapet, a’r geiriau Free a Library wedi’u naddu o boptu tarian â thorch o ddail derw, ac yn llawr "
        "mosaig y drws mae’r llythrennau CL mewn torch, am Carnegie Library.[[cite:f11c-cadw-treharrislib]]",
        "Uwchben y drws mae cloc haearn mawr. Dyma gofeb y dref i ddynion rhyfel 1914–18, ac mae’r llyfrgell ei hun wedi’i "
        "rhestru gan Cadw am ei diddordeb arbennig.[[cite:f11c-cadw-treharrislib]]",
        "## Yr Atom Nerthol",
        "Ganwyd mab enwocaf y dref, Jimmy Wilde, ym Mynwent y Crynwyr ar 12 Mai 1892, a symudodd gyda’i deulu i Tylorstown "
        "yn y Rhondda pan oedd yn bedair oed. Yn y lofa yno gweithiai gyda Dai Davies, hen ymladdwr mynydd, a’i dysgodd i "
        "focsio yn atig ei gartref.[[cite:pm-jwil-dwb]] Roedd perchennog y bwth, Jack Scarrott, a roddodd ei gyfle cyntaf "
        "iddo, yn amau dyfodol llanc pum troedfedd dwy fodfedd a hanner o daldra a than chwe stôn, ac eto mewn tua 864 o "
        "ornestau ni phwysodd Wilde erioed fwy na saith stôn a deg.[[cite:pm-jwil-dwb]]",
        "Yn 1911 gadawodd y pwll am y cylch proffesiynol, ac yn hwyr yn 1916 curodd Young Zulu Kid o America yn yr unfed "
        "rownd ar ddeg i ddod yn bencampwr pwysau pry’r byd. Cyn hynny roedd wedi curo Joe Symonds am deitl pwysau pry Prydain, ac "
        "yn Ionawr 1920 aeth ar daith i’r Unol Daleithiau a churo pob dyn a roddwyd o’i flaen. Rhoddai’r clod am nerth ei "
        "ddau ddwrn bach i focsio da, amseru perffaith a digon o hunanhyder. Fe’i galwyd yn Atom Nerthol ac yn Daranfollt Tylorstown, ac yn "
        "1938 adroddodd ei hanes ei hun yn Fighting Was My Business.[[cite:pm-jwil-dwb]] Y pwll dyfnaf yn y maes glo a’r "
        "pencampwr lleiaf yn y byd: mae’r ddau’n perthyn i’r gornel hon o’r cymoedd.",
    ],
)

# ---------------------------------------------------------------- sources: Chirk
_c("f11c-lewis-chirk", ("Lewis 1849", "Lewis 1849"), "Chirk", _LEWIS,
   ("The village, on the north bank of the Ceiriog, which here separates Denbighshire and Shropshire and so Wales and "
    "England, is ‘exceedingly clean and neat’, much improved by the late Mrs Myddelton Biddulph, who pulled down "
    "dilapidated buildings and built others of uniform appearance for her tenants; the Holyhead road had lately been "
    "widened and Chirk Hill partly levelled; fairs on 10 February, 10 June, 12 August and 12 November, and a yearly "
    "court leet; a coal mine at Black Park worked by Mr T. E. Ward on lease from the Chirk Castle estate, employing about "
    "200 men, the pits 240 yards deep, the annual sale above 50,000 tons, with a tramroad to a wharf on the Ellesmere "
    "canal; lime-works at the Vron employing about 100; Pont-y-blew forge in Halton, built 1710 for charcoal iron and "
    "enlarged in 1795 for puddled iron, making about 20 tons a week with ten men; Brynkinalt, seat of Viscount "
    "Dungannon, came in the female line from the Trevors, whose great ancestor Ednyfed Gam descended from Tudur Trevor, "
    "built in 1619, said to be from a design by Inigo Jones, on the western bank of the Ceiriog; St Mary’s church, with "
    "a square tower and a ring of bells, 57 feet by 39, holds marble effigies of the Myddeltons and a bust of Sir Thomas "
    "Myddelton, the parliamentary commander, with peaked beard and long hair, in armour, and another of his lady, of "
    "the Napier family of Luton; a boys’ school founded by Mrs Myddelton Biddulph in 1820 and a girls’ school built in "
    "1843; Mrs Catherine Trevor in 1698 left estates whose rent is given to the poor at Christmas and Easter.",
    "Mae’r pentref, ar lan ogleddol Ceiriog, sydd yma’n gwahanu Sir Ddinbych a Swydd Amwythig ac felly Cymru a Lloegr, "
    "yn ‘hynod lân a thaclus’, wedi’i wella’n fawr gan y ddiweddar Mrs Myddelton Biddulph, a dynnodd adeiladau "
    "adfeiliedig i lawr a chodi eraill o’r un olwg i’w thenantiaid; lledwyd ffordd Caergybi’n ddiweddar a lefelwyd Allt "
    "y Waun yn rhannol; ffeiriau ar 10 Chwefror, 10 Mehefin, 12 Awst a 12 Tachwedd, a llys lit bob blwyddyn; pwll glo yn "
    "y Parc Du a weithid gan Mr T. E. Ward ar les gan stad Castell y Waun, yn cyflogi tua 200 o ddynion, y pyllau 240 "
    "llath o ddyfnder, y gwerthiant blynyddol dros 50,000 o dunelli, â thramffordd i lanfa ar gamlas Ellesmere; "
    "gweithfeydd calch yn y Fron yn cyflogi tua 100; gefail Pont-y-blew yn Halton, a godwyd yn 1710 i wneud haearn "
    "golosg ac a helaethwyd yn 1795 i wneud haearn pwdl, yn gwneud tua 20 tunnell yr wythnos gyda deg dyn; daeth "
    "Brynkinalt, cartref yr Is-iarll Dungannon, drwy’r llinach fenywaidd oddi wrth y Treforiaid, y disgynnai eu hynafiad "
    "mawr Ednyfed Gam o Dudur Trefor, ac fe’i codwyd yn 1619, o gynllun gan Inigo Jones meddir, ar lan orllewinol "
    "Ceiriog; mae eglwys y Santes Fair, â thŵr sgwâr a chylch o glychau, 57 troedfedd wrth 39, yn cynnwys delwau marmor "
    "y Myddeltoniaid a phenddelw o Syr Thomas Myddelton, y cadlywydd seneddol, â barf bigog a gwallt hir, mewn arfwisg, "
    "ac un arall o’i wraig, o deulu Napier o Luton; ysgol fechgyn a sefydlwyd gan Mrs Myddelton Biddulph yn 1820 ac "
    "ysgol ferched a godwyd yn 1843; gadawodd Mrs Catherine Trevor yn 1698 stadau y rhoddir eu rhent i’r tlodion adeg y "
    "Nadolig a’r Pasg."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp241-248")

ADD["town:town-chirk"] = dict(
    en=[
        "## The Village on the Border",
        "Above the aqueduct and the viaduct the village itself sits on the north bank of the Ceiriog, which here parts "
        "Denbighshire from Shropshire, and so Wales from England.[[cite:f11c-lewis-chirk]] When Samuel Lewis described it "
        "in 1849 he found it ‘exceedingly clean and neat’. Mrs Myddelton Biddulph of the castle had pulled down the "
        "tumbledown buildings and put up new cottages of one handsome design for her tenants, and the Holyhead road had "
        "lately been widened, with Chirk Hill, once very steep, partly levelled for the coaches.[[cite:f11c-lewis-chirk]]",
        "The village has two names, and both are old. Chirk is thought to be an early English form of the name of "
        "the river Ceiriog, first written down in 1164–5 as Castelli de Chirc, while the Welsh name, Y Waun, the "
        "moorland, was in use by 1368. Standing on the old road from London to Holyhead, on the northern lip of the "
        "valley, Chirk was already a borough by 1324.[[cite:g72-cpat-chirk]]",
        "Four fairs a year were held in the village, on 10 February, 10 June, 12 August and 12 November, for livestock "
        "and pedlars’ goods, and once a year the court leet of the manor of Chirk met here, as it had done for "
        "centuries.[[cite:f11c-lewis-chirk]]",
        "## Coal at Black Park",
        "The canal that Telford carried over the Ceiriog served the work of the parish as well as the boats passing "
        "through. At Black Park there was a valuable coal mine, worked on a large scale by Mr T. E. Ward on a lease from "
        "the castle estate. Some 200 men worked there, the pits went down 240 yards, and more than 50,000 tons were sold "
        "each year, carried by a tramroad to a wharf on the canal where barges were loaded.[[cite:f11c-lewis-chirk]]",
        "Nearby, at the Vron, the same estate had lime-works giving work to about a hundred people, and on the Ceiriog "
        "in the township of Halton stood Pont-y-blew forge. It had been built in 1710 to make charcoal iron, and in 1795 "
        "it was enlarged to make puddled iron, turning out about twenty tons a week with ten men.[[cite:f11c-lewis-chirk]]",
        "## Brynkinalt and the Trevors",
        "Across the parish from the castle of the Myddeltons stands the other great house of Chirk, Brynkinalt, on the "
        "western bank of the Ceiriog among fine plantations. It came down in the female line from the Trevors, a Welsh "
        "family whose great ancestor, Ednyfed Gam, was descended from Tudur Trevor.[[cite:f11c-lewis-chirk]] The house was "
        "built in 1619, from a design said to be by Inigo Jones, and in Lewis’s day it was the seat of Viscount "
        "Dungannon, who had enlarged and adorned it.[[cite:f11c-lewis-chirk]] A Trevor of the house remembered the poor "
        "of the parish: in 1698 Mrs Catherine Trevor left two estates whose rent was shared among them every Christmas "
        "and Easter.[[cite:f11c-lewis-chirk]]",
        "## St Mary’s Church",
        "At the heart of the village stands St Mary’s church. It was probably founded late in the twelfth century, and "
        "there are hints of an older link with St Tysilio. It began as a chapel of Llangollen, and before 1275 it was "
        "given to the abbey of Valle Crucis, which held it until the Dissolution.[[cite:g72-cpat-chirk]]",
        "Lewis found it a handsome church with a square tower holding a ring of bells. Inside were the marble "
        "monuments of the Myddeltons of the castle, among them a bust of Sir Thomas Myddelton, the commander in the "
        "civil war, shown in armour with a peaked beard and long hair, and beside it a bust of his wife, of the Napier "
        "family.[[cite:f11c-lewis-chirk]] Mrs Myddelton Biddulph founded a school for the boys of the village in 1820, and "
        "a school for girls followed in 1843.[[cite:f11c-lewis-chirk]] From the battle in the valley to the canal, the "
        "coal and the schools, the story of Chirk has always been the story of a border village that stayed proudly "
        "itself.",
    ],
    cy=[
        "## Y pentref ar y ffin",
        "Uwchben y draphont ddŵr a’r draphont reilffordd saif y pentref ei hun ar lan ogleddol Ceiriog, sydd yma’n "
        "gwahanu Sir Ddinbych a Swydd Amwythig, ac felly Cymru a Lloegr.[[cite:f11c-lewis-chirk]] Pan ddisgrifiodd Samuel "
        "Lewis ef yn 1849 roedd yn ‘hynod lân a thaclus’. Roedd Mrs Myddelton Biddulph o’r castell wedi tynnu’r adeiladau "
        "adfeiliedig i lawr a chodi bythynnod newydd o’r un cynllun hardd i’w thenantiaid, ac roedd ffordd Caergybi wedi’i "
        "lledu’n ddiweddar, ac Allt y Waun, a fu’n serth iawn, wedi’i lefelu’n rhannol ar gyfer y goetsys.[[cite:f11c-lewis-chirk]]",
        "Mae gan y pentref ddau enw, ac mae’r ddau’n hen. Credir mai ffurf Saesneg gynnar ar enw’r afon Ceiriog yw "
        "Chirk, a ysgrifennwyd gyntaf yn 1164–5 fel Castelli de Chirc, tra oedd yr enw Cymraeg, Y Waun, y rhostir, ar "
        "arfer erbyn 1368. Ar yr hen ffordd o Lundain i Gaergybi, ar ymyl ogleddol y dyffryn, roedd y Waun eisoes yn "
        "fwrdeistref erbyn 1324.[[cite:g72-cpat-chirk]]",
        "Cynhelid pedair ffair y flwyddyn yn y pentref, ar 10 Chwefror, 10 Mehefin, 12 Awst a 12 Tachwedd, i werthu "
        "anifeiliaid a nwyddau pedleriaid, ac unwaith y flwyddyn cyfarfyddai llys lit maenor y Waun yma, fel y gwnaethai "
        "ers canrifoedd.[[cite:f11c-lewis-chirk]]",
        "## Glo yn y Parc Du",
        "Roedd y gamlas a gariodd Telford dros Geiriog yn gwasanaethu gwaith y plwyf yn ogystal â’r cychod a âi heibio. Yn "
        "y Parc Du roedd pwll glo gwerthfawr, a weithid ar raddfa fawr gan Mr T. E. Ward ar les gan stad y castell. "
        "Gweithiai tua 200 o ddynion yno, roedd y pyllau’n mynd i lawr 240 llath, a gwerthid dros 50,000 o dunelli bob "
        "blwyddyn, a’u cario ar dramffordd i lanfa ar y gamlas lle llwythid y badau.[[cite:f11c-lewis-chirk]]",
        "Gerllaw, yn y Fron, roedd gan yr un stad weithfeydd calch a roddai waith i tua chant o bobl, ac ar Geiriog yn "
        "nhrefgordd Halton safai gefail Pont-y-blew. Fe’i codwyd yn 1710 i wneud haearn golosg, ac yn 1795 fe’i helaethwyd "
        "i wneud haearn pwdl, gan gynhyrchu tua ugain tunnell yr wythnos gyda deg dyn.[[cite:f11c-lewis-chirk]]",
        "## Brynkinalt a’r Treforiaid",
        "Ar draws y plwyf o gastell y Myddeltoniaid saif tŷ mawr arall y Waun, Brynkinalt, ar lan orllewinol Ceiriog "
        "ymhlith planhigfeydd braf. Daeth i lawr drwy’r llinach fenywaidd oddi wrth y Treforiaid, teulu Cymreig y "
        "disgynnai eu hynafiad mawr, Ednyfed Gam, o Dudur Trefor.[[cite:f11c-lewis-chirk]] Codwyd y tŷ yn 1619, o gynllun "
        "gan Inigo Jones meddir, ac yn nyddiau Lewis roedd yn gartref i’r Is-iarll Dungannon, a’i helaethodd a’i "
        "harddu.[[cite:f11c-lewis-chirk]] Cofiodd un o Dreforiaid y tŷ am dlodion y plwyf: yn 1698 gadawodd Mrs Catherine "
        "Trevor ddwy stad y rhennid eu rhent rhyngddynt bob Nadolig a Phasg.[[cite:f11c-lewis-chirk]]",
        "## Eglwys y Santes Fair",
        "Yng nghanol y pentref saif eglwys y Santes Fair. Mae’n debyg iddi gael ei sefydlu’n hwyr yn y ddeuddegfed ganrif, "
        "ac mae awgrym o gysylltiad hŷn â Sant Tysilio. Dechreuodd fel capel i Langollen, a chyn 1275 fe’i rhoddwyd i "
        "abaty Glyn y Groes, a’i daliodd hyd y Diddymu.[[cite:g72-cpat-chirk]]",
        "Cafodd Lewis hi’n eglwys hardd â thŵr sgwâr a chylch o glychau ynddo. Y tu mewn roedd cofebion marmor "
        "Myddeltoniaid y castell, yn eu plith benddelw o Syr Thomas Myddelton, y cadlywydd yn y rhyfel cartref, mewn "
        "arfwisg â barf bigog a gwallt hir, ac wrth ei ochr benddelw o’i wraig, o deulu Napier.[[cite:f11c-lewis-chirk]] "
        "Sefydlodd Mrs Myddelton Biddulph ysgol i fechgyn y pentref yn 1820, a dilynodd ysgol i ferched yn "
        "1843.[[cite:f11c-lewis-chirk]] O’r frwydr yn y cwm i’r gamlas, y glo a’r ysgolion, hanes pentref ar y ffin a "
        "arhosodd yn falch yn ef ei hun fu hanes y Waun erioed.",
    ],
)

# ---------------------------------------------------------------- sources: Loughor 1150
_c("f11c-brut-1150", ("Brut y Tywysogion", "Brut y Tywysogion"), "Brut y Tywysogion, 1136–1170: the year 1150",
   ("Brut y Tywysogion, translated by John Williams ab Ithel (1860)", "Brut y Tywysogion, cyf. John Williams ab Ithel (1860)"),
   ("1150: Cadell, Maredudd and Rhys took the whole of Ceredigion from Hywel ab Owain except one castle at Pengwern in "
    "Llanfihangel, and won the castle of Llanrhystud after long fighting; ‘It was but a short time after that when Cadell "
    "and Maredudd and Rhys … repaired the castle of’ Ystrad Meurig (Welsh: ‘gastell Ystrat Meuruc’); after the burning "
    "of Aberllychwr, ‘In the same year, both of them repaired the castle of Dinweileir and Howel, son of Owain, repaired "
    "the castle of the son of Humfrey in the vale of Calettwr’.",
    "1150: dug Cadell, Maredudd a Rhys Geredigion gyfan oddi ar Hywel ab Owain ac eithrio un castell ym Mhengwern yn "
    "Llanfihangel, ac ennill castell Llanrhystud wedi hir ymladd; ‘Ny bu hayach wedy hynny … pan atgyweirawd Cadell a "
    "Maredud [a Rys] … gastell Ystrat Meuruc’; wedi llosgi Aber Llychwr, ‘Yn y vlwydyn honno yd atgyweirassant wy oil deu "
    "gastell Dinweleir ac yd atgyweiryawd Howel ab Owein gastell [vab] Ilwmftre yn nyffryn Clettwr’."),
   "https://historyofwales.cymru/en/library/brut-tywysogion-1136-1170")
_c("f11c-brut-cadell", ("Brut y Tywysogion", "Brut y Tywysogion"), "Brut y Tywysogion: Cadell ap Gruffudd, 1153 and 1175",
   ("Brut y Tywysogion, translated by John Williams ab Ithel (1860)", "Brut y Tywysogion, cyf. John Williams ab Ithel (1860)"),
   ("Under 1152 (for 1153): ‘In that year Cadell, son of Gruffudd, went on a pilgrimage, and left all his possessions "
    "and power in the keeping of his brothers, Maredudd and Rhys, until he should return’ (Welsh: ‘ydaeth Cadell uab "
    "Gruffud y bererindawt’). Under 1175: ‘Cadell, son of Gruffudd, died … and was buried at Strata Florida, after taking "
    "the religious habit’ (Welsh: ‘ac y cladwyt yn Ystrat Fflur wedy kymryt abit ycrefyd ymdanaw’).",
    "Dan 1152 (am 1153): ‘[Yn] y vlwydyn honno ydaeth Cadell uab Gruffud y bererindawt, ac yd edewis y holl uedyant ae "
    "allu ygkatwryaeth Maredud a Rys y vrodyr yny delei ef’. Dan 1175: bu farw Cadell ap Gruffudd ‘ac y cladwyt yn "
    "Ystrat Fflur wedy kymryt abit ycrefyd ymdanaw’."),
   "https://historyofwales.cymru/en/library/brut-tywysogion-1171-1200")
_c("f11c-lewis-loughor", ("Lewis 1849", "Lewis 1849"), "Loughor, or Castell-Llychwr", _LEWIS,
   ("Loughor takes its name from the river Llychwr; it is supposed by many to be the Leucarum of Antoninus, supported "
    "by the likeness of the names and by finds such as a coin of Trajan found in the river bed about 200 yards west of "
    "the town, and by the course of the Roman road from Nidus at Neath, which passed westward through the town; nearby "
    "is a place called Câdle, ‘the field of battle’; the place was anciently called Trêv Avanc from the many beavers of "
    "its rivers; the castle is said to have been built by Henry Beaumont, earl of Warwick, who entered Gower about 1099 "
    "and built it with the castles of Swansea, Penrice and Llanrhidian; in 1150 Maredudd and Rhys, sons of Gruffudd ap "
    "Rhys, laid waste Gower and took the town and castle of Aberllychwr, levelling the town, according to Warrington, "
    "and dismantling the castle; Edward II granted the castle to Hugh le Despenser, who is supposed to have rebuilt it, "
    "but it never regained its first importance.",
    "Daw enw Casllwchwr o afon Llwchwr; tybia llawer mai hon oedd Leucarum Antoninus, a ategir gan debygrwydd yr enwau "
    "a chan ddarganfyddiadau megis darn arian o Trajan a gafwyd yng ngwely’r afon tua 200 llath i’r gorllewin o’r dref, "
    "a chan gwrs y ffordd Rufeinig o Nidus yng Nghastell-nedd, a âi tua’r gorllewin drwy’r dref; gerllaw mae lle o’r enw "
    "Câdle, ‘maes y frwydr’; gelwid y lle gynt yn Dref Afanc oherwydd yr afancod lawer yn ei hafonydd; dywedir i’r "
    "castell gael ei godi gan Henry Beaumont, iarll Warwick, a ddaeth i Benrhyn Gŵyr tua 1099 a’i godi gyda chestyll "
    "Abertawe, Pen-rhys a Llanrhidian; yn 1150 anrheithiodd Maredudd a Rhys, meibion Gruffudd ap Rhys, Benrhyn Gŵyr a "
    "chipio tref a chastell Aber Llwchwr, gan wastatáu’r dref, yn ôl Warrington, a dymchwel y castell; rhoddodd Edward "
    "II y castell i Hugh le Despenser, y tybir iddo’i ailgodi, ond ni chafodd ei hen bwysigrwydd yn ôl."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp172-179")

ADD["battle:loughor1150"] = dict(
    en=[
        "## The Same Year",
        "Loughor fell again in 1215, but the year of the brothers’ first blow there was crowded with deeds of its own. "
        "In 1150 Cadell, Maredudd and Rhys took the whole of Ceredigion from Hywel ab Owain of Gwynedd, all but one "
        "castle at Pengwern in Llanfihangel, and won the castle of Llanrhystud after long fighting. Soon after, the "
        "three brothers repaired the castle of Ystrad Meurig, to hold the land they had won.[[cite:f11c-brut-1150]]",
        "When Maredudd and Rhys came home from Gower, with Aberllwchwr burned behind them, they did not rest. ‘In the "
        "same year,’ the Brut goes on, ‘both of them repaired the castle of Dinweileir’, while in the north Hywel ab "
        "Owain repaired the castle of the son of Humphrey in the vale of Clettwr.[[cite:f11c-brut-1150]] So the "
        "brothers worked in that year: they burned the castles of their enemies and made their own strong.",
        "## The Fort on the Llwchwr",
        "The castle they burned stood on old ground. Loughor takes its name from its river, the Llwchwr, and many have "
        "thought it the Leucarum of the Roman road books. In 1849 Samuel Lewis pointed to the likeness of the names, to "
        "a coin of the emperor Trajan found in the bed of the river about two hundred yards west of the town, and to "
        "the Roman road that ran westward from Neath and passed through the town.[[cite:f11c-lewis-loughor]] Nearby, he "
        "wrote, was a place still called Câdle, the field of battle, and the town had once been known as Tref Afanc, "
        "for the beavers, afancod, that filled its rivers.[[cite:f11c-lewis-loughor]]",
        "The Norman castle was said to have been raised by Henry de Beaumont, earl of Warwick, who came into Gower "
        "about 1099 and built Loughor together with the castles of Swansea, Penrice and Llanrhidian. After the burning "
        "of 1150, Lewis tells, it was later granted by Edward II to Hugh le Despenser, who is thought to have rebuilt "
        "it, but it never won back its old importance.[[cite:f11c-lewis-loughor]]",
        "## Cadell’s Road",
        "Cadell, the eldest brother, never fought again after the men of Tenby fell on him. In 1153 he set out on "
        "pilgrimage, and he ‘left all his possessions and power in the keeping of his brothers, Maredudd and Rhys, until "
        "he should return’.[[cite:f11c-brut-cadell]] He lived on for many years, and when he died in 1175 he was buried "
        "at Strata Florida, having taken the habit of a monk there.[[cite:f11c-brut-cadell]] The abbey he chose was the "
        "house that his brother Rhys did more than anyone to raise.[[cite:g07-dwb-rhys]]",
        "## Rhys and the Castles of the South",
        "What the brothers began together at Loughor, Rhys carried on for the rest of his long life. In 1189, the year "
        "King Henry died, the Lord Rhys took the castles of St Clears, Abercorran and Llansteffan.[[cite:b3f-brut-1189]] "
        "In 1190 he built a castle of his own at Cydweli,[[cite:kw-brut-1190]] and in 1196, the year before his death, he "
        "gathered an army and burned Carmarthen to the ground, all but the castle itself.[[cite:b3f-brut-1196]]",
        "Those last campaigns crowned a long reign. From 1155 Rhys ruled Deheubarth alone, and in the great rising of "
        "1164–5 he took Ceredigion and Emlyn, with the castles of Cardigan and Cilgerran, and held them for the rest of "
        "his life. After 1170 King Henry II sought his friendship and made him justice of South Wales, the foremost "
        "Welsh ruler of his day.[[cite:g07-dwb-rhys]] He began castles in the new style at Dinefwr and Cardigan, and at "
        "Cardigan in 1176 the eisteddfod was held under his care. Whitland abbey had his protection, Strata Florida was "
        "almost his own creation and Talley was his own foundation. He died on 28 April 1197 and was buried in St Davids "
        "cathedral.[[cite:g07-dwb-rhys]] The young man who rode into Gower in 1150 at his brother’s side, gyfun, as one, had become the master of the "
        "south.",
    ],
    cy=[
        "## Yr un flwyddyn",
        "Syrthiodd Casllwchwr eto yn 1215, ond roedd blwyddyn ergyd gyntaf y brodyr yno’n llawn gweithredoedd ei hun. Yn "
        "1150 dug Cadell, Maredudd a Rhys Geredigion gyfan oddi ar Hywel ab Owain o Wynedd, ac eithrio un castell ym "
        "Mhengwern yn Llanfihangel, ac ennill castell Llanrhystud wedi hir ymladd. Yn fuan wedyn atgyweiriodd y tri brawd "
        "gastell Ystrad Meurig, i ddal y tir a enillwyd ganddynt.[[cite:f11c-brut-1150]]",
        "Pan ddaeth Maredudd a Rhys adref o Benrhyn Gŵyr, ac Aber Llwchwr yn llosgi y tu ôl iddynt, ni orffwysasant. ‘Yn y "
        "vlwydyn honno,’ medd y Brut, ‘yd atgyweirassant wy oil deu gastell Dinweleir’, tra oedd Hywel ab Owain yn y "
        "gogledd yn atgyweirio castell mab Wmffre yn nyffryn Clettwr.[[cite:f11c-brut-1150]] Felly y gweithiodd y brodyr "
        "y flwyddyn honno: llosgi cestyll eu gelynion a chryfhau eu cestyll eu hunain.",
        "## Y gaer ar Lwchwr",
        "Safai’r castell a losgwyd ganddynt ar hen dir. Daw enw Casllwchwr o’i afon, Llwchwr, a thybiodd llawer mai hon "
        "oedd Leucarum llyfrau’r ffyrdd Rhufeinig. Yn 1849 cyfeiriodd Samuel Lewis at debygrwydd yr enwau, at ddarn arian "
        "o’r ymerawdwr Trajan a gafwyd yng ngwely’r afon tua dau gan llath i’r gorllewin o’r dref, ac at y ffordd Rufeinig "
        "a redai tua’r gorllewin o Gastell-nedd ac a âi drwy’r dref.[[cite:f11c-lewis-loughor]] Gerllaw, meddai, roedd lle "
        "o’r enw Câdle o hyd, maes y frwydr, a buasai’r dref unwaith yn cael ei galw’n Dref Afanc, oherwydd yr afancod a "
        "lanwai ei hafonydd.[[cite:f11c-lewis-loughor]]",
        "Dywedid mai Henry de Beaumont, iarll Warwick, a gododd y castell Normanaidd, wedi iddo ddod i Benrhyn Gŵyr tua "
        "1099 a chodi Casllwchwr ynghyd â chestyll Abertawe, Pen-rhys a Llanrhidian. Wedi llosgi 1150, medd Lewis, "
        "rhoddwyd y castell yn ddiweddarach gan Edward II i Hugh le Despenser, y tybir iddo’i ailgodi, ond ni chafodd "
        "ei hen bwysigrwydd yn ôl.[[cite:f11c-lewis-loughor]]",
        "## Ffordd Cadell",
        "Nid ymladdodd Cadell, y brawd hynaf, fyth eto wedi i wŷr Dinbych-y-pysgod ymosod arno. Yn 1153 aeth ar "
        "bererindod, ac ‘yd edewis y holl uedyant ae allu ygkatwryaeth Maredud a Rys y vrodyr yny delei ef’: gadawodd ei "
        "holl feddiant a’i allu yng ngofal ei frodyr Maredudd a Rhys hyd ei ddychwelyd.[[cite:f11c-brut-cadell]] Bu fyw am "
        "flynyddoedd lawer, a phan fu farw yn 1175 fe’i claddwyd yn Ystrad Fflur, wedi iddo gymryd abid mynach "
        "yno.[[cite:f11c-brut-cadell]] Yr abaty a ddewisodd oedd y tŷ y gwnaeth ei frawd Rhys fwy na neb i’w "
        "godi.[[cite:g07-dwb-rhys]]",
        "## Rhys a chestyll y de",
        "Yr hyn a ddechreuodd y brodyr gyda’i gilydd yng Nghasllwchwr, fe’i dygodd Rhys ymlaen am weddill ei oes hir. Yn "
        "1189, y flwyddyn y bu farw’r Brenin Harri, cipiodd yr Arglwydd Rhys gestyll Sanclêr, Abercorram a "
        "Llansteffan.[[cite:b3f-brut-1189]] Yn 1190 cododd gastell ei hun yng Nghydweli,[[cite:kw-brut-1190]] ac yn 1196, y "
        "flwyddyn cyn ei farw, casglodd fyddin a llosgi Caerfyrddin i’r llawr, ac eithrio’r castell ei "
        "hun.[[cite:b3f-brut-1196]]",
        "Coronodd yr ymgyrchoedd olaf hynny deyrnasiad hir. O 1155 Rhys oedd unig reolwr y Deheubarth, ac yng "
        "ngwrthryfel mawr 1164–5 cipiodd Geredigion ac Emlyn, gyda chestyll Aberteifi a Chilgerran, a’u dal am weddill ei "
        "oes. Wedi 1170 ceisiodd y Brenin Harri II ei gyfeillgarwch a’i wneud yn ustus De Cymru, y pennaf o reolwyr Cymru "
        "yn ei ddydd.[[cite:g07-dwb-rhys]] Dechreuodd gestyll yn y dull newydd yn Ninefwr ac Aberteifi, ac yn Aberteifi yn "
        "1176 cynhaliwyd yr eisteddfod dan ei nawdd. Cafodd abaty Hendy-gwyn ei amddiffyn, bu Ystrad Fflur bron yn "
        "greadigaeth iddo a Thalyllychau yn sefydliad ganddo ef ei hun. Bu farw ar 28 Ebrill 1197 a’i gladdu yn eglwys "
        "gadeiriol Tyddewi.[[cite:g07-dwb-rhys]] Roedd y llanc a farchogodd i Benrhyn Gŵyr yn 1150 wrth ochr ei frawd, yn gyfun, wedi "
        "dod yn feistr ar y de.",
    ],
)

# ---------------------------------------------------------------- sources: Marged ferch Ifan
_c("f11c-pennant-marged", ("Pennant", "Pennant"), "Tours in Wales: Llanberis, Margaret uch Evan and Drws y Coed", _PENNANT,
   ("Dolbadarn: a round tower of the thin laminated stones of the country, its inner diameter only twenty-six feet, "
    "built to defend the pass into Snowdonia and used as a state prison, its founder ‘evidently a Welsh prince’; Nant "
    "Peris a very picturesque vale, bounded by the base of Snowdon, Cefn Cwm Gafr, the two Glyders and the two Lliders, "
    "with meadows and two magnificent lakes joined by a river; a road, once ‘a succession of rude and stony stairs’, "
    "ran high above the lake, often cut out of the rock; near the end of the upper lake the church of St Peris, with "
    "the saint’s well enclosed by a wall; the upper lake said to be a hundred and forty "
    "yards deep in places and to have abounded with char before the streams from the copper mines on the hillsides "
    "reduced them; the lower lake about a mile and a half long, narrowing into a river that runs to Caernarfon, where it "
    "is called Seiont; ‘Near this end of the lake lives a celebrated personage, whom I was disappointed in not finding at "
    "home. This is Margaret uch Evan, of Penllyn, the last specimen of the strength and spirit of the antient British "
    "fair. She is at this time about ninety years of age’; ‘the greatest hunter, shooter, and fisher, of her time’; she "
    "kept ‘a dozen at least of dogs, terriers, grehounds, and spaniels, all excellent in their kinds’; she ‘rowed stoutly, and was queen of the lake’, "
    "played the fiddle excellently and knew all the old music of Wales; she once had a maid ‘of congenial qualities’; she was blacksmith, "
    "shoemaker, boat-builder and maker of harps, ‘under contract to convey the copper ore down the lakes’; ‘all the "
    "neighboring bards payed their addresses to Margaret, and celebrated her exploits in pure British verse’; she gave "
    "her hand to the gentlest of her admirers, ‘as if predetermined to maintain the superiority which nature had "
    "bestowed on her’. Drws y Coed, ‘The Door of the Wood’, a pass towards Clynnog between Tal Mignedd and Mynydd Mawr, "
    "where ‘some years ago here were considerable adventures for copper’, with thin laminae of native metal in the "
    "rocks; beyond lie the two lakes of Nantlle, with a noble view of Yr Wyddfa, painted ‘as magnificent as it is "
    "faithful’ by Mr Wilson.",
    "Dolbadarn: tŵr crwn o gerrig tenau haenog y wlad, ei led mewnol yn ddim ond chwe throedfedd ar hugain, a godwyd i "
    "amddiffyn y bwlch i berfeddion Eryri ac a ddefnyddiwyd yn garchar, a’i sylfaenydd ‘yn amlwg yn dywysog Cymreig’; "
    "Nant Peris yn ddyffryn hardd iawn, rhwng godre’r Wyddfa, Cefn Cwm Gafr, y ddwy Glyder a’r ddau Elidir, â dolydd a dau "
    "lyn ardderchog wedi’u cysylltu gan afon; rhedai ffordd, a fu unwaith yn olyniaeth o risiau garw a charegog, yn "
    "uchel uwchben y llyn, wedi’i thorri o’r graig yn aml; ger pen y llyn uchaf eglwys Sant Peris, a ffynnon y sant "
    "wedi’i hamgáu â mur; dywedid bod y llyn uchaf yn gant a deugain llath "
    "o ddyfnder mewn mannau ac yn llawn torgochiaid cyn i’r ffrydiau o’r gweithfeydd copr ar y llethrau eu lleihau; y "
    "llyn isaf tua milltir a hanner o hyd, yn culhau’n afon sy’n rhedeg i Gaernarfon, lle gelwir hi’n Seiont; ‘Ger y pen "
    "hwn i’r llyn mae person enwog yn byw, ac roeddwn yn siomedig o beidio â’i chael gartref. Dyma Farged ferch Ifan, o "
    "Benllyn, yr olaf o ferched cryf ac ysbrydol yr hen Frythoniaid. Mae hi’n awr tua naw deg oed’; y fwyaf o helwyr, "
    "saethwyr a physgotwyr ei hoes; cadwai ‘ddwsin o leiaf o gŵn, daeargwn, milgwn a sbaengwn, pob un yn rhagorol o’i fath’; rhwyfai’n gryf a hi oedd "
    "brenhines y llyn, canai’r ffidil yn ardderchog a gwyddai’r holl hen alawon; bu ganddi forwyn o’r un anian; roedd yn "
    "of, crydd, saer cychod a gwneuthurwr telynau, dan gytundeb i gludo’r mwyn copr i lawr y llynnoedd; talodd holl feirdd "
    "y gymdogaeth eu gwrogaeth i Farged a chanu ei champau ‘mewn pur Frythoneg’; rhoddodd ei llaw i’r addfwynaf o’i "
    "hedmygwyr, fel petai wedi penderfynu cadw’r rhagoriaeth a roddodd natur iddi. Drws y Coed, bwlch tua Chlynnog rhwng "
    "Tal-y-mignedd a Mynydd Mawr, lle bu ‘rai blynyddoedd yn ôl fentrau mawr am gopr’, â haenau tenau o fetel pur yn y "
    "creigiau; y tu hwnt mae dau lyn Nantlle, â golygfa ardderchog o’r Wyddfa, a baentiwyd gan Mr Wilson."),
   "https://archive.org/details/toursinwales02penn")

ADD["person:marged-ferch-ifan"] = dict(
    en=[
        "## Pennant by the Lakes",
        "Long before the quarry railway and the power station, Llyn Padarn and Llyn Peris were Marged’s waters, and the "
        "best picture of them in her day comes from the man who went looking for her. Thomas Pennant rode through the "
        "valley in 1786. He looked at Dolbadarn, a round tower built of the thin layered stones of the district, only "
        "twenty-six feet across inside, raised to guard the pass into the heart of Eryri and used as a prison of "
        "state.[[cite:f11c-pennant-marged]]",
        "The valley itself he thought very picturesque, shut in by the foot of Snowdon, Cefn Cwm Gafr, the two Glyders "
        "and the two Elidirs, all mountains of the first rank, with meadows on its floor and two fine lakes joined by a "
        "river. Dolbadarn, he was sure, had been built by a Welsh prince. High above one lake ran the old road, once ‘a "
        "succession of rude and stony stairs’, often cut out of the living rock, and near the end of the upper lake stood "
        "the church of St Peris, with the saint’s well walled round beside it.[[cite:f11c-pennant-marged]]",
        "He rode above the lakes to their lower end. The upper lake was said to be a hundred and forty yards deep in "
        "places, and it had once been full of char, until the streams from the copper mines worked on the hillsides "
        "drove them away. The lower lake, about a mile and a half long, narrowed into a river that ran down to "
        "Caernarfon, where it took the name Seiont.[[cite:f11c-pennant-marged]] Then he came to her door. ‘Near this end "
        "of the lake lives a celebrated personage,’ he wrote, ‘whom I was disappointed in not finding at "
        "home.’[[cite:f11c-pennant-marged]]",
        "## The Spirit of the Old Britons",
        "Pennant called her ‘the last specimen of the strength and spirit of the antient British fair’, and he noted "
        "that she was then about ninety years old. She had been ‘the greatest hunter, shooter, and fisher, of her "
        "time’. Her dozen dogs or more were terriers, greyhounds and spaniels, ‘all excellent in their kinds’. She "
        "‘rowed stoutly, and was queen of the lake’, and she played the fiddle excellently and knew all the old music of "
        "Wales.[[cite:f11c-pennant-marged]]",
        "For some years she had a maid of the same mettle, a true companion in the hunt and on the water, until her "
        "friend died before her. And all the while Marged worked under contract to carry the copper ore down the lakes, "
        "in boats she had built herself.[[cite:f11c-pennant-marged]]",
        "## Sung by the Bards",
        "A woman like that could not go unsung in Eryri. ‘All the neighboring bards,’ Pennant wrote, ‘payed their "
        "addresses to Margaret, and celebrated her exploits in pure British verse’, that is, in Cymraeg.[[cite:f11c-pennant-marged]] "
        "Of all her admirers she gave her hand to the gentlest, ‘as if predetermined to maintain the superiority which "
        "nature had bestowed on her’.[[cite:f11c-pennant-marged]] The old stanza of the big harp and the little harp, one "
        "for Caernarfon and one to keep her husband happy, is one of the verses that the people of the mountains made "
        "about her.",
        "## Drws-y-coed",
        "Marged’s story began on the far side of the mountain, in Dyffryn Nantlle, and Pennant knew that country too. "
        "He rode to Drws y Coed, the Door of the Wood, a pass towards Clynnog between Tal-y-mignedd and the great cliff "
        "of Mynydd Mawr. ‘Some years ago,’ he wrote, ‘here were considerable adventures for copper’, and in the rocks "
        "there were sometimes found very thin leaves of the pure metal.[[cite:f11c-pennant-marged]] These were the "
        "workings in whose great days Marged kept the Telyrniau tavern and played for her customers to "
        "dance.[[cite:pv-marged-dwb]]",
        "Beyond the pass lay the two lakes of Nantlle, with a noble view of Yr Wyddfa at the end of the valley, the "
        "view that the painter Richard Wilson had made famous.[[cite:f11c-pennant-marged]] From the copper of Drws-y-coed "
        "to the copper boats of Llyn Padarn, the whole of Marged’s long life ran with the work of the mountains she "
        "loved.",
    ],
    cy=[
        "## Pennant wrth y llynnoedd",
        "Ymhell cyn rheilffordd y chwarel a’r pwerdy, dyfroedd Marged oedd Llyn Padarn a Llyn Peris, a daw’r darlun gorau "
        "ohonynt yn ei dydd hi gan y dyn a aeth i chwilio amdani. Marchogodd Thomas Pennant drwy’r dyffryn yn 1786. "
        "Edrychodd ar Ddolbadarn, tŵr crwn a godwyd o gerrig tenau haenog yr ardal, dim ond chwe throedfedd ar hugain o "
        "led y tu mewn, a godwyd i warchod y bwlch i galon Eryri ac a ddefnyddiwyd yn garchar y "
        "wladwriaeth.[[cite:f11c-pennant-marged]]",
        "Roedd y dyffryn ei hun yn hardd iawn yn ei olwg, wedi’i gau gan odre’r Wyddfa, Cefn Cwm Gafr, y ddwy Glyder a’r "
        "ddau Elidir, pob un yn fynydd o’r radd flaenaf, â dolydd ar ei lawr a dau lyn hardd wedi’u cysylltu gan afon. "
        "Roedd yn sicr mai tywysog Cymreig a gododd Ddolbadarn. Yn uchel uwchben un llyn rhedai’r hen ffordd, a fu "
        "unwaith yn olyniaeth o risiau garw a charegog, wedi’i thorri’n aml o’r graig fyw, a ger pen y llyn uchaf safai "
        "eglwys Sant Peris, a ffynnon y sant â mur o’i hamgylch wrth ei hochr.[[cite:f11c-pennant-marged]]",
        "Marchogodd uwchben y llynnoedd i’w pen isaf. Dywedid bod y llyn uchaf yn gant a deugain llath o ddyfnder mewn "
        "mannau, a bu unwaith yn llawn torgochiaid, nes i’r ffrydiau o’r gweithfeydd copr ar y llethrau eu gyrru ymaith. "
        "Culhâi’r llyn isaf, tua milltir a hanner o hyd, yn afon a redai i lawr i Gaernarfon, lle câi’r enw "
        "Seiont.[[cite:f11c-pennant-marged]] Yna daeth at ei drws. ‘Ger y pen hwn i’r llyn,’ ysgrifennodd, ‘mae person "
        "enwog yn byw, ac roeddwn yn siomedig o beidio â’i chael gartref.’[[cite:f11c-pennant-marged]]",
        "## Ysbryd yr hen Frythoniaid",
        "Galwodd Pennant hi’n olaf o ferched cryf ac ysbrydol yr hen Frythoniaid, a nododd ei bod tua naw deg oed bryd "
        "hynny. Hi fuasai’r fwyaf o helwyr, saethwyr a physgotwyr ei hoes. Daeargwn, milgwn a sbaengwn oedd ei dwsin neu "
        "ragor o gŵn, ‘pob un yn rhagorol o’i fath’. Rhwyfai’n gryf, a hi oedd brenhines y llyn, a chanai’r ffidil yn "
        "ardderchog a gwyddai’r holl hen alawon.[[cite:f11c-pennant-marged]]",
        "Am rai blynyddoedd bu ganddi forwyn o’r un anian, cydymaith triw yn yr helfa ac ar y dŵr, nes i’w ffrind farw o’i "
        "blaen. A thrwy’r amser gweithiai Marged dan gytundeb i gludo’r mwyn copr i lawr y llynnoedd, mewn cychod a "
        "adeiladodd ei hun.[[cite:f11c-pennant-marged]]",
        "## Canu’r beirdd",
        "Ni allai gwraig fel hon fynd heb ei chanu yn Eryri. Talodd holl feirdd y gymdogaeth, meddai Pennant, eu gwrogaeth "
        "i Farged, a chanu ei champau mewn pur Frythoneg, hynny yw, yn Gymraeg.[[cite:f11c-pennant-marged]] O’i holl "
        "edmygwyr rhoddodd ei llaw i’r addfwynaf, ‘fel petai wedi penderfynu cadw’r rhagoriaeth a roddodd natur "
        "iddi’.[[cite:f11c-pennant-marged]] Mae’r hen bennill am y delyn fawr a’r delyn fechan, un i Gaernarfon ac un i "
        "gadw’r gŵr yn fodlon, yn un o’r penillion a wnaeth pobl y mynyddoedd amdani.",
        "## Drws-y-coed",
        "Dechreuodd hanes Marged ar ochr draw’r mynydd, yn Nyffryn Nantlle, ac roedd Pennant yn adnabod y wlad honno "
        "hefyd. Marchogodd i Ddrws y Coed, bwlch tua Chlynnog rhwng Tal-y-mignedd a chlogwyn mawr Mynydd Mawr. ‘Rai "
        "blynyddoedd yn ôl,’ ysgrifennodd, ‘bu yma fentrau mawr am gopr’, ac yn y creigiau ceid weithiau haenau tenau "
        "iawn o’r metel pur.[[cite:f11c-pennant-marged]] Dyma’r gweithfeydd yr oedd Marged yn cadw tafarn y Telyrniau yn "
        "eu dyddiau mawr ac yn canu i’w chwsmeriaid ddawnsio.[[cite:pv-marged-dwb]]",
        "Y tu hwnt i’r bwlch gorweddai dau lyn Nantlle, â golygfa ardderchog o’r Wyddfa ym mhen draw’r dyffryn, yr olygfa a "
        "wnaeth yr arlunydd Richard Wilson yn enwog.[[cite:f11c-pennant-marged]] O gopr Drws-y-coed i gychod copr Llyn "
        "Padarn, rhedodd holl oes hir Marged gyda gwaith y mynyddoedd a garai.",
    ],
)

# ---------------------------------------------------------------- sources: 18 Poems
_c("f11c-zsr-18poems", ("Wake Forest University Library", "Llyfrgell Prifysgol Wake Forest"),
   "18 Poems by Dylan Thomas, 1934", ("Z. Smith Reynolds Library, Wake Forest University", "Llyfrgell Z. Smith Reynolds, Prifysgol Wake Forest"),
   ("In March 1934 Thomas still lived with his parents in Swansea, and at twenty he had just moved to London; in a "
    "letter of May 1934 to Pamela Hansford Johnson he listed poems for the book: ‘Boys of Summer’, altered and twice its "
    "length, to open it, with ‘Light breaks where no sun shines’, ‘Before I knocked’, ‘A process in the weather’, ‘The "
    "force that through the green fuse’, ‘Where once the waters of your face’ and others; 25 Poems followed in 1936. "
    "The Sunday Referee had published a few of Thomas’s poems and awarded him its Poets’ Corner prize for 1934, which "
    "included publication of a book of poems; Victor Neuburg of the Referee had difficulty finding a publisher for the "
    "unknown young poet and publication was delayed for months, until David Archer of the Parton Bookshop took it on; "
    "the first edition was a small run of 250 copies, published in December 1934; the final selection differed from "
    "Thomas’s own list but kept ‘I see the boys of summer’ as the opening poem; the slender book had no portrait or "
    "introduction, apparently at Thomas’s request; it had several good reviews in the winter and spring of 1935, the "
    "Times Literary Supplement (14 March 1935) finding his idiom entirely his own and praising the poems’ imaginative "
    "audacities.",
    "Ym mis Mawrth 1934 roedd Thomas yn dal i fyw gyda’i rieni yn Abertawe, ac yn ugain oed newydd symud i Lundain; "
    "mewn llythyr ym mis Mai 1934 at Pamela Hansford Johnson rhestrodd gerddi i’r llyfr: ‘Boys of Summer’, wedi’i newid "
    "a’i dyblu o ran hyd, i’w agor, gyda ‘Light breaks where no sun shines’, ‘Before I knocked’, ‘A process in the "
    "weather’, ‘The force that through the green fuse’, ‘Where once the waters of your face’ ac eraill; dilynodd 25 "
    "Poems yn 1936. Roedd y Sunday Referee wedi cyhoeddi rhai o gerddi Thomas a rhoi iddo wobr Poets’ Corner am 1934, a oedd yn cynnwys "
    "cyhoeddi llyfr o gerddi; cafodd Victor Neuburg o’r Referee drafferth i gael cyhoeddwr i’r bardd ifanc anhysbys ac "
    "oedwyd y cyhoeddi am fisoedd, nes i David Archer o Siop Lyfrau Parton ei gymryd; argraffiad bach o 250 copi oedd yr "
    "argraffiad cyntaf, a gyhoeddwyd ym mis Rhagfyr 1934; roedd y dewis terfynol yn wahanol i restr Thomas ei hun ond "
    "cadwodd ‘I see the boys of summer’ yn gerdd agoriadol; nid oedd llun nac ysgrif ragarweiniol yn y llyfr main, ar "
    "gais Thomas mae’n debyg; cafodd sawl adolygiad da yng ngaeaf a gwanwyn 1935, a’r Times Literary Supplement (14 "
    "Mawrth 1935) yn gweld bod ei idiom yn gwbl eiddo iddo’i hun ac yn canmol beiddgarwch dychmygus y cerddi."),
   "https://zsr.wfu.edu/2014/18-poems-by-dylan-thomas-1934/")
_c("f11c-morgan-18poems", ("Morgan Library", "Llyfrgell Morgan"), "Thomas, Dylan. 18 poems (London, 1934)",
   ("The Morgan Library & Museum, New York, catalogue of printed books", "Amgueddfa a Llyfrgell Morgan, Efrog Newydd, catalog llyfrau printiedig"),
   ("Published in London by the Sunday Referee and the Parton Bookshop, 1934; 36 pages; first edition, first issue, "
    "one of 250 copies issued on 18 December 1934.",
    "Cyhoeddwyd yn Llundain gan y Sunday Referee a Siop Lyfrau Parton, 1934; 36 tudalen; argraffiad cyntaf, "
    "argraffiad cyntaf oll, un o 250 copi a ddaeth allan ar 18 Rhagfyr 1934."),
   "https://www.themorgan.org/printed-books/72897")

ADD["event:18 Poems"] = dict(
    en=[
        "## The Poets’ Corner Prize",
        "The fame that grew through the 1930s began with one small book, and that book had a hard road to the "
        "printer. The Sunday Referee, which had already printed a few of his poems, gave Dylan Thomas its Poets’ Corner "
        "prize for 1934, and the prize was the publication of a book of his poems.[[cite:f11c-zsr-18poems]]",
        "It proved easier to promise than to do. Victor Neuburg of the Referee could find no publisher willing to take "
        "on a young poet that hardly anyone had heard of, and for months the book waited. At last David Archer of the "
        "Parton Bookshop in London agreed to bring it out, together with the paper.[[cite:f11c-zsr-18poems,f11c-morgan-18poems]]",
        "While he waited, he was making the book in his head. In March 1934 he was still living with his parents in "
        "Swansea, and in May he wrote to his friend Pamela Hansford Johnson with the list of poems he meant to "
        "use.[[cite:f11c-zsr-18poems]] ‘Boys of Summer’, which he had altered and made twice as long, was to open the "
        "book. After it would come ‘Light breaks where no sun shines’, ‘Before I knocked’, ‘A process in the weather’, "
        "‘Where once the waters of your face’ and ‘The force that through the green fuse’, the poem that the Referee "
        "had already put before its readers, with six or seven more besides.[[cite:f11c-zsr-18poems,pm-dyth-dwb]] By the "
        "end of that year, at twenty, he had left home for London.[[cite:f11c-zsr-18poems]]",
        "## Two Hundred and Fifty Copies",
        "18 Poems came out in the week before Christmas, on 18 December 1934, a slim book of thirty-six pages in an "
        "edition of only two hundred and fifty copies.[[cite:f11c-morgan-18poems]] It carried no portrait of the poet "
        "and no introduction, apparently because Thomas wanted none: the poems were to speak for "
        "themselves.[[cite:f11c-zsr-18poems]]",
        "The poems chosen in the end were not quite the ones on the list he had first drawn up, but one thing stayed as "
        "he wished. The book opened with ‘I see the boys of summer’, the poem he had picked to lead the way.[[cite:f11c-zsr-18poems]] "
        "Many of the poems had first been shaped in the four exercise books he filled in Swansea between 1930 and 1934, "
        "the Notebooks, in his own bedroom in Cwmdonkin Drive.[[cite:pm-dyth-dwb]]",
        "## The First Reviews",
        "The little book did not go unnoticed. Through the winter and spring of 1935 it had several good reviews, and "
        "on 14 March 1935 the Times Literary Supplement wrote that his idiom was entirely his own, praising the "
        "imaginative daring of the poems.[[cite:f11c-zsr-18poems]] A young man of twenty from Swansea, with no university "
        "behind him, had made the London critics take notice. Some had seen it coming: the poet and critic William Empson "
        "remembered that when ‘The force that through the green fuse’ appeared as a prize poem in the Sunday Referee in "
        "1933, ‘from that day he was a famous poet’.[[cite:pm-dyth-dwb]]",
        "## After the First Book",
        "From 18 Poems everything else followed. A second book, 25 Poems, came out in 1936.[[cite:f11c-zsr-18poems]] "
        "In July 1937 he married Caitlin Macnamara at Penzance, and in May 1938 "
        "they settled for the first time at Laugharne, the village that shaped so much of his later work. The Map of "
        "Love came in 1939, and in 1940 Portrait of the Artist as a Young Dog, his greatest work in prose, full of the "
        "Swansea of his youth.[[cite:pm-dyth-dwb]]",
        "In the war years he wrote film scripts for Strand Films, and on BBC radio his learning, his invention and his "
        "unforgettable voice made him a household name. His broadcast Return Journey of 1947, in which he walks back "
        "through Swansea looking for the boy he had been, stands second only to Under Milk Wood among his works for "
        "radio.[[cite:pm-dyth-dwb]] All of it began with the slim book of December 1934, two hundred and fifty copies "
        "from a poet of Cwmdonkin Drive.",
    ],
    cy=[
        "## Gwobr Poets’ Corner",
        "Dechreuodd yr enwogrwydd a dyfodd drwy’r 1930au gydag un llyfr bach, a chafodd y llyfr hwnnw ffordd galed at yr "
        "argraffydd. Rhoddodd y Sunday Referee, a oedd eisoes wedi argraffu rhai o’i gerddi, wobr Poets’ Corner 1934 i "
        "Dylan Thomas, a’r wobr oedd cyhoeddi llyfr o’i gerddi.[[cite:f11c-zsr-18poems]]",
        "Haws oedd addo na gwneud. Ni allai Victor Neuburg o’r Referee gael cyhoeddwr a fyddai’n fodlon mentro ar fardd "
        "ifanc na chlywsai bron neb amdano, ac am fisoedd bu’r llyfr yn aros. O’r diwedd cytunodd David Archer o Siop "
        "Lyfrau Parton yn Llundain i’w gyhoeddi, ar y cyd â’r papur.[[cite:f11c-zsr-18poems,f11c-morgan-18poems]]",
        "Tra oedd yn aros, roedd yn llunio’r llyfr yn ei ben. Ym mis Mawrth 1934 roedd yn dal i fyw gyda’i rieni yn "
        "Abertawe, ac ym mis Mai ysgrifennodd at ei ffrind Pamela Hansford Johnson gyda rhestr y cerddi y bwriadai eu "
        "defnyddio.[[cite:f11c-zsr-18poems]] ‘Boys of Summer’, a newidiodd ac a wnaeth ddwywaith mor hir, oedd i agor y "
        "llyfr. Ar ei hôl deuai ‘Light breaks where no sun shines’, ‘Before I knocked’, ‘A process in the weather’, "
        "‘Where once the waters of your face’ a ‘The force that through the green fuse’, y gerdd yr oedd y Referee "
        "eisoes wedi’i rhoi gerbron ei ddarllenwyr, gyda chwech neu saith arall hefyd.[[cite:f11c-zsr-18poems,pm-dyth-dwb]] "
        "Erbyn diwedd y flwyddyn honno, yn ugain oed, roedd wedi gadael cartref am Lundain.[[cite:f11c-zsr-18poems]]",
        "## Dau gant a hanner o gopïau",
        "Daeth 18 Poems allan yn yr wythnos cyn y Nadolig, ar 18 Rhagfyr 1934, llyfr main o dri deg chwe thudalen mewn "
        "argraffiad o ddim ond dau gant a hanner o gopïau.[[cite:f11c-morgan-18poems]] Nid oedd llun o’r bardd ynddo na "
        "rhagair, am nad oedd Thomas eisiau un mae’n debyg: roedd y cerddi i siarad drostynt eu hunain.[[cite:f11c-zsr-18poems]]",
        "Nid y cerddi a ddewiswyd yn y diwedd oedd yr union rai ar y rhestr a luniodd gyntaf, ond arhosodd un peth fel y "
        "dymunai. Agorodd y llyfr gydag ‘I see the boys of summer’, y gerdd a ddewisodd ef i arwain y "
        "ffordd.[[cite:f11c-zsr-18poems]] Roedd llawer o’r cerddi wedi’u llunio gyntaf yn y pedwar llyfr ysgrifennu a "
        "lanwodd yn Abertawe rhwng 1930 ac 1934, y Llyfrau Nodiadau, yn ei ystafell wely ei hun yn Cwmdonkin "
        "Drive.[[cite:pm-dyth-dwb]]",
        "## Yr adolygiadau cyntaf",
        "Ni aeth y llyfr bach heb sylw. Drwy aeaf a gwanwyn 1935 cafodd sawl adolygiad da, ac ar 14 Mawrth 1935 "
        "ysgrifennodd y Times Literary Supplement fod ei idiom yn gwbl eiddo iddo’i hun, gan ganmol beiddgarwch dychmygus "
        "y cerddi.[[cite:f11c-zsr-18poems]] Roedd dyn ifanc ugain oed o Abertawe, heb brifysgol y tu cefn iddo, wedi "
        "gwneud i feirniaid Llundain gymryd sylw. Roedd rhai wedi gweld hyn yn dod: cofiai’r bardd a’r beirniad "
        "William Empson, pan ymddangosodd ‘The force that through the green fuse’ yn gerdd fuddugol yn y Sunday Referee "
        "yn 1933, mai ‘o’r diwrnod hwnnw roedd yn fardd enwog’.[[cite:pm-dyth-dwb]]",
        "## Wedi’r llyfr cyntaf",
        "O 18 Poems y dilynodd popeth arall. Daeth ail lyfr, 25 Poems, allan yn 1936.[[cite:f11c-zsr-18poems]] "
        "Ym mis Gorffennaf 1937 priododd Caitlin Macnamara yn Penzance, ac ym mis Mai "
        "1938 ymgartrefasant am y tro cyntaf yn Nhalacharn, y pentref a luniodd gymaint o’i waith diweddarach. Daeth The "
        "Map of Love yn 1939, ac yn 1940 Portrait of the Artist as a Young Dog, ei waith rhyddiaith mwyaf, yn llawn "
        "Abertawe ei ieuenctid.[[cite:pm-dyth-dwb]]",
        "Ym mlynyddoedd y rhyfel ysgrifennodd sgriptiau ffilm i Strand Films, ac ar radio’r BBC gwnaeth ei ddysg, ei "
        "ddyfeisgarwch a’i lais bythgofiadwy ef yn enw cyfarwydd ar yr aelwyd. Mae ei ddarllediad Return Journey o 1947, "
        "lle mae’n cerdded yn ôl drwy Abertawe i chwilio am y bachgen a fu, yn ail yn unig i Under Milk Wood ymhlith ei "
        "weithiau i’r radio.[[cite:pm-dyth-dwb]] Dechreuodd y cyfan gyda llyfr main Rhagfyr 1934, dau gant a hanner o "
        "gopïau gan fardd o Cwmdonkin Drive.",
    ],
)

# ---------------------------------------------------------------- sources: Flemingston
_c("f11c-lewis-flemingston", ("Lewis 1849", "Lewis 1849"), "Flemingston, otherwise Flimston", _LEWIS,
   ("Flemingston had 74 people, 4 miles south-east by south of Cowbridge; the name is said to come from the "
    "descendants of Sir John Fleming, one of Fitzhamon’s knights, settled at St George’s on the Ely, and near the "
    "churchyard are remains of a castellated mansion where they lived; the village stands on a high part of the Vale and "
    "‘its appearance bears evident marks of antiquity’; Flimston Moors, previously unproductive, had been drained; "
    "Edward Williams, ‘Edward Williams the Bard’, was a native of the village and lived there till his death at eighty; "
    "a stonemason, his first poems were in Welsh, his knowledge of the antiquities of his country profound; Malkin "
    "wrote that ‘had his talents been noticed in early life, the public would probably have gained an eminent "
    "architect, or sculptor, without losing a valuable antiquary’.",
    "Roedd gan Drefflemin 74 o bobl, 4 milltir i’r de-ddwyrain o’r Bont-faen; dywedir bod yr enw’n dod o ddisgynyddion "
    "Syr John Fleming, un o farchogion Fitzhamon, a ymsefydlodd yn Llanfair-ar-y-bryn ar Elái, ac ger y fynwent mae "
    "olion plasty castellog lle buont yn byw; saif y pentref ar dir uchel yn y Fro, a’i olwg yn dangos ôl hynafiaeth; "
    "draeniwyd Gwaun Trefflemin, a fu’n ddiffrwyth; roedd Edward Williams, ‘Edward Williams y Bardd’, yn frodor o’r "
    "pentref ac yn byw yno hyd ei farw’n bedwar ugain; saer maen, yn Gymraeg y bu ei gerddi cyntaf, a’i wybodaeth o "
    "hynafiaethau ei wlad yn ddwys; ysgrifennodd Malkin y byddai’r cyhoedd, petai ei ddoniau wedi’u sylwi’n gynnar, "
    "wedi ennill pensaer neu gerflunydd blaenllaw heb golli hynafiaethydd gwerthfawr."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp332-338")

ADD["town:town-flemingston"] = dict(
    en=[
        "## The Flemings and the Moor",
        "The quiet of the hillside by the old Rectory is older than any of its houses. When Samuel Lewis described "
        "Flemingston in 1849 it was a parish of only seventy-four people, set on a high part of the fertile Vale of "
        "Glamorgan, and he thought that the look of the village bore ‘evident marks of antiquity’.[[cite:f11c-lewis-flemingston]]",
        "Its English name, he wrote, was said to come from the descendants of Sir John Fleming, one of the knights of "
        "Robert Fitzhamon, and near the churchyard there were still remains of the castellated house where the family "
        "had lived. Below the village lay Flemingston Moor, a broad tract of land that had once been of little use and "
        "had lately been drained for farming.[[cite:f11c-lewis-flemingston]]",
        "## A Mason Who Read",
        "The village’s great son never forgot how he learned. In the preface to his Poems, Lyric and Pastoral of 1794 "
        "Iolo wrote that his mother, born a Matthews and well educated, taught him to read from a book of songs called "
        "The Vocal Miscellany, and taught him to write, the first rules of arithmetic and something of music. Her little "
        "library held the Bible, Pope and Milton, the Spectator, the Tatler and the Guardian, and Golding’s Ovid in old "
        "black letter.[[cite:p5-iolo-poems1794]]",
        "English was the language of his father’s house, yet his first poems were in Cymraeg, the speech of the "
        "countryside around him. He worked at his father’s trade from the age of nine, and after his mother died in 1770 "
        "he wandered for some years over much of England and Wales, studying architecture and the sciences that his "
        "craft needed.[[cite:p5-iolo-poems1794]] Lewis quoted the verdict of the writer Benjamin Malkin: had his talents "
        "been noticed early, ‘the public would probably have gained an eminent architect, or sculptor, without losing a "
        "valuable antiquary’.[[cite:f11c-lewis-flemingston]]",
        "## The Bard of Liberty",
        "From his Flemingston home Iolo went out into the great questions of his age. Visiting a radical preacher "
        "imprisoned in Newgate, he signed himself ‘Bard of Liberty’, a name he used with pride, and all his life he "
        "spoke up for Breiniau Dyn, the Rights of Man.[[cite:g83-iolo-radical]] When he kept a shop for a short time in "
        "nearby Cowbridge, he sold sugar from the East Indies rather than sugar grown by enslaved people in the West "
        "Indies.[[cite:lp-trefflemin-dwb]] The end of slavery was one of his lasting causes from the 1790s, and his first "
        "poem against it dates from about 1789.[[cite:lp-trefflemin-dwb]] While he was seeing his Poems, Lyric and "
        "Pastoral through the press in 1794, he was deep in the political life of the London-Welsh societies, and he "
        "carried the same hopes into the ceremonies of his Gorsedd.[[cite:g83-iolo-radical]]",
        "Close to home, on Stalling Down above Cowbridge, he held the first Gorsedd in Wales, on Alban Eilir, 21 March "
        "1795, and another was held on the same ground in 1995 to mark its two hundredth year.[[cite:g08-pcw-iolo]]",
        "## Taliesin and the Manuscripts",
        "Iolo died in his village on 18 December 1826.[[cite:lp-trefflemin-dwb]] Mary Williams, the wife of his son "
        "Taliesin, wrote in 1846 that ‘Iolo was buried inside the church’, and the church of St Michael keeps a memorial "
        "to father and son, with a stained-glass window given in memory of Taliesin’s son, Edward "
        "Williams.[[cite:lp-trefflemin-iolo]]",
        "It was Taliesin, schoolmaster at Merthyr Tydfil, who carried his father’s work on. He chose from the great "
        "mass of Iolo’s papers, with English translations and notes, and the selection was published in 1848 as the "
        "Iolo Manuscripts, to follow on from the Myvyrian Archaiology.[[cite:p5-iolo-mss1848]] Iolo’s many hymns were "
        "published too, as Salmau yr Eglwys yn yr Anialwch, and Taliesin bound his father’s papers into volumes, which "
        "are kept today in the National Library of Wales.[[cite:lp-trefflemin-dwb]] So the work begun by a "
        "mason’s boy in a cottage at Flemingston went out to the whole nation.",
    ],
    cy=[
        "## Y Flemingiaid a’r waun",
        "Mae tawelwch y llethr wrth yr hen Reithordy yn hŷn nag unrhyw un o’i dai. Pan ddisgrifiodd Samuel Lewis "
        "Drefflemin yn 1849 plwyf o ddim ond saith deg pedwar o bobl ydoedd, ar ran uchel o Fro Morgannwg ffrwythlon, a "
        "thybiai fod golwg y pentref yn dangos ‘ôl hynafiaeth amlwg’.[[cite:f11c-lewis-flemingston]]",
        "Dywedid, meddai, fod ei enw Saesneg yn dod o ddisgynyddion Syr John Fleming, un o farchogion Robert Fitzhamon, "
        "ac ger y fynwent roedd olion o hyd o’r tŷ castellog lle bu’r teulu’n byw. Islaw’r pentref gorweddai Gwaun "
        "Trefflemin, darn eang o dir na fu fawr o werth unwaith ac a ddraeniwyd yn ddiweddar i’w "
        "ffermio.[[cite:f11c-lewis-flemingston]]",
        "## Saer maen a ddarllenai",
        "Nid anghofiodd mab mawr y pentref sut y dysgodd. Yn y rhagair i’w Poems, Lyric and Pastoral yn 1794 ysgrifennodd "
        "Iolo fod ei fam, Matthews o’i geni ac wedi cael addysg dda, wedi ei ddysgu i ddarllen o lyfr caneuon o’r enw The "
        "Vocal Miscellany, a’i ddysgu i ysgrifennu, rheolau cyntaf rhifyddeg a pheth cerddoriaeth. Yn ei llyfrgell fach "
        "roedd y Beibl, Pope a Milton, y Spectator, y Tatler a’r Guardian, ac Ofydd Golding mewn hen lythyren "
        "ddu.[[cite:p5-iolo-poems1794]]",
        "Saesneg oedd iaith tŷ ei dad, ac eto yn Gymraeg, iaith y wlad o’i gwmpas, y bu ei gerddi cyntaf. Gweithiodd wrth "
        "grefft ei dad o naw oed, ac wedi i’w fam farw yn 1770 crwydrodd am rai blynyddoedd dros lawer o Loegr a Chymru, "
        "gan astudio pensaernïaeth a’r gwyddorau yr oedd eu hangen ar ei grefft.[[cite:p5-iolo-poems1794]] Dyfynnodd Lewis "
        "farn yr awdur Benjamin Malkin: petai ei ddoniau wedi’u sylwi’n gynnar, byddai’r cyhoedd ‘wedi ennill pensaer neu "
        "gerflunydd blaenllaw, heb golli hynafiaethydd gwerthfawr’.[[cite:f11c-lewis-flemingston]]",
        "## Bardd Rhyddid",
        "O’i gartref yn Nhrefflemin aeth Iolo allan at gwestiynau mawr ei oes. Wrth ymweld â phregethwr radical a "
        "garcharwyd yn Newgate, llofnododd ei hun yn ‘Bard of Liberty’, enw a ddefnyddiai’n falch, a thrwy gydol ei oes "
        "siaradodd dros Freiniau Dyn.[[cite:g83-iolo-radical]] Pan gadwodd siop am gyfnod byr yn y Bont-faen gerllaw, "
        "gwerthai siwgr o India’r Dwyrain yn hytrach na siwgr a dyfwyd gan gaethweision yn India’r "
        "Gorllewin.[[cite:lp-trefflemin-dwb]] Bu diddymu caethwasiaeth yn un o’i achosion parhaol o’r 1790au, ac mae ei "
        "gerdd gyntaf yn ei erbyn yn dyddio o tua 1789.[[cite:lp-trefflemin-dwb]] Tra oedd yn llywio’i Poems, Lyric and "
        "Pastoral drwy’r wasg yn 1794, roedd yn ddwfn ym mywyd gwleidyddol cymdeithasau Cymry Llundain, a dygodd yr un "
        "gobeithion i seremonïau ei Orsedd.[[cite:g83-iolo-radical]]",
        "Yn agos at gartref, ar Fryn Owain uwchben y Bont-faen, cynhaliodd yr Orsedd gyntaf yng Nghymru, ar Alban Eilir, "
        "21 Mawrth 1795, a chynhaliwyd un arall ar yr un tir yn 1995 i nodi ei daucanmlwyddiant.[[cite:g08-pcw-iolo]]",
        "## Taliesin a’r llawysgrifau",
        "Bu farw Iolo yn ei bentref ar 18 Rhagfyr 1826.[[cite:lp-trefflemin-dwb]] Ysgrifennodd Mary Williams, gwraig ei "
        "fab Taliesin, yn 1846 fod ‘Iolo wedi’i gladdu y tu mewn i’r eglwys’, ac mae eglwys Sant Mihangel yn cadw cofeb i’r "
        "tad a’r mab, gyda ffenestr liw a roddwyd er cof am fab Taliesin, Edward Williams.[[cite:lp-trefflemin-iolo]]",
        "Taliesin, ysgolfeistr ym Merthyr Tudful, a ddygodd waith ei dad ymlaen. Dewisodd o blith pentwr mawr papurau "
        "Iolo, gyda chyfieithiadau Saesneg a nodiadau, a chyhoeddwyd y detholiad yn 1848 fel yr Iolo Manuscripts, i "
        "ddilyn y Myvyrian Archaiology.[[cite:p5-iolo-mss1848]] Cyhoeddwyd emynau niferus Iolo hefyd, fel Salmau yr Eglwys "
        "yn yr Anialwch, a rhwymodd Taliesin bapurau ei dad yn gyfrolau, a gedwir heddiw yn Llyfrgell Genedlaethol "
        "Cymru.[[cite:lp-trefflemin-dwb]] Felly yr aeth y gwaith a ddechreuodd bachgen saer maen "
        "mewn bwthyn yn Nhrefflemin allan i’r genedl gyfan.",
    ],
)

# ---------------------------------------------------------------- sources: Dafydd Elis-Thomas
_c("f11c-leg-wla1993", ("legislation.gov.uk", "legislation.gov.uk"), "Welsh Language Act 1993 (c. 38), as enacted",
   ("The National Archives, legislation.gov.uk", "Yr Archifau Cenedlaethol, legislation.gov.uk"),
   ("‘An Act to establish a Board having the function of promoting and facilitating the use of the Welsh language, to "
    "provide for the preparation by public bodies of schemes giving effect to the principle that in the conduct of "
    "public business and the administration of justice in Wales the English and Welsh languages should be treated on a "
    "basis of equality’; Royal Assent 21 October 1993; section 1 establishes ‘Bwrdd yr Iaith Gymraeg or the Welsh "
    "Language Board’; section 5 requires public bodies serving the public in Wales to prepare schemes for the use of "
    "Welsh in their services.",
    "Deddf i sefydlu Bwrdd â’r swyddogaeth o hybu a hwyluso defnyddio’r Gymraeg, ac i ddarparu i gyrff cyhoeddus "
    "baratoi cynlluniau sy’n gweithredu’r egwyddor y dylid trin y Gymraeg a’r Saesneg ar sail cydraddoldeb wrth gynnal "
    "busnes cyhoeddus a gweinyddu cyfiawnder yng Nghymru; Cydsyniad Brenhinol 21 Hydref 1993; mae adran 1 yn sefydlu "
    "‘Bwrdd yr Iaith Gymraeg or the Welsh Language Board’; mae adran 5 yn gofyn i gyrff cyhoeddus sy’n gwasanaethu’r "
    "cyhoedd yng Nghymru baratoi cynlluniau ar gyfer defnyddio’r Gymraeg yn eu gwasanaethau."),
   "https://www.legislation.gov.uk/ukpga/1993/38/enacted")
_c("f11c-senedd-landmark", ("Senedd Cymru", "Senedd Cymru"), "The Senedd: A Landmark Building",
   ("Welsh Parliament", "Senedd Cymru"),
   ("The Senedd in Cardiff Bay was officially opened on St David’s Day 2006; it was designed by the Richard Rogers "
    "Partnership, chosen through a global competition; its glass walls and public spaces were meant to be open and "
    "accessible, with the Siambr, the debating chamber, at its heart and a public gallery above; its sweeping roof, "
    "slate plinth and funnel; Welsh slate, British steel and Western red cedar; the funnel draws light and air into the "
    "Siambr, and rainwater from the roof is recycled; glass walls, reflective surfaces and a mirrored funnel cut the "
    "need for electric light; a ground source heat pump, a biomass boiler and the thermal mass of concrete and slate help "
    "keep the temperature even; automated windows and a turning roof cowl give natural airflow; rainwater from the roof "
    "is used for maintenance and flushing toilets, so that in a normal month the building uses about as much mains water "
    "as a large house.",
    "Agorwyd y Senedd ym Mae Caerdydd yn swyddogol ar Ddydd Gŵyl Dewi 2006; fe’i cynlluniwyd gan Bartneriaeth Richard "
    "Rogers, a ddewiswyd drwy gystadleuaeth fyd-eang; bwriadwyd ei waliau gwydr a’i fannau cyhoeddus i fod yn agored a "
    "hygyrch, gyda’r Siambr yn ei chalon ac oriel gyhoeddus uwchben; ei tho ysgubol, ei phlinth llechi a’i thwndis; "
    "llechi Cymru, dur Prydain a chedrwydd coch y Gorllewin; mae’r twndis yn tynnu golau ac awyr i’r Siambr, ac "
    "ailddefnyddir dŵr glaw o’r to; mae waliau gwydr, arwynebau adlewyrchol a thwndis drych yn lleihau’r angen am olau "
    "trydan; mae pwmp gwres o’r ddaear, boeler biomas a màs thermol y concrit a’r llechi’n cadw’r tymheredd yn wastad; mae "
    "ffenestri awtomatig a chwfl to sy’n troi yn rhoi llif aer naturiol; defnyddir dŵr glaw o’r to i gynnal yr adeilad "
    "ac i fflysio toiledau, fel bod yr adeilad mewn mis arferol yn defnyddio tua chymaint o ddŵr y prif gyflenwad â thŷ "
    "mawr."),
   "https://senedd.wales/visit/our-estate/the-senedd-a-landmark-building/")
_c("f11c-senedd-opening", ("Senedd Cymru", "Senedd Cymru"), "Senedd Building History: Official Opening",
   ("Welsh Parliament", "Senedd Cymru"),
   ("On 1 March 2006 the Queen and other members of the royal family were presented on the plinth to the Presiding "
    "Officer, the Lord Dafydd Elis-Thomas, and the First Minister, Rhodri Morgan; soldiers of the Welsh Guards and the "
    "Royal Welsh gave a royal salute, a 21-gun salute was fired by HMS Westminster at Britannia Quay, and four Hawk jets "
    "from RAF Valley flew over; in the Siambr the Presiding Officer welcomed the Queen and invited her to address the "
    "Assembly; the New South Wales Parliament presented a Mace to the National Assembly; the Presiding Officer gave the "
    "Queen the first strike in gold of the £5 coin made by the Royal Mint at Llantrisant for her 80th birthday.",
    "Ar 1 Mawrth 2006 cyflwynwyd y Frenhines ac aelodau eraill o’r teulu brenhinol ar y plinth i’r Llywydd, yr "
    "Arglwydd Dafydd Elis-Thomas, a’r Prif Weinidog, Rhodri Morgan; rhoddodd milwyr y Gwarchodlu Cymreig a’r Cymry "
    "Brenhinol saliwt brenhinol, taniwyd saliwt 21 gwn gan HMS Westminster yng Nghei Britannia, a hedfanodd pedair "
    "awyren Hawk o’r Fali drosodd; yn y Siambr croesawodd y Llywydd y Frenhines a’i gwahodd i annerch y Cynulliad; "
    "cyflwynodd Senedd De Cymru Newydd Fyrllysg i’r Cynulliad Cenedlaethol; rhoddodd y Llywydd i’r Frenhines y darn aur "
    "cyntaf o’r darn £5 a wnaed gan y Bathdy Brenhinol yn Llantrisant ar gyfer ei phen-blwydd yn 80."),
   "https://senedd.wales/visit/our-estate/senedd-at-15/senedd-building-history-official-opening/")

ADD["person:dafydd-elis-thomas"] = dict(
    en=[
        "## Merioneth and Nant Conwy",
        "From the Conwy valley of his boyhood Dafydd Elis-Thomas went to speak for the hills around it. He sat for "
        "Merioneth from 28 February 1974 to 9 June 1983, and then, when the seats were redrawn, for the new seat of "
        "Meirionnydd Nant Conwy, which took in the valley of Llanrwst, until April 1992. He first spoke in the Commons on "
        "14 March 1974, a few weeks after his election.[[cite:g66-hansard-elisthomas]]",
        "When the National Assembly came in 1999, Meirionnydd Nant Conwy chose him again, as its Assembly "
        "Member,[[cite:g66-bbc-elisthomas-1999]] and he went on to sit for Dwyfor Meirionnydd.[[cite:g66-bbc-elisthomas-2016]] "
        "In all he served in the Assembly and the Senedd from 1999 until 2021.[[cite:g66-bbccy-elisthomas-death]]",
        "## The Act of 1993",
        "The law he saw into being as chairman of the Welsh Language Board was the Welsh Language Act of 1993. It "
        "received the Royal Assent on 21 October 1993, and its opening words set out its purpose: to set up a Board to "
        "promote and ease the use of Cymraeg, and to have public bodies draw up schemes giving effect to the principle "
        "that, in public business and in the courts of Wales, Cymraeg and English should be treated on a basis of "
        "equality.[[cite:f11c-leg-wla1993]]",
        "The first section of the Act set up ‘Bwrdd yr Iaith Gymraeg or the Welsh Language Board’, and every public "
        "body that served the people of Wales could be asked to prepare its own scheme for the use of Cymraeg in its "
        "work.[[cite:f11c-leg-wla1993]] For five years after he entered the Lords he chaired that Board, as the schemes "
        "began to change the face of public life in Wales.[[cite:g66-bbc-elisthomas-1999]]",
        "## A Home for the Assembly",
        "As the first Presiding Officer he gave the Assembly more than a new style. At his funeral Aled Eirug "
        "remembered that it was Dafydd Elis-Thomas who secured the Senedd building.[[cite:g66-nation-elisthomas-funeral]] "
        "Designed by the Richard Rogers Partnership after a competition open to the world, it rises from Cardiff Bay on a "
        "plinth of Welsh slate, with glass walls so that the people can see their democracy at work, and the Siambr, the "
        "debating chamber, at its heart, with a public gallery looking down on the members.[[cite:f11c-senedd-landmark]] "
        "Welsh slate, British steel and western red cedar were chosen for it, and a great funnel above the Siambr draws "
        "in daylight and fresh air.[[cite:f11c-senedd-landmark]]",
        "It was built to last and to waste little. Glass walls, shining surfaces and the mirrored funnel cut the need "
        "for electric light, while a ground source heat pump, a biomass boiler and the weight of concrete and slate "
        "keep the temperature steady. Windows that open by themselves and a turning cowl on the roof let the air move "
        "through, and the rain that falls on the roof is gathered for cleaning and for the toilets, so that in a normal "
        "month the whole parliament uses about as much mains water as one large house.[[cite:f11c-senedd-landmark]]",
        "## St David’s Day 2006",
        "The building was opened on St David’s Day, 1 March 2006.[[cite:f11c-senedd-landmark]] On the slate plinth the "
        "Queen was presented to the Presiding Officer and to the First Minister, Rhodri Morgan. The Welsh Guards and the "
        "Royal Welsh gave the royal salute, HMS Westminster fired a salute of twenty-one guns from Britannia Quay, and "
        "four Hawk jets from RAF Valley in Anglesey flew over the Bay.[[cite:f11c-senedd-opening]]",
        "Inside, in the Siambr, Dafydd Elis-Thomas welcomed the Queen and invited her to address the Assembly. The "
        "Parliament of New South Wales gave the Assembly a Mace, and the Presiding Officer presented the Queen with the "
        "first gold striking of a £5 coin made at the Royal Mint in Llantrisant.[[cite:f11c-senedd-opening]] For the boy "
        "from Llanrwst who had gone to Westminster at twenty-seven, it was the day the nation’s own parliament came "
        "home.",
    ],
    cy=[
        "## Meirionnydd a Nant Conwy",
        "O ddyffryn Conwy ei fachgendod aeth Dafydd Elis-Thomas i siarad dros y bryniau o’i gwmpas. Bu’n aelod dros "
        "Feirionnydd o 28 Chwefror 1974 hyd 9 Mehefin 1983, ac yna, pan ail-luniwyd y seddau, dros sedd newydd "
        "Meirionnydd Nant Conwy, a oedd yn cynnwys dyffryn Llanrwst, hyd fis Ebrill 1992. Siaradodd gyntaf yn Nhŷ’r "
        "Cyffredin ar 14 Mawrth 1974, ychydig wythnosau wedi’i ethol.[[cite:g66-hansard-elisthomas]]",
        "Pan ddaeth y Cynulliad Cenedlaethol yn 1999, dewisodd Meirionnydd Nant Conwy ef eto, yn Aelod "
        "Cynulliad,[[cite:g66-bbc-elisthomas-1999]] ac aeth ymlaen i gynrychioli Dwyfor Meirionnydd.[[cite:g66-bbc-elisthomas-2016]] "
        "Gwasanaethodd yn y Cynulliad a’r Senedd i gyd o 1999 hyd 2021.[[cite:g66-bbccy-elisthomas-death]]",
        "## Deddf 1993",
        "Y gyfraith a welodd yn dod i rym fel cadeirydd Bwrdd yr Iaith Gymraeg oedd Deddf yr Iaith Gymraeg 1993. Cafodd "
        "Gydsyniad Brenhinol ar 21 Hydref 1993, ac mae ei geiriau agoriadol yn gosod ei diben: sefydlu Bwrdd i hybu a "
        "hwyluso defnyddio’r Gymraeg, a pheri i gyrff cyhoeddus lunio cynlluniau i weithredu’r egwyddor y dylid trin y "
        "Gymraeg a’r Saesneg ar sail cydraddoldeb mewn busnes cyhoeddus ac yn llysoedd Cymru.[[cite:f11c-leg-wla1993]]",
        "Sefydlodd adran gyntaf y Ddeddf ‘Bwrdd yr Iaith Gymraeg or the Welsh Language Board’, a gellid gofyn i bob corff "
        "cyhoeddus a wasanaethai bobl Cymru baratoi ei gynllun ei hun ar gyfer defnyddio’r Gymraeg yn ei "
        "waith.[[cite:f11c-leg-wla1993]] Am bum mlynedd wedi iddo fynd i Dŷ’r Arglwyddi bu’n cadeirio’r Bwrdd hwnnw, wrth i’r "
        "cynlluniau ddechrau newid wyneb bywyd cyhoeddus Cymru.[[cite:g66-bbc-elisthomas-1999]]",
        "## Cartref i’r Cynulliad",
        "Fel y Llywydd cyntaf rhoddodd fwy na dull newydd i’r Cynulliad. Yn ei angladd cofiodd Aled Eirug mai Dafydd "
        "Elis-Thomas a sicrhaodd adeilad y Senedd.[[cite:g66-nation-elisthomas-funeral]] Fe’i cynlluniwyd gan Bartneriaeth "
        "Richard Rogers wedi cystadleuaeth a oedd yn agored i’r byd, ac mae’n codi o Fae Caerdydd ar blinth o lechi Cymru, "
        "â waliau gwydr fel y gall y bobl weld eu democratiaeth wrth ei gwaith, a’r Siambr yn ei chalon, ag oriel "
        "gyhoeddus yn edrych i lawr ar yr aelodau.[[cite:f11c-senedd-landmark]] Dewiswyd llechi Cymru, dur Prydain a "
        "chedrwydd coch y Gorllewin ar ei gyfer, ac mae twndis mawr uwchben y Siambr yn tynnu golau dydd ac awyr iach "
        "i mewn.[[cite:f11c-senedd-landmark]]",
        "Fe’i codwyd i bara ac i wastraffu cyn lleied â phosibl. Mae waliau gwydr, arwynebau disglair a’r twndis drych yn lleihau’r "
        "angen am olau trydan, tra bo pwmp gwres o’r ddaear, boeler biomas a phwysau’r concrit a’r llechi yn cadw’r "
        "tymheredd yn gyson. Mae ffenestri sy’n agor ohonynt eu hunain a chwfl sy’n troi ar y to yn gadael i’r awyr "
        "symud drwyddo, a chesglir y glaw sy’n disgyn ar y to i lanhau ac i’r toiledau, fel bod y senedd gyfan, mewn mis "
        "arferol, yn defnyddio tua chymaint o ddŵr y prif gyflenwad ag un tŷ mawr.[[cite:f11c-senedd-landmark]]",
        "## Dydd Gŵyl Dewi 2006",
        "Agorwyd yr adeilad ar Ddydd Gŵyl Dewi, 1 Mawrth 2006.[[cite:f11c-senedd-landmark]] Ar y plinth llechi cyflwynwyd "
        "y Frenhines i’r Llywydd ac i’r Prif Weinidog, Rhodri Morgan. Rhoddodd y Gwarchodlu Cymreig a’r Cymry Brenhinol y "
        "saliwt brenhinol, taniodd HMS Westminster saliwt o un gwn ar hugain o Gei Britannia, a hedfanodd pedair awyren "
        "Hawk o’r Fali ym Môn dros y Bae.[[cite:f11c-senedd-opening]]",
        "Y tu mewn, yn y Siambr, croesawodd Dafydd Elis-Thomas y Frenhines a’i gwahodd i annerch y Cynulliad. Rhoddodd "
        "Senedd De Cymru Newydd Fyrllysg i’r Cynulliad, a chyflwynodd y Llywydd i’r Frenhines y darn aur cyntaf o ddarn "
        "£5 a wnaed yn y Bathdy Brenhinol yn Llantrisant.[[cite:f11c-senedd-opening]] I’r bachgen o Lanrwst a aethai i "
        "San Steffan yn saith ar hugain oed, hwn oedd y dydd y daeth senedd y genedl ei hun adref.",
    ],
)

# ---------------------------------------------------------------- sources: Shotton
_c("f11c-vob-shotton", ("A Vision of Britain", "A Vision of Britain"), "Shotton: John Marius Wilson, Imperial Gazetteer "
   "of England and Wales (1870–72)", ("A Vision of Britain through Time, University of Portsmouth", "A Vision of Britain through Time, Prifysgol Portsmouth"),
   ("SHOTTON, a township, with Ninehouses hamlet, in Hawarden parish, Flint; 3¼ miles WNW of Hawarden; acres 683; "
    "population 336; houses 79.",
    "SHOTTON, trefgordd, gyda phentrefan Ninehouses, ym mhlwyf Penarlâg, sir y Fflint; 3¼ milltir i’r "
    "gorllewin-ogledd-orllewin o Benarlâg; 683 erw; poblogaeth 336; 79 o dai."),
   "https://www.visionofbritain.org.uk/descriptions/934550")
_c("f11c-genuki-shotton", ("GENUKI", "GENUKI"), "Shotton, Flintshire", ("GENUKI: UK and Ireland Genealogy", "GENUKI: Achyddiaeth y DU ac Iwerddon"),
   ("By the third quarter of the 19th century the Shotton district of Hawarden parish was becoming industrialised, "
    "with a fast-growing population; a combined school and chapel, named after St Ethelwold, was opened on 12 February "
    "1875, replacing the old school built by Earl Spencer, which had become small, damp and smoky; after the opening of "
    "Hawarden Bridge Steelworks the population rose suddenly, and in 1898 it was decided to build a new church, "
    "consecrated on 7 August 1902, with room for six hundred, of mottled Hollington stone, with an apsidal chancel and a "
    "chapel to serve as vestries ‘until the tower is built’; the tower was never built; Shotton remained in the parish "
    "of Hawarden until 30 May 1921, when the new parish of Shotton was formed from parts of Shotton, Aston, Sealand and "
    "Saltney.",
    "Erbyn trydydd chwarter y 19eg ganrif roedd ardal Shotton ym mhlwyf Penarlâg yn diwydiannu, a’i phoblogaeth yn "
    "tyfu’n gyflym; agorwyd ysgol a chapel ynghyd, a enwyd ar ôl Sant Ethelwold, ar 12 Chwefror 1875, yn lle’r hen ysgol "
    "a godwyd gan Iarll Spencer, a oedd wedi mynd yn fach, yn llaith ac yn fyglyd; wedi agor Gwaith Dur Pont Penarlâg "
    "cododd y boblogaeth yn sydyn, ac yn 1898 penderfynwyd codi eglwys newydd, a gysegrwyd ar 7 Awst 1902, â lle i chwe "
    "chant, o garreg frith Hollington, â changell apsidaidd a chapel i fod yn festri ‘hyd nes codi’r tŵr’; ni chodwyd y "
    "tŵr erioed; arhosodd Shotton ym mhlwyf Penarlâg hyd 30 Mai 1921, pan ffurfiwyd plwyf newydd Shotton o rannau o "
    "Shotton, Aston, Sealand a Saltney."),
   "https://www.genuki.org.uk/big/wal/FLN/Shotton")
_c("f11c-lewis-hawarden", ("Lewis 1849", "Lewis 1849"), "Hawarden", _LEWIS,
   ("The parish abounds with coal: the upper seam, the Hollin coal, six to seven feet deep; the second, the Brassy "
    "coal, about three feet; the third, the rough coal, also about three feet; the fourth and lowest, the main coal, ten "
    "feet thick; the Chester and Holyhead railway runs for about seven miles through the parish, parallel with the Dee; "
    "several schooners and flats carry coal, bricks and other produce, and two smacks are engaged in a fishery off the "
    "Isle of Man, conducted by people of the parish.",
    "Mae’r plwyf yn llawn glo: yr wythïen uchaf, glo’r Hollin, chwech i saith troedfedd o ddyfnder; yr ail, glo’r Brassy, "
    "tua thair troedfedd; y drydedd, y glo garw, tua thair troedfedd hefyd; y bedwaredd a’r isaf, y prif lo, deg "
    "troedfedd o drwch; mae rheilffordd Caer a Chaergybi’n rhedeg am tua saith milltir drwy’r plwyf, yn gyfochrog â’r "
    "Ddyfrdwy; mae sawl sgwner a fflat yn cario glo, brics a chynnyrch arall, ac mae dwy smac yn pysgota oddi ar Ynys "
    "Manaw, dan ofal pobl y plwyf."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp396-411")
_c("f11c-cadw-summersoffice", ("Cadw", "Cadw"), "Office Building, Corus Steelworks, Sealand (85247)", _CADW,
   ("Office building of 1907 by James France, a follower of the Manchester Edwardian school of terracotta and red "
    "brick; John Summers & Sons of Stalybridge set up the steelworks in 1896, drawn by cheap land, plentiful water and "
    "good rail links to the ports of Liverpool and Birkenhead; the first galvanised steel sheets were made in 1896, and "
    "by 1900 there were 30 rolling mills; on the 1911 Ordnance Survey it is labelled Hawarden Bridge Steelworks, later "
    "Shotton Steelworks; red brick with yellow terracotta under slate gambrel roofs, symmetrical with a central "
    "castellated five-stage tower with a clock on each face; the keystone of the entrance arch bears the JS motif, and "
    "the doorway holds a narrow revolving door between walls of green decorative tiles.",
    "Adeilad swyddfa o 1907 gan James France, un o ddilynwyr ysgol Edwardaidd Manceinion o deracota a brics coch; "
    "sefydlodd John Summers a’i Feibion o Stalybridge y gwaith dur yn 1896, wedi’u denu gan dir rhad, digon o ddŵr a "
    "chysylltiadau rheilffordd da â phorthladdoedd Lerpwl a Phenbedw; gwnaed y dalennau dur galfanedig cyntaf yn 1896, "
    "ac erbyn 1900 roedd 30 o felinau rholio; ar fap Ordnans 1911 fe’i gelwir yn Hawarden Bridge Steelworks, wedyn "
    "Shotton Steelworks; brics coch â theracota melyn dan doeau gambrel o lechi, yn gymesur â thŵr castellog pum llawr "
    "yn y canol â chloc ar bob wyneb; mae carreg glo bwa’r fynedfa’n dwyn y llythrennau JS, ac yn y drws mae drws "
    "troi cul rhwng waliau o deils gwyrdd addurnol."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=85247")

ADD["town:town-shotton"] = dict(
    en=[
        "## A Township of Hawarden",
        "Before the steel and the great bridge, Shotton was a small farming township of the old parish of Hawarden. "
        "In the gazetteer that John Marius Wilson published in 1870–72 it had 683 acres, with the hamlet of Ninehouses, "
        "and only 79 houses and 336 people.[[cite:f11c-vob-shotton]] Yet by then the district was already changing, as "
        "industry came to the Dee and the number of people grew fast.[[cite:f11c-genuki-shotton]]",
        "Hawarden was a parish of coal. In 1849 Samuel Lewis set down its seams one below another: the Hollin coal, six "
        "to seven feet deep, then the Brassy coal and the rough coal, each about three feet, and lowest of all the main "
        "coal, ten feet thick, much sought after for Dublin and other markets.[[cite:f11c-lewis-hawarden,g24-lewis-hawarden-works]] "
        "Collieries were worked across the parish, beside large works for fire-bricks, tiles and draining pipes, and "
        "potteries for the coarser kinds of earthenware.[[cite:g24-lewis-hawarden-works]] The Chester and Holyhead "
        "railway ran for about seven miles through the parish beside the Dee, schooners and flats carried its coal and "
        "bricks away by water, and two smacks manned by men of the parish fished off the Isle of Man.[[cite:f11c-lewis-hawarden]]",
        "The ground had its pride, too. In 1157, when King Henry II camped on Saltney marsh, a picked body of his troops "
        "under his chief barons was passing through the narrow pass of Coed Ewlo when Dafydd and Cynan, sons of Owain "
        "Gwynedd, fell on them from ambush and put them to flight. The ivy-covered ruins of Ewloe Castle still stand in "
        "a wooded dingle close by, guarded by a deep ravine and a wide ditch.[[cite:g24-lewis-hawarden-works]]",
        "The old school of Shotton, built by Earl Spencer, had done good work in its day, but it had become small, "
        "damp and smoky. So on 12 February 1875 a new building was opened that served as both school and chapel, and "
        "it was named after St Ethelwold.[[cite:f11c-genuki-shotton]]",
        "## Why Summers Came",
        "The family firm of John Summers and Sons of Stalybridge, near Manchester, chose this stretch of the Dee for "
        "good reasons: the land was cheap, there was plenty of water, and the railways ran straight to the ports of "
        "Liverpool and Birkenhead.[[cite:f11c-cadw-summersoffice]] The first galvanised steel sheets were made in 1896, "
        "the year the works opened, and by 1900 thirty rolling mills were at work on the site.[[cite:f11c-cadw-summersoffice]]",
        "## The Clock Tower",
        "In 1907 the firm built its head office beside the river, next to Hawarden Bridge. Its architect was James "
        "France, a follower of the Manchester school of red brick and terracotta, and the building is unlike any other "
        "in Wales: red brick dressed with yellow terracotta under slate roofs, with a castellated tower of five stages "
        "rising from the middle, and a clock on each of its faces.[[cite:f11c-cadw-summersoffice]] Over the great arched "
        "entrance the keystone carries the letters JS, for John Summers, and the doorway holds a narrow revolving door "
        "set between walls of glazed green tiles.[[cite:f11c-cadw-summersoffice]] On the map of 1911 it is marked as the "
        "Hawarden Bridge Steelworks, the works that later took Shotton’s name, and the building is listed by Cadw.[[cite:f11c-cadw-summersoffice]]",
        "## St Ethelwold’s",
        "When the steelworks opened, the number of people in Shotton rose sharply, and the little school-chapel could "
        "no longer hold them. In 1898 it was decided to build a new church, and the church of St Ethelwold was "
        "consecrated on 7 August 1902.[[cite:f11c-genuki-shotton]] Built of mottled Hollington stone, it had room for six "
        "hundred people, a broad nave with aisles to north and south, a rounded chancel, and a side chapel to be used as "
        "vestries ‘until the tower is built’. The tower never was built.[[cite:f11c-genuki-shotton]]",
        "Shotton remained part of the parish of Hawarden until 30 May 1921, when a new parish of Shotton was made out "
        "of parts of Shotton, Aston, Sealand and Saltney.[[cite:f11c-genuki-shotton]] In fifty years the township of 79 "
        "houses had become a town with its own parish, its own church and, across the river, one of the great "
        "steelworks of Britain.",
    ],
    cy=[
        "## Trefgordd ym Mhenarlâg",
        "Cyn y dur a’r bont fawr, trefgordd ffermio fach yn hen blwyf Penarlâg oedd Shotton. Yn y gasetïr a gyhoeddodd John "
        "Marius Wilson yn 1870–72 roedd ganddi 683 erw, gyda phentrefan Ninehouses, a dim ond 79 o dai a 336 o "
        "bobl.[[cite:f11c-vob-shotton]] Ac eto erbyn hynny roedd yr ardal eisoes yn newid, wrth i ddiwydiant ddod at "
        "afon Dyfrdwy ac i nifer y bobl dyfu’n gyflym.[[cite:f11c-genuki-shotton]]",
        "Plwyf glo oedd Penarlâg. Yn 1849 cofnododd Samuel Lewis ei wythiennau y naill o dan y llall: glo’r Hollin, "
        "chwech i saith troedfedd o ddyfnder, yna glo’r Brassy a’r glo garw, tua thair troedfedd yr un, ac isaf oll y "
        "prif lo, deg troedfedd o drwch, y mawr alw amdano yn Nulyn a marchnadoedd eraill.[[cite:f11c-lewis-hawarden,g24-lewis-hawarden-works]] "
        "Gweithid glofeydd ar draws y plwyf, wrth ymyl gweithfeydd mawr brics tân, teils a phibellau draenio, a "
        "chrochendai i wneud y mathau brasaf o lestri pridd.[[cite:g24-lewis-hawarden-works]] Rhedai rheilffordd Caer a "
        "Chaergybi am tua saith milltir drwy’r plwyf wrth ymyl y Ddyfrdwy, cariai sgwneri a fflatiau ei glo a’i frics "
        "ymaith ar y dŵr, a physgotai dwy smac dan ddynion y plwyf oddi ar Ynys Manaw.[[cite:f11c-lewis-hawarden]]",
        "Roedd gan y tir ei falchder hefyd. Yn 1157, pan wersyllodd y Brenin Harri II ar gors Saltney, roedd mintai "
        "ddethol o’i filwyr dan ei brif farwniaid yn mynd drwy fwlch cul Coed Ewlo pan ymosododd Dafydd a Chynan, meibion "
        "Owain Gwynedd, arnynt o guddfan a’u gyrru ar ffo. Mae adfeilion Castell Ewlo dan eiddew yn sefyll o hyd mewn "
        "pant coediog gerllaw, wedi’u gwarchod gan geunant dwfn a ffos lydan.[[cite:g24-lewis-hawarden-works]]",
        "Roedd hen ysgol Shotton, a godwyd gan Iarll Spencer, wedi gwneud gwaith da yn ei dydd, ond roedd wedi mynd yn "
        "fach, yn llaith ac yn fyglyd. Felly ar 12 Chwefror 1875 agorwyd adeilad newydd a oedd yn ysgol ac yn gapel "
        "ynghyd, a’i enwi ar ôl Sant Ethelwold.[[cite:f11c-genuki-shotton]]",
        "## Pam y daeth Summers",
        "Dewisodd cwmni teuluol John Summers a’i Feibion o Stalybridge, ger Manceinion, y rhan hon o afon Dyfrdwy am "
        "resymau da: roedd y tir yn rhad, roedd digon o ddŵr, ac roedd y rheilffyrdd yn rhedeg yn syth i borthladdoedd "
        "Lerpwl a Phenbedw.[[cite:f11c-cadw-summersoffice]] Gwnaed y dalennau dur galfanedig cyntaf yn 1896, y flwyddyn yr "
        "agorodd y gwaith, ac erbyn 1900 roedd deg ar hugain o felinau rholio wrth eu gwaith ar y "
        "safle.[[cite:f11c-cadw-summersoffice]]",
        "## Tŵr y cloc",
        "Yn 1907 cododd y cwmni ei brif swyddfa ar lan yr afon, ger Pont Penarlâg. Ei bensaer oedd James France, un o "
        "ddilynwyr ysgol Manceinion o frics coch a theracota, ac nid oes adeilad tebyg iddo yng Nghymru: brics coch wedi’u "
        "haddurno â theracota melyn dan doeau llechi, â thŵr castellog pum llawr yn codi o’r canol, a chloc ar bob un o’i "
        "wynebau.[[cite:f11c-cadw-summersoffice]] Uwchben y fynedfa fwaog fawr mae’r garreg glo’n dwyn y llythrennau JS, am "
        "John Summers, ac yn y drws mae drws troi cul rhwng waliau o deils gwyrdd gwydrog.[[cite:f11c-cadw-summersoffice]] "
        "Ar fap 1911 fe’i nodir fel Gwaith Dur Pont Penarlâg, y gwaith a gymerodd enw Shotton yn ddiweddarach, ac mae’r "
        "adeilad wedi’i restru gan Cadw.[[cite:f11c-cadw-summersoffice]]",
        "## Eglwys Sant Ethelwold",
        "Pan agorodd y gwaith dur, cododd nifer y bobl yn Shotton yn sydyn, ac ni allai’r ysgol-gapel fach eu dal mwyach. "
        "Yn 1898 penderfynwyd codi eglwys newydd, a chysegrwyd eglwys Sant Ethelwold ar 7 Awst 1902.[[cite:f11c-genuki-shotton]] "
        "Fe’i codwyd o garreg frith Hollington, ac roedd lle ynddi i chwe chant o bobl, corff llydan ag eiliau i’r gogledd "
        "a’r de, cangell gron, a chapel ochr i’w ddefnyddio’n festri ‘hyd nes codi’r tŵr’. Ni chodwyd y tŵr "
        "erioed.[[cite:f11c-genuki-shotton]]",
        "Arhosodd Shotton yn rhan o blwyf Penarlâg hyd 30 Mai 1921, pan wnaed plwyf newydd Shotton o rannau o Shotton, "
        "Aston, Sealand a Saltney.[[cite:f11c-genuki-shotton]] Mewn hanner can mlynedd roedd y drefgordd o 79 o dai wedi dod "
        "yn dref â’i phlwyf ei hun, ei heglwys ei hun ac, ar draws yr afon, un o weithfeydd dur mawr Prydain.",
    ],
)

# ---------------------------------------------------------------- Radio comes to Wales (existing cites)
_c("f11c-rt-rw40", ("RadioToday", "RadioToday"), "BBC Radio Wales celebrates 40 years on-air",
   ("RadioToday, 13 November 2018", "RadioToday, 13 Tachwedd 2018"),
   ("BBC Radio Wales first broadcast on 13 November 1978; Anita Morgan was the first voice heard, presenting AM, the "
    "first breakfast show; rugby dominated the headlines and a talking parrot joined her in the studio; she recalled "
    "‘It was the birth of BBC Radio Wales’; for its fortieth birthday in 2018 the station toured Aberdare, Barmouth, "
    "Connah’s Quay and Llandrindod Wells; its editor, Colin Paterson, said it ‘has been a part of the social fabric of "
    "Wales for forty years’.",
    "Darlledodd BBC Radio Wales gyntaf ar 13 Tachwedd 1978; Anita Morgan oedd y llais cyntaf a glywyd, yn cyflwyno AM, "
    "y sioe frecwast gyntaf; rygbi oedd yn y penawdau a pharot siarad gyda hi yn y stiwdio; cofiai mai ‘dyna eni BBC "
    "Radio Wales’; ar ei phen-blwydd yn ddeugain yn 2018 aeth yr orsaf ar daith i Aberdâr, y Bermo, Cei Connah a "
    "Llandrindod; dywedodd ei golygydd, Colin Paterson, ei bod wedi bod yn rhan o wead cymdeithasol Cymru ers deugain "
    "mlynedd."),
   "https://radiotoday.co.uk/2018/11/bbc-radio-wales-celebrates-40-years-on-air/")
_c("f11c-iwa-rc2", ("IWA", "IWA"), "New kid on the block",
   ("Rhodri Talfan Davies, Director of BBC Wales, Institute of Welsh Affairs, 26 January 2018",
    "Rhodri Talfan Davies, Cyfarwyddwr BBC Cymru, Sefydliad Materion Cymreig, 26 Ionawr 2018"),
   ("Written the week before the launch of Radio Cymru 2, ‘on Monday’, a new sister service to Radio Cymru on DAB and "
    "mobile, giving a lighter start to the day with music, chat and entertainment, while Radio Cymru kept its news "
    "programme Post Cyntaf; the launch was part of a major reinvestment in BBC Wales after the renewal of "
    "the BBC’s charter; for four decades Radio Cymru had been the only Welsh-language radio choice, and it remains "
    "the most popular station of all among fluent speakers, reaching about a third of them each week.",
    "Ysgrifennwyd yr wythnos cyn lansio Radio Cymru 2, ‘ddydd Llun’, gwasanaeth newydd yn chwaer i Radio Cymru ar DAB "
    "a ffonau symudol, i roi dechrau ysgafnach i’r dydd gyda cherddoriaeth, sgwrs ac adloniant, tra cadwai Radio Cymru "
    "ei rhaglen newyddion Post Cyntaf; roedd y lansio’n rhan o fuddsoddiad mawr newydd yn BBC Cymru wedi adnewyddu "
    "siarter y BBC; am bedwar degawd Radio Cymru fu’r unig ddewis radio Cymraeg, ac mae’n parhau’n "
    "orsaf fwyaf poblogaidd oll ymhlith siaradwyr rhugl, gan gyrraedd tua thraean ohonynt bob wythnos."),
   "https://iwa.wales/agenda/2018/01/new-kid-block")

ADD["event:Radio comes to Wales"] = dict(
    en=[
        "## Wales and the West",
        "Pobol y Cwm every day and two national radio stations were a long way from the little studio in Castle "
        "Street, and the road between them was not easy. At first 5WA had to serve the west of England as well as "
        "Wales, from the one transmitter in Cardiff.[[cite:g14-bbc-5wa90]] Listeners in Bristol complained about the "
        "Welsh content of the programmes, and in time their complaints led to the two services being split, so that "
        "Wales could have programmes of its own.[[cite:g14-bbc-5wa90]]",
        "The audience grew all the time. From about two hundred licences on the first night, Wales reached three "
        "hundred thousand radio licences by 1936, the year before the Welsh Region began.[[cite:g14-bbc-5wa90]] The "
        "wireless had become part of family life in the valleys, the towns and the farms.",
        "## Broadcasting House, Llandaff",
        "As radio and then television grew, the BBC in Wales needed a home to match. Broadcasting House at Llandaff, "
        "designed by the architect Ivan Dale Owen, was built from 1963, and its radio studios were in use by the end of "
        "1966.[[cite:g08-bbc-walesbh]] Princess Margaret opened it on St David’s Day 1967, and for more than fifty years "
        "the voices of Wales, in Cymraeg and in English, went out from there.[[cite:g08-bbc-walesbh]] In 2019 BBC Cymru "
        "Wales began moving to its new headquarters in Central Square in the heart of Cardiff, a short walk from the old "
        "studio of 1923. Radio and television news began broadcasting from the new building in 2020.[[cite:g08-bbc-walesbh,f11c-bbc-review2021]]",
        "## Helo Bobol",
        "Before 1977 programmes in Cymraeg had shared medium wave with programmes in English ever since the 1930s, "
        "fitted in where room could be found.[[cite:g16-bbc-rc30]] Then, at a quarter to seven on the morning of Monday 3 "
        "January 1977, Radio Cymru first went on the air on VHF, a whole station of its own.[[cite:g16-bbc-rc30]]",
        "Gwyn Llewelyn read the news in its first hours, between seven and nine, with a fifteen-minute bulletin every "
        "hour inside Helo Bobol, the morning programme presented by Hywel Gwynfryn. The first match the new station "
        "broadcast was Wales against Scotland at Anfield.[[cite:g16-bbc-rc30]] At first Radio Cymru was on the air only "
        "in the mornings, but it grew year by year, and by 2007 programmes in Cymraeg ran from five in the morning until "
        "one the next morning.[[cite:g16-bbc-rc30]]",
        "## Radio Wales and a Sister Station",
        "Radio Cymru soon had a partner in English. On 13 November 1978 BBC Radio Wales went on the air, and the first "
        "voice heard on it was Anita Morgan, presenting AM, the station’s first breakfast programme. Rugby filled the "
        "headlines that morning, and a talking parrot kept her company in the studio. ‘It was the birth of BBC Radio "
        "Wales,’ she remembered.[[cite:f11c-rt-rw40,g14-bbc-medhurst]] Forty years later, in November 2018, the station "
        "went on tour to Aberdare, Barmouth, Connah’s Quay and Llandrindod Wells, and its editor said that Radio Wales "
        "had been part of the social fabric of Wales for forty years.[[cite:f11c-rt-rw40]]",
        "For four decades Radio Cymru was the only choice for anyone who wanted to listen to radio in Cymraeg, and it "
        "remained the most popular station of all among fluent speakers, reaching about a third of them every "
        "week.[[cite:f11c-iwa-rc2]] Then, at the end of January 2018, a sister service, Radio Cymru 2, joined it on "
        "digital radio and on mobile phones. It gave listeners a lighter start to the day, with music, chat and "
        "entertainment, while Radio Cymru kept its morning news programme, Post Cyntaf. The new station was part of a large fresh "
        "investment in BBC Wales that followed the renewal of the BBC’s charter.[[cite:f11c-iwa-rc2]]",
        "From Mostyn Thomas singing ‘Dafydd y Garreg Wen’ over a music shop in 1923 to a whole day of broadcasting in "
        "Cymraeg, the radio had become one of the great homes of the language.",
    ],
    cy=[
        "## Cymru a’r Gorllewin",
        "Roedd Pobol y Cwm bob dydd a dwy orsaf radio genedlaethol yn bell iawn o’r stiwdio fach yn Stryd y Castell, ac nid "
        "oedd y ffordd rhyngddynt yn hawdd. Ar y dechrau bu’n rhaid i 5WA wasanaethu gorllewin Lloegr yn ogystal â Chymru, o’r "
        "un trosglwyddydd yng Nghaerdydd.[[cite:g14-bbc-5wa90]] Cwynodd gwrandawyr ym Mryste am y cynnwys Cymreig yn y "
        "rhaglenni, ac ymhen amser arweiniodd eu cwynion at rannu’r ddau wasanaeth, fel y gallai Cymru gael ei rhaglenni ei "
        "hun.[[cite:g14-bbc-5wa90]]",
        "Tyfai’r gynulleidfa drwy’r amser. O tua dau gant o drwyddedau ar y noson gyntaf, cyrhaeddodd Cymru dri chan mil o "
        "drwyddedau radio erbyn 1936, y flwyddyn cyn i Ranbarth Cymru ddechrau.[[cite:g14-bbc-5wa90]] Roedd y weiarles wedi "
        "dod yn rhan o fywyd teulu yn y cymoedd, y trefi a’r ffermydd.",
        "## Tŷ Darlledu, Llandaf",
        "Wrth i’r radio ac yna’r teledu dyfu, roedd angen cartref teilwng ar y BBC yng Nghymru. Codwyd Tŷ Darlledu yn "
        "Llandaf, a gynlluniwyd gan y pensaer Ivan Dale Owen, o 1963 ymlaen, ac roedd ei stiwdios radio yn cael eu "
        "defnyddio erbyn diwedd 1966.[[cite:g08-bbc-walesbh]] Agorwyd ef gan y Dywysoges Margaret ar Ddydd Gŵyl Dewi 1967, "
        "ac am dros hanner can mlynedd aeth lleisiau Cymru, yn Gymraeg ac yn Saesneg, allan oddi yno.[[cite:g08-bbc-walesbh]] "
        "Yn 2019 dechreuodd BBC Cymru Wales symud i’w bencadlys newydd yn y Sgwâr Canolog yng nghanol Caerdydd, dafliad carreg o "
        "hen stiwdio 1923. Dechreuodd ddarlledu radio a newyddion teledu o’r adeilad newydd yn 2020.[[cite:g08-bbc-walesbh,f11c-bbc-review2021]]",
        "## Helo Bobol",
        "Cyn 1977 roedd rhaglenni Cymraeg wedi rhannu’r donfedd ganol â rhaglenni Saesneg byth ers y 1930au, wedi’u gwasgu i "
        "mewn lle ceid lle.[[cite:g16-bbc-rc30]] Yna, am chwarter i saith fore Llun 3 Ionawr 1977, aeth Radio Cymru ar yr "
        "awyr gyntaf ar VHF, gorsaf gyfan ei hun.[[cite:g16-bbc-rc30]]",
        "Gwyn Llewelyn a ddarllenodd y newyddion yn ei horiau cyntaf, rhwng saith a naw, gyda bwletin chwarter awr bob awr "
        "o fewn Helo Bobol, rhaglen y bore a gyflwynid gan Hywel Gwynfryn. Y gêm gyntaf a ddarlledodd yr orsaf newydd oedd "
        "Cymru yn erbyn yr Alban yn Anfield.[[cite:g16-bbc-rc30]] Ar y dechrau dim ond yn y boreau y darlledai Radio Cymru, "
        "ond tyfodd flwyddyn ar ôl blwyddyn, ac erbyn 2007 rhedai rhaglenni Cymraeg o bump y bore hyd un o’r gloch y bore "
        "wedyn.[[cite:g16-bbc-rc30]]",
        "## Radio Wales a gorsaf chwaer",
        "Cyn hir roedd gan Radio Cymru bartner yn Saesneg. Ar 13 Tachwedd 1978 aeth BBC Radio Wales ar yr awyr, a’r llais "
        "cyntaf a glywyd arni oedd Anita Morgan, yn cyflwyno AM, rhaglen frecwast gyntaf yr orsaf. Rygbi oedd yn llenwi’r "
        "penawdau y bore hwnnw, ac roedd parot siarad yn gwmni iddi yn y stiwdio. ‘Dyna eni BBC Radio Wales,’ "
        "cofiai.[[cite:f11c-rt-rw40,g14-bbc-medhurst]] Ddeugain mlynedd yn ddiweddarach, ym mis Tachwedd 2018, aeth yr orsaf "
        "ar daith i Aberdâr, y Bermo, Cei Connah a Llandrindod, a dywedodd ei golygydd fod Radio Wales wedi bod yn rhan o "
        "wead cymdeithasol Cymru ers deugain mlynedd.[[cite:f11c-rt-rw40]]",
        "Am bedwar degawd Radio Cymru oedd yr unig ddewis i unrhyw un a fynnai wrando ar radio yn Gymraeg, ac arhosodd yn "
        "orsaf fwyaf poblogaidd oll ymhlith siaradwyr rhugl, gan gyrraedd tua thraean ohonynt bob "
        "wythnos.[[cite:f11c-iwa-rc2]] Yna, ddiwedd Ionawr 2018, ymunodd gwasanaeth chwaer, Radio Cymru 2, â hi ar radio "
        "digidol ac ar ffonau symudol. Rhoddai ddechrau ysgafnach i’r dydd i’r gwrandawyr, gyda cherddoriaeth, sgwrs ac "
        "adloniant, tra cadwai Radio Cymru ei rhaglen newyddion foreol, Post Cyntaf. Roedd yr orsaf newydd yn rhan o fuddsoddiad "
        "mawr newydd yn BBC Cymru a ddilynodd adnewyddu siarter y BBC.[[cite:f11c-iwa-rc2]]",
        "O Mostyn Thomas yn canu ‘Dafydd y Garreg Wen’ uwchben siop gerdd yn 1923 i ddiwrnod cyfan o ddarlledu yn Gymraeg, "
        "roedd y radio wedi dod yn un o gartrefi mawr yr iaith.",
    ],
)

# ---------------------------------------------------------------- sources: Edgar Evans
_c("f11c-dwb-edgar", ("DWB", "Y Bywgraffiadur"), "EVANS, EDGAR (1876–1912), explorer",
   ("Lyn Owen, Dictionary of Welsh Biography, National Library of Wales (2021)",
    "Lyn Owen, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru (2021)"),
   ("Born 7 March 1876 at Fernhill Top Cottage, Middleton, near Rhossili, the eldest of four children of Charles "
    "Evans, mariner, and Sarah (née Beynon); educated at St Helen’s Boys School, Swansea, to 13; worked briefly at the "
    "Castle Hotel and the Swansea post office, then in 1891, aged 15, ran away to join the Royal Navy; after the "
    "Discovery expedition he married Lois Beynon of Rhossili, his mother’s niece, in 1904; they lived in Portsmouth, "
    "where he completed a gunnery instructor’s training, and had three children, Muriel, Ralph and Norman; a petty "
    "officer (first class) and still eager for adventure, he was invited to join Scott’s Terra Nova expedition in 1910 "
    "and the navy agreed that he could go; the Terra Nova expedition left Cardiff docks in June 1910, much of its support raised from "
    "businessmen in the city, and after a stop in New Zealand sailed for the Antarctic in November 1910; base camp was "
    "set up early in 1911; his body was never found; his wife and children were awarded £1,500 by the Lord Mayor’s "
    "Committee and a pension of £48 a year by the Admiralty; a plaque to him was unveiled in Swansea in September 2014.",
    "Ganwyd 7 Mawrth 1876 ym Mwthyn Fernhill Top, Middleton, ger Rhosili, yr hynaf o bedwar plentyn Charles Evans, "
    "morwr, a Sarah (née Beynon); addysg yn Ysgol Fechgyn St Helen, Abertawe, hyd 13; gweithiodd am gyfnod byr yng "
    "Ngwesty’r Castell a swyddfa bost Abertawe, yna yn 1891, yn 15 oed, rhedodd ymaith i ymuno â’r Llynges Frenhinol; "
    "wedi taith y Discovery priododd Lois Beynon o Rosili, nith ei fam, yn 1904; buont yn byw yn Portsmouth, lle "
    "cwblhaodd hyfforddiant hyfforddwr gynnau, a chawsant dri o blant, Muriel, Ralph a Norman; swyddog mân (dosbarth "
    "cyntaf) ac yn dal yn awyddus am antur, fe’i gwahoddwyd i ymuno â thaith Terra Nova Scott yn 1910 a chytunodd y "
    "llynges iddo fynd; gadawodd taith y Terra Nova ddociau Caerdydd ym mis Mehefin 1910, llawer o’i chefnogaeth wedi’i chodi gan "
    "fusnesau’r ddinas, ac wedi aros yn Seland Newydd hwyliodd am yr Antarctig ym mis Tachwedd 1910; sefydlwyd y "
    "gwersyll yn gynnar yn 1911; ni chafwyd ei gorff erioed; dyfarnwyd £1,500 i’w wraig a’i blant gan Bwyllgor yr "
    "Arglwydd Faer a phensiwn o £48 y flwyddyn gan y Morlys; dadorchuddiwyd plac iddo yn Abertawe ym mis Medi 2014."),
   "https://biography.wales/article/s12-EVAN-EDG-1876")

_c("f11c-hek-edgar", ("Hektoen International", "Hektoen International"),
   "Captain Scott’s brave and loyal assistant: Petty Officer Edgar Evans",
   ("Isobel P. Williams, Hektoen International, vol. 4, issue 3 (Summer 2012)",
    "Isobel P. Williams, Hektoen International, cyf. 4, rhif 3 (Haf 2012)"),
   ("The navy offered ‘a wonderful chance to see more of the world than South Wales’; he rose from seaman to petty "
    "officer in about five years, with training in gunnery and torpedoes; his last ship before the Antarctic was HMS "
    "Majestic, flagship of the Channel and Atlantic Fleet, whose torpedo officer was Lieutenant Robert Scott; in 1903 "
    "Evans, Scott and William Lashly climbed the Ferrar Glacier to nearly 9,000 feet and reached a point 300 miles from "
    "base, the first long journey onto the Plateau; the 1948 film Scott of the Antarctic showed him as an important "
    "member of the expedition; in the 1960s the Royal Navy named the Edgar Evans Building in Portsmouth, the first not "
    "named after an admiral; in 1986 the Footsteps of Scott expedition took his polar medal and clasp to the South Pole; "
    "he is in the Oxford Companion to the Literature of Wales and the Oxford Dictionary of National Biography (2004).",
    "Cynigiai’r llynges ‘gyfle gwych i weld mwy o’r byd na De Cymru’; cododd o forwr i swyddog mân mewn tua phum "
    "mlynedd, wedi’i hyfforddi mewn gynnau a thorpidos; ei long olaf cyn yr Antarctig oedd HMS Majestic, llong flaen "
    "Llynges y Sianel a’r Iwerydd, a’i swyddog torpidos oedd yr Is-gapten Robert Scott; yn 1903 dringodd Evans, Scott a "
    "William Lashly Rewlif Ferrar i bron 9,000 troedfedd a chyrraedd man 300 milltir o’r gwersyll, y daith hir gyntaf i’r "
    "Llwyfandir; dangosodd ffilm 1948 Scott of the Antarctic ef yn aelod pwysig o’r daith; yn y 1960au enwodd y Llynges "
    "Frenhinol Adeilad Edgar Evans yn Portsmouth, y cyntaf heb ei enwi ar ôl llyngesydd; yn 1986 aeth taith Footsteps of "
    "Scott â’i fedal begynol a’i chlasb i Begwn y De; mae yn Oxford Companion to the Literature of Wales ac yn yr Oxford "
    "Dictionary of National Biography (2004)."),
   "https://hekint.org/2017/01/30/captain-scotts-brave-and-loyal-assistant-petty-officer-edgar-evans/")

ADD["person:edgar-evans"] = dict(
    en=[
        "## The Bay He Came From",
        "The memorials stretch from Portsmouth to the ice, but the story begins on the cliffs of Gower. Edgar Evans "
        "was born at Fernhill Top Cottage in Middleton, above Rhossili, the eldest of the four children of Charles Evans, "
        "a mariner, and his wife Sarah, born a Beynon.[[cite:f11c-dwb-edgar]]",
        "It is a place of sea and sky. Below the village the great beach of Rhossili runs north, with the hillforts of "
        "the Iron Age above it, and out to the west lies Worm’s Head, about a mile long, whose name comes from the Old "
        "English word for a dragon. In the old church of St Mary at Rhossili hangs the memorial to the boy from "
        "Middleton who went to the Pole.[[cite:g08-bbc-wormswalk]]",
        "## Swansea and the Sea",
        "When the family moved to Swansea, Edgar went to St Helen’s Boys School until he was thirteen. Then he went to "
        "work, for a short while at the Castle Hotel and at the Swansea post office.[[cite:f11c-dwb-edgar]] But a "
        "mariner’s son wanted more than a hotel and a sorting office could give him. In 1891, at the age of fifteen, he "
        "ran away to join the Royal Navy, and the sea became his life.[[cite:f11c-dwb-edgar]]",
        "The navy gave a boy from Gower, in the words of his biographer Isobel Williams, ‘a wonderful chance to see "
        "more of the world than South Wales’. Within about five years he had risen from seaman to petty officer, with "
        "training in gunnery and torpedoes, and his last ship before the Antarctic was HMS Majestic, the flagship of the "
        "Channel and Atlantic Fleet.[[cite:f11c-hek-edgar]]",
        "## A Home in Portsmouth",
        "Between his two great journeys south, Edgar Evans made a home. On the first, in 1903, he had climbed the "
        "Ferrar Glacier with Scott and William Lashly to nearly 9,000 feet, on the first long journey onto the polar "
        "plateau, and reached a point three hundred miles from base.[[cite:f11c-hek-edgar]] After the Discovery expedition he married Lois "
        "Beynon of Rhossili, his mother’s niece, in 1904, and they set up house in Portsmouth, the home of the navy.[[cite:f11c-dwb-edgar]] "
        "There he trained and qualified as a gunnery instructor, and there "
        "their three children, Muriel, Ralph and Norman, were born.[[cite:f11c-dwb-edgar]]",
        "But he did not settle for a quiet life. He was still a petty officer of the first class and eager for "
        "adventure, and when Scott invited him in 1910 to join the Terra Nova expedition, the navy agreed that he could "
        "go.[[cite:f11c-dwb-edgar]] Portsmouth has kept his name: in the 1960s the Royal Navy named the Edgar Evans "
        "Building there, the first of its buildings to be named after someone who was not an admiral.[[cite:f11c-hek-edgar]]",
        "## Cardiff’s Expedition",
        "Wales gave Scott’s last expedition its port of departure. The Terra Nova sailed from Cardiff docks in "
        "June 1910, and much of the support it needed had been raised from the businessmen of the city.[[cite:f11c-dwb-edgar]] "
        "After a stop in New Zealand the ship headed south for the Antarctic in November 1910, and early in 1911 the "
        "base camp was set up on the shore of the frozen continent.[[cite:f11c-dwb-edgar]]",
        "Edgar Evans never came home, and his body was never found. The Lord Mayor’s Committee gave his wife and "
        "children £1,500, and the Admiralty a pension of £48 a year.[[cite:f11c-dwb-edgar]] Wales has gone on honouring "
        "him: in September 2014 a plaque in his memory was unveiled in Swansea, the town where he had grown up and from "
        "which he had first gone to sea.[[cite:f11c-dwb-edgar]] His name has travelled far. The film Scott of the "
        "Antarctic, in 1948, showed him as one of the important men of the expedition; in 1986 the Footsteps of Scott "
        "expedition carried his polar medal and clasp to the South Pole itself; and he has his place in the Oxford "
        "Companion to the Literature of Wales.[[cite:f11c-hek-edgar]] From the cottage above Rhossili Bay to the foot of the "
        "Beardmore Glacier, he was a son of Gower all his life.",
    ],
    cy=[
        "## Y bae y daeth ohono",
        "Mae’r cofebion yn ymestyn o Portsmouth i’r iâ, ond ar glogwyni Gŵyr y mae’r hanes yn dechrau. Ganwyd Edgar Evans "
        "ym Mwthyn Fernhill Top yn Middleton, uwchben Rhosili, yr hynaf o bedwar plentyn Charles Evans, morwr, a’i wraig "
        "Sarah, Beynon o’i geni.[[cite:f11c-dwb-edgar]]",
        "Lle o fôr ac awyr ydyw. Islaw’r pentref mae traeth mawr Rhosili’n rhedeg tua’r gogledd, â bryngaerau Oes yr Haearn "
        "uwch ei ben, ac allan i’r gorllewin gorwedd Pen Pyrod, tua milltir o hyd, y daw ei enw Saesneg o’r hen air Saesneg "
        "am ddraig. Yn hen eglwys y Santes Fair yn Rhosili mae’r gofeb i’r bachgen o Middleton a aeth i’r "
        "Pegwn.[[cite:g08-bbc-wormswalk]]",
        "## Abertawe a’r môr",
        "Pan symudodd y teulu i Abertawe, aeth Edgar i Ysgol Fechgyn St Helen hyd nes oedd yn dair ar ddeg. Yna aeth i "
        "weithio, am gyfnod byr yng Ngwesty’r Castell ac yn swyddfa bost Abertawe.[[cite:f11c-dwb-edgar]] Ond roedd mab "
        "morwr eisiau mwy nag y gallai gwesty a swyddfa ddidoli ei roi iddo. Yn 1891, yn bymtheg oed, rhedodd ymaith i "
        "ymuno â’r Llynges Frenhinol, a daeth y môr yn fywyd iddo.[[cite:f11c-dwb-edgar]]",
        "Rhoddodd y llynges i fachgen o Ŵyr, yng ngeiriau ei gofiannydd Isobel Williams, ‘gyfle gwych i weld mwy o’r byd "
        "na De Cymru’. O fewn tua phum mlynedd roedd wedi codi o forwr i swyddog mân, wedi’i hyfforddi mewn gynnau a "
        "thorpidos, a’i long olaf cyn yr Antarctig oedd HMS Majestic, llong flaen Llynges y Sianel a’r "
        "Iwerydd.[[cite:f11c-hek-edgar]]",
        "## Cartref yn Portsmouth",
        "Rhwng ei ddwy daith fawr tua’r de, gwnaeth Edgar Evans gartref. Ar y gyntaf, yn 1903, roedd wedi dringo "
        "Rhewlif Ferrar gyda Scott a William Lashly i bron 9,000 troedfedd, ar y daith hir gyntaf i’r llwyfandir pegynol, a "
        "chyrraedd man dri chan milltir o’r gwersyll.[[cite:f11c-hek-edgar]] Wedi taith y Discovery priododd Lois Beynon o "
        "Rosili, nith ei fam, yn 1904, a gwnaethant eu cartref yn Portsmouth, cartref y llynges.[[cite:f11c-dwb-edgar]] Yno "
        "hyfforddodd a chymhwyso’n hyfforddwr gynnau, ac yno y ganwyd eu tri phlentyn, "
        "Muriel, Ralph a Norman.[[cite:f11c-dwb-edgar]]",
        "Ond ni setlodd i fywyd tawel. Roedd yn dal yn swyddog mân dosbarth cyntaf ac yn awyddus am antur, a phan "
        "wahoddodd Scott ef yn 1910 i ymuno â thaith y Terra Nova, cytunodd y llynges iddo gael mynd.[[cite:f11c-dwb-edgar]] "
        "Mae Portsmouth wedi cadw ei enw: yn y 1960au enwodd y Llynges Frenhinol Adeilad Edgar Evans yno, y cyntaf o’i "
        "hadeiladau i’w enwi ar ôl rhywun nad oedd yn llyngesydd.[[cite:f11c-hek-edgar]]",
        "## Taith Caerdydd",
        "Rhoddodd Cymru ei phorthladd cychwyn i daith olaf Scott. Hwyliodd y Terra Nova o ddociau Caerdydd ym mis Mehefin "
        "1910, a chodwyd llawer o’r gefnogaeth yr oedd ei hangen arni gan fusnesau’r ddinas.[[cite:f11c-dwb-edgar]] Wedi "
        "aros yn Seland Newydd hwyliodd y llong tua’r de am yr Antarctig ym mis Tachwedd 1910, ac yn gynnar yn 1911 "
        "sefydlwyd y gwersyll ar lan y cyfandir rhewllyd.[[cite:f11c-dwb-edgar]]",
        "Ni ddaeth Edgar Evans fyth adref, ac ni chafwyd ei gorff erioed. Rhoddodd Pwyllgor yr Arglwydd Faer £1,500 i’w "
        "wraig a’i blant, a’r Morlys bensiwn o £48 y flwyddyn.[[cite:f11c-dwb-edgar]] Mae Cymru wedi dal ati i’w anrhydeddu: "
        "ym mis Medi 2014 dadorchuddiwyd plac er cof amdano yn Abertawe, y dref lle y tyfodd ac yr aeth i’r môr ohoni "
        "gyntaf.[[cite:f11c-dwb-edgar]] Mae ei enw wedi teithio ymhell. Dangosodd y ffilm Scott of the Antarctic, yn "
        "1948, ef yn un o ddynion pwysig y daith; yn 1986 cariodd taith Footsteps of Scott ei fedal begynol a’i chlasb i "
        "Begwn y De ei hun; ac mae ganddo ei le yn yr Oxford Companion to the Literature of Wales.[[cite:f11c-hek-edgar]] "
        "O’r bwthyn uwchben Bae Rhosili i droed Rhewlif Beardmore, mab i Ŵyr ydoedd ar hyd "
        "ei oes.",
    ],
)

# ---------------------------------------------------------------- sources: Tudful
_c("f11c-lewis-merthyr", ("Lewis 1849", "Lewis 1849"), "Merthyr-Tydvil (Merthyr-Tudfyl)", _LEWIS,
   ("The parish had 34,977 people; the name comes from Tydvil, or Tudvyl, daughter of Brychan, prince of Brycheiniog in "
    "the fifth century, who late in life retired with part of his family to this neighbourhood and was attacked by a "
    "party of Saxons and Irish Picts, who killed him with his son Rhun Dremrudd and his daughter Tydfil; a church was "
    "soon raised near the place in honour of Tydfil, and the rude building was called Merthyr Tydvil; until the middle "
    "of the last century it remained an obscure village, noted in the Welsh annals only for Morlais Castle, built by "
    "Gilbert, lord of Glamorgan; in the reign of Henry I the fortress is said to have been held by Ivor Bach, a native "
    "lord of Upper Senghenydd, who took Robert, earl of Gloucester, and his lady from Cardiff Castle and held them until "
    "they agreed to keep the ancient customs of the country and restore the laws of Hywel Dda; the church of St Tydfil, "
    "entirely rebuilt of late years, is a spacious building in the later English style with a high tower, with 344 "
    "added sittings; in 1846 a new church of St David was begun at Merthyr.",
    "Roedd 34,977 o bobl yn y plwyf; daw’r enw o Dudful, merch Brychan, tywysog Brycheiniog yn y bumed ganrif, a "
    "ymneilltuodd yn hwyr yn ei oes gyda rhan o’i deulu i’r gymdogaeth hon ac yr ymosododd mintai o Saeson a Phictiaid "
    "Gwyddelig arno, gan ei ladd ef a’i fab Rhun Dremrudd a’i ferch Tudful; codwyd eglwys yn fuan ger y fan er anrhydedd "
    "i Dudful, a galwyd yr adeilad garw yn Ferthyr Tudful; hyd ganol y ganrif ddiwethaf pentref di-nod ydoedd, a nodir "
    "yn yr annalau Cymreig am Gastell Morlais yn unig, a godwyd gan Gilbert, arglwydd Morgannwg; yn nheyrnasiad Harri I "
    "dywedir i Ifor Bach, arglwydd brodorol Senghennydd Uchaf, ddal y gaer, ac iddo gipio Robert, iarll Caerloyw, a’i "
    "wraig o Gastell Caerdydd a’u cadw nes iddynt gytuno i gadw hen arferion y wlad ac adfer cyfreithiau Hywel Dda; mae "
    "eglwys Sant Tudful, a ailgodwyd yn llwyr yn ddiweddar, yn adeilad eang yn y dull Seisnig diweddarach â thŵr uchel, "
    "a 344 o seddau ychwanegol; yn 1846 dechreuwyd eglwys newydd Dewi Sant ym Merthyr."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp196-213")
_c("f11c-cadw-sttydfil", ("Cadw", "Cadw"), "St Tydfil’s Church, Merthyr Tydfil (11449)", _CADW,
   ("On the site of the martyrdom of St Tydfil in the fifth century AD; the entire church rebuilt 1895–1901 to designs "
    "by J. L. Pearson of London, keeping the 18th-century lower storeys of the tower; closed for worship in 1968; "
    "Burgundian Romanesque style, with apsidal chancel, aisled nave, transept chapels and tall west tower; furnishings "
    "include a medieval octagonal font under the tower, Pearson’s round panelled pulpit, a pelican lectern and good "
    "neo-classical wall monuments from the earlier church; against the north wall a pair of early Christian carved "
    "stones, one the famous ring-cross incised pillar stone of ARTBEU, the other the ANNICIUS stone.",
    "Ar safle merthyrdod Santes Tudful yn y bumed ganrif OC; ailgodwyd yr eglwys gyfan 1895–1901 i gynlluniau J. L. "
    "Pearson o Lundain, gan gadw lloriau isaf y tŵr o’r 18fed ganrif; caewyd i addoli yn 1968; arddull Romanésg "
    "Bwrgwyn, â changell apsidaidd, corff ag eiliau, capeli croes a thŵr gorllewinol uchel; ymhlith y dodrefn mae "
    "bedyddfaen wythonglog canoloesol dan y tŵr, pulpud crwn paneliog Pearson, darllenfa pelican a chofebion mur "
    "neo-glasurol da o’r eglwys gynt; yn erbyn y mur gogleddol mae pâr o gerrig Cristnogol cynnar cerfiedig, un yn "
    "garreg biler enwog ARTBEU â’i chroes mewn cylch, a’r llall yn garreg ANNICIUS."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11449")

ADD["person:tudful"] = dict(
    en=[
        "## The Account in Lewis",
        "The hope of finding her grave shows how dear Tudful was to the valleys, and every age has told her story in "
        "its own words. When Samuel Lewis came to write of Merthyr Tydfil in 1849, he began with her. The town, he "
        "wrote, takes its name from Tudful, daughter of Brychan, prince of Brycheiniog in the fifth century.[[cite:f11c-lewis-merthyr]]",
        "In the account he gave, Brychan, near the end of his life, came with part of his family to live in this "
        "valley. A raiding party of Saxons and Irish Picts fell upon them and killed Brychan, his son Rhun Dremrudd and "
        "his daughter Tudful. Soon afterwards a church was raised near the place where they fell, in honour of the "
        "murdered Tudful, and the rough building was called Merthyr Tudful.[[cite:f11c-lewis-merthyr]] Her family is "
        "remembered across the land: Thomas Morgan noted that Brecon itself was named after Brychan, as Merthyr was "
        "named after his daughter.[[cite:g09-morgan-placenames]]",
        "## Merthyr Before the Iron",
        "For more than a thousand years the place that bore her name stayed small. Until the middle of the 1700s, "
        "Lewis wrote, Merthyr was an obscure village, and the old Welsh annals spoke of it only for Morlais Castle, "
        "built on the hill above by Gilbert de Clare, lord of Glamorgan.[[cite:f11c-lewis-merthyr]]",
        "Yet the valley had its own heroes. In the reign of Henry I, Lewis tells, the stronghold there was said to have "
        "been held by Ifor Bach, a Welsh lord of Upper Senghenydd, who came down on Cardiff Castle, took Robert, earl of "
        "Gloucester, and his lady, and kept them until they agreed to keep the ancient customs of the country and "
        "restore the laws of Hywel Dda.[[cite:f11c-lewis-merthyr]]",
        "## St Tydfil’s Church",
        "Her church has been rebuilt more than once on the same ground. In Lewis’s day it had lately been rebuilt "
        "entirely, a spacious church with a high tower, and so many people now came that 344 more seats had been "
        "added.[[cite:f11c-lewis-merthyr]] Fifty years later the town built again. Between 1895 and 1901 the whole church "
        "was rebuilt to the designs of J. L. Pearson of London, in the round-arched style of Burgundy, keeping only the "
        "lower stages of the Georgian tower.[[cite:f11c-cadw-sttydfil]]",
        "Cadw records the church as standing on the site of Tudful’s martyrdom. Inside it keeps a medieval octagonal "
        "font beneath the tower, and against the north wall stand two carved stones of the early Christian centuries, "
        "the famous pillar stone of Artbeu with its ring-cross and the stone of Annicius, witnesses from the first ages "
        "of the faith in her valley.[[cite:f11c-cadw-sttydfil]]",
        "Pearson gave her church a rounded apse at the east end, an aisled nave, chapels in the arms of the cross and a "
        "tall tower at the west. He designed its round panelled pulpit too, and beside it stand a pelican lectern and "
        "fine wall monuments of the classical age, carried over from the older church that Samuel Lewis had known.[[cite:f11c-cadw-sttydfil]]",
        "## The Town of Iron",
        "Then iron changed everything. Dowlais, at the head of the valley, became the largest ironworks in the world, "
        "and in 1821 it made the rails for the Stockton and Darlington Railway.[[cite:cadw-dowlais]] By 1845 the Dowlais "
        "works had eighteen furnaces and 7,300 workers, and made about 89,000 tons of iron a year.[[cite:graces-dowlais]] "
        "The people needed more churches as well as more seats: in 1846 a new church of St David was begun in the "
        "town.[[cite:f11c-lewis-merthyr]] By 1841 the parish of "
        "Merthyr Tydfil held 34,977 people.[[cite:f11c-lewis-merthyr]] The furnaces, the chapels and the crowded streets "
        "all grew round the little church of a daughter of Brychan, and the greatest town of industrial Wales still "
        "carries her name.",
    ],
    cy=[
        "## Hanes Lewis",
        "Mae’r gobaith o gael hyd i’w bedd yn dangos mor annwyl oedd Tudful i’r cymoedd, ac mae pob oes wedi adrodd ei "
        "hanes yn ei geiriau ei hun. Pan ddaeth Samuel Lewis i ysgrifennu am Ferthyr Tudful yn 1849, gyda hi y dechreuodd. "
        "Mae’r dref, meddai, yn cymryd ei henw oddi wrth Dudful, merch Brychan, tywysog Brycheiniog yn y bumed "
        "ganrif.[[cite:f11c-lewis-merthyr]]",
        "Yn yr hanes a roddodd, daeth Brychan, tua diwedd ei oes, gyda rhan o’i deulu i fyw yn y cwm hwn. Ymosododd "
        "mintai o Saeson a Phictiaid Gwyddelig arnynt a lladd Brychan, ei fab Rhun Dremrudd a’i ferch Tudful. Yn fuan "
        "wedyn codwyd eglwys ger y fan lle syrthiasant, er anrhydedd i Dudful a laddwyd, a galwyd yr adeilad garw’n Ferthyr "
        "Tudful.[[cite:f11c-lewis-merthyr]] Cofir ei theulu ar draws y wlad: nododd Thomas Morgan fod Aberhonddu ei hun, "
        "Brecon yn Saesneg, wedi’i enwi ar ôl Brychan, fel yr enwyd Merthyr ar ôl ei ferch.[[cite:g09-morgan-placenames]]",
        "## Merthyr cyn yr haearn",
        "Am dros fil o flynyddoedd arhosodd y lle a ddygai ei henw’n fach. Hyd ganol y 1700au, meddai Lewis, pentref "
        "di-nod oedd Merthyr, ac ni soniai’r hen annalau Cymreig amdano ond am Gastell Morlais, a godwyd ar y bryn uwchben "
        "gan Gilbert de Clare, arglwydd Morgannwg.[[cite:f11c-lewis-merthyr]]",
        "Ac eto roedd gan y cwm ei arwyr ei hun. Yn nheyrnasiad Harri I, medd Lewis, dywedid mai Ifor Bach, arglwydd "
        "Cymreig Senghennydd Uchaf, a ddaliai’r gaer yno, ac iddo ddisgyn ar Gastell Caerdydd, cipio Robert, iarll "
        "Caerloyw, a’i wraig, a’u cadw nes iddynt gytuno i gadw hen arferion y wlad ac adfer cyfreithiau Hywel "
        "Dda.[[cite:f11c-lewis-merthyr]]",
        "## Eglwys Sant Tudful",
        "Ailgodwyd ei heglwys fwy nag unwaith ar yr un tir. Yn nyddiau Lewis roedd wedi’i hailgodi’n llwyr yn ddiweddar, "
        "eglwys eang â thŵr uchel, a deuai cymaint o bobl erbyn hynny nes ychwanegu 344 o seddau.[[cite:f11c-lewis-merthyr]] "
        "Hanner can mlynedd yn ddiweddarach adeiladodd y dref eto. Rhwng 1895 ac 1901 ailgodwyd yr eglwys gyfan i gynlluniau "
        "J. L. Pearson o Lundain, yn null bwa crwn Bwrgwyn, gan gadw dim ond lloriau isaf y tŵr Sioraidd.[[cite:f11c-cadw-sttydfil]]",
        "Mae Cadw yn cofnodi bod yr eglwys yn sefyll ar safle merthyrdod Tudful. Y tu mewn mae’n cadw bedyddfaen "
        "wythonglog canoloesol dan y tŵr, ac yn erbyn y mur gogleddol saif dwy garreg gerfiedig o’r canrifoedd Cristnogol "
        "cynnar, carreg biler enwog Artbeu â’i chroes mewn cylch a charreg Annicius, tystion o oesoedd cyntaf y ffydd yn ei "
        "chwm.[[cite:f11c-cadw-sttydfil]]",
        "Rhoddodd Pearson gromen gron i’w heglwys yn y pen dwyreiniol, corff ag eiliau, capeli ym mreichiau’r groes a thŵr "
        "uchel yn y gorllewin. Ef a gynlluniodd ei phulpud crwn paneliog hefyd, ac wrth ei ymyl saif darllenfa pelican a "
        "chofebion mur cain o’r oes glasurol, a ddygwyd o’r eglwys hŷn a adwaenai Samuel Lewis.[[cite:f11c-cadw-sttydfil]]",
        "## Tref yr haearn",
        "Yna newidiodd haearn bopeth. Daeth Dowlais, ym mhen y cwm, yn waith haearn mwyaf y byd, ac yn 1821 gwnaeth y "
        "cledrau ar gyfer Rheilffordd Stockton a Darlington.[[cite:cadw-dowlais]] Erbyn 1845 roedd gan waith Dowlais "
        "ddeunaw ffwrnais a 7,300 o weithwyr, a gwnâi tua 89,000 tunnell o haearn y flwyddyn.[[cite:graces-dowlais]] Roedd "
        "ar y bobl angen rhagor o eglwysi yn ogystal â rhagor o seddau: yn 1846 dechreuwyd eglwys newydd Dewi Sant yn y "
        "dref.[[cite:f11c-lewis-merthyr]] Erbyn 1841 roedd 34,977 o bobl ym mhlwyf "
        "Merthyr Tudful.[[cite:f11c-lewis-merthyr]] Tyfodd y ffwrneisi, y capeli a’r strydoedd llawn i gyd o amgylch eglwys "
        "fach un o ferched Brychan, ac mae tref fwyaf Cymru ddiwydiannol yn dal i ddwyn ei henw.",
    ],
)

# ---------------------------------------------------------------- sources: Cennydd
_c("f11c-lewis-llangennith", ("Lewis 1849", "Lewis 1849"), "Llangennith (Llan-Genydd)", _LEWIS,
   ("Llangennith, with 436 people, takes its name from the dedication of its church to St Cenydd, in whose honour a "
    "priory was also founded, according to Bishop Tanner, by Roger de Beaumont, earl of Warwick; the priory, of which "
    "the parish church was most probably the chapel, was annexed to the abbey of St Taurinus at Évreux in Normandy, "
    "seized as an alien priory under Henry V, and granted in 1441 to the Warden and Fellows of All Souls College, "
    "Oxford; old deeds mention ‘East Town’, ‘West Town’ and ‘Prior’s Town’; the village lies at the south-west foot of "
    "Llanmadoc hill, with a view over the Burry, which gives its name to the estuary of the Loughor; the church, a "
    "spacious building, keeps signs of its old importance as part of the priory; the glebe-house is supposed to stand "
    "on the site of St Cenydd’s abode and is still called the College; on Holmes island are the remains of an old "
    "chapel that belonged to the church.",
    "Mae Llangynydd, â 436 o bobl, yn cymryd ei enw o gysegru ei eglwys i Sant Cennydd, ac er ei anrhydedd ef "
    "sefydlwyd priordy hefyd, yn ôl yr Esgob Tanner, gan Roger de Beaumont, iarll Warwick; atodwyd y priordy, y mae’n "
    "debyg mai eglwys y plwyf oedd ei gapel, i abaty Sant Taurin yn Évreux yn Normandi, fe’i cipiwyd fel priordy estron "
    "dan Harri V, a’i roi yn 1441 i Warden a Chymrodyr Coleg All Souls, Rhydychen; mae hen weithredoedd yn sôn am ‘East "
    "Town’, ‘West Town’ a ‘Prior’s Town’; saif y pentref wrth droed de-orllewinol bryn Llanmadog, â golygfa dros y "
    "Burry, sy’n rhoi ei enw i aber Llwchwr; mae’r eglwys, adeilad eang, yn cadw arwyddion o’i hen bwysigrwydd fel rhan "
    "o’r priordy; tybir bod tŷ’r llan ar safle preswylfa Sant Cennydd, a gelwir ef o hyd yn y Coleg; ar ynys Holmes mae "
    "olion hen gapel a berthynai i’r eglwys."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp36-47")
_c("f11c-ggat-burryholms", ("Heneb (GGAT)", "Heneb (GGAT)"), "Historic Landscape Characterisation: Gower 006, Burry Holms and the Tors",
   ("Glamorgan-Gwent Archaeological Trust, for Cadw", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, i Cadw"),
   ("Burry Holms has evidence of occupation from the Mesolithic, including a flint assemblage; a Bronze Age midden and "
    "cairn; an Iron Age promontory fort on the west of the island, with a rampart about 100 m long; on the east side a "
    "medieval hermitage and church settlement; Henry, earl of Warwick, lord of Swansea and Gower, granted Burry Holms "
    "with other properties in north-west Gower to the abbey of St Taurin at Évreux between 1095 and 1115; the site was "
    "known as ‘the church of the isle’ or ‘the hermitage of St Kenydd-atte-Holme’; excavations in the mid-1960s found "
    "evidence of a pre-Norman settlement, though the main surviving structures, a church, dwellings, a hall and a "
    "possible schoolroom, date from the 12th to the 14th century, and second-century Roman grey pottery was found.",
    "Mae tystiolaeth ar Burry Holms o fyw yno o’r Oes Fesolithig, gan gynnwys casgliad o fflintiau; tomen a charnedd o’r "
    "Oes Efydd; caer bentir o Oes yr Haearn ar orllewin yr ynys, â rhagfur tua 100 m o hyd; ar yr ochr ddwyreiniol "
    "meudwyfa ac anheddiad eglwysig canoloesol; rhoddodd Harri, iarll Warwick, arglwydd Abertawe a Gŵyr, Burry Holms "
    "gydag eiddo arall yng ngogledd-orllewin Gŵyr i abaty Sant Taurin yn Évreux rhwng 1095 a 1115; gelwid y safle’n "
    "‘eglwys yr ynys’ neu ‘feudwyfa Sant Kenydd-atte-Holme’; cafodd cloddiadau ganol y 1960au dystiolaeth o anheddiad "
    "cyn y Normaniaid, er bod y prif adeiladau sy’n goroesi, eglwys, anheddau, neuadd ac ystafell ysgol bosibl, o’r "
    "12fed i’r 14eg ganrif, a chafwyd crochenwaith llwyd Rhufeinig o’r ail ganrif."),
   "https://heneb.org.uk/archive/ggat/cadw/historic_landscape/gower/english/Gower_006.htm")

ADD["person:cennydd"] = dict(
    en=[
        "## The Priory of Llangennith",
        "His name travelled to Brittany, but it was in Gower that Cennydd’s memory took root most deeply, in the "
        "village that bears his name. In 1849 Samuel Lewis wrote that Llangennith takes its name from the dedication of "
        "its church to St Cenydd, and that a priory was founded there in his honour, by Roger de Beaumont, earl of "
        "Warwick, as Bishop Tanner believed.[[cite:f11c-lewis-llangennith]]",
        "The priory was given to the abbey of St Taurin at Évreux in Normandy, and the parish church was most likely "
        "its chapel. Seized by the Crown as an alien priory under Henry V, it was granted in 1441 to All Souls College, "
        "Oxford. Old deeds spoke of an East Town, a West Town and a Prior’s Town, as if the place had once been much "
        "bigger than it is now.[[cite:f11c-lewis-llangennith]] The spacious church still kept the marks of its old "
        "importance, and the vicar’s house was believed to stand on the very spot where Cennydd had lived. It was still "
        "called the College.[[cite:f11c-lewis-llangennith]]",
        "That church is the largest in Gower, built in the late eleventh and early twelfth centuries on the site of "
        "the first church of the sixth century, and the round line of the first llan can still be traced in the "
        "churchyard. Since 2008 St Cenydd’s Stone, a carved cross base of the ninth century, has stood in a niche in "
        "the chancel arch, and the east window, made in 1945, shows the saint beside Christ and St David.[[cite:g62-gowerma-llangennith]] "
        "The village itself lies at the south-west foot of Llanmadoc hill, looking out over the Burry.[[cite:f11c-lewis-llangennith]]",
        "## The Hermitage on Burry Holms",
        "Off the shore, at the northern end of Rhossili Bay, lies the tidal island where Cennydd’s hermitage is "
        "remembered. Burry Holms has been used by people since the Middle Stone Age, when hunters left their flints "
        "there. In the Bronze Age people raised a cairn on it and left a midden of their waste, and in the Iron Age "
        "a promontory fort was made on its western side, cut off by a rampart about a hundred metres "
        "long.[[cite:f11c-ggat-burryholms]]",
        "On the eastern side stood the church of the isle. Between 1095 and 1115 Henry, earl of Warwick, lord of "
        "Swansea and Gower, gave Burry Holms and other lands of north-west Gower to the abbey of St Taurin, and the site "
        "was known as the church of the isle, or the hermitage of St Kenydd atte Holme.[[cite:f11c-ggat-burryholms]] "
        "When it was dug in the 1960s, the archaeologists found signs of a settlement older than the Normans, beneath "
        "a church, dwellings, a hall and perhaps a schoolroom of the twelfth to fourteenth centuries, and even grey "
        "pottery of the Roman second century.[[cite:f11c-ggat-burryholms]] Lewis knew it too: on Holmes island, he wrote, "
        "were the remains of an old chapel that had belonged to the church of Llangennith.[[cite:f11c-lewis-llangennith]]",
        "## The Land That Morgan Gave",
        "The old Life of Cennydd remembers how the hermit was given a home for ever. Morgan, prince of Glamorgan, "
        "granted him land to be his in perpetuity, and there he lived out his life in prayer.[[cite:g62-lbs-cenydd]] The "
        "Life gives the day of his death as 1 August, while the village keeps its own Mabsant at midsummer.[[cite:g62-lbs-cenydd,g62-gowerma-llangennith]]",
        "From his church the view runs out over the Burry, the little river that gives its name to the broad estuary of "
        "the Llwchwr, and across the water lies Loughor, the place of his birth in the old story.[[cite:f11c-lewis-llangennith,g62-lbs-cenydd]] "
        "So the life of the hermit saint of Gower is held between two shores of one estuary: born at Aber Llychwr, "
        "carried by the tide, and remembered for fourteen centuries in the village that still hoists its gull for him "
        "every July.",
    ],
    cy=[
        "## Priordy Llangynydd",
        "Teithiodd ei enw i Lydaw, ond ym Mhenrhyn Gŵyr y gwreiddiodd cof Cennydd ddyfnaf, yn y pentref sy’n dwyn ei enw. "
        "Yn 1849 ysgrifennodd Samuel Lewis fod Llangynydd yn cymryd ei enw o gysegru ei eglwys i Sant Cennydd, a bod priordy "
        "wedi’i sefydlu yno er ei anrhydedd, gan Roger de Beaumont, iarll Warwick, fel y credai’r Esgob "
        "Tanner.[[cite:f11c-lewis-llangennith]]",
        "Rhoddwyd y priordy i abaty Sant Taurin yn Évreux yn Normandi, ac mae’n debyg mai eglwys y plwyf oedd ei gapel. "
        "Cipiwyd ef gan y Goron fel priordy estron dan Harri V, a’i roi yn 1441 i Goleg All Souls, Rhydychen. Soniai hen "
        "weithredoedd am East Town, West Town a Prior’s Town, fel petai’r lle unwaith yn llawer mwy nag ydyw "
        "heddiw.[[cite:f11c-lewis-llangennith]] Cadwai’r eglwys eang olion ei hen bwysigrwydd o hyd, a chredid bod tŷ’r "
        "ficer yn sefyll ar yr union fan lle bu Cennydd yn byw. Fe’i gelwid o hyd yn y Coleg.[[cite:f11c-lewis-llangennith]]",
        "Yr eglwys honno yw’r fwyaf yng Ngŵyr, a godwyd ddiwedd yr unfed ganrif ar ddeg a dechrau’r ddeuddegfed ar safle’r "
        "eglwys gyntaf o’r chweched ganrif, a gellir olrhain llinell gron y llan gyntaf yn y fynwent o hyd. Ers 2008 saif "
        "Carreg Sant Cenydd, sylfaen croes gerfiedig o’r nawfed ganrif, mewn cilfach ym mwa’r gangell, ac mae’r ffenestr "
        "ddwyreiniol, a wnaed yn 1945, yn dangos y sant wrth ochr Crist a Dewi Sant.[[cite:g62-gowerma-llangennith]] Saif y "
        "pentref ei hun wrth droed de-orllewinol bryn Llanmadog, yn edrych allan dros y Burry.[[cite:f11c-lewis-llangennith]]",
        "## Y feudwyfa ar Burry Holms",
        "Oddi ar y lan, ym mhen gogleddol Bae Rhosili, gorwedd yr ynys lanw lle cofir meudwyfa Cennydd. Bu pobl yn "
        "defnyddio Burry Holms ers Oes Ganol y Cerrig, pan adawodd helwyr eu fflintiau yno. Yn yr Oes Efydd cododd pobl garnedd arni a "
        "gadael tomen o’u gwastraff, ac yn Oes yr Haearn gwnaed caer bentir ar ei hochr orllewinol, wedi’i thorri i ffwrdd "
        "gan ragfur tua chan metr o hyd.[[cite:f11c-ggat-burryholms]]",
        "Ar yr ochr ddwyreiniol safai eglwys yr ynys. Rhwng 1095 a 1115 rhoddodd Harri, iarll Warwick, arglwydd Abertawe a "
        "Gŵyr, Burry Holms a thiroedd eraill yng ngogledd-orllewin Gŵyr i abaty Sant Taurin, a gelwid y safle’n eglwys yr "
        "ynys, neu feudwyfa Sant Kenydd atte Holme.[[cite:f11c-ggat-burryholms]] Pan gloddiwyd yno yn y 1960au, cafodd yr "
        "archaeolegwyr arwyddion o anheddiad hŷn na’r Normaniaid, dan eglwys, anheddau, neuadd ac efallai ystafell ysgol o’r "
        "ddeuddegfed i’r bedwaredd ganrif ar ddeg, a hyd yn oed grochenwaith llwyd o’r ail ganrif Rufeinig.[[cite:f11c-ggat-burryholms]] "
        "Gwyddai Lewis amdani hefyd: ar ynys Holmes, meddai, roedd olion hen gapel a berthynai i eglwys "
        "Llangynydd.[[cite:f11c-lewis-llangennith]]",
        "## Y tir a roddodd Morgan",
        "Mae hen Fuchedd Cennydd yn cofio sut y cafodd y meudwy gartref am byth. Rhoddodd Morgan, tywysog Morgannwg, dir "
        "iddo i fod yn eiddo iddo dros byth, ac yno y treuliodd weddill ei oes mewn gweddi.[[cite:g62-lbs-cenydd]] Mae’r "
        "Fuchedd yn rhoi 1 Awst yn ddydd ei farw, tra bo’r pentref yn cadw ei Fabsant ei hun ganol "
        "haf.[[cite:g62-lbs-cenydd,g62-gowerma-llangennith]]",
        "O’i eglwys mae’r olygfa’n ymestyn dros y Burry, yr afon fach sy’n rhoi ei henw i aber llydan Llwchwr, a thros y dŵr "
        "gorwedd Casllwchwr, man ei eni yn yr hen hanes.[[cite:f11c-lewis-llangennith,g62-lbs-cenydd]] Felly mae bywyd sant "
        "meudwyaidd Gŵyr wedi’i ddal rhwng dwy lan un aber: wedi’i eni yn Aber Llychwr, wedi’i gario gan y llanw, ac wedi’i "
        "gofio am bedair canrif ar ddeg yn y pentref sy’n dal i godi ei wylan iddo bob mis Gorffennaf.",
    ],
)

# ---------------------------------------------------------------- sources: Pontrhydyfen
_c("f11c-cadw-bontfawr", ("Cadw", "Cadw"), "Bont Fawr Aqueduct, Pontrhydyfen (22890)", _CADW,
   ("Built 1824–7 by the ironmaster John Reynolds to supply waterwheels at the Oakwood Ironworks; the furnaces were "
    "sold about 1840 to the Governor and Company of Copper Miners, after which the aqueduct seems no longer to have "
    "supplied water to the works; small boats are said to have used it, and after 1841 a railway was laid across the "
    "deck, which later carried a minor road, now a public footpath; a large four-bay aqueduct of rubble stone with "
    "elliptical arches on wider tapering piers; listed grade II* as one of the few surviving structures of water power in "
    "the iron industry of the region and ‘among the finest surviving works of civil engineering in early C19 Wales’; "
    "also a scheduled ancient monument.",
    "Codwyd 1824–7 gan y meistr haearn John Reynolds i gyflenwi olwynion dŵr Gwaith Haearn Oakwood; gwerthwyd y "
    "ffwrneisi tua 1840 i Lywodraethwr a Chwmni’r Mwynwyr Copr, ac wedi hynny mae’n debyg na chyflenwai’r draphont "
    "ddŵr i’r gwaith mwyach; dywedir i gychod bach ei defnyddio, ac wedi 1841 gosodwyd rheilffordd ar draws y dec, a "
    "gariodd ffordd fach yn ddiweddarach, sydd bellach yn llwybr cyhoeddus; traphont ddŵr fawr bedwar bwa o gerrig rwbel "
    "â bwâu hirgrwn ar bileri meinhaol lletach; rhestredig gradd II* fel un o’r ychydig adeiladau sy’n goroesi o bŵer "
    "dŵr yn niwydiant haearn y rhanbarth ac ‘ymhlith y gweithiau peirianneg sifil gorau sydd wedi goroesi yng Nghymru "
    "ddechrau’r 19eg ganrif’; heneb gofrestredig hefyd."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=22890")
_c("f11c-lewis-cwmavon", ("Lewis 1849", "Lewis 1849"), "Cwmavon; Michaelston-super-Avon", _LEWIS,
   ("Cwmavon, mainly in Michaelston-super-Avon, had about 6,000 people; its iron, tin and copper works belonged to the "
    "Governor and Company of the Copper-miners of England, incorporated in 1691; after blackband ironstone was found "
    "about 1843 the iron trade grew greatly; in 1845 the company raised 134,556 tons of coal; the works covered 4,000 "
    "acres and could support 10,000 people, making bar-iron, tinplates, fine copper and chemicals; the copper works were "
    "1,200 feet long, their flues joining in one stone culvert about 1,500 feet long carrying the smoke to the top of "
    "the Foel mountain; some eighty miles of tramroad underground and thirty above, with three locomotives carrying "
    "goods to Port Talbot, three miles away, for shipment. Michaelston-super-Avon, with 2,531 people, takes its name from "
    "its church of St Michael on the Afan; its village, once a few scattered cottages, had been transformed by the "
    "works, with many houses built for the workmen; a fossil trunk of what was thought an extinct palm or tree-fern had "
    "been dug up there.",
    "Roedd tua 6,000 o bobl yng Nghwmafan, yn bennaf ym mhlwyf Llanfihangel Ynys Afan; perthynai ei weithfeydd haearn, "
    "tun a chopr i Lywodraethwr a Chwmni Mwynwyr Copr Lloegr, a gorfforwyd yn 1691; wedi darganfod mwyn haearn "
    "blackband tua 1843 tyfodd y fasnach haearn yn fawr; yn 1845 cododd y cwmni 134,556 tunnell o lo; ymestynnai’r "
    "gweithfeydd dros 4,000 erw a gallent gynnal 10,000 o bobl, gan wneud barrau haearn, tunplat, copr pur a "
    "chemegion; roedd y gwaith copr yn 1,200 troedfedd o hyd, a’i ffliwiau’n uno mewn un ceuffos garreg tua 1,500 "
    "troedfedd o hyd a gariai’r mwg i ben mynydd y Foel; tua phedwar ugain milltir o dramffordd dan ddaear a deg ar "
    "hugain uwchben, â thair injan yn cario nwyddau i Bort Talbot, dair milltir i ffwrdd, i’w hallforio. Mae "
    "Llanfihangel Ynys Afan, â 2,531 o bobl, yn cymryd ei henw o’i heglwys Sant Mihangel ar Afan; roedd ei phentref, a "
    "fu unwaith yn ychydig fythynnod ar wasgar, wedi’i drawsnewid gan y gweithfeydd, â llawer o dai wedi’u codi i’r "
    "gweithwyr; codwyd yno foncyff ffosil o’r hyn a dybid yn balmwydden neu’n rhedynen goed ddiflanedig."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp273-276")
_c("f11c-dwb-emmanuel", ("DWB", "Y Bywgraffiadur"), "EMMANUEL, IVOR LEWIS (1927–2007), singer and actor",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Born at 3 Prince Street, Margam, on 7 November 1927; before he was a year old the family moved to Pontrhydyfen, "
    "the village where Richard Burton was born, and the two became friends; on leaving school he worked in the Port "
    "Talbot steelworks and in a coalmine; inspired by the records of Caruso on a wind-up gramophone, he won prizes in "
    "small eisteddfodau and joined the Port Talbot Amateur Operatic Society; before he was twenty-one he went to London, "
    "lodged briefly with Richard Burton, and joined the D’Oyly Carte Opera Company for a year; major roles in the West "
    "End in Oklahoma! and South Pacific in 1951 and The King and I in 1953; his regular appearances from 1958 in the "
    "weekly bilingual television show Land of Song, Gwlad y Gân, made by TWW in Cardiff for the ITV network, made him a "
    "national favourite; in the 1964 film Zulu, co-produced by his friend Stanley Baker, as Private Owen he led the "
    "soldiers in singing ‘Men of Harlech’.",
    "Ganwyd yn 3 Prince Street, Margam, ar 7 Tachwedd 1927; cyn ei fod yn flwydd symudodd y teulu i Bontrhydyfen, y "
    "pentref lle ganwyd Richard Burton, a daeth y ddau’n ffrindiau; wedi gadael yr ysgol gweithiodd yng ngwaith dur "
    "Port Talbot ac mewn pwll glo; wedi’i ysbrydoli gan recordiau Caruso ar gramoffon weindio, enillodd wobrau mewn "
    "eisteddfodau bach ac ymuno â Chymdeithas Operatig Amatur Port Talbot; cyn ei fod yn un ar hugain aeth i Lundain, "
    "lletya am ychydig gyda Richard Burton, ac ymuno â Chwmni Opera D’Oyly Carte am flwyddyn; prif rannau yn y West End "
    "yn Oklahoma! a South Pacific yn 1951 a The King and I yn 1953; gwnaeth ei ymddangosiadau cyson o 1958 yn y sioe "
    "deledu ddwyieithog wythnosol Land of Song, Gwlad y Gân, a wnaed gan TWW yng Nghaerdydd i rwydwaith ITV, ef yn "
    "ffefryn cenedlaethol; yn y ffilm Zulu yn 1964, a gyd-gynhyrchwyd gan ei ffrind Stanley Baker, fel y Preifat Owen "
    "arweiniodd y milwyr i ganu ‘Men of Harlech’."),
   "https://biography.wales/article/s10-EMMA-LEW-1927")
_c("f11c-nation-murals", ("Nation.Cymru", "Nation.Cymru"), "Giant mural of Zulu star appears in Welsh village",
   ("Nation.Cymru, 15 June 2026", "Nation.Cymru, 15 Mehefin 2026"),
   ("A giant mural of Ivor Emmanuel, painted by the artist Dave ‘Gnasher’ Nash, has been created on the side of The "
    "Colliers Arms in Pontrhydyfen, part-funded by the Pen y Cymoedd Wind Farm Community Fund, by the Burton Bont "
    "Festival group; in 2024, to mark a century since Richard Burton’s birth, a mural of Burton by the same artist was "
    "unveiled on the Miners Arms, where Burton’s father used to drink and where his parents met and married.",
    "Mae murlun anferth o Ivor Emmanuel, a baentiwyd gan yr artist Dave ‘Gnasher’ Nash, wedi’i greu ar ochr y Colliers "
    "Arms ym Mhontrhydyfen, wedi’i ariannu’n rhannol gan Gronfa Gymunedol Fferm Wynt Pen y Cymoedd, gan grŵp Gŵyl Burton "
    "Bont; yn 2024, i nodi canrif ers geni Richard Burton, dadorchuddiwyd murlun o Burton gan yr un artist ar y Miners "
    "Arms, lle byddai tad Burton yn yfed a lle cyfarfu ei rieni a phriodi."),
   "https://nation.cymru/culture/giant-mural-of-zulu-star-appears-in-welsh-village/")

ADD["town:town-pontrhydyfen"] = dict(
    en=[
        "## The Bridge After the Furnace",
        "The star on Hollywood Boulevard belongs to a village whose greatest landmark has had more than one life. "
        "The furnaces of Oakwood, for which John Reynolds built Y Bont Fawr, did not last long as an ironworks of their "
        "own. About 1840 they were sold to the Governor and Company of Copper Miners, and after that the great bridge "
        "seems no longer to have carried water to the works.[[cite:f11c-cadw-bontfawr]]",
        "Instead it found new work. Small boats are said to have used it, and after 1841 a railway was laid across its "
        "deck; later still it carried a road, and today it is a footpath.[[cite:f11c-cadw-bontfawr]] Its four great "
        "elliptical arches of rough stone stand on tapering piers, and Cadw counts it among the finest works of civil "
        "engineering left from the early nineteenth century in Wales, listed in the second highest grade and scheduled "
        "as an ancient monument.[[cite:f11c-cadw-bontfawr]]",
        "## The Copper Miners of the Afan",
        "The company that bought the Oakwood furnaces was one of the oldest in Britain. The Governor and Company of the "
        "Copper-miners of England had been incorporated in 1691, and in the 1840s its works at Cwmafan, just down the "
        "valley, were growing fast after blackband ironstone was found there about 1843.[[cite:f11c-lewis-cwmavon]] In "
        "1845 the company raised 134,556 tons of coal. Its works covered four thousand acres, enough to support ten "
        "thousand people, making bar iron, tinplate, fine copper and chemicals, and the smoke of its copper furnaces was "
        "carried in one great stone culvert some fifteen hundred feet long to the top of the Foel mountain.[[cite:f11c-lewis-cwmavon]]",
        "The parish of Michaelston-super-Avon, in which Pontrhydyfen lies, had been changed beyond knowing. Its village "
        "had once been a few scattered cottages, rarely visited by strangers, but by 1849 the parish held 2,531 people (from the census of 1841), "
        "and many houses had been built for the workmen. In its coal the miners even found the fossil trunk of an "
        "ancient tree, which was dug out and admired.[[cite:f11c-lewis-cwmavon]] It was into this world of copper and "
        "coal that the Jenkins family was born.[[cite:t3e-swansea-burton]]",
        "## Ivor Emmanuel",
        "Burton’s friend Ivor Emmanuel was born at Margam on 7 November 1927, but before he was a year old his family "
        "moved to Pontrhydyfen, and there the two boys became friends.[[cite:f11c-dwb-emmanuel]] After school Ivor worked "
        "in the Port Talbot steelworks and in a coalmine, but music had him from the start. He listened again and again "
        "to the records of Caruso on a wind-up gramophone, won prizes at small eisteddfodau and joined the Port Talbot "
        "Amateur Operatic Society.[[cite:f11c-dwb-emmanuel]]",
        "Before he was twenty-one he went to London, lodged for a while with Richard Burton, and joined the D’Oyly Carte "
        "Opera Company. He took leading parts in the West End in Oklahoma! and South Pacific in 1951 and The King and I "
        "in 1953, and from 1958 the weekly bilingual television show Land of Song, Gwlad y Gân, made in Cardiff, made "
        "him a favourite across Britain.[[cite:f11c-dwb-emmanuel]] In the film Zulu of 1964, made by his friend Stanley "
        "Baker, he played Private Owen, who answers the war chants by leading the soldiers in ‘Men of "
        "Harlech’.[[cite:f11c-dwb-emmanuel]]",
        "## Faces on the Walls",
        "The village has not forgotten its sons. In 2024, to mark a hundred years since Burton’s birth, a great mural "
        "of him by the artist Dave Nash was unveiled on the side of the Miners Arms, the inn where his parents met and "
        "married. In 2026 a second mural by the same artist, of Ivor Emmanuel, appeared on the Colliers Arms.[[cite:f11c-nation-murals]] "
        "Beneath the arches of Y Bont Fawr, the two friends from the Afan valley look down on the village that made "
        "them.",
    ],
    cy=[
        "## Y bont wedi’r ffwrnais",
        "Mae’r seren ar Hollywood Boulevard yn perthyn i bentref y bu i’w dirnod mwyaf fwy nag un bywyd. Ni pharhaodd "
        "ffwrneisi Oakwood, y cododd John Reynolds Y Bont Fawr ar eu cyfer, yn hir fel gwaith haearn ar eu pen eu hunain. "
        "Tua 1840 fe’u gwerthwyd i Lywodraethwr a Chwmni’r Mwynwyr Copr, ac wedi hynny mae’n ymddangos na chariai’r bont "
        "fawr ddŵr i’r gwaith mwyach.[[cite:f11c-cadw-bontfawr]]",
        "Yn hytrach cafodd waith newydd. Dywedir i gychod bach ei defnyddio, ac wedi 1841 gosodwyd rheilffordd ar draws ei "
        "dec; yn ddiweddarach eto cariodd ffordd, a heddiw llwybr troed ydyw.[[cite:f11c-cadw-bontfawr]] Saif ei phedwar bwa "
        "hirgrwn mawr o gerrig garw ar bileri meinhaol, ac mae Cadw yn ei chyfrif ymhlith y gweithiau peirianneg sifil gorau "
        "sydd ar ôl o ddechrau’r bedwaredd ganrif ar bymtheg yng Nghymru, wedi’i rhestru yn yr ail radd uchaf ac yn heneb "
        "gofrestredig.[[cite:f11c-cadw-bontfawr]]",
        "## Mwynwyr copr Afan",
        "Roedd y cwmni a brynodd ffwrneisi Oakwood yn un o’r hynaf ym Mhrydain. Corfforwyd Llywodraethwr a Chwmni Mwynwyr "
        "Copr Lloegr yn 1691, ac yn y 1840au roedd ei weithfeydd yng Nghwmafan, i lawr y cwm, yn tyfu’n gyflym wedi i fwyn "
        "haearn blackband gael ei ddarganfod yno tua 1843.[[cite:f11c-lewis-cwmavon]] Yn 1845 cododd y cwmni 134,556 tunnell o "
        "lo. Ymestynnai ei weithfeydd dros bedair mil o erwau, digon i gynnal deng mil o bobl, gan wneud barrau haearn, "
        "tunplat, copr pur a chemegion, a chariwyd mwg ei ffwrneisi copr mewn un geuffos garreg fawr tua mil a hanner o "
        "droedfeddi o hyd i ben mynydd y Foel.[[cite:f11c-lewis-cwmavon]]",
        "Roedd plwyf Llanfihangel Ynys Afan, lle mae Pontrhydyfen, wedi newid y tu hwnt i adnabod. Ychydig fythynnod ar "
        "wasgar fu ei bentref unwaith, nad ymwelai dieithriaid ag ef ond anaml, ond erbyn 1849 roedd 2,531 o bobl (yn ôl cyfrifiad 1841) yn y plwyf, "
        "a llawer o dai wedi’u codi i’r gweithwyr. Yn ei lo cafodd y glowyr hyd yn oed foncyff ffosil hen goeden, a’i godi "
        "a’i edmygu.[[cite:f11c-lewis-cwmavon]] I’r byd hwn o gopr a glo y ganwyd teulu Jenkins.[[cite:t3e-swansea-burton]]",
        "## Ivor Emmanuel",
        "Ganwyd ffrind Burton, Ivor Emmanuel, ym Margam ar 7 Tachwedd 1927, ond cyn ei fod yn flwydd symudodd ei deulu i "
        "Bontrhydyfen, ac yno daeth y ddau fachgen yn ffrindiau.[[cite:f11c-dwb-emmanuel]] Wedi’r ysgol gweithiodd Ivor yng "
        "ngwaith dur Port Talbot ac mewn pwll glo, ond roedd cerddoriaeth wedi gafael ynddo o’r dechrau. Gwrandawai dro ar "
        "ôl tro ar recordiau Caruso ar gramoffon weindio, enillodd wobrau mewn eisteddfodau bach ac ymunodd â Chymdeithas "
        "Operatig Amatur Port Talbot.[[cite:f11c-dwb-emmanuel]]",
        "Cyn ei fod yn un ar hugain aeth i Lundain, lletya am ychydig gyda Richard Burton, ac ymuno â Chwmni Opera D’Oyly "
        "Carte. Cymerodd brif rannau yn y West End yn Oklahoma! a South Pacific yn 1951 a The King and I yn 1953, ac o 1958 "
        "gwnaeth y sioe deledu ddwyieithog wythnosol Land of Song, Gwlad y Gân, a wnaed yng Nghaerdydd, ef yn ffefryn ar "
        "draws Prydain.[[cite:f11c-dwb-emmanuel]] Yn y ffilm Zulu yn 1964, a wnaed gan ei ffrind Stanley Baker, chwaraeodd y "
        "Preifat Owen, sy’n ateb y llafarganu rhyfel drwy arwain y milwyr i ganu ‘Men of Harlech’.[[cite:f11c-dwb-emmanuel]]",
        "## Wynebau ar y waliau",
        "Nid yw’r pentref wedi anghofio ei feibion. Yn 2024, i nodi can mlynedd ers geni Burton, dadorchuddiwyd murlun mawr "
        "ohono gan yr artist Dave Nash ar ochr y Miners Arms, y dafarn lle cyfarfu ei rieni a phriodi. Yn 2026 ymddangosodd ail "
        "furlun gan yr un artist, o Ivor Emmanuel, ar y Colliers Arms.[[cite:f11c-nation-murals]] Islaw bwâu’r Bont Fawr, "
        "mae’r ddau ffrind o gwm Afan yn edrych i lawr ar y pentref a’u gwnaeth.",
    ],
)
