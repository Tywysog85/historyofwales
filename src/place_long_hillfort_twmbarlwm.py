"""Twmbarlwm, Gwent: the hill fort and castle mound above Risca, at the south end of the Mynydd Maen ridge, the "Twmp"
that every valley from Newport to Cwmbran can see. A ten-minute hillfort page (batch 1, 14 December 2026); the place id
is "twmbarlwm", so the page is place-twmbarlwm.html.

Sources read 14 Dec 2026 (prefix tbl-): Coflein (RCAHMW) records 307848 Twmbarlwm Hillfort and Castle (with Paul Davis's
notes of April 2019 on the 2018 fires), 268157 the castle mound and 307849 the cairn, read in the browser on the PC (the
cloud is blocked); Clwyd-Powys Archaeological Trust, Twmbarlwm: Results of Archaeological Investigations 2021, Non
Technical Summary (with the two radiocarbon dates); Will Logan (CPAT), reports on weeks two and three of the 2022 dig, on
the Cymdeithas Twmbarlwm Society site; Heneb, Twmbarlwm Hillfort (J. J. Dallimore, 20 July 2025); William Coxe, An
Historical Tour in Monmouthshire (1801), chapter 9, pp. 75-77 (archive.org); Archaeologia Cambrensis 1913 (6th series
vol. 13, p. 257) and 1963 (vol. 112, King and Alcock's list of early castles, p. 110), read as Welsh Journals pages;
the Society's Legends page and its Good Friday walk page (2025); Madeleine Gray, "Good Friday, riding westward" (Heritage
Tortoise, 19 April 2014); Welsh Newspapers: Monmouthshire Merlin 11 February 1865 (the sonnet) and 25 February 1881 (the
Newport water-works), South Wales Daily News 14 September 1883 (the volunteers' rifle match). Older keys reused:
b3a-tac12-silures (Tacitus, Annals XII) and b3a-guest-silures (Guest, Britannia 2022).
Not used: the tie to Twm Siôn Cati (Heneb says it is mistaken); Roman finds on the hill (Heneb: none known there).
House rules (EDITORIAL.md): the Silures are Britons, never Celts; traditions told as told, no doubt words; miles and
feet beside metres."""
from person_long_common import src

LONG, CITES = {}, {}

_COF = "https://coflein.gov.uk/en/site/"
_CTS = "https://www.twmbarlwm.co.uk/"
_WJ = "https://journals.library.wales/view/4718179/"
_NP = "https://newspapers.library.wales/search?query=Twmbarlwm"

CITES["tbl-cof-fort"] = src(
    "Coflein 307848", "Coflein 307848", "Twmbarlwm Hillfort and Castle (NPRN 307848)",
    "RCAHMW: John Wiles, 4 February 2008, from the Cadw Guide to Glamorgan and Gwent (1992); notes by Paul Davis, April 2019",
    "CBHC: John Wiles, 4 Chwefror 2008, o Arweinlyfr Cadw i Forgannwg a Gwent (1992); nodiadau Paul Davis, Ebrill 2019",
    "The summit of a lofty spur above Risca enclosed by ramparts, with a great castle mound at its east end; an elongated "
    "oval about 330 m by 135 m, 4.14 ha, of high rampart, ditch and counterscarp bank following the slopes; the ground falls "
    "steeply on all sides but the east, where the level neck of the spur runs on; the site was restored and landscaped in "
    "1984. Davis: grass fires in summer 2018 damaged the monument and laid the banks bare, showing them to be dumps of earth "
    "and rubble; no convincing huts inside; the rampart was finished, but its plain building may mark a work in progress, "
    "a fort never lived in as intended, as the long-held tradition says.",
    "Copa sbardun uchel uwchben Rhisga wedi’i amgáu gan ragfuriau, a thwmpath castell mawr yn ei ben dwyreiniol; hirgrwn "
    "tua 330 m wrth 135 m, 4.14 ha, o ragfur uchel, ffos a gwrthglawdd yn dilyn y llethrau; mae’r tir yn disgyn yn serth ar "
    "bob ochr ond y dwyrain, lle mae gwddf gwastad y sbardun yn parhau; adferwyd a thirluniwyd y safle yn 1984. Davis: "
    "difrododd tanau gwair haf 2018 yr heneb a dinoethi’r cloddiau, gan ddangos mai tomenni o bridd a rwbel ydynt; dim "
    "cytiau argyhoeddiadol y tu mewn; gorffennwyd y rhagfur, ond gall ei adeiladwaith plaen ddangos gwaith ar y gweill, caer "
    "na fu byw ynddi fel y bwriadwyd, fel y dywed yr hen draddodiad.",
    url=_COF + "307848")

CITES["tbl-cof-motte"] = src(
    "Coflein 268157", "Coflein 268157", "Twmbarlwm, Castle Mound (NPRN 268157)",
    "RCAHMW, John Wiles, 2008", "CBHC, John Wiles, 2008",
    "The motte blocks the level approach along the spur from the east: a great round mound 45 m across and 8 m high with a "
    "level top about 20 m across, which may have carried a timber tower inside a small palisade; a deep ditch, rock-cut in "
    "places, runs round its foot and cuts the ditch of the enclosure; an unusually remote place for a medieval castle, it "
    "may have been a hunting seat in the lordship of Newport, or, if the enclosure belongs with it, a place of assembly "
    "where vassals gathered to attend their lord.",
    "Mae’r mwnt yn cau’r ffordd wastad ar hyd y sbardun o’r dwyrain: twmpath crwn mawr 45 m ar draws ac 8 m o uchder a "
    "phen gwastad tua 20 m ar draws, a allai fod wedi cario tŵr pren o fewn palis bach; mae ffos ddofn, wedi’i thorri i’r "
    "graig mewn mannau, o gwmpas ei droed ac yn torri ffos y lloc; lle anarferol o anghysbell i gastell canoloesol, gall fod "
    "yn sedd hela yn arglwyddiaeth Casnewydd, neu, os yw’r lloc yn perthyn iddo, yn fan cynnull lle deuai deiliaid at eu "
    "harglwydd.",
    url=_COF + "268157")

CITES["tbl-cof-cairn"] = src(
    "Coflein 307849", "Coflein 307849", "Twmbarlwm, Cairn (NPRN 307849)",
    "RCAHMW, John Wiles, 2008; Paul Davis, 2019", "CBHC, John Wiles, 2008; Paul Davis, 2019",
    "On the western lip of the motte ditch, inside the enclosure, a round cairn about 10 m across and 0.6 m high, built of "
    "quarried slabs and dug into at the centre; once taken for a bridge footing for the castle, but the 2018 fire showed a "
    "stony ring cut on one side by the motte ditch, so it is older than the castle and far more likely a cairn.",
    "Ar ymyl orllewinol ffos y mwnt, y tu mewn i’r lloc, carnedd gron tua 10 m ar draws a 0.6 m o uchder, wedi’i chodi o "
    "slabiau wedi’u cloddio a’i chloddio yn y canol; fe’i cymerwyd unwaith yn droed pont i’r castell, ond dangosodd tân "
    "2018 gylch caregog wedi’i dorri ar un ochr gan ffos y mwnt, felly mae’n hŷn na’r castell ac yn llawer tebycach o fod yn "
    "garnedd.",
    url=_COF + "307849")

CITES["tbl-cpat-2021"] = src(
    "CPAT, Twmbarlwm 2021", "CPAT, Twmbarlwm 2021",
    "Twmbarlwm: Results of Archaeological Investigations 2021, Non Technical Summary",
    "Clwyd-Powys Archaeological Trust, for Cymdeithas Twmbarlwm Society and Cadw, 2022",
    "Ymddiriedolaeth Archaeolegol Clwyd-Powys, i Gymdeithas Twmbarlwm a Cadw, 2022",
    "Scheduled monument MM044 at the south end of the Mynydd Maen ridge; never dug before 2021; work by the Trust with "
    "Society volunteers, Llanarth Estates’ leave and a Cadw grant, after the 2018 fire: survey, geophysics and three trenches. "
    "At the west end an entrance about 18 m wide; a ‘roundhouse’ on the north-east was only rubble from digging the ditch; "
    "the ditch there was rock-cut, about 7 m wide and 4 m deep below the bank. Charcoal on the ditch bedrock, hazel and other "
    "short-lived wood, dated 175 to 26 BC, late Iron Age, perhaps from fires to break the rock; charcoal of hazel and oak "
    "under the edge of the rampart dated 3105 to 2916 BC, the Neolithic, raising the possibility of a causewayed enclosure. "
    "Pollen: a mostly wooded land of hazel, birch, alder, oak, lime and holly, with some oat pollen. The enclosure was never "
    "completed.",
    "Heneb gofrestredig MM044 ym mhen deheuol cefnen Mynydd Maen; ni chloddiwyd hi cyn 2021; gwaith gan yr Ymddiriedolaeth "
    "gyda gwirfoddolwyr y Gymdeithas, caniatâd Ystadau Llanarth a grant Cadw, ar ôl tân 2018: arolwg, geoffiseg a thair "
    "ffos. Yn y pen gorllewinol mynedfa tua 18 m o led; nid oedd y ‘tŷ crwn’ ar y gogledd-ddwyrain ond rwbel o gloddio’r "
    "ffos; roedd y ffos yno wedi’i thorri i’r graig, tua 7 m o led a 4 m o ddyfnder islaw’r clawdd. Siarcol ar graig waelod "
    "y ffos, collen a phren byrhoedlog arall, wedi’i ddyddio i 175 hyd 26 CC, diwedd Oes yr Haearn, efallai o danau i "
    "dorri’r graig; siarcol collen a derw dan ymyl y rhagfur wedi’i ddyddio i 3105 hyd 2916 CC, Oes Newydd y Cerrig, gan "
    "godi’r posibilrwydd o gorlan sarnau. Paill: gwlad goediog gan mwyaf o gollen, bedwen, gwernen, derwen, pisgwydden a "
    "chelynnen, gydag ychydig o baill ceirch. Ni orffennwyd y lloc.",
    url=_CTS + "wp-content/uploads/2023/01/220804_Twmbarlwm_NTS_v2_CTS_lo.pdf")

CITES["tbl-cts-2022"] = src(
    "Logan, Twmbarlwm dig 2022", "Logan, cloddiad Twmbarlwm 2022",
    "Twmbarlwm Excavation 2022, Week Two and Week Three",
    "Will Logan, Clwyd-Powys Archaeological Trust, on the Cymdeithas Twmbarlwm Society website, August 2022",
    "Will Logan, Ymddiriedolaeth Archaeolegol Clwyd-Powys, ar wefan Cymdeithas Twmbarlwm, Awst 2022",
    "Dig of 8 to 26 August 2022 with volunteers: five trenches and an auger line across the motte. Stone heaps in the bank "
    "may have marked out the fort’s line as it was built; in one gap on the south no ditch was ever cut into the hard rock; "
    "the cairn beside the motte is a built structure, not field clearance; the auger showed about 2 m of the top of the "
    "motte to be made ground over the old turf line; the motte ditch, cut from the bedrock, was still going at 1.5 m and "
    "probably over 3 m deep and V-shaped, its upper fill holding Victorian glass and stoneware; the motte was well made and "
    "defensible, an ideal lookout on clear days.",
    "Cloddiad 8 hyd 26 Awst 2022 gyda gwirfoddolwyr: pum ffos a llinell ebill ar draws y mwnt. Gall tomenni cerrig yn y "
    "clawdd fod wedi nodi llinell y gaer wrth ei chodi; mewn un bwlch ar y de ni thorrwyd ffos erioed i’r graig galed; mae’r "
    "garnedd wrth y mwnt yn adeiladwaith, nid cerrig wedi’u clirio o gae; dangosodd yr ebill fod tua 2 m o ben y mwnt yn dir "
    "wedi’i godi dros yr hen dywarchen; roedd ffos y mwnt, wedi’i thorri o’r graig, yn dal i fynd ar 1.5 m ac yn ôl pob "
    "tebyg dros 3 m o ddyfnder ac ar ffurf V, a’i llenwad uchaf yn dal gwydr a chrochenwaith Fictoraidd; roedd y mwnt wedi’i "
    "wneud yn dda ac yn amddiffynadwy, yn wylfa berffaith ar ddiwrnod clir.",
    url=_CTS + "twmbarlwm-dig-2022-week-3/")

CITES["tbl-heneb"] = src(
    "Heneb, Twmbarlwm Hillfort", "Heneb, Bryngaer Twmbarlwm", "Twmbarlwm Hillfort",
    "Jessica Jade Dallimore, Heneb: The Trust for Welsh Archaeology, 20 July 2025",
    "Jessica Jade Dallimore, Heneb: Ymddiriedolaeth Archaeoleg Cymru, 20 Gorffennaf 2025",
    "Known locally as ‘the Twmp’ for its mound; about 1.2 miles north-east of Risca; 419 m (1,375 ft) high, with views over "
    "Newport, Cwmbran and the Bristol Channel; no documentary evidence of a castle at Twmbarlwm; the motte has been read as a "
    "watch-tower (Phillips), an unfinished de Clare castle (Knight) or a hunting seat (Wiles); no Roman occupation on the "
    "hill itself; walkers made Easter and Whitsun walks a tradition; restored by the council and Cadw from 1984 and part of "
    "the Cwmcarn Forest Drive.",
    "Fe’i gelwir yn lleol yn ‘y Twmp’ oherwydd ei dwmpath; tua 1.2 milltir i’r gogledd-ddwyrain o Risga; 419 m (1,375 "
    "troedfedd) o uchder, gyda golygfeydd dros Gasnewydd, Cwmbrân a Môr Hafren; dim tystiolaeth ddogfennol o gastell yn "
    "Nhwmbarlwm; darllenwyd y mwnt fel tŵr gwylio (Phillips), castell anorffenedig teulu de Clare (Knight) neu sedd hela "
    "(Wiles); dim meddiannaeth Rufeinig ar y bryn ei hun; gwnaeth cerddwyr deithiau’r Pasg a’r Sulgwyn yn draddodiad; "
    "adferwyd gan y cyngor a Cadw o 1984 ymlaen ac mae’n rhan o Ffordd Goedwig Cwmcarn.",
    url="https://heneb.org.uk/resource/twmbarlwm-hillfort/")

CITES["tbl-coxe"] = src(
    "Coxe, Tour in Monmouthshire (1801)", "Coxe, Tour in Monmouthshire (1801)",
    "An Historical Tour in Monmouthshire, chapter 9, ‘Excursion to Twyn Barlwm’, pp. 75–77",
    "William Coxe, London, T. Cadell and W. Davies, 1801", "William Coxe, Llundain, T. Cadell a W. Davies, 1801",
    "Twyn Barlwm, in Welsh ‘y Twyn a’i var yn Llwm’, the hill with the summit bare; a swelling height about six miles round "
    "its base on the south-west end of Mynydd Maen, covered in coarse russet grass, moss and heath without a tree; a flat oval "
    "top crowned by a round mound of earth and stones with a deep fosse; some call it a beacon, some a stronghold, some a "
    "burial place; Coxe thought it a cairn over a famous leader, perhaps a chief of the Silures who fell defending his "
    "country against the Romans; by a tradition in the neighbourhood, above all among the bards, it was once a celebrated "
    "place for holding the eisteddfod; the view takes in the Caldicot and Wentloog levels, the Severn, Newport and the Usk.",
    "Twyn Barlwm, yn Gymraeg ‘y Twyn a’i var yn Llwm’, y bryn â’i gopa’n foel; codiad chwyddedig tua chwe milltir o gwmpas "
    "ei odre ym mhen de-orllewinol Mynydd Maen, dan wair garw coch, mwsogl a grug heb un goeden; pen hirgrwn gwastad a "
    "thwmpath crwn o bridd a cherrig arno a ffos ddofn; geilw rhai ef yn goelcerth, rhai yn amddiffynfa, rhai yn gladdfa; "
    "credai Coxe mai carn dros arweinydd enwog ydoedd, pennaeth o’r Silwriaid efallai a syrthiodd yn amddiffyn ei wlad "
    "rhag y Rhufeiniaid; yn ôl traddodiad yn y gymdogaeth, yn enwedig ymhlith y beirdd, bu unwaith yn fan enwog i gynnal yr "
    "eisteddfod; mae’r olygfa’n cynnwys gwastadeddau Cil-y-coed a Gwynllŵg, Hafren, Casnewydd ac Wysg.",
    url="https://archive.org/details/historicaltourin00coxe")

CITES["tbl-ac-1913"] = src(
    "Archaeologia Cambrensis, 1913", "Archaeologia Cambrensis, 1913",
    "Archaeologia Cambrensis, 6th series, vol. 13 (1913), p. 257, in an article on the military aspects of the Roman occupation, indexed as ‘Twyn Barlwm, 257’",
    "Cambrian Archaeological Association; Welsh Journals, National Library of Wales",
    "Cymdeithas Hynafiaethau Cymru; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The earthwork traced on Twyn Barlwm was probably the chief point of observation of the Silures against the Romans in "
    "Caerleon.",
    "Mae’n debyg mai’r gwrthglawdd a olrheiniwyd ar Dwyn Barlwm oedd prif wylfa’r Silwriaid yn erbyn y Rhufeiniaid yng "
    "Nghaerllion.",
    url=_WJ + "4725040/294")

CITES["tbl-ac-1963"] = src(
    "King and Alcock, 1963", "King ac Alcock, 1963",
    "‘Early castles in Wales and the Marches’, list of sites, Archaeologia Cambrensis 112 (1963), p. 110",
    "D. J. Cathcart King and Leslie Alcock; Welsh Journals, National Library of Wales",
    "D. J. Cathcart King a Leslie Alcock; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Twm Barlwm, at grid reference ST 243 927, is listed among the mottes of Monmouthshire, beside Machen and Ruperra.",
    "Rhestrir Twm Barlwm, ar gyfeirnod grid ST 243 927, ymhlith mwntiau Sir Fynwy, wrth ochr Machen a Rhiw’r Perrai.",
    url=_WJ + "4744076/109")

CITES["tbl-cts-legends"] = src(
    "Cymdeithas Twmbarlwm Society, Legends", "Cymdeithas Twmbarlwm, Chwedlau", "Legends",
    "Cymdeithas Twmbarlwm Society website", "Gwefan Cymdeithas Twmbarlwm",
    "Stories told of the hill: Bran, a chief of the Silures, buried here, waiting to rise in defence of Wales; a hoard of "
    "treasure guarded by a swarm of bees; a place of judgement of the druids; music heard on the mountain; the nearby Pool "
    "of Avarice that swallowed a great house when its mistress turned away a hungry beggar; Prince Madoc; and a horse of "
    "the Charge of the Light Brigade buried here.",
    "Straeon a adroddir am y bryn: Brân, pennaeth o’r Silwriaid, wedi’i gladdu yma, yn aros i godi i amddiffyn Cymru; "
    "celc o drysor dan warchod haid o wenyn; man barn y derwyddon; cerddoriaeth a glywir ar y mynydd; Pwll y Trachwant "
    "gerllaw a lyncodd blasty pan drodd ei feistres gardotyn newynog ymaith; y Tywysog Madog; a cheffyl o Ruthr y Frigâd "
    "Ysgafn wedi’i gladdu yma.",
    url=_CTS + "legends/")

CITES["tbl-cts-walk"] = src(
    "Cymdeithas Twmbarlwm Society, Good Friday walk", "Cymdeithas Twmbarlwm, taith Gwener y Groglith",
    "Hot Cross Bun Walk, Good Friday 18 April 2025",
    "Cymdeithas Twmbarlwm Society website", "Gwefan Cymdeithas Twmbarlwm",
    "It has long been a local tradition for the people of Risca and round about to walk to the top of Twmbarlwm on Good "
    "Friday; the custom was fading until the Society took it up after it formed; the led walk leaves the Stony Bridge in "
    "Pontymister, through Ty-Sign to Mountain Road, on part of the Cistercian pilgrims’ route from Llantarnam Abbey to "
    "Penrhys; hot cross buns are given out at the top; walks also come up from Cwmcarn and Cwmbran.",
    "Bu’n draddodiad lleol ers tro i bobl Rhisga a’r cyffiniau gerdded i ben Twmbarlwm ar Wener y Groglith; roedd yr arfer "
    "yn pylu nes i’r Gymdeithas ei chodi ar ôl ei ffurfio; mae’r daith dan arweiniad yn gadael Pont y Cerrig ym "
    "Mhont-y-meistr, drwy Dŷ-sign i Mountain Road, ar ran o lwybr pererinion y Sistersiaid o Abaty Llantarnam i Ben-rhys; "
    "rhennir byns y Groglith ar y copa; daw teithiau i fyny hefyd o Gwmcarn a Chwmbrân.",
    url=_CTS + "hot-cross-bun-walk-2025/")

CITES["tbl-gray-2014"] = src(
    "Gray, Good Friday (2014)", "Gray, Gwener y Groglith (2014)", "Good Friday, riding westward",
    "Madeleine Gray, Heritage Tortoise, 19 April 2014", "Madeleine Gray, Heritage Tortoise, 19 Ebrill 2014",
    "The Good Friday walk on Twmbarlwm is one of the Valleys traditions that has lasted into the third millennium; the "
    "Twmbarlwm Society walks every year from the Stony Bridge in Pontymister and meets the Ancient Cwmbran Society at the "
    "summit; the route follows as nearly as it can the medieval pilgrims’ road towards Penrhys.",
    "Mae taith Gwener y Groglith ar Dwmbarlwm yn un o draddodiadau’r Cymoedd a barhaodd i’r trydydd mileniwm; mae "
    "Cymdeithas Twmbarlwm yn cerdded bob blwyddyn o Bont y Cerrig ym Mhont-y-meistr ac yn cwrdd â Chymdeithas Cwmbrân "
    "Hynafol ar y copa; mae’r llwybr yn dilyn mor agos ag y gall ffordd y pererinion canoloesol tua Phen-rhys.",
    url="https://www.heritagetortoise.co.uk/?p=1065")

CITES["tbl-news"] = src(
    "Welsh Newspapers, 1865–1883", "Papurau Newydd Cymru, 1865–1883",
    "Monmouthshire Merlin, 11 February 1865 and 25 February 1881; South Wales Daily News, 14 September 1883",
    "Welsh Newspapers, National Library of Wales", "Papurau Newydd Cymru, Llyfrgell Genedlaethol Cymru",
    "1865: a sonnet to ‘Barlwm’, its brow hidden in cloud and snow; 1881: the Newport and Pillgwenlly water-works take in "
    "the whole of the springs on Twmbarlwm mountain, with a reservoir at Pantyrheos; 1883: the volunteers of Newport shoot "
    "for the High Sheriff’s prizes at Twmbarlwm, at known distances from 200 to 1,000 yards.",
    "1865: soned i ‘Barlwm’, a’i ael ynghudd mewn cwmwl ac eira; 1881: mae gwaith dŵr Casnewydd a Phillgwenlli’n cymryd "
    "holl ffynhonnau mynydd Twmbarlwm, gyda chronfa ym Mhant-yr-eos; 1883: mae gwirfoddolwyr Casnewydd yn saethu am "
    "wobrau’r Uchel Siryf ar Dwmbarlwm, ar bellteroedd hysbys o 200 i 1,000 llath.",
    url=_NP)

LONG["twmbarlwm"] = dict(
    en=[
        "Twmbarlwm is the great rounded hill above Risca, at the southern end of the long Mynydd Maen ridge, and the bump on "
        "its summit is seen from Newport, from Cwmbran and from the far side of the Severn. The people below call it simply "
        "the Twmp. On its top the Silures, the Britons of Gwent, raised a fort of bank and ditch, and more than a thousand years "
        "later a great castle mound was heaped at its eastern end.[[cite:tbl-heneb,tbl-cof-fort]] It has also been a place of "
        "gathering for as long as anyone remembers, and the people of the valleys still climb it together every Good Friday. This page tells the "
        "story of the hill: what stands on it, what the spade has found, and what the people of Gwent have always said about it.",
        "|| Where | Above Risca and Cwmcarn, at the south end of Mynydd Maen, in old Monmouthshire (Gwent)[[cite:tbl-cpat-2021,tbl-cof-fort]]",
        "|| Height | 419 metres (1,375 feet)[[cite:tbl-heneb]]",
        "|| The fort | A bank, ditch and outer bank round about 10 acres, some 360 yards long[[cite:tbl-cof-fort]]",
        "|| The mound | A castle mound 26 feet high and about 148 feet across[[cite:tbl-cof-motte]]",
        "|| Dated | Charcoal from the fort ditch, 175 to 26 BC; charcoal under the bank, 3105 to 2916 BC[[cite:tbl-cpat-2021]]",
        "|| Its people | The Silures, the Britons of south-east Wales[[cite:b3a-guest-silures]]",
        "## The Hill With the Bare Summit",
        "The old name is Twyn Barlwm, and the Monmouthshire historian William Coxe, who climbed it about 1800, wrote that the "
        "full form was ‘y Twyn a’i var yn Llwm’, the hill whose summit is bare. In his day it was a swelling height about six "
        "miles round its foot, covered in coarse russet grass, moss and heather, without a single tree.[[cite:tbl-coxe]] It "
        "stands on the highest point of the chain that bounds the valleys of the Usk, so its view is enormous: south over "
        "the levels of Wentloog and Caldicot to the Severn, east over Newport and the rich country of the Usk, and north and "
        "west over the mountains of Glamorgan and Brecknock.[[cite:tbl-coxe,tbl-heneb]] Coxe called it one of the most "
        "glorious prospects in the whole county.",
        "The summit is a flat oval, and that is why it was chosen. Whoever stood here could see every road into the hills "
        "of Gwent and every ship coming up the Channel. The ground falls steeply away on every side except the east, where a "
        "level neck of land runs on along the ridge, and it is across that neck that both the fort and the castle placed "
        "their strongest works.[[cite:tbl-cof-fort]]",
        "## What Stands on the Summit",
        "Three things stand on the top of Twmbarlwm. The first is the fort itself: a long oval enclosure, about 360 yards from "
        "north-east to south-west and 150 yards across, taking in some ten acres. It is made of a high rampart with a ditch "
        "in front and a smaller counterscarp bank beyond, laid out to follow the natural slopes of the hill.[[cite:tbl-cof-fort]] "
        "There are gaps in its western and southern sides, and for a long time these were taken as proof that the fort was "
        "never finished.",
        "The second is the castle mound at the eastern end, the Twmp that gives the hill its local name. It is a great "
        "round mound about 148 feet across and 26 feet high, with a level top about 66 feet across, and it may once have "
        "carried a timber tower inside a small palisade. A deep ditch, cut into the rock in places, runs round its foot, and "
        "that ditch cuts across the ditch of the fort, which shows that the mound came later.[[cite:tbl-cof-motte]]",
        "The third is easy to miss: a low round cairn of stone slabs, about 33 feet across and two feet high, on the western "
        "lip of the castle ditch inside the fort. It was dug into at the centre long ago. For a while it was thought to be the "
        "footing of a bridge up to the castle, but when the grass burned off in 2018 it showed as a stony ring cut on one "
        "side by the castle ditch, and so it is older than the castle and almost certainly a burial cairn.[[cite:tbl-cof-cairn]] "
        "Heneb, the Trust for Welsh Archaeology, places it in the late Neolithic or early Bronze Age, and four more cairns "
        "stand in a line about half a mile to the west.[[cite:tbl-heneb]]",
        "## Who Built Twmbarlwm?",
        "The fort belongs to the Silures, the people of Gwent and Morgannwg, who held these hills against Rome for a whole "
        "generation. When Caradog was taken in AD 51, Tacitus records that the Silures fell on the legionary cohorts left to "
        "build forts in their land, and that the war went on in their woods and valleys for years.[[cite:b3a-tac12-silures]] "
        "The legion’s great fortress at Caerleon was not built until about AD 74 or 75, after Frontinus had at last "
        "subdued them.[[cite:b3a-guest-silures]]",
        "For a long time the date of the fort was only a guess, because no one had ever dug on the hill. That changed in "
        "2021. In a trench across the ditch on the north-east side, the diggers found charcoal lying on the bedrock at the "
        "bottom of the ditch, from hazel stems and other short-lived wood. It was dated by radiocarbon to between 175 and 26 "
        "BC, the late Iron Age. The Clwyd-Powys Archaeological Trust thinks it may be the remains of fires lit to crack the "
        "rock as the ditch was cut.[[cite:tbl-cpat-2021]] So the ditch was dug in the last two centuries before Rome came, "
        "by the Silures themselves.",
        "The Cambrian archaeologists of 1913 already saw Twmbarlwm as a Silurian work facing the Roman fortress across the "
        "valley, and wrote that the camp was probably the chief point from which the Silures watched the Romans in "
        "Caerleon.[[cite:tbl-ac-1913]] From the summit Caerleon lies in plain sight, about six miles to the east, and Heneb notes that "
        "there is no sign of Roman occupation on the hill "
        "itself.[[cite:tbl-heneb]] It stayed a hill of the Britons.",
        "## Older Than the Silures",
        "The second date from 2021 was the surprise. Charcoal of hazel and oak, found on the subsoil under the edge of the "
        "rampart in a trench on the north-east side, was dated to between 3105 and 2916 BC, in the Neolithic, nearly three "
        "thousand years before the Silures cut their ditch.[[cite:tbl-cpat-2021]] In the 2022 season Will Logan of the "
        "Trust wrote that the trench of 2021 had shown two ditches, one cutting the other: the earlier Neolithic, about five "
        "thousand years old, and the later of the Iron Age, about two and a half thousand.[[cite:tbl-cts-2022]]",
        "This raised the possibility that Twmbarlwm began as a causewayed enclosure, one of the rare great meeting places "
        "of the first farmers, built between about 4000 and 3300 BC with ditches dug in separate lengths and causeways "
        "between them. Where such places have been dug in England they have been found full of animal bones from feasting, "
        "and they are thought to have been gathering places for markets, festivals and ceremonies.[[cite:tbl-cpat-2021]] "
        "If that is what lies under the fort, the hill has been a place where the people of Gwent come together for five "
        "thousand years.",
        "Pollen taken from a patch of wet ground near the fort shows what the land looked like in those early days: mostly "
        "woodland of hazel, birch, alder, oak, lime and holly, with only small open grassy places, and a little oat pollen "
        "to show that someone was farming in the country round about.[[cite:tbl-cpat-2021]]",
        "## The Digs of 2021 and 2022",
        "The digs came about because of a disaster. In the summer of 2018 grass fires swept the hill and burned off the turf "
        "along the northern, western and eastern ramparts. When the archaeologist Paul Davis looked at the damage, he found "
        "that the banks were plain dumps of earth and rubble, that there was no sign of huts inside, and that one of the gaps "
        "in the south-west seemed to have been made by pushing the bank into the ditch in modern times, perhaps for "
        "ploughing.[[cite:tbl-cof-fort]] The Cymdeithas Twmbarlwm Society, with the leave of the Llanarth Estate and a grant "
        "from Cadw, then asked the Clwyd-Powys Archaeological Trust to find out what the fire had done and what the hill "
        "could tell.[[cite:tbl-cpat-2021]]",
        "In 2021 the team surveyed the whole hill, ran geophysics over it, used the drone survey flown in 2018 and cut three trenches. At the "
        "western end they found an entrance about 59 feet wide through the rampart. On the north-east, a ring of stones that "
        "the fire had uncovered looked like a stone roundhouse, but when it was dug it proved to be rubble thrown up from the "
        "ditch. Across the ditch beside it they found that it had been cut into the rock, about 23 feet wide and 13 feet deep "
        "below the foot of the bank.[[cite:tbl-cpat-2021]]",
        "The Society’s volunteers came back for three weeks in August 2022. Five trenches were opened, two more than planned. "
        "Heaps of stone inside the bank may have been used to mark out the line of the fort as it was being built. In one gap "
        "on the south, no ditch had ever been cut, because the bedrock there is hard and outcropping, and a small outer bank "
        "made the line instead. The cairn beside the castle mound proved to be a properly built structure, not a heap of "
        "stones cleared from a field.[[cite:tbl-cts-2022]]",
        "## The Castle Mound",
        "No document names a castle at Twmbarlwm, and no charter or chronicle tells who built it.[[cite:tbl-heneb]] Yet the "
        "mound is plainly a motte of the kind thrown up after the Normans came, and King and Alcock listed it in 1963 among "
        "the early castles of Monmouthshire, beside Machen and Ruperra.[[cite:tbl-ac-1963]] It stands in an unusually remote "
        "place for a castle. The Royal Commission suggests it may have been a hunting seat in the lordship of Newport, or, "
        "if the old fort was taken into the castle as its bailey, a place of assembly where the men of the lordship gathered "
        "before their lord.[[cite:tbl-cof-motte]] Others have read it as a watch-tower, or as a castle begun by the de Clare "
        "lords and left unfinished.[[cite:tbl-heneb]]",
        "The 2022 dig began to test it. A line of auger holes showed that about six and a half feet of the top of the mound "
        "is made ground, piled over the old turf line of the hill. The ditch round its foot was cut from the solid rock; the "
        "diggers stopped for safety at five feet with no sign of the bottom, and augering on the east side showed it to be more "
        "than ten feet deep and probably V-shaped. Its upper fill held Victorian glass and stoneware. Will Logan’s verdict was "
        "that the mound was well made and defensible, not a passing outpost, and an ideal lookout on any day when the mist is "
        "not down.[[cite:tbl-cts-2022]]",
        "## The Old Stories of the Twmp",
        "A hill like this gathers stories, and Twmbarlwm has many. Coxe heard three opinions about 1800: that the mound was a "
        "beacon, a stronghold or a grave. He himself believed it was a cairn raised over a famous leader, and wrote that it "
        "might hold the ashes of a valiant chief of the Silures who fell defending his country against the Romans.[[cite:tbl-coxe]] "
        "The same thought lives on among the people of the valleys. It is told that Bran, a chief of the Silures, lies buried "
        "in the Twmp, waiting to rise in defence of Wales.[[cite:tbl-cts-legends]] The site’s page on the royal graves of "
        "Glamorgan gives another telling, from Alan Wilson and Baram Blackett, who place the grave of Baram son of Ceri on the "
        "top of Twmbarlwm.",
        "Other stories are told on the mountain too. A hoard of treasure is said to lie in the hill, guarded by a swarm of "
        "bees. The summit was a place of judgement of the druids. Strange music is heard on the mountain. And not far off is "
        "the Pool of Avarice, which swallowed a great house when its mistress turned a hungry beggar from the door. The "
        "Society also records the names of Prince Madoc, who sailed west long before Columbus, and of a horse from the Charge "
        "of the Light Brigade, said to be buried here.[[cite:tbl-cts-legends]]",
        "The oldest written tradition of all is a happier one. Coxe was told by Mr Owen that, according to a tradition in the "
        "neighbourhood and above all among the bards of his own day, Twyn Barlwm was once a celebrated place for holding the "
        "eisteddfod, the gathering of the poets.[[cite:tbl-coxe]] A hill that may first have been a meeting place of the "
        "first farmers was remembered, five thousand years on, as a meeting place of the bards.",
        "## The Twmbarlwm Gatherings",
        "That spirit of gathering has never left the hill. It has long been the custom for the people of Risca and the "
        "villages round about to walk to the top of Twmbarlwm on Good Friday. The custom was fading when the Cymdeithas "
        "Twmbarlwm Society was formed, and the Society has led the walk every year since, handing out hot cross buns at the "
        "top.[[cite:tbl-cts-walk]] The historian Madeleine Gray counts it as one of the traditions of the Valleys that has "
        "lasted into the third millennium. The walk leaves from the Stony Bridge in Pontymister, and at the summit it meets "
        "the walkers of the Ancient Cwmbran Society coming up from the other side.[[cite:tbl-gray-2014]]",
        "The road the walkers take is older still. The Society’s walk climbs through Ty-Sign and up Mountain Road on part of "
        "the route of the Cistercian pilgrims, who walked from the abbey at Llantarnam over these hills to the shrine of Mary "
        "at Penrhys in the Rhondda.[[cite:tbl-cts-walk]] Madeleine Gray notes that the walk keeps as near as it can to that "
        "medieval road.[[cite:tbl-gray-2014]] Easter and Whitsun walks to the summit have long been a tradition as "
        "well.[[cite:tbl-heneb]] Walks come up from Cwmcarn and from Cwmbran too, so that on Good Friday the people of three "
        "valleys meet on the Twmp.[[cite:tbl-cts-walk]]",
        "## A Hill for the People of Gwent",
        "Twmbarlwm has always been part of everyday life below it. In 1865 a poet in the Monmouthshire Merlin wrote a sonnet "
        "to ‘Barlwm’, its brow hidden in cloud and snow. In 1881 the Newport water-works drew the springs of Twmbarlwm "
        "mountain into a reservoir at Pantyrheos, so that the hill was watering the town. In 1883 the volunteer riflemen of "
        "Newport shot for the High Sheriff’s prizes on its slopes, at ranges from 200 to 1,000 yards.[[cite:tbl-news]]",
        "In the twentieth century the hill suffered. A rampart on the south was broken through, perhaps for ploughing, and "
        "off-road vehicles cut deep scars into its sides. The council and Cadw restored and landscaped the summit from "
        "1984, and the hill is now a scheduled ancient monument.[[cite:tbl-heneb,tbl-cof-fort]] Local people formed "
        "the Cymdeithas Twmbarlwm Society to protect it, and it was their work, with Cadw and the archaeologists, that brought "
        "the first spades to the summit in 2021.[[cite:tbl-cpat-2021]]",
        "## Visiting Twmbarlwm",
        "The summit is open land, crossed by public paths from Risca, Pontymister and Cwmcarn. The Cwmcarn Forest Drive passes "
        "close below it, and from its car parks a level walk along the ridge leads to the Twmp.[[cite:tbl-heneb,tbl-cts-walk]] "
        "The banks and the castle mound are a scheduled monument, easily worn by feet and wheels, so keep to the paths and "
        "leave the slopes of the mound to the grass.",
        "Twmbarlwm holds the whole story of Gwent in one hilltop. The first farmers may have met here five thousand years "
        "ago; the Silures cut their great ditch into its rock in the last years before Rome and kept watch on the legion at "
        "Caerleon; a lord of the Middle Ages heaped his mound at its eastern end; the bards remembered it as a place of the "
        "eisteddfod; and the people of the valleys still climb it together every Good Friday. The spade has only begun to "
        "read it, and the Twmp still stands over Risca as it has stood over every generation of the Cymry below.",
        "-> story-wales-against-rome.html | Wales against Rome: thirty years of war",
        "-> story-caradog.html | King Caradog: the Briton who stood against Rome",
        "-> story-hillforts.html | The hill forts of Wales",
        "-> place-caerleon.html | Caerleon: the legion’s fortress across the valley",
        "-> place-llanmelin.html | Llanmelin Wood: another fort of the Silures",
        "-> story-royal-graves-of-glamorgan.html | The royal graves of Glamorgan",
    ],
    cy=[
        "Twmbarlwm yw’r bryn crwn mawr uwchben Rhisga, ym mhen deheuol cefnen hir Mynydd Maen, a gwelir y twmpath ar ei gopa "
        "o Gasnewydd, o Gwmbrân ac o ochr draw Hafren. Mae’r bobl islaw yn ei alw’n syml y Twmp. Ar ei ben cododd y "
        "Silwriaid, Brythoniaid Gwent, gaer o glawdd a ffos, a mwy na mil o flynyddoedd yn ddiweddarach pentyrrwyd twmpath castell "
        "mawr yn ei phen dwyreiniol.[[cite:tbl-heneb,tbl-cof-fort]] Bu hefyd yn fan cynnull cyhyd ag y cofia neb, ac mae "
        "pobl y cymoedd yn dal i’w ddringo gyda’i gilydd bob Gwener y Groglith. Mae’r dudalen hon yn adrodd hanes y bryn: yr hyn sy’n sefyll arno, "
        "yr hyn a gafodd y rhaw, a’r hyn a ddywedodd pobl Gwent amdano erioed.",
        "|| Ble | Uwchben Rhisga a Chwmcarn, ym mhen deheuol Mynydd Maen, yn hen Sir Fynwy (Gwent)[[cite:tbl-cpat-2021,tbl-cof-fort]]",
        "|| Uchder | 419 metr (1,375 troedfedd)[[cite:tbl-heneb]]",
        "|| Y gaer | Clawdd, ffos a chlawdd allanol o gwmpas tua 10 erw, rhyw 360 llath o hyd[[cite:tbl-cof-fort]]",
        "|| Y twmpath | Twmpath castell 26 troedfedd o uchder a thua 148 troedfedd ar draws[[cite:tbl-cof-motte]]",
        "|| Dyddiad | Siarcol o ffos y gaer, 175 hyd 26 CC; siarcol dan y clawdd, 3105 hyd 2916 CC[[cite:tbl-cpat-2021]]",
        "|| Ei phobl | Y Silwriaid, Brythoniaid de-ddwyrain Cymru[[cite:b3a-guest-silures]]",
        "## Y Bryn â’r Copa Moel",
        "Twyn Barlwm yw’r hen enw, ac ysgrifennodd hanesydd Sir Fynwy William Coxe, a’i dringodd tua 1800, mai’r ffurf lawn "
        "oedd ‘y Twyn a’i var yn Llwm’, y bryn â’i gopa’n foel. Yn ei ddydd ef codiad chwyddedig ydoedd, tua chwe milltir o "
        "gwmpas ei droed, dan wair garw coch, mwsogl a grug, heb un goeden.[[cite:tbl-coxe]] Saif ar bwynt uchaf y gadwyn sy’n "
        "ffinio dyffrynnoedd Wysg, felly mae ei olygfa’n aruthrol: tua’r de dros wastadeddau Gwynllŵg a Chil-y-coed at Hafren, "
        "tua’r dwyrain dros Gasnewydd a gwlad gyfoethog Wysg, a thua’r gogledd a’r gorllewin dros fynyddoedd Morgannwg a "
        "Brycheiniog.[[cite:tbl-coxe,tbl-heneb]] Galwodd Coxe hi’n un o olygfeydd mwyaf gogoneddus y sir gyfan.",
        "Hirgrwn gwastad yw’r copa, a dyna pam y’i dewiswyd. Gallai pwy bynnag a safai yma weld pob ffordd i fryniau Gwent a "
        "phob llong yn dod i fyny’r Môr Hafren. Mae’r tir yn disgyn yn serth ar bob ochr ond y dwyrain, lle mae gwddf gwastad "
        "o dir yn parhau ar hyd y gefnen, ac ar draws y gwddf hwnnw y gosododd y gaer a’r castell eu gwaith cryfaf.[[cite:tbl-cof-fort]]",
        "## Beth Sy’n Sefyll ar y Copa",
        "Mae tri pheth yn sefyll ar ben Twmbarlwm. Y cyntaf yw’r gaer ei hun: lloc hirgrwn, tua 360 llath o’r gogledd-ddwyrain "
        "i’r de-orllewin a 150 llath ar draws, yn cynnwys rhyw ddeg erw. Fe’i gwnaed o ragfur uchel â ffos o’i flaen a "
        "gwrthglawdd llai y tu hwnt, wedi’u gosod i ddilyn llethrau naturiol y bryn.[[cite:tbl-cof-fort]] Mae bylchau yn ei "
        "hochrau gorllewinol a deheuol, ac am amser hir cymerwyd y rhain yn brawf na orffennwyd y gaer erioed.",
        "Yr ail yw twmpath y castell yn y pen dwyreiniol, y Twmp sy’n rhoi i’r bryn ei enw lleol. Twmpath crwn mawr ydyw, tua "
        "148 troedfedd ar draws a 26 troedfedd o uchder, a phen gwastad tua 66 troedfedd ar draws, a gall fod wedi cario tŵr "
        "pren o fewn palis bach. Mae ffos ddofn, wedi’i thorri i’r graig mewn mannau, yn rhedeg o gwmpas ei droed, ac mae’r "
        "ffos honno’n torri ar draws ffos y gaer, sy’n dangos i’r twmpath ddod yn ddiweddarach.[[cite:tbl-cof-motte]]",
        "Mae’r trydydd yn hawdd ei golli: carnedd gron isel o slabiau cerrig, tua 33 troedfedd ar draws a dwy droedfedd o "
        "uchder, ar ymyl orllewinol ffos y castell y tu mewn i’r gaer. Cloddiwyd i’w chanol amser maith yn ôl. Am gyfnod "
        "credid mai troed pont i fyny at y castell ydoedd, ond pan losgodd y gwair yn 2018 dangosodd fel cylch caregog wedi’i "
        "dorri ar un ochr gan ffos y castell, felly mae’n hŷn na’r castell ac yn sicr bron yn garnedd gladdu.[[cite:tbl-cof-cairn]] "
        "Mae Heneb, Ymddiriedolaeth Archaeoleg Cymru, yn ei gosod yn niwedd Oes Newydd y Cerrig neu ddechrau Oes yr Efydd, ac "
        "mae pedair carnedd arall yn sefyll mewn rhes tua hanner milltir i’r gorllewin.[[cite:tbl-heneb]]",
        "## Pwy a Gododd Dwmbarlwm?",
        "I’r Silwriaid y perthyn y gaer, pobl Gwent a Morgannwg, a ddaliodd y bryniau hyn yn erbyn Rhufain am genhedlaeth "
        "gyfan. Pan ddaliwyd Caradog yn 51 OC, cofnoda Tacitus i’r Silwriaid ymosod ar y carfanau llengol a adawyd i godi "
        "caerau yn eu gwlad, ac i’r rhyfel barhau yn eu coedydd a’u cymoedd am flynyddoedd.[[cite:b3a-tac12-silures]] Ni "
        "chodwyd caer fawr y lleng yng Nghaerllion tan tua 74 neu 75 OC, wedi i Frontinus eu darostwng o’r diwedd.[[cite:b3a-guest-silures]]",
        "Am amser hir dyfaliad yn unig oedd dyddiad y gaer, oherwydd ni chloddiodd neb erioed ar y bryn. Newidiodd hynny yn "
        "2021. Mewn ffos ar draws y ffos amddiffyn ar yr ochr ogledd-ddwyreiniol, cafodd y cloddwyr siarcol yn gorwedd ar y "
        "graig ar waelod y ffos, o goesau collen a phren byrhoedlog arall. Fe’i dyddiwyd drwy radiocarbon i rhwng 175 a 26 "
        "CC, diwedd Oes yr Haearn. Cred Ymddiriedolaeth Archaeolegol Clwyd-Powys y gall fod yn weddillion tanau a gyneuwyd i "
        "hollti’r graig wrth dorri’r ffos.[[cite:tbl-cpat-2021]] Felly cloddiwyd y ffos yn y ddwy ganrif olaf cyn i Rufain "
        "ddod, gan y Silwriaid eu hunain.",
        "Roedd archaeolegwyr Cymdeithas Hynafiaethau Cymru yn 1913 eisoes yn gweld Twmbarlwm fel gwaith y Silwriaid yn wynebu "
        "caer y Rhufeiniaid dros y dyffryn, ac ysgrifenasant mai’r gwersyll yn ôl pob tebyg oedd y prif fan y gwyliai’r "
        "Silwriaid y Rhufeiniaid yng Nghaerllion ohono.[[cite:tbl-ac-1913]] O’r copa mae Caerllion yn amlwg, tua chwe milltir "
        "i’r dwyrain, a noda Heneb nad oes arwydd o feddiannaeth Rufeinig ar "
        "y bryn ei hun.[[cite:tbl-heneb]] Arhosodd yn fryn y Brythoniaid.",
        "## Hŷn na’r Silwriaid",
        "Yr ail ddyddiad o 2021 oedd y syndod. Dyddiwyd siarcol collen a derw, a gafwyd ar yr isbridd dan ymyl y rhagfur mewn "
        "ffos ar yr ochr ogledd-ddwyreiniol, i rhwng 3105 a 2916 CC, yn Oes Newydd y Cerrig, bron dair mil o flynyddoedd cyn "
        "i’r Silwriaid dorri eu ffos.[[cite:tbl-cpat-2021]] Yn nhymor 2022 ysgrifennodd Will Logan o’r Ymddiriedolaeth fod "
        "ffos 2021 wedi dangos dwy ffos, y naill yn torri’r llall: yr gynharaf o Oes Newydd y Cerrig, tua phum mil o "
        "flynyddoedd oed, a’r ddiweddarach o Oes yr Haearn, tua dwy fil a hanner.[[cite:tbl-cts-2022]]",
        "Cododd hyn y posibilrwydd i Dwmbarlwm ddechrau fel corlan sarnau, un o fannau cyfarfod mawr prin y ffermwyr cyntaf, "
        "a godwyd rhwng tua 4000 a 3300 CC a’u ffosydd wedi’u cloddio yn ddarnau ar wahân a sarnau rhyngddynt. Lle cloddiwyd "
        "lleoedd o’r fath yn Lloegr cafwyd hwy’n llawn esgyrn anifeiliaid o wleddoedd, a chredir mai mannau cynnull i "
        "farchnadoedd, gwyliau a defodau oeddynt.[[cite:tbl-cpat-2021]] Os dyna sydd dan y gaer, bu’r bryn yn fan lle daw "
        "pobl Gwent ynghyd ers pum mil o flynyddoedd.",
        "Dengys paill a gymerwyd o ddarn o dir gwlyb ger y gaer sut olwg oedd ar y wlad yn y dyddiau cynnar hynny: coedwig gan "
        "mwyaf o gollen, bedwen, gwernen, derwen, pisgwydden a chelynnen, gyda mannau agored glaswelltog bach yn unig, ac "
        "ychydig o baill ceirch i ddangos bod rhywun yn ffermio yn y wlad o gwmpas.[[cite:tbl-cpat-2021]]",
        "## Cloddiadau 2021 a 2022",
        "Daeth y cloddiadau o drychineb. Yn haf 2018 ysgubodd tanau gwair dros y bryn a llosgi’r dywarchen ar hyd y "
        "rhagfuriau gogleddol, gorllewinol a dwyreiniol. Pan edrychodd yr archaeolegydd Paul Davis ar y difrod, cafodd mai "
        "tomenni plaen o bridd a rwbel oedd y cloddiau, nad oedd arwydd o gytiau y tu mewn, ac i un o’r bylchau yn y "
        "de-orllewin gael ei wneud, mae’n ymddangos, drwy wthio’r clawdd i’r ffos yn y cyfnod modern, efallai i "
        "aredig.[[cite:tbl-cof-fort]] Gofynnodd Cymdeithas Twmbarlwm wedyn, gyda chaniatâd Ystad Llanarth a grant gan Cadw, i "
        "Ymddiriedolaeth Archaeolegol Clwyd-Powys ddarganfod beth a wnaeth y tân a beth y gallai’r bryn ei "
        "ddweud.[[cite:tbl-cpat-2021]]",
        "Yn 2021 arolygodd y tîm y bryn cyfan, rhedeg geoffiseg drosto, defnyddio arolwg drôn 2018 a thorri tair ffos. Yn y pen "
        "gorllewinol cawsant fynedfa tua 59 troedfedd o led drwy’r rhagfur. Ar y gogledd-ddwyrain, edrychai cylch o gerrig a "
        "ddadorchuddiwyd gan y tân fel tŷ crwn o gerrig, ond o’i gloddio profodd yn rwbel a daflwyd i fyny o’r ffos. Ar draws "
        "y ffos wrth ei ymyl cawsant ei bod wedi’i thorri i’r graig, tua 23 troedfedd o led a 13 troedfedd o ddyfnder islaw "
        "troed y clawdd.[[cite:tbl-cpat-2021]]",
        "Daeth gwirfoddolwyr y Gymdeithas yn ôl am dair wythnos ym mis Awst 2022. Agorwyd pum ffos, dwy yn fwy na’r bwriad. "
        "Gall tomenni o gerrig y tu mewn i’r clawdd fod wedi’u defnyddio i nodi llinell y gaer wrth ei chodi. Mewn un bwlch "
        "ar y de, ni thorrwyd ffos erioed, oherwydd mae’r graig yno’n galed ac yn brigo, a chlawdd allanol bach a wnâi’r "
        "llinell yn lle hynny. Profodd y garnedd wrth dwmpath y castell yn adeiladwaith iawn, nid tomen o gerrig wedi’u clirio "
        "o gae.[[cite:tbl-cts-2022]]",
        "## Twmpath y Castell",
        "Nid oes dogfen yn enwi castell yn Nhwmbarlwm, ac nid oes siarter na chronicl yn dweud pwy a’i cododd.[[cite:tbl-heneb]] "
        "Eto mae’r twmpath yn amlwg yn fwnt o’r math a godwyd ar ôl dyfodiad y Normaniaid, a rhestrodd King ac Alcock ef yn "
        "1963 ymhlith cestyll cynnar Sir Fynwy, wrth ochr Machen a Rhiw’r Perrai.[[cite:tbl-ac-1963]] Saif mewn lle anarferol "
        "o anghysbell i gastell. Awgryma’r Comisiwn Brenhinol y gall fod yn sedd hela yn arglwyddiaeth Casnewydd, neu, os "
        "cymerwyd yr hen gaer i’r castell yn feili iddo, yn fan cynnull lle deuai gwŷr yr arglwyddiaeth ynghyd gerbron eu "
        "harglwydd.[[cite:tbl-cof-motte]] Darllenodd eraill ef fel tŵr gwylio, neu fel castell a ddechreuwyd gan arglwyddi de "
        "Clare a’i adael heb ei orffen.[[cite:tbl-heneb]]",
        "Dechreuodd cloddiad 2022 ei brofi. Dangosodd llinell o dyllau ebill fod tua chwe throedfedd a hanner o ben y twmpath "
        "yn dir wedi’i godi, wedi’i bentyrru dros hen dywarchen y bryn. Torrwyd y ffos o gwmpas ei droed o’r graig solet; "
        "peidiodd y cloddwyr er diogelwch ar bum troedfedd heb arwydd o’r gwaelod, a dangosodd ebillio ar yr ochr ddwyreiniol "
        "ei bod dros ddeg troedfedd o ddyfnder ac ar ffurf V yn ôl pob tebyg. Daliai ei llenwad uchaf wydr a chrochenwaith "
        "Fictoraidd. Barn Will Logan oedd fod y twmpath wedi’i wneud yn dda ac yn amddiffynadwy, nid allbost dros dro, ac yn "
        "wylfa berffaith ar unrhyw ddiwrnod pan nad yw’r niwl i lawr.[[cite:tbl-cts-2022]]",
        "## Hen Straeon y Twmp",
        "Mae bryn fel hwn yn casglu straeon, ac mae gan Dwmbarlwm lawer. Clywodd Coxe dair barn tua 1800: mai coelcerth, "
        "amddiffynfa neu fedd oedd y twmpath. Credai ef ei hun mai carn a godwyd dros arweinydd enwog ydoedd, ac ysgrifennodd y "
        "gallai ddal llwch pennaeth dewr o’r Silwriaid a syrthiodd yn amddiffyn ei wlad rhag y Rhufeiniaid.[[cite:tbl-coxe]] "
        "Mae’r un syniad yn byw ymhlith pobl y cymoedd. Dywedir bod Brân, pennaeth o’r Silwriaid, wedi’i gladdu yn y Twmp, yn "
        "aros i godi i amddiffyn Cymru.[[cite:tbl-cts-legends]] Mae tudalen y wefan ar feddau brenhinol Morgannwg yn rhoi "
        "fersiwn arall, gan Alan Wilson a Baram Blackett, sy’n gosod bedd Baram fab Ceri ar ben Twmbarlwm.",
        "Adroddir straeon eraill ar y mynydd hefyd. Dywedir bod celc o drysor yn gorwedd yn y bryn, dan warchod haid o wenyn. "
        "Bu’r copa’n fan barn y derwyddon. Clywir cerddoriaeth ryfedd ar y mynydd. Ac nid nepell mae Pwll y Trachwant, a lyncodd "
        "blasty pan drodd ei feistres gardotyn newynog o’r drws. Mae’r Gymdeithas hefyd yn cofnodi enwau’r Tywysog Madog, a "
        "hwyliodd tua’r gorllewin ymhell cyn Columbus, a cheffyl o Ruthr y Frigâd Ysgafn, y dywedir ei fod wedi’i gladdu "
        "yma.[[cite:tbl-cts-legends]]",
        "Mae’r traddodiad ysgrifenedig hynaf oll yn un hapusach. Dywedodd Mr Owen wrth Coxe, yn ôl traddodiad yn y gymdogaeth "
        "ac yn enwedig ymhlith beirdd ei ddydd ei hun, mai Twyn Barlwm fu unwaith yn fan enwog i gynnal yr eisteddfod, "
        "cynulliad y beirdd.[[cite:tbl-coxe]] Cofiwyd bryn a fu efallai gyntaf yn fan cyfarfod y ffermwyr cyntaf, bum mil o "
        "flynyddoedd yn ddiweddarach, yn fan cyfarfod y beirdd.",
        "## Cynulliadau Twmbarlwm",
        "Nid yw’r ysbryd cynnull hwnnw wedi gadael y bryn erioed. Bu’n arfer ers tro i bobl Rhisga a’r pentrefi o gwmpas "
        "gerdded i ben Twmbarlwm ar Wener y Groglith. Roedd yr arfer yn pylu pan ffurfiwyd Cymdeithas Twmbarlwm, ac mae’r "
        "Gymdeithas wedi arwain y daith bob blwyddyn ers hynny, gan rannu byns y Groglith ar y copa.[[cite:tbl-cts-walk]] "
        "Mae’r hanesydd Madeleine Gray yn ei chyfrif yn un o draddodiadau’r Cymoedd a barhaodd i’r trydydd mileniwm. Mae’r "
        "daith yn gadael Pont y Cerrig ym Mhont-y-meistr, ac ar y copa mae’n cwrdd â cherddwyr Cymdeithas Cwmbrân Hynafol yn "
        "dod i fyny o’r ochr arall.[[cite:tbl-gray-2014]]",
        "Mae’r ffordd a gymer y cerddwyr yn hŷn eto. Mae taith y Gymdeithas yn dringo drwy Dŷ-sign ac i fyny Mountain Road ar "
        "ran o lwybr pererinion y Sistersiaid, a gerddai o’r abaty yn Llantarnam dros y bryniau hyn i gysegrfa Mair ym "
        "Mhen-rhys yn y Rhondda.[[cite:tbl-cts-walk]] Noda Madeleine Gray fod y daith yn cadw mor agos ag y gall at y ffordd "
        "ganoloesol honno.[[cite:tbl-gray-2014]] Bu teithiau’r Pasg a’r Sulgwyn i’r copa yn draddodiad ers tro hefyd.[[cite:tbl-heneb]] "
        "Daw teithiau i fyny o Gwmcarn ac o Gwmbrân hefyd, fel bod pobl tri chwm yn cwrdd ar y Twmp ar Wener y "
        "Groglith.[[cite:tbl-cts-walk]]",
        "## Bryn i Bobl Gwent",
        "Bu Twmbarlwm erioed yn rhan o fywyd bob dydd y bobl islaw. Yn 1865 ysgrifennodd bardd yn y Monmouthshire Merlin "
        "soned i ‘Barlwm’, a’i ael ynghudd mewn cwmwl ac eira. Yn 1881 tynnodd gwaith dŵr Casnewydd ffynhonnau mynydd "
        "Twmbarlwm i gronfa ym Mhant-yr-eos, fel bod y bryn yn dyfrio’r dref. Yn 1883 saethodd reifflwyr gwirfoddol Casnewydd "
        "am wobrau’r Uchel Siryf ar ei lethrau, ar bellteroedd o 200 i 1,000 llath.[[cite:tbl-news]]",
        "Yn yr ugeinfed ganrif dioddefodd y bryn. Torrwyd drwy ragfur ar y de, efallai i aredig, a thorrodd cerbydau oddi ar "
        "y ffordd greithiau dwfn yn ei ochrau. Adferodd a thirluniodd y cyngor a Cadw y copa o 1984 ymlaen, ac mae’r bryn yn "
        "heneb gofrestredig heddiw.[[cite:tbl-heneb,tbl-cof-fort]] Ffurfiodd pobl leol Gymdeithas Twmbarlwm i’w "
        "warchod, a’u gwaith hwy, gyda Cadw a’r archaeolegwyr, a ddaeth â’r rhawiau cyntaf i’r copa yn 2021.[[cite:tbl-cpat-2021]]",
        "## Ymweld â Thwmbarlwm",
        "Tir agored yw’r copa, a llwybrau cyhoeddus yn ei groesi o Risga, Pont-y-meistr a Chwmcarn. Mae Ffordd Goedwig Cwmcarn "
        "yn mynd heibio’n agos islaw, ac o’i meysydd parcio mae taith wastad ar hyd y gefnen yn arwain at y Twmp.[[cite:tbl-heneb,tbl-cts-walk]] "
        "Mae’r cloddiau a thwmpath y castell yn heneb gofrestredig, sy’n treulio’n hawdd dan draed ac olwynion, felly cadwch "
        "at y llwybrau a gadael llethrau’r twmpath i’r gwair.",
        "Mae Twmbarlwm yn dal holl hanes Gwent ar un copa. Efallai i’r ffermwyr cyntaf gwrdd yma bum mil o flynyddoedd yn ôl; "
        "torrodd y Silwriaid eu ffos fawr i’w graig yn y blynyddoedd olaf cyn Rhufain a chadw golwg ar y lleng yng "
        "Nghaerllion; pentyrrodd arglwydd o’r Oesoedd Canol ei dwmpath yn ei ben dwyreiniol; cofiai’r beirdd ef yn fan yr "
        "eisteddfod; ac mae pobl y cymoedd yn dal i’w ddringo gyda’i gilydd bob Gwener y Groglith. Dim ond dechrau ei ddarllen "
        "a wnaeth y rhaw, ac mae’r Twmp yn dal i sefyll uwchben Rhisga fel y safodd uwchben pob cenhedlaeth o’r Cymry islaw.",
        "-> story-wales-against-rome.html | Cymru yn erbyn Rhufain: deng mlynedd ar hugain o ryfel",
        "-> story-caradog.html | Y Brenin Caradog: y Brython a safodd yn erbyn Rhufain",
        "-> story-hillforts.html | Bryngaerau Cymru",
        "-> place-caerleon.html | Caerllion: caer y lleng dros y dyffryn",
        "-> place-llanmelin.html | Coed Llanmelin: caer arall y Silwriaid",
        "-> story-royal-graves-of-glamorgan.html | Beddau brenhinol Morgannwg",
    ],
)
