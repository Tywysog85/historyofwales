"""Garn Goch, Bethlehem, Carmarthenshire: the two stone hillforts Y Gaer Fawr and Y Gaer Fach on the ridge above the
Tywi between Llandeilo and Llangadog. A ten-minute hillfort page (batch 3, 17 December 2026); the place id is
"garn-goch", so the page is place-garn-goch.html. The village page place-bethlehem.html already gives the outline of
the fort; this page goes deeper into the fort itself and links back to it.

Sources read 17 Dec 2026 (prefix ggc-): Coflein (RCAHMW) records 100866 Y Gaer Fawr (T. Driver 2009, updated 2022),
100872 Gaer Fach (J. Wiles 2004) and 409533 the long cairn (T. Driver 2009, quoting Hogg 1974), read in the browser on
the PC; A. H. A. Hogg, 'Carn Goch, Carmarthenshire', Archaeologia Cambrensis 123 (1974), read as OCR snippets on Welsh
Journals; Archdeacon John Williams, 'On Carn Goch, in Caermarthenshire', Arch. Camb. 2nd series IV (1853), 262-70, and
the discussion of it at Brecon (pp. 314-16), archive.org; the report of the Llandeilo meeting of 1855, Arch. Camb.
3rd series I (October 1855), archive.org; the report of the Llandeilo-fawr meeting with Edward Laws's address, Arch.
Camb. 5th series X (1893), 172-5, archive.org. Older keys reused: k3b-bb-garngoch and k3b-bb-beaconsway (Bannau
Brycheiniog National Park). House rules: the Britons by their own name; miles, feet for heights; no feelings in the voice."""
from person_long_common import src

LONG, CITES = {}, {}

_COF = "https://coflein.gov.uk/en/site/"
_IA = "https://archive.org/details/"
_RC = ("Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW)",
       "Comisiwn Brenhinol Henebion Cymru (CBHC)")

CITES["ggc-coflein-fawr"] = src(
    "Coflein 100866", "Coflein 100866", "Y Gaer Fawr, hillfort on Garn Goch or Carn Goch (NPRN 100866)",
    _RC[0] + "; T. Driver, 28 September 2009, updated 23 November 2022",
    _RC[1] + "; T. Driver, 28 Medi 2009, diweddarwyd 23 Tachwedd 2022",
    "A very large stone-walled enclosure on a dramatic isolated ridge, owned and managed by the National Park Authority; "
    "a Late Bronze Age or Iron Age date most likely for its main building, perhaps taking in earlier monuments; 16.6 ha "
    "with its annexe, surpassed in south Wales only by the 22 ha Deer Park promontory fort (Penycloddiau, 20.5 ha, is in "
    "north-east Wales); about 1,700 m of rampart, the annexe adding 700 m more; 720 m end to end and 230 m at its widest; "
    "surveyed by A. H. A. Hogg for the Royal Commission in the early 1970s from specially flown photographs, and by drone "
    "for the National Park by Mark Walters in 2019; at least eight entrances: two main gates (a pair of slab-lined "
    "passages at the north-east end and a walled, slab-lined passage through the south-west scree, with stepped "
    "drystone walling) and six posterns built of tall upright slabs; the best-kept postern is in the south-east rampart, "
    "perhaps kept clear by later use, as the National Park Archaeologist Alice Thorne has suggested; a central pond and "
    "boggy ground; the rock-cut platform of one roundhouse; a possible low standing stone about 1 m tall found by Toby "
    "Driver in September 2009; a medieval farmstead with a rectangular house and a 30 m barn whose size may imply a "
    "monastic estate; a stone long cairn about 55 m long on the highest summit; Y Gaer Fach, 1.5 ha, lies 180 m to the "
    "west and Llwyn-du Camp 600 m beyond it.",
    "Lloc mawr iawn â muriau cerrig ar grib unig drawiadol, yn eiddo i Awdurdod y Parc Cenedlaethol ac yn cael ei rheoli "
    "ganddo; diwedd Oes yr Efydd neu Oes yr Haearn yw’r dyddiad mwyaf tebygol i’r prif waith adeiladu, efallai’n cynnwys "
    "henebion cynharach; 16.6 ha gyda’i hatodiad, a dim ond caer bentir 22 ha Deer Park sy’n fwy yn ne Cymru "
    "(mae Penycloddiau, 20.5 ha, yn y gogledd-ddwyrain); tua 1,700 m o ragfur, a’r atodiad yn ychwanegu 700 m arall; "
    "720 m o ben i ben a 230 m ar ei lletaf; arolygwyd gan A. H. A. Hogg i’r Comisiwn Brenhinol ddechrau’r 1970au o "
    "luniau a dynnwyd o’r awyr yn arbennig, a chan Mark Walters â drôn i’r Parc Cenedlaethol yn 2019; o leiaf wyth "
    "mynedfa: dau brif borth (pâr o dramwyfeydd â llechfeini yn y pen gogledd-ddwyreiniol a thramwyfa â muriau a "
    "llechfeini drwy’r sgri yn y de-orllewin, â waliau sych grisiog) a chwe phorth cefn o lechfeini unionsyth tal; mae’r "
    "porth cefn gorau yn y rhagfur de-ddwyreiniol, wedi’i gadw’n glir efallai gan ddefnydd diweddarach, fel yr awgrymodd "
    "Alice Thorne, Archaeolegydd y Parc; pwll canolog a thir corsiog; llwyfan crwn un tŷ wedi’i dorri i’r graig; maen "
    "hir isel posibl tua 1 m o uchder a welodd Toby Driver ym Medi 2009; fferm ganoloesol â thŷ hirsgwar ac ysgubor 30 m "
    "y gallai ei maint awgrymu ystâd fynachaidd; carnedd hir o gerrig tua 55 m o hyd ar y copa uchaf; mae Y Gaer Fach, "
    "1.5 ha, 180 m i’r gorllewin, a Gwersyll Llwyn-du 600 m y tu hwnt iddi.",
    url=_COF + "100866")

CITES["ggc-coflein-fach"] = src(
    "Coflein 100872", "Coflein 100872", "Gaer Fach, hillfort on y Garn Goch (NPRN 100872)",
    _RC[0] + "; J. Wiles, 28 January 2004", _RC[1] + "; J. Wiles, 28 Ionawr 2004",
    "An oval stone-walled enclosure of about 1.5 ha, roughly 168 m east to west by 115 m, on a distinct summit; its "
    "east-facing entrance opens onto a walled trackway running down into a hollow below the great 11 ha fort of Gaer Fawr; "
    "an Archaeology Wales watching brief on Y Garn Goch is listed (report 1284, 2014).",
    "Lloc hirgrwn â mur cerrig o tua 1.5 ha, tua 168 m o’r dwyrain i’r gorllewin wrth 115 m, ar gopa amlwg; mae ei "
    "mynedfa tua’r dwyrain yn agor ar lwybr â muriau sy’n disgyn i bant islaw caer fawr 11 ha Y Gaer Fawr; rhestrir "
    "briff gwylio gan Archaeology Wales ar Y Garn Goch (adroddiad 1284, 2014).",
    url=_COF + "100872")

CITES["ggc-coflein-cairn"] = src(
    "Coflein 409533", "Coflein 409533", "Gaer Fawr, Carn Goch, long cairn (NPRN 409533)",
    _RC[0] + "; T. Driver, field visit 25 September 2009", _RC[1] + "; T. Driver, ymweliad maes 25 Medi 2009",
    "A substantial long cairn of loose rubble on the summit of the fort; quoting Hogg (1974, p. 44): a mass of rubble some "
    "3 m high piled on a natural crag, ruinous, with no trace of revetment or inner structures, 55 m by 20 m in plan; "
    "‘almost certainly a burial cairn’, of the Bronze Age or the Neolithic, the former ‘rather more probable’.",
    "Carnedd hir sylweddol o rwbel rhydd ar gopa’r gaer; gan ddyfynnu Hogg (1974, t. 44): pentwr o rwbel tua 3 m o "
    "uchder wedi’i godi ar graig naturiol, yn adfail, heb ôl wyneb na strwythurau mewnol, 55 m wrth 20 m; ‘bron yn sicr "
    "yn garnedd gladdu’, o Oes yr Efydd neu’r Oes Neolithig, a’r gyntaf ‘braidd yn fwy tebygol’.",
    url=_COF + "409533")

CITES["ggc-hogg1974"] = src(
    "Hogg, 1974", "Hogg, 1974", "A. H. A. Hogg, ‘Carn Goch, Carmarthenshire’, Archaeologia Cambrensis 123 (1974)",
    "Cambrian Archaeological Association; read on Welsh Journals, National Library of Wales",
    "Cymdeithas Hynafiaethau Cymru; darllenwyd ar Gylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The two forts drew antiquaries as early as 1853 and a plan was published seven years later; Llwyn-du, an oval of "
    "1.8 ha cut by a cross-rampart, and the small fort of Carreg Cegyn make a group of four within an oval about 1.9 miles by "
    "0.9 miles, the Tywi 1¼ miles to the north; the next forts on that side of the river are 5½ miles south-west and nearly 9 miles "
    "north-east; the small fort or ‘Lower Camp’ stands on a hillock at 212 m, with a saddle at 200 m, and shows two "
    "periods of building, the second unfinished; the large fort or ‘Upper Camp’ is ‘exceptionally well suited to a "
    "defended settlement’; traces of an earlier, Period I wall; in Period II at least eight gateways: a main entrance "
    "with a double portal at the north-east, a single broad gateway on the south-west, and six posterns, four on the "
    "north-west and two on the south-east, almost all lined with large upright slabs; the west rampart’s ruins stand "
    "3 to 4 m high inside and 6 or 7 m outside; at the north corner they are 10 m wide and 2 m high.",
    "Denodd y ddwy gaer hynafiaethwyr mor gynnar ag 1853 a chyhoeddwyd cynllun saith mlynedd wedyn; mae Llwyn-du, hirgrwn "
    "1.8 ha wedi’i rannu gan ragfur croes, a chaer fach Carreg Cegyn yn gwneud grŵp o bedair o fewn hirgrwn tua 1.9 milltir wrth "
    "0.9 milltir, a Thywi 1¼ milltir i’r gogledd; mae’r caerau nesaf ar yr ochr honno i’r afon 5½ milltir i’r de-orllewin a bron 9 milltir i’r "
    "gogledd-ddwyrain; saif y gaer fach neu’r ‘Lower Camp’ ar fryncyn 212 m, â bwlch ar 200 m, ac mae iddi ddau gyfnod "
    "adeiladu, a’r ail heb ei orffen; mae’r gaer fawr neu’r ‘Upper Camp’ yn ‘exceptionally well suited to a defended "
    "settlement’; olion mur cynharach, Cyfnod I; yng Nghyfnod II o leiaf wyth porth: prif fynedfa â phorth dwbl yn y "
    "gogledd-ddwyrain, un porth llydan yn y de-orllewin, a chwe phorth cefn, pedwar ar y gogledd-orllewin a dau ar y "
    "de-ddwyrain, bron bob un wedi’i leinio â llechfeini unionsyth mawr; mae adfeilion y rhagfur gorllewinol 3 i 4 m o "
    "uchder y tu mewn a 6 neu 7 m y tu allan; yn y gornel ogleddol maent 10 m o led a 2 m o uchder.",
    url="https://journals.library.wales/view/4718179/4746669/69")

CITES["ggc-williams1853"] = src(
    "Williams, 1853", "Williams, 1853",
    "Archdeacon John Williams, ‘On Carn Goch, in Caermarthenshire’, Archaeologia Cambrensis, 2nd series, vol. IV (1853), 262–70, with the discussion at Brecon, 314–16",
    "Cambrian Archaeological Association; archive.org", "Cymdeithas Hynafiaethau Cymru; archive.org",
    "Read at Brecon by Mr Fitzwilliams: Carn Goch, ‘a detached mountain on the left bank of the Towy’, looks down on Dynevor and Grongar; "
    "its summit ‘is crowned with the ruins of an immense fortress, which nothing but a strong effort of concentrated "
    "power could have constructed’; two camps; the larger wall about half a mile round; in its centre ‘a plashy pool "
    "usually full of water’; a great entrance facing the lesser fort, its rock floor ‘deeply rutted’; he asks for the "
    "remains to be surveyed by a military engineer from the barracks of Carmarthen (about 17 miles) or Brecon (about "
    "30); in the discussion Mr Fitzwilliams thought the cairn a commander’s tomb, and Mr Stephens asked whether it might "
    "be Roman, from the name Coch.",
    "Darllenwyd yn Aberhonddu gan Mr Fitzwilliams: mae Carn Goch, ‘a detached mountain on the left bank of the Towy’, yn edrych i lawr ar "
    "Ddinefwr a Grongar; mae ei chopa ‘is crowned with the ruins of an immense fortress, which nothing but a strong "
    "effort of concentrated power could have constructed’; dau wersyll; mur y mwyaf tua hanner milltir o’i amgylch; yn "
    "ei ganol ‘a plashy pool usually full of water’; mynedfa fawr yn wynebu’r gaer leiaf, ei llawr craig ‘deeply "
    "rutted’; mae’n gofyn am i beiriannydd milwrol o farics Caerfyrddin (tua 17 milltir) neu Aberhonddu (tua 30) arolygu’r "
    "olion; yn y drafodaeth credai Mr Fitzwilliams mai bedd cadlywydd oedd y garnedd, a gofynnodd Mr Stephens ai Rhufeinig "
    "ydoedd, oherwydd yr enw Coch.",
    url=_IA + "sim_archaeologia-cambrensis_1853-10_4_16")

CITES["ggc-cambrians1855"] = src(
    "Arch. Camb., 1855", "Arch. Camb., 1855",
    "Cambrian Archaeological Association, Ninth Annual Meeting, Llandeilo Fawr, 27 August to 1 September 1855: report, Archaeologia Cambrensis, 3rd series, vol. I (October 1855)",
    "Cambrian Archaeological Association; archive.org", "Cymdeithas Hynafiaethau Cymru; archive.org",
    "On Friday 31 August the party climbed Carn Goch, which ‘seems greater than that of Catherthun’; the stone mounds "
    "are the debris of built walls, with passages lined at intervals with large flat stones set on end and roofed with "
    "lintels and overlapping slabs; in the evening the Archdeacon of Cardigan read a second paper on Carn Goch; it was "
    "alleged that stones had been carted from Carn Goch the day before; the land was held by five gentlemen, one of whom "
    "pledged himself to stop it, and Lord Dynevor and Mr Jones of Pantglas promised their influence; on Trichrug, a mile "
    "and a half south-west, two of the three carns had been removed to make a fence.",
    "Ddydd Gwener 31 Awst dringodd y cwmni Garn Goch, sy’n ‘seems greater than that of Catherthun’; malurion muriau a "
    "godwyd yw’r pentyrrau cerrig, â thramwyfeydd wedi’u leinio bob hyn a hyn â cherrig gwastad mawr ar eu pennau a’u "
    "toi â chapfeini a llechi’n gorgyffwrdd; gyda’r nos darllenodd Archddiacon Ceredigion ail bapur ar Garn Goch; "
    "honnwyd bod cerrig wedi’u cario o Garn Goch y diwrnod cynt; roedd y tir yn eiddo i bum gŵr bonheddig, ac addawodd "
    "un ohonynt ei atal, ac addawodd yr Arglwydd Dinefwr a Mr Jones o Bantglas eu dylanwad; ar Drichrug, filltir a "
    "hanner i’r de-orllewin, roedd dwy o’r tair carn wedi’u symud i wneud clawdd.",
    url=_IA + "sim_archaeologia-cambrensis_1855-10_1_4")

CITES["ggc-laws1893"] = src(
    "Laws, 1893", "Laws, 1893",
    "Cambrian Archaeological Association, Llandeilo-fawr meeting of August 1892: report, with the address of Edward Laws at Carn Goch, Archaeologia Cambrensis, 5th series, vol. X (1893), 172–5",
    "Cambrian Archaeological Association; archive.org", "Cymdeithas Hynafiaethau Cymru; archive.org",
    "‘Walls of cyclopean masonry’; about fifteen acres, nearly 2,000 ft long and 580 ft broad; dry walls about 16 ft "
    "high, ‘of enormous thickness’, with small chambers; ‘nearly in the centre of the camp is a fine pool’; entrances "
    "arranged as at Tre’r Ceiri; Laws had ‘undertaken to describe a city, for such Carn Goch must have been’; he had "
    "found a flint chip on the stones and a rough wheel-turned potsherd between the camps, and thought the walls built by "
    "people who used bronze; ‘the largest in the southern counties’; he would clean out the pond and examine the cairn, "
    "but only ‘by skilled hands’.",
    "‘Walls of cyclopean masonry’; tua phymtheg erw, bron 2,000 troedfedd o hyd a 580 troedfedd o led; muriau sych tua "
    "16 troedfedd o uchder, ‘of enormous thickness’, â siambrau bach; ‘nearly in the centre of the camp is a fine "
    "pool’; y mynedfeydd wedi’u trefnu fel yn Nhre’r Ceiri; roedd Laws wedi ‘undertaken to describe a city, for such "
    "Carn Goch must have been’; cafodd sglodyn fflint ar y cerrig a darn o grochenwaith garw wedi’i droi ar olwyn rhwng "
    "y gwersylloedd, a chredai mai pobl a ddefnyddiai efydd a gododd y muriau; ‘the largest in the southern counties’; "
    "byddai’n glanhau’r pwll ac yn archwilio’r garnedd, ond dim ond ‘by skilled hands’.",
    url=_IA + "sim_archaeologia-cambrensis_1893-04_10_38")

LONG["garn-goch"] = dict(
    en=[
        "On a long, bare ridge above the Tywi, between Llandeilo and Llangadog, stand two of the great stone forts of Wales. "
        "The ridge is Garn Goch, the red cairn. Its larger fort, Y Gaer Fawr, is one of the biggest hillforts in the whole "
        "of Wales, and in the south only one enclosure is larger. Its smaller neighbour, Y Gaer Fach, sits on its own summit "
        "a short walk to the west.[[cite:ggc-coflein-fawr]] Together they are the work of the Britons of the Tywi valley, a "
        "people strong and organised enough to wall a whole hilltop in stone.",
        "The village of Bethlehem lies at the foot of the hill, and its own page tells how the hill fills the sky above it. "
        "This page climbs the ridge and looks closely at the forts themselves: how they were built, what lies inside them, "
        "and how the antiquaries of the nineteenth century first tried to read them.",
        "## Two Forts on the Red Cairn",
        "Garn Goch is a ridge of coarse sandstone that stands apart from the hills around it. Y Gaer Fawr, the great fort, "
        "covers its eastern and higher part. Y Gaer Fach, the little fort, is an oval of about 3¾ acres on a separate summit "
        "some 200 yards to the west, roughly 185 yards long and 125 yards wide. Its gate faces east and opens onto a walled "
        "track that runs down into the hollow below its great neighbour.[[cite:ggc-coflein-fach,ggc-coflein-fawr]]",
        "They are not alone. Another 650 yards or so further west is a third fort, Llwyn-du, an oval of about 4½ acres cut "
        "in two by a cross-rampart, and a small fort called Carreg Cegyn lies a little to the south-east. The archaeologist "
        "A. H. A. Hogg, who surveyed the forts for the Royal Commission, pointed out that these four make one close group, "
        "all within an oval about 1.9 miles long and less than a mile wide, with the Tywi about 1¼ miles to the north. Beyond "
        "the group, the next forts on that side of the river are 5½ miles away to the south-west and nearly 9 miles to the "
        "north-east. The country around Garn Goch, he wrote, seems to have had a particular attraction for settlement.[[cite:ggc-hogg1974]]",
        "## How Big Is Y Gaer Fawr?",
        "The numbers are large. Y Gaer Fawr runs for about 790 yards from end to end, north-east to south-west, and is about "
        "250 yards across at its widest point. More than a mile of rampart surrounds the main fort, and an annexe on the north "
        "side adds another 770 yards of earth and stone. With its annexe it encloses about 41 acres. In all of south Wales, "
        "only the Deer Park promontory fort in western Pembrokeshire, at about 54 acres, encloses more.[[cite:ggc-coflein-fawr]]",
        "The rampart is not a heap of loose stones thrown up on the hillside. It was a built wall, faced with stone, and the "
        "National Park describes walls that once stood about 33 feet high and 16 feet thick.[[cite:k3b-bb-garngoch]] Even in "
        "ruin it is huge. On the west side Hogg measured the fallen rampart at 10 to 13 feet high on the inner side and some "
        "20 to 23 feet high on the outer face. At the north corner, where it crosses the ridge, the ruins are about 33 feet "
        "wide and still more than 6 feet high.[[cite:ggc-hogg1974]]",
        "Hogg called the position of the great fort exceptionally well suited to a defended settlement.[[cite:ggc-hogg1974]] "
        "The fort wraps around a broad natural valley on the line of a route climbing from the floor of the Tywi to the higher "
        "ground, and at the south-west end the wall swings out to take in a sheltered lower annexe of more level ground beneath "
        "a line of cliffs.[[cite:ggc-coflein-fawr]]",
        "## The Gates of the Great Fort",
        "Few hillforts in Wales have as many gateways as Y Gaer Fawr. Hogg counted at least eight in the main enclosure: a "
        "main entrance with a double portal at the north-east end, a single broad gateway at the south-west, and six narrow "
        "posterns, four through the north-west side and two through the south-east.[[cite:ggc-hogg1974]]",
        "Almost every one of these gate passages was lined with tall upright slabs, with drystone walling built in between "
        "them. At the north-east end the main gate is a pair of parallel slab-lined passages. At the south-west the gate runs "
        "through the great mass of scree of the rampart, and stepped drystone walling still stands on its northern side, "
        "holding back the high bank of stone beyond. Loose slabs lying in the north-west posterns suggest that some of these "
        "narrow passages were once roofed with capstones.[[cite:ggc-coflein-fawr,ggc-hogg1974]]",
        "The best preserved of all is a postern in the south-east rampart, a narrow passage lined with tall stones and still "
        "largely clear of rubble. Alice Thorne, the National Park’s archaeologist, has suggested that it stayed open because it "
        "went on being used, for it lies close to the farmstead that was built inside the fort in the Middle Ages.[[cite:ggc-coflein-fawr]] "
        "Hogg noted that many passages show where their great slabs had been taken away, and that more posterns may still lie "
        "buried in the fallen rampart.[[cite:ggc-hogg1974]]",
        "## Two Periods of Building",
        "Garn Goch was not built in one season. Hogg found traces of an earlier wall, which he called Period I, beneath and "
        "beside the great rampart of Period II. On the east side a narrow early postern can still be traced, made of stones much "
        "smaller than those in the later gateways.[[cite:ggc-hogg1974]] The Royal Commission now dates the main building of the "
        "fort most likely to the Late Bronze Age or the Iron Age, and allows that it may take in monuments that are older "
        "still.[[cite:ggc-coflein-fawr]] The National Park describes it as a major Iron Age settlement, a busy place on the "
        "hilltop about 2,500 years ago.[[cite:k3b-bb-garngoch]]",
        "The little fort has its own story of building. Hogg found that Y Gaer Fach too had two periods, and that the second "
        "was never finished. It stands on a steep oval hillock about 695 feet above the sea, joined to the great fort by a "
        "saddle about 40 feet lower.[[cite:ggc-hogg1974]] The National Park reads the unfinished work as a fort left during "
        "rebuilding.[[cite:k3b-bb-garngoch]]",
        "## The Cairn on the Summit",
        "On the highest summit inside Y Gaer Fawr lies a great mound of loose stone about 180 feet long and 65 feet wide, piled "
        "on a natural crag so that it looks taller still from the north-east. Hogg, who measured it, judged it almost certainly "
        "a burial cairn, of the Bronze Age or of the Neolithic, and thought the Bronze Age rather more likely.[[cite:ggc-coflein-cairn]] "
        "Either way it is older than the walls that surround it. The builders of the fort did not tear it down for stone. They "
        "built their town around it and left the grave of their forebears standing on the top of the hill.",
        "Garn Goch shares this with other great stone forts of Wales. At Foel Drygarn in the Preseli Hills, at Pen Dinas above "
        "Aberystwyth and at Tre’r Ceiri on the Llŷn peninsula, older cairns also survive inside the later walls, and the Royal "
        "Commission draws the same lesson from them: the people of the forts honoured their distant ancestors.[[cite:ggc-coflein-fawr]] "
        "It may be that the red cairn which gave the hill its name is this very mound.",
        "## What Lay Inside",
        "The inside of the great fort is a wide hollow with a pond and boggy ground at its centre, and rock outcrops here and "
        "there. A slab outcrop in the eastern part may have supplied some of the great stones for the gateways. The rock-cut "
        "platform of one roundhouse can be seen in the southern middle of the fort, and just north of it Toby Driver of the "
        "Royal Commission found a low standing stone about 3 feet tall in September 2009.[[cite:ggc-coflein-fawr]]",
        "Most of the houses of the Iron Age town have left no mark on the surface. The Royal Commission expects that they were "
        "built of timber and that a large geophysical survey, or careful excavation, would find them.[[cite:ggc-coflein-fawr]] "
        "The pond itself was one of the fort’s great strengths. Many hilltop forts had little water, but here a pool lay inside "
        "the walls, and every visitor of the nineteenth century remarked on it.[[cite:ggc-williams1853,ggc-laws1893]]",
        "Long after the Iron Age the hill was still in use. In the middle of the fort stand the boulder footings of a "
        "rectangular house of the Middle Ages and, north of it, a barn about 100 feet long. A barn of that size may point to "
        "the work of a monastic estate.[[cite:ggc-coflein-fawr]] West of the fort a fragment of pottery, perhaps turned on a "
        "wheel, was once found in the saddle and later kept at Derwydd.[[cite:ggc-coflein-fawr]]",
        "## The Antiquaries Come, 1853",
        "Garn Goch drew the antiquaries early. In 1853 Mr Fitzwilliams read a paper by Archdeacon John Williams to the Cambrian "
        "Archaeological Association at Brecon. The Archdeacon described a detached mountain on the left bank of the Tywi, looking down on Dinefwr and "
        "Grongar, and crowned with ‘the ruins of an immense fortress, which nothing but a strong effort of concentrated power "
        "could have constructed’.[[cite:ggc-williams1853]]",
        "He noted the two camps, the wall of the larger running about half a mile round, the pool in its centre, and a great "
        "gateway facing the lesser fort whose rock floor was deeply rutted by traffic. He held Carn Goch to be a fortress of "
        "great antiquity, and he asked for it to be surveyed by a military engineer from the barracks at Carmarthen, about 17 "
        "miles away, or Brecon, about 30.[[cite:ggc-williams1853]]",
        "In the discussion that followed, one member thought the cairn the tomb of a commander who had died there. Another, "
        "Thomas Stephens, wondered whether the fort might be Roman, since the word coch, red, was found in the names of some "
        "Roman sites.[[cite:ggc-williams1853]] Time has settled the question. The walls are the work of the Britons, raised "
        "centuries before the legions came.[[cite:ggc-coflein-fawr,k3b-bb-garngoch]]",
        "## The Stones Carted Away, 1855",
        "Two years later the Association met at Llandeilo, and on Friday 31 August 1855 its members climbed Garn Goch. They "
        "judged it greater in extent than the famous fort of Caterthun in Scotland. Looking closely, they saw that the long "
        "mounds of stone were the debris of walls that had once been properly built, and they described two passages through "
        "them, lined at intervals with large flat stones set on end and roofed with lintels and overlapping slabs.[[cite:ggc-cambrians1855]] "
        "These are the slab-lined gateways that the Royal Commission records today.[[cite:ggc-coflein-fawr]]",
        "That evening the Archdeacon read a second paper on Garn Goch. Then came worse news. It was said that stones had been "
        "carted away from Garn Goch only the day before. The hill belonged to five gentlemen, and one of them, who was present, "
        "promised to do all he could to stop it; Lord Dynevor and Mr Jones of Pantglas promised to use their influence with "
        "the others. On Trichrug, a mile and a half to the south-west, two of the three cairns that gave that hill its name "
        "had already been carried off to build a fence.[[cite:ggc-cambrians1855]]",
        "## Edward Laws and the City on the Hill",
        "The Association returned to Llandeilo in August 1892, and on Friday 12 August its members again climbed Garn Goch. Its report "
        "spoke of walls of ‘cyclopean masonry’, about fifteen acres in extent, nearly 2,000 feet long and 580 feet broad, the "
        "dry walls still about 16 feet high and of enormous thickness, with a fine pool near the centre, and entrances arranged "
        "like those at Tre’r Ceiri.[[cite:ggc-laws1893]]",
        "Edward Laws, the historian of south Pembrokeshire, gave the address on the hill. He said that he had undertaken ‘to "
        "describe a city, for such Carn Goch must have been’. He had found a flint chip on the stones, and between the camps a "
        "rough piece of wheel-turned pottery. The water supply and the size of the works, he said, proved the co-operation of "
        "a very large population, and he thought the walls had been raised by people who used bronze. It was, he said, the "
        "largest fort in the southern counties.[[cite:ggc-laws1893]]",
        "Laws ended with a warning. If he were to dig at Garn Goch, he would clean out the pond, examine the inner enclosure and "
        "the cairn; but all of it should be done by skilled hands, for whoever destroyed the relics of the past out of idle "
        "curiosity did a great wrong.[[cite:ggc-laws1893]]",
        "## Hogg’s Survey and the Drone",
        "The first full modern survey came in the early 1970s, when Hogg planned the forts for the Royal Commission from "
        "aerial photographs flown specially for the purpose, so that the ground could be contoured and every feature placed "
        "exactly. He published it in Archaeologia Cambrensis in 1974.[[cite:ggc-coflein-fawr,ggc-hogg1974]] In 2019 Mark "
        "Walters made a new three-dimensional model of the fort from drone photographs for the National Park.[[cite:ggc-coflein-fawr]] "
        "A watching brief by Archaeology Wales was carried out on the hill in 2014.[[cite:ggc-coflein-fach]]",
        "No full excavation has yet been made inside the great fort. The National Park, which owns and cares for it, keeps it "
        "as open hill, and the questions that Laws wanted answered, the date of the pond, the houses and the cairn, still wait "
        "for a careful spade.[[cite:ggc-coflein-fawr,k3b-bb-garngoch]]",
        "## Visiting Garn Goch",
        "Garn Goch is open hill, owned and managed by the Bannau Brycheiniog National Park Authority.[[cite:ggc-coflein-fawr]] "
        "Paths climb to it from the lane above Bethlehem, and the Beacons Way passes through its ruined walls on its stage from "
        "Carreg Cennen Castle to Bethlehem.[[cite:k3b-bb-beaconsway]] From the top the Tywi valley opens below, with Dinefwr on "
        "its crag down the river towards Llandeilo.[[cite:ggc-williams1853]]",
        "Garn Goch is a monument to the Britons of Ystrad Tywi. They raised more than a mile of stone wall, set gateways of "
        "great slabs into it, kept a pool of water at its heart and left the grave of their ancestors standing on the summit. "
        "Antiquaries came to wonder at it, quarrymen came to take its stones, and surveyors came to measure it. The walls have "
        "outlasted them all, and they still stand on the red ridge above the Tywi.",
        "-> place-bethlehem.html | Bethlehem: the village below Garn Goch",
        "-> place-dinefwr.html | Dinefwr, the royal seat of Deheubarth",
        "-> place-carregcennen.html | Carreg Cennen Castle",
        "-> place-trerceiri.html | Tre’r Ceiri, the town of the giants",
        "-> story-hillforts.html | The hillforts of Wales",
    ],
    cy=[
        "Ar grib hir, foel uwchben Tywi, rhwng Llandeilo a Llangadog, saif dwy o gaerau cerrig mawr Cymru. Garn Goch yw’r "
        "grib. Mae ei chaer fwyaf, Y Gaer Fawr, yn un o fryngaerau mwyaf Cymru gyfan, a dim ond un lloc sy’n fwy yn y de. "
        "Saif ei chymydog llai, Y Gaer Fach, ar ei chopa ei hun dafliad carreg i’r gorllewin.[[cite:ggc-coflein-fawr]] Gyda’i "
        "gilydd maent yn waith Brythoniaid dyffryn Tywi, pobl a oedd yn ddigon cryf a threfnus i amgáu pen bryn cyfan â "
        "cherrig.",
        "Mae pentref Bethlehem wrth droed y bryn, ac mae ei dudalen ei hun yn dweud sut mae’r bryn yn llenwi’r awyr uwch ei "
        "ben. Mae’r dudalen hon yn dringo’r grib ac yn edrych yn fanwl ar y caerau eu hunain: sut y’u codwyd, beth sydd y tu "
        "mewn iddynt, a sut y ceisiodd hynafiaethwyr y bedwaredd ganrif ar bymtheg eu darllen gyntaf.",
        "## Dwy Gaer ar y Garn Goch",
        "Crib o dywodfaen bras yw Garn Goch sy’n sefyll ar wahân i’r bryniau o’i chwmpas. Mae’r Gaer Fawr yn gorchuddio ei "
        "rhan ddwyreiniol ac uchaf. Hirgrwn o tua 3¾ erw ar gopa ar wahân, rhyw 200 llath i’r gorllewin, yw’r Gaer Fach, tua "
        "185 llath o hyd a 125 llath o led. Mae ei phorth yn wynebu’r dwyrain ac yn agor ar lwybr â muriau sy’n disgyn i’r pant "
        "islaw ei chymydog mawr.[[cite:ggc-coflein-fach,ggc-coflein-fawr]]",
        "Nid ydynt ar eu pennau eu hunain. Rhyw 650 llath ymhellach i’r gorllewin mae trydedd gaer, Llwyn-du, hirgrwn o tua "
        "4½ erw wedi’i rannu’n ddau gan ragfur croes, ac mae caer fach o’r enw Carreg Cegyn ychydig i’r de-ddwyrain. Nododd yr "
        "archaeolegydd A. H. A. Hogg, a arolygodd y caerau i’r Comisiwn Brenhinol, fod y pedair hyn yn gwneud un grŵp agos, "
        "i gyd o fewn hirgrwn tua 1.9 milltir o hyd a llai na milltir o led, a Thywi tua 1¼ milltir i’r gogledd. Y tu hwnt i’r "
        "grŵp, mae’r caerau nesaf ar yr ochr honno i’r afon 5½ milltir i ffwrdd i’r de-orllewin a bron i 9 milltir i’r "
        "gogledd-ddwyrain. Ymddengys, meddai, fod gan y wlad o amgylch Garn Goch atyniad arbennig i bobl ymsefydlu.[[cite:ggc-hogg1974]]",
        "## Pa Mor Fawr Yw’r Gaer Fawr?",
        "Mae’r ffigurau’n fawr. Mae’r Gaer Fawr yn ymestyn tua 790 llath o ben i ben, o’r gogledd-ddwyrain i’r de-orllewin, ac "
        "mae tua 250 llath ar draws yn ei man lletaf. Mae mwy na milltir o ragfur o amgylch y brif gaer, ac mae atodiad ar yr "
        "ochr ogleddol yn ychwanegu 770 llath arall o bridd a cherrig. Gyda’i hatodiad mae’n amgáu tua 41 erw. Yn ne Cymru "
        "gyfan, dim ond caer bentir Deer Park yng ngorllewin Sir Benfro, tua 54 erw, sy’n amgáu mwy.[[cite:ggc-coflein-fawr]]",
        "Nid pentwr o gerrig rhydd wedi’u taflu ar y llethr yw’r rhagfur. Mur wedi’i adeiladu ydoedd, ag wyneb o garreg, ac "
        "mae’r Parc Cenedlaethol yn disgrifio muriau a fu unwaith tua 33 troedfedd o uchder ac 16 troedfedd o drwch.[[cite:k3b-bb-garngoch]] "
        "Hyd yn oed yn adfail mae’n anferth. Ar yr ochr orllewinol mesurodd Hogg y rhagfur syrthiedig yn 10 i 13 troedfedd o "
        "uchder ar yr ochr fewnol a rhyw 20 i 23 troedfedd ar yr wyneb allanol. Yn y gornel ogleddol, lle mae’n croesi’r grib, "
        "mae’r adfeilion tua 33 troedfedd o led ac yn dal dros 6 troedfedd o uchder.[[cite:ggc-hogg1974]]",
        "Dywedodd Hogg fod safle’r gaer fawr yn arbennig o addas i anheddiad amddiffynnol.[[cite:ggc-hogg1974]] Mae’r gaer yn "
        "lapio am ddyffryn naturiol llydan ar lwybr sy’n dringo o lawr dyffryn Tywi i’r tir uwch, ac yn y pen de-orllewinol mae’r "
        "mur yn troi allan i gynnwys atodiad isaf cysgodol o dir mwy gwastad dan res o glogwyni.[[cite:ggc-coflein-fawr]]",
        "## Pyrth y Gaer Fawr",
        "Ychydig o fryngaerau Cymru sydd â chynifer o byrth â’r Gaer Fawr. Cyfrifodd Hogg o leiaf wyth yn y prif loc: prif "
        "fynedfa â phorth dwbl yn y pen gogledd-ddwyreiniol, un porth llydan yn y de-orllewin, a chwe phorth cefn cul, pedwar "
        "drwy’r ochr ogledd-orllewinol a dau drwy’r de-ddwyrain.[[cite:ggc-hogg1974]]",
        "Roedd bron pob un o’r tramwyfeydd hyn wedi’u leinio â llechfeini tal unionsyth, a waliau sych wedi’u codi rhyngddynt. "
        "Yn y pen gogledd-ddwyreiniol pâr o dramwyfeydd cyfochrog â llechfeini yw’r prif borth. Yn y de-orllewin mae’r porth yn "
        "rhedeg drwy bentwr mawr sgri’r rhagfur, ac mae waliau sych grisiog yn dal i sefyll ar ei ochr ogleddol, yn dal y "
        "clawdd uchel o gerrig y tu hwnt yn ôl. Mae llechi rhydd yn y pyrth cefn gogledd-orllewinol yn awgrymu bod rhai o’r "
        "tramwyfeydd cul hyn wedi’u toi â chapfeini ar un adeg.[[cite:ggc-coflein-fawr,ggc-hogg1974]]",
        "Y gorau oll yw porth cefn yn y rhagfur de-ddwyreiniol, tramwyfa gul wedi’i leinio â cherrig tal ac yn dal yn glir o "
        "rwbel ar y cyfan. Awgrymodd Alice Thorne, archaeolegydd y Parc Cenedlaethol, iddo aros ar agor am iddo barhau i gael "
        "ei ddefnyddio, gan ei fod yn agos at y fferm a godwyd y tu mewn i’r gaer yn yr Oesoedd Canol.[[cite:ggc-coflein-fawr]] "
        "Nododd Hogg fod llawer tramwyfa’n dangos lle cymerwyd eu llechfeini mawr ymaith, ac y gallai rhagor o byrth cefn fod "
        "wedi’u claddu o hyd yn y rhagfur syrthiedig.[[cite:ggc-hogg1974]]",
        "## Dau Gyfnod o Adeiladu",
        "Nid mewn un tymor y codwyd Garn Goch. Cafodd Hogg olion mur cynharach, a alwodd yn Gyfnod I, o dan ac wrth ymyl rhagfur "
        "mawr Cyfnod II. Ar yr ochr ddwyreiniol gellir olrhain porth cefn cynnar cul o hyd, wedi’i wneud o gerrig llawer llai na "
        "rhai’r pyrth diweddarach.[[cite:ggc-hogg1974]] Mae’r Comisiwn Brenhinol bellach yn dyddio prif adeiladu’r gaer yn fwyaf "
        "tebygol i ddiwedd Oes yr Efydd neu i Oes yr Haearn, ac yn caniatáu y gall gynnwys henebion hŷn fyth.[[cite:ggc-coflein-fawr]] "
        "Mae’r Parc Cenedlaethol yn ei disgrifio fel safle anheddu mawr o Oes yr Haearn, lle prysur ar ben y bryn tua 2,500 o "
        "flynyddoedd yn ôl.[[cite:k3b-bb-garngoch]]",
        "Mae gan y gaer fach ei hanes adeiladu ei hun. Cafodd Hogg fod dau gyfnod i’r Gaer Fach hefyd, ac na orffennwyd yr ail "
        "erioed. Saif ar fryncyn hirgrwn serth tua 695 troedfedd uwch y môr, wedi’i chysylltu â’r gaer fawr gan fwlch tua 40 "
        "troedfedd yn is.[[cite:ggc-hogg1974]] Mae’r Parc Cenedlaethol yn darllen y gwaith anorffen fel caer a adawyd ar ganol "
        "ei hailgodi.[[cite:k3b-bb-garngoch]]",
        "## Y Garnedd ar y Copa",
        "Ar y copa uchaf y tu mewn i’r Gaer Fawr gorwedd twmpath mawr o gerrig rhydd tua 180 troedfedd o hyd a 65 troedfedd o "
        "led, wedi’i bentyrru ar graig naturiol fel ei fod yn edrych yn dalach fyth o’r gogledd-ddwyrain. Barnodd Hogg, a’i "
        "mesurodd, ei fod bron yn sicr yn garnedd gladdu, o Oes yr Efydd neu o’r Oes Neolithig, a thybiai fod Oes yr Efydd braidd "
        "yn fwy tebygol.[[cite:ggc-coflein-cairn]] Y naill ffordd neu’r llall mae’n hŷn na’r muriau sydd o’i chwmpas. Ni "
        "chwalodd adeiladwyr y gaer hi am gerrig. Codasant eu tref o’i hamgylch a gadael bedd eu cyndadau’n sefyll ar ben y "
        "bryn.",
        "Mae Garn Goch yn rhannu hyn â chaerau cerrig mawr eraill Cymru. Yn Foel Drygarn ym Mynyddoedd y Preseli, ym Mhen Dinas "
        "uwchben Aberystwyth ac yn Nhre’r Ceiri ar benrhyn Llŷn, mae carneddau hŷn hefyd wedi goroesi y tu mewn i’r muriau "
        "diweddarach, ac mae’r Comisiwn Brenhinol yn tynnu’r un wers ohonynt: roedd pobl y caerau’n anrhydeddu eu hynafiaid "
        "pell.[[cite:ggc-coflein-fawr]] Efallai mai’r twmpath hwn yw’r union garn goch a roddodd ei enw i’r bryn.",
        "## Beth Oedd y Tu Mewn",
        "Pant llydan yw tu mewn y gaer fawr, â phwll a thir corsiog yn ei ganol, a brigiadau craig yma a thraw. Efallai mai "
        "brigiad o lechfaen yn y rhan ddwyreiniol a roddodd rai o feini mawr y pyrth. Gellir gweld llwyfan crwn un tŷ wedi’i "
        "dorri i’r graig yng nghanol deheuol y gaer, ac ychydig i’r gogledd ohono cafodd Toby Driver o’r Comisiwn Brenhinol faen "
        "hir isel tua 3 troedfedd o uchder ym Medi 2009.[[cite:ggc-coflein-fawr]]",
        "Nid yw’r rhan fwyaf o dai tref Oes yr Haearn wedi gadael ôl ar yr wyneb. Mae’r Comisiwn Brenhinol yn disgwyl mai o bren "
        "y’u codwyd ac y byddai arolwg geoffisegol mawr, neu gloddio gofalus, yn dod o hyd iddynt.[[cite:ggc-coflein-fawr]] Roedd "
        "y pwll ei hun yn un o gryfderau mawr y gaer. Ychydig o ddŵr oedd gan lawer caer ar ben bryn, ond yma roedd pwll y tu mewn "
        "i’r muriau, a sylwodd pob ymwelydd yn y bedwaredd ganrif ar bymtheg arno.[[cite:ggc-williams1853,ggc-laws1893]]",
        "Ymhell ar ôl Oes yr Haearn roedd y bryn yn dal i gael ei ddefnyddio. Yng nghanol y gaer saif sylfeini clogfeini tŷ "
        "hirsgwar o’r Oesoedd Canol ac, i’r gogledd ohono, ysgubor tua 100 troedfedd o hyd. Gall ysgubor o’r maint hwnnw "
        "awgrymu gwaith ystâd fynachaidd.[[cite:ggc-coflein-fawr]] I’r gorllewin o’r gaer cafwyd darn o grochenwaith, wedi’i "
        "droi ar olwyn efallai, yn y bwlch un tro, a’i gadw wedyn yn Nerwydd.[[cite:ggc-coflein-fawr]]",
        "## Daw’r Hynafiaethwyr, 1853",
        "Denodd Garn Goch yr hynafiaethwyr yn gynnar. Yn 1853 darllenodd Mr Fitzwilliams bapur gan yr Archddiacon John Williams i "
        "Gymdeithas Hynafiaethau Cymru yn Aberhonddu. Disgrifiodd yr Archddiacon fynydd ar wahân ar lan chwith Tywi, yn edrych i lawr ar Ddinefwr a "
        "Grongar, ac wedi’i goroni ag ‘adfeilion caer anferth na allai dim ond ymdrech gref o rym unedig fod wedi’i "
        "chodi’.[[cite:ggc-williams1853]]",
        "Nododd y ddau wersyll, mur y mwyaf yn rhedeg tua hanner milltir o’i amgylch, y pwll yn ei ganol, a phorth mawr yn wynebu’r "
        "gaer leiaf a’i lawr craig wedi’i rychu’n ddwfn gan draffig. Daliai fod Carn Goch yn gaer hynafol iawn, a gofynnodd am i "
        "beiriannydd milwrol o farics Caerfyrddin, tua 17 milltir i ffwrdd, neu Aberhonddu, tua 30, ei harolygu.[[cite:ggc-williams1853]]",
        "Yn y drafodaeth a ddilynodd, credai un aelod mai bedd cadlywydd a fu farw yno oedd y garnedd. Gofynnodd un arall, Thomas "
        "Stephens, ai Rhufeinig oedd y gaer, gan fod y gair coch i’w gael yn enwau rhai safleoedd Rhufeinig.[[cite:ggc-williams1853]] "
        "Mae amser wedi setlo’r cwestiwn. Gwaith y Brythoniaid yw’r muriau, a godwyd ganrifoedd cyn i’r llengoedd ddod.[[cite:ggc-coflein-fawr,k3b-bb-garngoch]]",
        "## Cario’r Cerrig Ymaith, 1855",
        "Ddwy flynedd yn ddiweddarach cyfarfu’r Gymdeithas yn Llandeilo, a ddydd Gwener 31 Awst 1855 dringodd ei haelodau Garn "
        "Goch. Barnasant ei bod yn fwy o faint na chaer enwog Caterthun yn yr Alban. O edrych yn fanwl, gwelsant mai malurion "
        "muriau a fu unwaith wedi’u codi’n iawn oedd y pentyrrau hir o gerrig, a disgrifiasant ddwy dramwyfa drwyddynt, wedi’u "
        "leinio bob hyn a hyn â cherrig gwastad mawr ar eu pennau a’u toi â chapfeini a llechi’n gorgyffwrdd.[[cite:ggc-cambrians1855]] "
        "Dyma’r pyrth â llechfeini y mae’r Comisiwn Brenhinol yn eu cofnodi heddiw.[[cite:ggc-coflein-fawr]]",
        "Y noson honno darllenodd yr Archddiacon ail bapur ar Garn Goch. Yna daeth newyddion gwaeth. Dywedwyd bod cerrig wedi’u "
        "cario o Garn Goch y diwrnod cynt. Roedd y bryn yn eiddo i bum gŵr bonheddig, ac addawodd un ohonynt, a oedd yn "
        "bresennol, wneud ei orau i’w atal; addawodd yr Arglwydd Dinefwr a Mr Jones o Bantglas ddefnyddio’u dylanwad ar y lleill. "
        "Ar Drichrug, filltir a hanner i’r de-orllewin, roedd dwy o’r tair carnedd a roddodd i’r bryn hwnnw ei enw eisoes wedi’u "
        "cario ymaith i godi clawdd.[[cite:ggc-cambrians1855]]",
        "## Edward Laws a’r Ddinas ar y Bryn",
        "Dychwelodd y Gymdeithas i Landeilo ym mis Awst 1892, a ddydd Gwener 12 Awst dringodd ei haelodau Garn Goch eto. Soniodd ei "
        "hadroddiad am furiau o ‘waith seiclopaidd’, tua phymtheg erw o faint, bron 2,000 troedfedd o hyd a 580 troedfedd o "
        "led, y muriau sych yn dal tua 16 troedfedd o uchder ac o drwch anferth, â phwll braf ger y canol, a mynedfeydd wedi’u "
        "trefnu fel rhai Tre’r Ceiri.[[cite:ggc-laws1893]]",
        "Edward Laws, hanesydd de Sir Benfro, a roddodd yr anerchiad ar y bryn. Dywedodd ei fod wedi ymgymryd ‘â disgrifio "
        "dinas, oherwydd dyna a fu Carn Goch’. Roedd wedi cael sglodyn fflint ar y cerrig, a rhwng y gwersylloedd ddarn garw o "
        "grochenwaith wedi’i droi ar olwyn. Profai’r cyflenwad dŵr a maint y gwaith, meddai, gydweithrediad poblogaeth fawr "
        "iawn, a chredai mai pobl a ddefnyddiai efydd a gododd y muriau. Hon, meddai, oedd y gaer fwyaf yn siroedd y de.[[cite:ggc-laws1893]]",
        "Gorffennodd Laws â rhybudd. Pe bai’n cloddio yng Ngharn Goch, byddai’n glanhau’r pwll, yn archwilio’r lloc mewnol a’r "
        "garnedd; ond dylid gwneud y cyfan gan ddwylo medrus, oherwydd gwnâi pwy bynnag a ddinistriai greiriau’r gorffennol o "
        "chwilfrydedd ofer gam mawr.[[cite:ggc-laws1893]]",
        "## Arolwg Hogg a’r Drôn",
        "Daeth yr arolwg modern llawn cyntaf ddechrau’r 1970au, pan gynlluniodd Hogg y caerau i’r Comisiwn Brenhinol o luniau a "
        "dynnwyd o’r awyr yn arbennig i’r diben, fel y gellid rhoi cyfuchliniau i’r tir a gosod pob nodwedd yn union. Fe’i "
        "cyhoeddodd yn Archaeologia Cambrensis yn 1974.[[cite:ggc-coflein-fawr,ggc-hogg1974]] Yn 2019 gwnaeth Mark Walters fodel "
        "tri dimensiwn newydd o’r gaer o luniau drôn i’r Parc Cenedlaethol.[[cite:ggc-coflein-fawr]] Cynhaliodd Archaeology Wales "
        "friff gwylio ar y bryn yn 2014.[[cite:ggc-coflein-fach]]",
        "Ni wnaed cloddiad llawn y tu mewn i’r gaer fawr eto. Mae’r Parc Cenedlaethol, sy’n berchen arni ac yn gofalu amdani, yn "
        "ei chadw’n fryn agored, ac mae’r cwestiynau yr oedd Laws am eu hateb, oed y pwll, y tai a’r garnedd, yn dal i aros am "
        "raw ofalus.[[cite:ggc-coflein-fawr,k3b-bb-garngoch]]",
        "## Ymweld â Garn Goch",
        "Bryn agored yw Garn Goch, yn eiddo i Awdurdod Parc Cenedlaethol Bannau Brycheiniog ac yn cael ei reoli ganddo.[[cite:ggc-coflein-fawr]] "
        "Mae llwybrau’n dringo iddo o’r lôn uwchben Bethlehem, ac mae Ffordd y Bannau’n mynd drwy ei muriau adfeiliedig ar ei "
        "chymal o Gastell Carreg Cennen i Fethlehem.[[cite:k3b-bb-beaconsway]] O’r copa mae dyffryn Tywi’n agor islaw, a "
        "Dinefwr ar ei graig i lawr yr afon tua Llandeilo.[[cite:ggc-williams1853]]",
        "Cofeb i Frythoniaid Ystrad Tywi yw Garn Goch. Codasant fwy na milltir o fur carreg, gosod pyrth o lechfeini mawr ynddo, "
        "cadw pwll o ddŵr yn ei galon a gadael bedd eu hynafiaid yn sefyll ar y copa. Daeth hynafiaethwyr i ryfeddu ati, daeth "
        "chwarelwyr i gymryd ei cherrig, a daeth arolygwyr i’w mesur. Mae’r muriau wedi goroesi pob un ohonynt, ac maent yn dal "
        "i sefyll ar y grib goch uwchben Tywi.",
        "-> place-bethlehem.html | Bethlehem: y pentref islaw Garn Goch",
        "-> place-dinefwr.html | Dinefwr, prif lys Deheubarth",
        "-> place-carregcennen.html | Castell Carreg Cennen",
        "-> place-trerceiri.html | Tre’r Ceiri, tref y cewri",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
