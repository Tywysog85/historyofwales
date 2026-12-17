"""Cefn Carnedd, Llandinam, Powys: the multivallate hillfort on the spur between the Severn and the Cerist above the
Caersws basin, one of the hills named as the place of Caradog's last battle against Ostorius Scapula in AD 51.
A ten-minute hillfort page (batch 3, 17 December 2026); the place id is "cefn-carnedd", so the page is
place-cefn-carnedd.html.

Sources read 17 Dec 2026 (prefix cfc-): Coflein (RCAHMW) 94016 the hillfort (T. Driver, 2007) and 403831 the possible
battle site (RCAHMW 2010, citing J. E. Lloyd 1912 and J. K. S. St Joseph, Antiquity 35, 1961), read in the browser on
the PC; CPAT's Caersws historic landscape pages (characterisation and settlement history); 'The Site of the Last
Battle of Caractacus', Arch. Camb. 2nd series II (April 1851), quoting Hartshorne's Salopia Antiqua (1841),
archive.org; the Rev. David Davies, 'Roman Remains at Caersws', Arch. Camb. 3rd series III (April 1857), archive.org;
'Ancient Arwystli', Arch. Camb. 3rd series XIV (January 1868), archive.org; Edward Lhuyd's Parochialia, as printed in
the Montgomeryshire Collections 37 (1915) (Welsh Journals snippet); 'Powysiana', Montgomeryshire Collections 58
(1963) (Welsh Journals snippet). Older keys reused: b3a-tac12-caradog (Tacitus, Annals XII), d11s-coflein-caersws
(Caersws Roman fort). House rules: Caradog a king of the Britons; no doubt words; miles."""
from person_long_common import src

LONG, CITES = {}, {}

_IA = "https://archive.org/details/"
_RC = ("Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW)",
       "Comisiwn Brenhinol Henebion Cymru (CBHC)")

CITES["cfc-coflein-fort"] = src(
    "Coflein 94016", "Coflein 94016", "Cefn Carnedd Hillfort, near Caersws (NPRN 94016)",
    _RC[0] + "; T. Driver, 20 July 2007", _RC[1] + "; T. Driver, 20 Gorffennaf 2007",
    "An elongated enclosure about 437 m by 84 m on the summit of Cefn Carnedd, with entrances on the north-east and "
    "south-west; scarps with triple banks and ditches on the north-west forming a ‘barbican’ enclosure with an outer "
    "inturned entrance before the north-east gate; a bank and ditch cut off about 130 m by 68 m at the south-west end; "
    "an original enclosure about 235 m long seems to have been extended north-east, the old rampart visible from the "
    "air, so the cross-bank is later; recent air photography found complex earthworks on the north and a major "
    "north-west gateway that may have replaced the original ridge-top west gate; erosion shows coarse shale rubble and "
    "earth, little sign of massive stonework; around the main west gate much of the shale has a reddish hue and seems "
    "burnt, which ‘could suggest a burning episode at one time’; the central rock-cut ditch on the north-east was "
    "waterlogged, with good potential for buried remains; the north-east defences take in a spring still active; two "
    "sherds of Very Coarse Pottery, used to carry salt from the Midlands plain, found by fieldwalking in the 1970s "
    "(Guilbert and Morris, Archaeology in Wales 19, 1979); a possible sling-shot, a smooth river cobble about 2½ by 2 inches, "
    "found about 140 m west of the west gate.",
    "Lloc hirgul tua 437 m wrth 84 m ar gopa Cefn Carnedd, â mynedfeydd ar y gogledd-ddwyrain a’r de-orllewin; llethrau "
    "serth â thri chlawdd a thair ffos ar y gogledd-orllewin yn ffurfio lloc ‘barbican’ â mynedfa allanol wedi’i throi i "
    "mewn o flaen y porth gogledd-ddwyreiniol; clawdd a ffos yn torri ymaith tua 130 m wrth 68 m yn y pen de-orllewinol; "
    "ymddengys i loc gwreiddiol tua 235 m o hyd gael ei estyn tua’r gogledd-ddwyrain, a’r hen ragfur i’w weld o’r awyr, "
    "felly mae’r clawdd croes yn ddiweddarach; cafodd lluniau awyr diweddar wrthgloddiau cymhleth ar y gogledd a phorth "
    "mawr gogledd-orllewinol a allai fod wedi disodli’r porth gorllewinol gwreiddiol ar y grib; dengys erydu rwbel siâl "
    "bras a phridd, heb fawr o ôl gwaith cerrig mawr; o amgylch y prif borth gorllewinol mae lliw cochlyd ar lawer o’r "
    "siâl ac mae’n ymddangos wedi’i losgi, a ‘could suggest a burning episode at one time’; roedd y ffos ganol a dorrwyd i’r "
    "graig ar y gogledd-ddwyrain yn ddwrlawn, â photensial da i olion claddedig; mae’r amddiffynfeydd gogledd-ddwyreiniol "
    "yn cynnwys ffynnon sy’n dal i lifo; dau ddarn o Grochenwaith Bras Iawn, a ddefnyddid i gario halen o wastadedd "
    "Canolbarth Lloegr, a gafwyd wrth gerdded caeau yn y 1970au (Guilbert a Morris, Archaeology in Wales 19, 1979); carreg "
    "dafl bosibl, carreg afon lefn tua 2½ wrth 2 fodfedd, a gafwyd tua 140 m i’r gorllewin o’r porth gorllewinol.",
    url="https://coflein.gov.uk/en/site/94016")

CITES["cfc-coflein-battle"] = src(
    "Coflein 403831", "Coflein 403831", "Cefn Carnedd: Possible Battle Site, near Caersws (NPRN 403831)",
    _RC[0] + "; 19 April 2010", _RC[1] + "; 19 Ebrill 2010",
    "Caratacus organised the resistance of the Silures and Ordovices to the Romans; the places suggested for his final "
    "defeat in AD 51 include Caer Caradoc near Church Stretton, Caer Caradoc or Gaer Ditches near Clun, Coxall Knoll, "
    "Cefn Carnedd near Caersws and the Breiddin near Welshpool (J. E. Lloyd, A History of Wales, 1912, p. 53); Dr St "
    "Joseph suggested that Cefn Carnedd was a stronghold of the Ordovices and that it and its surroundings were the site "
    "of the defeat of Caractacus by the Romans in AD 51 (Antiquity 35, 1961, 270–1); burnt shale at the west gate and a "
    "possible sling-shot noted on a visit of 19 March 2007.",
    "Trefnodd Caradog wrthwynebiad y Silwriaid a’r Ordoficiaid i’r Rhufeiniaid; ymhlith y mannau a awgrymwyd ar gyfer ei "
    "orchfygiad olaf yn 51 OC mae Caer Caradoc ger Church Stretton, Caer Caradoc neu Gaer Ditches ger Clun, Coxall Knoll, "
    "Cefn Carnedd ger Caersŵs a’r Breiddin ger y Trallwng (J. E. Lloyd, A History of Wales, 1912, t. 53); awgrymodd Dr St "
    "Joseph mai cadarnle’r Ordoficiaid oedd Cefn Carnedd ac mai hi a’i chyffiniau oedd safle gorchfygu Caradog gan y "
    "Rhufeiniaid yn 51 OC (Antiquity 35, 1961, 270–1); nodwyd siâl llosg wrth y porth gorllewinol a charreg dafl bosibl ar "
    "ymweliad 19 Mawrth 2007.",
    url="https://coflein.gov.uk/en/site/403831")

CITES["cfc-cpat"] = src(
    "CPAT", "CPAT", "Caersws Basin historic landscape: characterisation and settlement history",
    "Clwyd-Powys Archaeological Trust (now Heneb)", "Ymddiriedolaeth Archaeolegol Clwyd-Powys (Heneb bellach)",
    "The Caersws basin is a natural arena in the centre of mid Wales ringed by hills of 300 to 400 m, its flat floor "
    "rising only 20 m from east to west, with the Carno and Trannon joining the Severn at Caersws; the Ordovices were the "
    "dominant people of the region in the Iron Age; Cefn Carnedd, north-west of Llandinam on the upland spur between "
    "the Severn and the Cerist, has multiple banks and ditches enclosing over 3 ha and may have been the focus of a "
    "tribal grouping ruling the basin, the nearest comparable forts 7 to 10 miles away along the Severn; unexcavated, "
    "perhaps occupied from about 700–800 BC to the Roman conquest as a fortified village of roundhouses; a "
    "predominantly pastoral economy likely; Tacitus tells of a final battle in Ordovician land on a steep hill behind a "
    "treacherous river, and Cefn Carnedd is ‘one of the places which it has been thought may have been the site of the "
    "battle’; Roman forts at Llwyn-y-brain and Caersws followed, the later fort built about AD 75 near the meeting of the "
    "Carno and the Severn.",
    "Mae basn Caersŵs yn arena naturiol yng nghanol canolbarth Cymru wedi’i amgylchynu gan fryniau 300 i 400 m, a’i lawr "
    "gwastad yn codi dim ond 20 m o’r dwyrain i’r gorllewin, a Charno a Threannon yn ymuno â Hafren yng Nghaersŵs; yr "
    "Ordoficiaid oedd prif bobl y rhanbarth yn Oes yr Haearn; mae gan Gefn Carnedd, i’r gogledd-orllewin o Landinam ar y "
    "sbardun rhwng Hafren a Cherist, sawl clawdd a ffos yn amgáu dros 3 ha, a gallai fod yn ganolfan grŵp llwythol a "
    "reolai’r basn, a’r caerau tebyg agosaf 7 i 10 milltir i ffwrdd ar hyd Hafren; heb ei chloddio, wedi’i meddiannu "
    "efallai o tua 700–800 CC hyd y goncwest Rufeinig fel pentref caerog o dai crwn; economi fugeiliol yn bennaf yn "
    "debygol; mae Tacitus yn adrodd am frwydr olaf yng ngwlad yr Ordoficiaid ar fryn serth y tu ôl i afon dwyllodrus, ac "
    "mae Cefn Carnedd yn ‘one of the places which it has been thought may have been the site of the battle’; dilynodd "
    "caerau Rhufeinig yn Llwyn-y-brain a Chaersŵs, a’r gaer ddiweddarach wedi’i chodi tua 75 OC ger cymer Carno a Hafren.",
    url="https://cpat.org.uk/projects/longer/histland/caersws/swsset.htm")

CITES["cfc-ac1851"] = src(
    "Arch. Camb., 1851", "Arch. Camb., 1851",
    "‘The Site of the Last Battle of Caractacus’ (read at Dolgellau), Archaeologia Cambrensis, new series, vol. II (April 1851)",
    "Cambrian Archaeological Association; archive.org", "Cymdeithas Hynafiaethau Cymru; archive.org",
    "From the days of Camden antiquaries have sought the spot; the places favoured by the best authors are Caer Caradoc "
    "between Knighton and Clun, Coxall Knoll near Leintwardine, the Breiddin, and Cefn Carnedd, ‘a mountain near "
    "Llandinam, in Montgomeryshire, and on the western bank of the river Severn’, to which all objections but one had "
    "been found; Mr Hartshorne (Salopia Antiqua, pp. 61–4) chose Cefn Carnedd as having ‘well founded claims to take "
    "pre-eminence of all’, free of the geographical objection he raised against the Breiddin: ‘Cefn Carnedd adapts the "
    "figure of its entrenchments to the shape of its own summit, which is a very elongated parallelogram, about 500 paces "
    "long, and 200 broad, the angles being rounded’, with a single rampart on the north-west and a double one on the "
    "north-east, ‘from which quarter the attack upon its possessors would be made’; the writer finds some discrepancies "
    "with Tacitus at Cefn Carnedd too.",
    "Ers dyddiau Camden bu hynafiaethwyr yn chwilio am y fan; y mannau a ffefrir gan yr awduron gorau yw Caer Caradoc rhwng "
    "Trefyclo a Chlun, Coxall Knoll ger Leintwardine, y Breiddin, a Chefn Carnedd, ‘a mountain near Llandinam, in "
    "Montgomeryshire, and on the western bank of the river Severn’, y cafwyd gwrthwynebiadau i bob un ond hwn; dewisodd Mr "
    "Hartshorne (Salopia Antiqua, tt. 61–4) Gefn Carnedd fel un â ‘well founded claims to take pre-eminence of all’, heb y "
    "gwrthwynebiad daearyddol a gododd yn erbyn y Breiddin: ‘Cefn Carnedd adapts the figure of its entrenchments to the "
    "shape of its own summit, which is a very elongated parallelogram, about 500 paces long, and 200 broad, the angles "
    "being rounded’, ag un rhagfur ar y gogledd-orllewin a dau ar y gogledd-ddwyrain, ‘from which quarter the attack upon "
    "its possessors would be made’; mae’r awdur yn cael rhai anghysondebau â Thacitus yng Nghefn Carnedd hefyd.",
    url=_IA + "sim_archaeologia-cambrensis_1851-04_2_6")

CITES["cfc-davies1857"] = src(
    "Davies, 1857", "Davies, 1857",
    "Rev. David Davies, ‘Roman Remains at Caersws’, Archaeologia Cambrensis, 3rd series, vol. III (April 1857)",
    "Cambrian Archaeological Association; archive.org", "Cymdeithas Hynafiaethau Cymru; archive.org",
    "The district is full of camps and entrenchments, ‘the largest camp in the county being at Cefn-Carnedd, about a mile "
    "south of the spot’; one zealous and learned antiquary has placed the battle with Caractacus on Cefn Carnedd, a mile "
    "south of the Roman station; ‘if Mr. Hartshorne’s supposition … was at Cefn Carnedd, that general, having his soldiers "
    "posted at Caersws, would have three streams to wade through in reaching the camp of the British army. The “objectus "
    "amnis,” “additum vallum,” and the “imminentia juga” of Tacitus are all to be found here’; the Severn has shifted "
    "its course full half a mile in this valley; ‘a piece of silver, probably the hilt of a sword, and a fine quern, the "
    "latter now in the possession of the Hon. H. H. Tracy, were dug up in the large camp to the south on Cefn Carnedd’; "
    "digging resumed in March 1855.",
    "Mae’r ardal yn llawn gwersylloedd a ffosydd, ‘the largest camp in the county being at Cefn-Carnedd, about a mile "
    "south of the spot’; mae un hynafiaethydd brwd a dysgedig wedi gosod y frwydr â Charadog ar Gefn Carnedd, filltir i’r "
    "de o’r orsaf Rufeinig; ‘if Mr. Hartshorne’s supposition … was at Cefn Carnedd, that general, having his soldiers "
    "posted at Caersws, would have three streams to wade through in reaching the camp of the British army. The “objectus "
    "amnis,” “additum vallum,” and the “imminentia juga” of Tacitus are all to be found here’; mae Hafren wedi symud ei "
    "chwrs hanner milltir lawn yn y dyffryn hwn; ‘a piece of silver, probably the hilt of a sword, and a fine quern, the "
    "latter now in the possession of the Hon. H. H. Tracy, were dug up in the large camp to the south on Cefn Carnedd’; "
    "ailddechreuwyd cloddio ym Mawrth 1855.",
    url=_IA + "sim_archaeologia-cambrensis_1857-04_3_10")

CITES["cfc-arwystli1868"] = src(
    "Arch. Camb., 1868", "Arch. Camb., 1868",
    "‘Ancient Arwystli’, Archaeologia Cambrensis, 3rd series, vol. XIV (January 1868), 5–8",
    "Cambrian Archaeological Association; archive.org", "Cymdeithas Hynafiaethau Cymru; archive.org",
    "The camp occupies the whole summit of Cefn Carnedd, a hill ‘which commands the entrance of the upper vale of the "
    "Severn on the right, and of the valley of the Carno on the left’, equally distant from Caersws and Llandinam; one of "
    "the largest camps in the county, nearly oval, south-west to north-east, measured at 650 yards by an average 200; a "
    "cross-rampart about 150 yards from the west end divides it, the smaller part the stronger; at the opposite end, "
    "where the hill slopes more gently to the river, ‘no less than three broad deep ditches, with their accompanying "
    "ramparts’; no systematic excavation, but ‘part of a sword and a fine quern have been dug up by some labourers’; the "
    "view takes in Caersws, Llanwnog, Trefeglwys and Llandinam, distant Plynlimon, the Van, Pen-y-gaer and Pen-clun; "
    "Gaer Fechan, the small fort, named probably in contrast to it, a mile and a quarter to the south; Pennant called it ‘a British post surrounded by a number of fosses, from one to five’; a farmhouse was built on it in 1863.",
    "Mae’r gwersyll yn llenwi holl gopa Cefn Carnedd, bryn ‘which commands the entrance of the upper vale of the Severn "
    "on the right, and of the valley of the Carno on the left’, yr un mor bell o Gaersŵs a Llandinam; un o wersylloedd "
    "mwyaf y sir, bron yn hirgrwn, o’r de-orllewin i’r gogledd-ddwyrain, wedi’i fesur yn 650 llath wrth 200 ar gyfartaledd; "
    "mae rhagfur croes tua 150 llath o’r pen gorllewinol yn ei rannu, a’r rhan leiaf yw’r gryfaf; yn y pen arall, lle "
    "mae’r bryn yn goleddu’n fwy graddol at yr afon, ‘no less than three broad deep ditches, with their accompanying "
    "ramparts’; dim cloddio trefnus, ond ‘part of a sword and a fine quern have been dug up by some labourers’; mae’r "
    "olygfa’n cynnwys Caersŵs, Llanwnnog, Trefeglwys a Llandinam, Pumlumon yn y pellter, y Fan, Pen-y-gaer a Phen-clun; "
    "Gaer Fechan, y gaer fach, a enwyd yn ôl pob tebyg mewn cyferbyniad â hi, filltir a chwarter i’r de; galwodd Pennant hi’n ‘a British post surrounded by a number of fosses, from one to five’; codwyd ffermdy arni yn 1863.",
    url=_IA + "sim_archaeologia-cambrensis_1868-01_14_53")

CITES["cfc-lhuyd"] = src(
    "Lhuyd, Parochialia", "Lhuyd, Parochialia",
    "Edward Lhuyd, Parochialia (answers of about 1698), Caersws, printed in ‘Lhwyd’s Parochialia’, Collections Historical and Archaeological relating to Montgomeryshire 37 (1915), 312",
    "Powysland Club; read on Welsh Journals, National Library of Wales",
    "Clwb Powysland; darllenwyd ar Gylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Eastward from the town is a place called Rhos-ddiarbed, ‘where a bloudy Battle was fought (as we have by "
    "Tradition), whence the place came to be so-called’, in the parish of Llandinam, with a trench and a very big mound "
    "or barrow; ‘There are works (about a quarter of a mile westward from the Town) upon a place called Cefn-Carnedd much "
    "like the former’; about half a mile south of Cefn Carnedd ‘a very famous Trench upon the top of a Hill above "
    "Llandinam Church and within the Trench a house called Gaer-fechan’.",
    "I’r dwyrain o’r dref mae lle o’r enw Rhos-ddiarbed, ‘where a bloudy Battle was fought (as we have by Tradition), "
    "whence the place came to be so-called’, ym mhlwyf Llandinam, â ffos a thwmpath neu grug mawr iawn; ‘There are works "
    "(about a quarter of a mile westward from the Town) upon a place called Cefn-Carnedd much like the former’; tua hanner "
    "milltir i’r de o Gefn Carnedd ‘a very famous Trench upon the top of a Hill above Llandinam Church and within the "
    "Trench a house called Gaer-fechan’.",
    url="https://journals.library.wales/view/1238716/1240391/311")

CITES["cfc-montcoll1963"] = src(
    "Mont. Coll., 1963", "Mont. Coll., 1963",
    "‘Powysiana’, Montgomeryshire Collections 58 (1963), 194",
    "Powysland Club; read on Welsh Journals, National Library of Wales",
    "Clwb Powysland; darllenwyd ar Gylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "‘CEFN CARNEDD (LLANDINAM). The claim that this hill is the site of the last stand of Caractacus is strongly upheld "
    "by Dr. J. K. S. St. Joseph’.",
    "‘CEFN CARNEDD (LLANDINAM). The claim that this hill is the site of the last stand of Caractacus is strongly upheld "
    "by Dr. J. K. S. St. Joseph’.",
    url="https://journals.library.wales/view/1264487/1266920/193")

LONG["cefn-carnedd"] = dict(
    en=[
        "On a long spur above the upper Severn, between the villages of Caersws and Llandinam in Montgomeryshire, lies one "
        "of the strongest hillforts of mid Wales. Cefn Carnedd crowns the ridge between the Severn and its tributary the "
        "Cerist, with triple banks and ditches on its most open side, and it looks out over the whole of the Caersws "
        "basin.[[cite:cfc-coflein-fort,cfc-cpat]] It was a stronghold of the Ordovices, the people of the hills of mid and "
        "north Wales, and for more than 150 years it has been named as one of the places where Caradog, king of the Britons, "
        "fought his last battle against Rome in AD 51.[[cite:cfc-coflein-battle,cfc-ac1851]]",
        "This page looks at what the hill itself shows, what the antiquaries found and argued about, and why so many have "
        "looked to this spur for the scene of the most famous battle of the Britons.",
        "## The Hill Above the Caersws Basin",
        "The Caersws basin is a natural arena in the centre of mid Wales. A rim of low hills, between about 1,000 and 1,300 "
        "feet high, surrounds a wide, flat floor where the Carno and the Trannon flow into the Severn. Roads have met here "
        "since Roman times, and the place has always mattered to whoever wished to control mid Wales.[[cite:cfc-cpat]]",
        "Cefn Carnedd stands on the south-west side of this arena, on the upland spur between the Severn and the Cerist, "
        "north-west of Llandinam.[[cite:cfc-cpat]] A writer in Archaeologia Cambrensis in 1868 described how the hill "
        "commands the entrance to the upper vale of the Severn on one side and the valley of the Carno on the other, and how "
        "it lies an equal distance from Caersws and from Llandinam. From the top, he wrote, the eye takes in the villages of "
        "Caersws, Llanwnnog, Trefeglwys and Llandinam, with Plynlimon in the distance and the hills of the Van, Pen-y-gaer "
        "and Pen-clun.[[cite:cfc-arwystli1868]]",
        "## The Shape of the Fort",
        "The Royal Commission describes Cefn Carnedd as a long enclosure about 480 yards by 90 yards that fills the summit of "
        "the hill, with entrances at the north-east and south-west ends.[[cite:cfc-coflein-fort]] The Clwyd-Powys "
        "Archaeological Trust gives the area inside its banks as more than 7 acres.[[cite:cfc-cpat]]",
        "The fort was not built all at once. An original enclosure about 260 yards long seems to have been extended to the "
        "north-east, and the line of its first north-eastern rampart can still be seen from the air. At the south-west end a "
        "bank and ditch cut off an area of about 140 by 75 yards, and since the original fort was extended, the Royal "
        "Commission reads this cross-bank as a later addition.[[cite:cfc-coflein-fort]]",
        "On the north-west the defences are strongest. There, steep scarps carry three banks and three ditches, forming an "
        "outer enclosure like a barbican, with its own inturned entrance in front of the north-east gate. Recent air "
        "photographs have found more earthworks on the north side, including a major north-west gateway that may have "
        "replaced the first gate on the ridge top at the west.[[cite:cfc-coflein-fort]] The writer of 1868 saw the same "
        "plan: at the end where the hill slopes gently towards the river, ‘no less than three broad deep ditches, with their "
        "accompanying ramparts’, showing the side from which the defenders expected attack.[[cite:cfc-arwystli1868]]",
        "The ramparts are built mostly of coarse shale rubble and earth, the stone of the hill itself, with little sign of "
        "great stone walls where erosion has opened them, although such walls may lie deeper where the ramparts are best "
        "preserved.[[cite:cfc-coflein-fort]]",
        "## The Burnt Gate",
        "In March 2007 Toby Driver of the Royal Commission walked the fort and found something striking. Around the main "
        "west gate, where burrowing animals and livestock had worn into the rampart, much of the shale rubble had a reddish "
        "colour and seemed to have been burnt. It was the same all around the gate. The Royal Commission records that this "
        "could point to a time when the gate was burned.[[cite:cfc-coflein-fort,cfc-coflein-battle]]",
        "On the same visit he found, about 150 yards west of the west gate, a smooth oval river cobble about 2½ inches by 2 "
        "inches lying on the grass. The track it had rolled from held only the broken shale of the hill, with no imported "
        "cobbles, and its place on the slope below the defences fits well with a sling-stone thrown from the fort that came "
        "to rest outside it.[[cite:cfc-coflein-fort]]",
        "## Water and Salt",
        "The fort held its own water. Where the north-eastern defences come down to the main east gate they take in a spring "
        "that still flows today. The middle of the three ditches on that side was cut into the rock, and on the Royal "
        "Commission’s visit it lay waterlogged, with standing water and boggy ground, which promises that remains of plants "
        "and other material may survive in it.[[cite:cfc-coflein-fort]]",
        "In the 1970s, walking the fields of the fort, archaeologists picked up two pieces of a coarse kind of pottery made to "
        "carry salt. Salt in containers of this sort was traded from the plain of the English Midlands in prehistoric times, "
        "and the sherds show that the people of Cefn Carnedd were part of that trade.[[cite:cfc-coflein-fort]]",
        "## Finds of the Nineteenth Century",
        "No full excavation has ever been made at Cefn Carnedd, but the hill has given up a few things by chance. In 1857 the "
        "Rev. David Davies, who dug at the Roman fort of Caersws, recorded that ‘a piece of silver, probably the hilt of a "
        "sword, and a fine quern’ had been dug up in the great camp on Cefn Carnedd, and that the quern was then kept by the "
        "Hon. H. H. Tracy.[[cite:cfc-davies1857,d11s-coflein-caersws]] The writer of 1868 recorded the same finds as part of a "
        "sword and a fine quern found by labourers.[[cite:cfc-arwystli1868]] A quern is a hand mill for grinding corn, and it "
        "speaks of homes and daily bread on the hill.",
        "Davies called Cefn Carnedd the largest camp in the county.[[cite:cfc-davies1857]] The writer of 1868 measured it at "
        "650 yards by about 200, nearly oval, with a cross-rampart some 150 yards from its western end, the smaller part "
        "being the stronger.[[cite:cfc-arwystli1868]]",
        "## Lhuyd and the Bloody Moor",
        "The oldest written notice of the fort comes from the great scholar Edward Lhuyd, who gathered descriptions of every "
        "parish in Wales around 1698. The answer for Caersws noted ‘works … upon a place called Cefn-Carnedd’, like the "
        "trench on Gwynfynydd. Half a mile south of Cefn Carnedd, it said, was ‘a very famous Trench upon the top of a Hill "
        "above Llandinam Church’, with a house inside called Gaer-fechan.[[cite:cfc-lhuyd]]",
        "The same answer told of a place east of the town called Rhos-ddiarbed, the moor of no sparing, in the parish of "
        "Llandinam, ‘where a bloudy Battle was fought (as we have by Tradition), whence the place came to be so-called’.[[cite:cfc-lhuyd]] "
        "The people of the Caersws basin kept the memory of a great slaughter in the very name of their land.",
        "## Gaer Fechan, the Small Fort",
        "Cefn Carnedd did not stand alone. On the hill above Llandinam church, to the south, lies a second and smaller "
        "enclosure called Gaer Fechan, the small fort. Lhuyd’s answer of about 1698 called it ‘a very famous Trench’, with a "
        "house standing inside it.[[cite:cfc-lhuyd]] The writer of 1868 judged that it took its name in contrast to the great "
        "camp on Cefn Carnedd. He quoted the traveller Thomas Pennant, who had described it as a ‘British post surrounded by "
        "a number of fosses, from one to five’, and he recorded that a farmhouse had been built on it in 1863.[[cite:cfc-arwystli1868]]",
        "The two names belong together. A small fort is named so only beside a greater one, and the greater one here is the "
        "long camp on the spur to the north, one of the largest in the county. Together the great fort and the small one "
        "look down on the Severn and the parish of Llandinam, two strongholds of the same hills.[[cite:cfc-lhuyd,cfc-arwystli1868]]",
        "## Caradog’s Last Battle",
        "To understand why Cefn Carnedd has been named as Caradog’s battlefield, one must read the account of the Roman "
        "historian Tacitus. Caradog, he wrote, had raised himself far above all the other leaders of the Britons by many "
        "battles. Trusting in him, the Silures fought on, and Caradog moved the war into the land of the Ordovices.[[cite:b3a-tac12-caradog]]",
        "There he chose a place where advance and retreat would be hard for the Romans and easy for his own men. On steep "
        "hills he piled up stones like a rampart wherever the slope could be climbed, and in front of his position flowed a "
        "river of uncertain depth. The leaders went from rank to rank, and every warrior swore by the oath of his people not "
        "to give way to weapons or wounds.[[cite:b3a-tac12-caradog]]",
        "The Roman general, Ostorius Scapula, was daunted by the river, the rampart and the hills. His men crossed the river, "
        "and while the fight was one of thrown weapons the wounds and the slaughter fell mostly on the Romans. Then they "
        "locked their shields over their heads, broke down the loose stone rampart and drove the Britons up to the heights. "
        "Caradog’s wife and daughter were captured and his brothers gave themselves up. He himself escaped, only to be "
        "handed over to the Romans later.[[cite:b3a-tac12-caradog]]",
        "## Where Was the Battle Fought?",
        "Tacitus did not name the place, and since the days of Camden scholars have sought it. A paper read to the Cambrian "
        "Archaeological Association at Dolgellau and printed in 1851 listed the places favoured by the best authorities: "
        "Caer Caradoc between Knighton and Clun, Coxall Knoll near Leintwardine, the Breiddin near Welshpool, and Cefn "
        "Carnedd near Llandinam.[[cite:cfc-ac1851]] J. E. Lloyd, the great historian of Wales, gave the same list in 1912, "
        "with Caer Caradoc near Church Stretton as well.[[cite:cfc-coflein-battle]]",
        "The champion of Cefn Carnedd was Charles Hartshorne, whose Salopia Antiqua appeared in 1841. Having weighed the "
        "Breiddin and found it in the wrong place, he judged that Cefn Carnedd had ‘well founded claims to take pre-eminence "
        "of all’. He described the hill as a long, round-cornered summit about 500 paces by 200, with a single rampart on "
        "the north-west and a double one on the north-east, ‘from which quarter the attack upon its possessors would be "
        "made’.[[cite:cfc-ac1851]] The writer of 1851 found some differences between the hill and Tacitus’s words, as every "
        "writer has found at every one of the sites.[[cite:cfc-ac1851]]",
        "In 1857 David Davies took up Hartshorne’s case from the Roman side. If the Britons stood on Cefn Carnedd, he wrote, "
        "a Roman general with his soldiers posted at Caersws would have had three streams to wade through to reach them, and "
        "the river in front, the added rampart and the overhanging heights of Tacitus were ‘all to be found here’.[[cite:cfc-davies1857]] "
        "He noted too that the Severn had shifted its course by as much as half a mile in this valley, so that the rivers "
        "Caradog knew may not have run where they run now.[[cite:cfc-davies1857]]",
        "In the twentieth century the case for Cefn Carnedd was taken up by one of the greatest air archaeologists of "
        "Britain. In 1961 J. K. S. St Joseph of Cambridge, who had found many Roman camps from the air, argued that the "
        "fort was a stronghold of the Ordovices and that it and the land around it were the site of Caradog’s defeat in AD "
        "51.[[cite:cfc-coflein-battle]] The Montgomeryshire Collections noted in 1963 that the claim was ‘strongly upheld’ "
        "by him.[[cite:cfc-montcoll1963]] The Clwyd-Powys Archaeological Trust today counts Cefn Carnedd among the places "
        "thought to be the site of the battle.[[cite:cfc-cpat]]",
        "## The Romans at Caersws",
        "Whatever happened on the spur in AD 51, Rome came back to the basin to stay. The conquest of the Ordovices was "
        "completed only about AD 78, and a network of forts and roads was built to hold their land. A Roman fort was built "
        "first to the east of the present village of Caersws and then, by about AD 75, a new fort near the meeting of the "
        "Carno and the Severn, little more than a mile from Cefn Carnedd.[[cite:cfc-cpat,d11s-coflein-caersws]] It covered "
        "about 8 acres and stood at the heart of the Roman military network of mid Wales, with roads running out in every "
        "direction.[[cite:d11s-coflein-caersws]] The fort on the hill and the fort in the valley faced each other across the "
        "Severn.",
        "## A Chief Seat of the Ordovices",
        "Before the Romans came, Cefn Carnedd was the leading place of the basin. The Clwyd-Powys Archaeological Trust "
        "suggests that it was the centre of one of the tribal groups of the Ordovices, whose leader held power over the "
        "Caersws basin; the nearest forts of comparable size lie 7 to 10 miles away along the Severn in either direction. "
        "Like similar forts in the region, it was probably lived in, on and off or without a break, from the end of the "
        "Bronze Age around 700 to 800 BC until the Roman conquest, a fortified village of round houses and other "
        "buildings.[[cite:cfc-cpat]] Its people seem to have lived mostly by their herds, using the valley pastures in winter "
        "and the hill pastures in summer, with some fields of corn.[[cite:cfc-cpat]]",
        "## Seeing Cefn Carnedd",
        "The long, level-topped spur of Cefn Carnedd is easy to pick out from the hills and lanes around Caersws and "
        "Llandinam, standing above the meeting of the Severn and the Cerist. Its banks and ditches remain unexcavated, and "
        "the waterlogged ditch, the burnt gate and the spring wait for the archaeologists who will one day open them.[[cite:cfc-coflein-fort,cfc-cpat]]",
        "Cefn Carnedd is the stronghold of the Ordovices at the heart of mid Wales. Its people walled the long spur with "
        "triple ramparts, drew water from their own spring and traded for salt from far beyond the hills. Edward Lhuyd heard "
        "the memory of a bloody battle on the moor below, Hartshorne and St Joseph saw in it the last stand of Caradog, and "
        "the burnt stone of its west gate still lies in the rampart. Whatever a future dig may show, the hill stands as a "
        "witness to the Britons who held the upper Severn against the greatest army in the world.",
        "-> story-caradog.html | King Caradog: the Briton who stood against Rome",
        "-> person-caratacus.html | Caradog (Caratacus), king of the Britons",
        "-> battle-caradogs-last-stand.html | Caradog’s last stand",
        "-> place-caersws-roman-fort.html | Caersws Roman fort",
        "-> place-breiddin.html | The Breiddin hillfort",
        "-> story-hillforts.html | The hillforts of Wales",
    ],
    cy=[
        "Ar sbardun hir uwchben Hafren uchaf, rhwng pentrefi Caersŵs a Llandinam yn Sir Drefaldwyn, mae un o fryngaerau "
        "cryfaf canolbarth Cymru. Mae Cefn Carnedd yn coroni’r grib rhwng Hafren a’i his-afon Cerist, â thri chlawdd a thair "
        "ffos ar ei hochr fwyaf agored, ac mae’n edrych allan dros holl fasn Caersŵs.[[cite:cfc-coflein-fort,cfc-cpat]] "
        "Cadarnle’r Ordoficiaid ydoedd, pobl bryniau canolbarth a gogledd Cymru, ac ers dros 150 o flynyddoedd fe’i henwyd fel "
        "un o’r mannau lle ymladdodd Caradog, brenin y Brythoniaid, ei frwydr olaf yn erbyn Rhufain yn 51 OC.[[cite:cfc-coflein-battle,cfc-ac1851]]",
        "Mae’r dudalen hon yn edrych ar yr hyn a ddengys y bryn ei hun, yr hyn a gafodd yr hynafiaethwyr ac y dadleuasant "
        "amdano, a pham y bu cynifer yn edrych at y sbardun hwn am leoliad brwydr enwocaf y Brythoniaid.",
        "## Y Bryn Uwchben Basn Caersŵs",
        "Arena naturiol yng nghanol canolbarth Cymru yw basn Caersŵs. Mae ymyl o fryniau isel, rhwng tua 1,000 a 1,300 troedfedd "
        "o uchder, yn amgylchynu llawr llydan, gwastad lle mae Carno a Threannon yn llifo i Hafren. Mae ffyrdd wedi cyfarfod yma "
        "ers oes y Rhufeiniaid, a bu’r lle o bwys erioed i bwy bynnag a fynnai reoli canolbarth Cymru.[[cite:cfc-cpat]]",
        "Saif Cefn Carnedd ar ochr dde-orllewinol yr arena hon, ar y sbardun uchel rhwng Hafren a Cherist, i’r gogledd-orllewin "
        "o Landinam.[[cite:cfc-cpat]] Disgrifiodd awdur yn Archaeologia Cambrensis yn 1868 sut mae’r bryn yn rheoli’r fynedfa i "
        "ddyffryn uchaf Hafren ar un ochr a dyffryn Carno ar y llall, a’i fod yr un mor bell o Gaersŵs ag o Landinam. O’r copa, "
        "meddai, gwêl y llygad bentrefi Caersŵs, Llanwnnog, Trefeglwys a Llandinam, â Phumlumon yn y pellter a bryniau’r Fan, "
        "Pen-y-gaer a Phen-clun.[[cite:cfc-arwystli1868]]",
        "## Siâp y Gaer",
        "Mae’r Comisiwn Brenhinol yn disgrifio Cefn Carnedd fel lloc hir tua 480 llath wrth 90 llath sy’n llenwi copa’r bryn, "
        "â mynedfeydd yn y pen gogledd-ddwyreiniol a’r pen de-orllewinol.[[cite:cfc-coflein-fort]] Mae Ymddiriedolaeth "
        "Archaeolegol Clwyd-Powys yn rhoi’r arwynebedd y tu mewn i’w chloddiau’n fwy na 7 erw.[[cite:cfc-cpat]]",
        "Ni chodwyd y gaer i gyd ar unwaith. Ymddengys i loc gwreiddiol tua 260 llath o hyd gael ei estyn tua’r "
        "gogledd-ddwyrain, a gellir gweld llinell ei ragfur gogledd-ddwyreiniol cyntaf o’r awyr o hyd. Yn y pen de-orllewinol "
        "mae clawdd a ffos yn torri ymaith ddarn tua 140 wrth 75 llath, a chan i’r gaer wreiddiol gael ei hestyn, mae’r "
        "Comisiwn Brenhinol yn darllen y clawdd croes hwn fel ychwanegiad diweddarach.[[cite:cfc-coflein-fort]]",
        "Ar y gogledd-orllewin mae’r amddiffynfeydd gryfaf. Yno, mae llethrau serth yn cario tri chlawdd a thair ffos, gan "
        "ffurfio lloc allanol fel barbican, â’i fynedfa ei hun wedi’i throi i mewn o flaen y porth gogledd-ddwyreiniol. Mae "
        "lluniau awyr diweddar wedi dod o hyd i ragor o wrthgloddiau ar yr ochr ogleddol, gan gynnwys porth mawr "
        "gogledd-orllewinol a allai fod wedi disodli’r porth cyntaf ar ben y grib yn y gorllewin.[[cite:cfc-coflein-fort]] "
        "Gwelodd awdur 1868 yr un cynllun: yn y pen lle mae’r bryn yn goleddu’n raddol tua’r afon, ‘no less than three broad "
        "deep ditches, with their accompanying ramparts’, yn dangos yr ochr y disgwyliai’r amddiffynwyr ymosodiad ohoni.[[cite:cfc-arwystli1868]]",
        "Rwbel siâl bras a phridd, carreg y bryn ei hun, yw’r rhagfuriau’n bennaf, heb fawr o ôl muriau cerrig mawr lle mae "
        "erydu wedi’u hagor, er y gall muriau o’r fath orwedd yn ddyfnach lle mae’r rhagfuriau wedi’u cadw orau.[[cite:cfc-coflein-fort]]",
        "## Y Porth a Losgwyd",
        "Ym Mawrth 2007 cerddodd Toby Driver o’r Comisiwn Brenhinol y gaer a chael rhywbeth trawiadol. O amgylch y prif borth "
        "gorllewinol, lle roedd anifeiliaid tyllu a da byw wedi treulio’r rhagfur, roedd lliw cochlyd ar lawer o’r rwbel siâl "
        "ac ymddangosai wedi’i losgi. Roedd yr un fath o amgylch y porth i gyd. Mae’r Comisiwn Brenhinol yn cofnodi y gallai "
        "hyn gyfeirio at adeg pan losgwyd y porth.[[cite:cfc-coflein-fort,cfc-coflein-battle]]",
        "Ar yr un ymweliad cafodd, tua 150 llath i’r gorllewin o’r porth gorllewinol, garreg afon hirgron lefn tua 2½ modfedd "
        "wrth 2 fodfedd yn gorwedd ar y glaswellt. Nid oedd yn y llwybr y treiglodd ohono ond siâl drylliedig y bryn, heb "
        "gerrig crynion wedi’u cludo yno, ac mae ei lle ar y llethr islaw’r amddiffynfeydd yn cyd-fynd yn dda â charreg dafl a "
        "daflwyd o’r gaer ac a ddaeth i orffwys y tu allan iddi.[[cite:cfc-coflein-fort]]",
        "## Dŵr a Halen",
        "Roedd gan y gaer ei dŵr ei hun. Lle mae’r amddiffynfeydd gogledd-ddwyreiniol yn dod i lawr at y prif borth dwyreiniol "
        "maent yn cynnwys ffynnon sy’n dal i lifo heddiw. Torrwyd y ganol o’r tair ffos ar yr ochr honno i’r graig, ac ar "
        "ymweliad y Comisiwn Brenhinol roedd yn ddwrlawn, â dŵr llonydd a thir corsiog, sy’n addo y gall olion planhigion a "
        "deunydd arall oroesi ynddi.[[cite:cfc-coflein-fort]]",
        "Yn y 1970au, wrth gerdded caeau’r gaer, cododd archaeolegwyr ddau ddarn o fath bras o grochenwaith a wnaed i gario "
        "halen. Masnachid halen mewn llestri o’r fath o wastadedd Canolbarth Lloegr yn y cyfnod cynhanes, ac mae’r darnau’n "
        "dangos bod pobl Cefn Carnedd yn rhan o’r fasnach honno.[[cite:cfc-coflein-fort]]",
        "## Darganfyddiadau’r Bedwaredd Ganrif ar Bymtheg",
        "Ni wnaed cloddiad llawn erioed yng Nghefn Carnedd, ond mae’r bryn wedi rhoi ambell beth drwy hap. Yn 1857 cofnododd y "
        "Parch. David Davies, a gloddiodd yng nghaer Rufeinig Caersŵs, fod ‘a piece of silver, probably the hilt of a sword, "
        "and a fine quern’ wedi’u codi yn y gwersyll mawr ar Gefn Carnedd, a bod y freuan yn eiddo i’r Anrh. H. H. Tracy ar y "
        "pryd.[[cite:cfc-davies1857,d11s-coflein-caersws]] Cofnododd awdur 1868 yr un darganfyddiadau fel rhan o gleddyf a "
        "breuan braf a gafwyd gan labrwyr.[[cite:cfc-arwystli1868]] Melin law i falu ŷd yw breuan, ac mae’n sôn am gartrefi a "
        "bara beunyddiol ar y bryn.",
        "Galwodd Davies Gefn Carnedd yn wersyll mwyaf y sir.[[cite:cfc-davies1857]] Mesurodd awdur 1868 hi’n 650 llath wrth "
        "tua 200, bron yn hirgrwn, â rhagfur croes rhyw 150 llath o’i phen gorllewinol, a’r rhan leiaf yn gryfaf.[[cite:cfc-arwystli1868]]",
        "## Lhuyd a’r Rhos Waedlyd",
        "Daw’r sôn ysgrifenedig hynaf am y gaer gan yr ysgolhaig mawr Edward Lhuyd, a gasglodd ddisgrifiadau o bob plwyf yng "
        "Nghymru tua 1698. Nododd yr ateb ar gyfer Caersŵs ‘works … upon a place called Cefn-Carnedd’, fel y ffos ar "
        "Wynfynydd. Hanner milltir i’r de o Gefn Carnedd, meddai, roedd ‘a very famous Trench upon the top of a Hill above "
        "Llandinam Church’, â thŷ y tu mewn o’r enw Gaer-fechan.[[cite:cfc-lhuyd]]",
        "Soniai’r un ateb am le i’r dwyrain o’r dref o’r enw Rhos-ddiarbed, ym mhlwyf Llandinam, ‘where a bloudy Battle was "
        "fought (as we have by Tradition), whence the place came to be so-called’.[[cite:cfc-lhuyd]] Cadwodd pobl basn Caersŵs "
        "gof am laddfa fawr yn union enw eu tir.",
        "## Gaer Fechan, y Gaer Fach",
        "Nid oedd Cefn Carnedd ar ei phen ei hun. Ar y bryn uwchben eglwys Llandinam, i’r de, mae ail amgaead llai o’r enw "
        "Gaer Fechan, y gaer fach. Galwodd ateb Lhuyd tua 1698 hi’n ‘a very famous Trench’, gyda thŷ yn sefyll y tu mewn "
        "iddi.[[cite:cfc-lhuyd]] Barnodd awdur 1868 iddi gael ei henw mewn cyferbyniad â’r gwersyll mawr ar Gefn Carnedd. "
        "Dyfynnodd y teithiwr Thomas Pennant, a’i disgrifiodd fel ‘British post surrounded by a number of fosses, from one "
        "to five’, a chofnododd fod ffermdy wedi’i godi arni yn 1863.[[cite:cfc-arwystli1868]]",
        "Mae’r ddau enw’n perthyn i’w gilydd. Ni elwir caer yn fach ond wrth ymyl un fwy, a’r un fwy yma yw’r gwersyll hir "
        "ar y grib i’r gogledd, un o wersylloedd mwyaf y sir. Gyda’i gilydd mae’r gaer fawr a’r gaer fach yn edrych i lawr "
        "ar Hafren a phlwyf Llandinam, dau gadarnle ar yr un bryniau.[[cite:cfc-lhuyd,cfc-arwystli1868]]",
        "## Brwydr Olaf Caradog",
        "I ddeall pam yr enwyd Cefn Carnedd yn faes brwydr Caradog, rhaid darllen hanes yr hanesydd Rhufeinig Tacitus. Roedd "
        "Caradog, meddai, wedi codi ei hun ymhell uwchlaw holl arweinwyr eraill y Brythoniaid drwy lawer brwydr. Gan ymddiried "
        "ynddo, ymladdodd y Silwriaid ymlaen, a symudodd Caradog y rhyfel i wlad yr Ordoficiaid.[[cite:b3a-tac12-caradog]]",
        "Yno dewisodd fan lle byddai mynd ymlaen a chilio’n anodd i’r Rhufeiniaid ac yn hawdd i’w wŷr ei hun. Ar fryniau serth "
        "pentyrrodd gerrig fel rhagfur lle bynnag y gellid dringo’r llethr, ac o flaen ei safle llifai afon o ddyfnder "
        "ansicr. Aeth yr arweinwyr o reng i reng, a thyngodd pob rhyfelwr wrth lw ei bobl na chiliai rhag arf na chlwyf.[[cite:b3a-tac12-caradog]]",
        "Digalonnwyd y cadfridog Rhufeinig, Ostorius Scapula, gan yr afon, y rhagfur a’r bryniau. Croesodd ei wŷr yr afon, a "
        "thra oedd yr ymladd yn frwydr taflu arfau ar y Rhufeiniaid yn bennaf y syrthiodd y clwyfau a’r lladd. Yna clymasant"
        " eu tarianau uwch eu pennau, torri’r rhagfur cerrig rhydd a gyrru’r Brythoniaid i fyny i’r copaon. Daliwyd "
        "gwraig a merch Caradog ac ildiodd ei frodyr. Dihangodd ef ei hun, dim ond i gael ei drosglwyddo i’r Rhufeiniaid yn "
        "ddiweddarach.[[cite:b3a-tac12-caradog]]",
        "## Ble yr Ymladdwyd y Frwydr?",
        "Nid enwodd Tacitus y lle, ac ers dyddiau Camden bu ysgolheigion yn chwilio amdano. Rhestrodd papur a ddarllenwyd i "
        "Gymdeithas Hynafiaethau Cymru yn Nolgellau ac a argraffwyd yn 1851 y mannau a ffefrid gan yr awdurdodau gorau: Caer "
        "Caradoc rhwng Trefyclo a Chlun, Coxall Knoll ger Leintwardine, y Breiddin ger y Trallwng, a Chefn Carnedd ger "
        "Llandinam.[[cite:cfc-ac1851]] Rhoddodd J. E. Lloyd, hanesydd mawr Cymru, yr un rhestr yn 1912, a Chaer Caradoc ger "
        "Church Stretton hefyd.[[cite:cfc-coflein-battle]]",
        "Pencampwr Cefn Carnedd oedd Charles Hartshorne, yr ymddangosodd ei Salopia Antiqua yn 1841. Wedi pwyso a mesur y "
        "Breiddin a’i chael yn y lle anghywir, barnodd fod gan Gefn Carnedd ‘well founded claims to take pre-eminence of all’. "
        "Disgrifiodd y bryn fel copa hir â chorneli crwn tua 500 cam wrth 200, ag un rhagfur ar y gogledd-orllewin a dau ar y "
        "gogledd-ddwyrain, ‘from which quarter the attack upon its possessors would be made’.[[cite:cfc-ac1851]] Cafodd awdur "
        "1851 rai gwahaniaethau rhwng y bryn a geiriau Tacitus, fel y cafodd pob awdur ym mhob un o’r safleoedd.[[cite:cfc-ac1851]]",
        "Yn 1857 cododd David Davies achos Hartshorne o’r ochr Rufeinig. Pe safai’r Brythoniaid ar Gefn Carnedd, meddai, byddai "
        "gan gadfridog Rhufeinig a’i filwyr yng Nghaersŵs dair nant i’w rhydio i’w cyrraedd, ac roedd yr afon o’u blaen, y "
        "rhagfur ychwanegol a chopaon uwchben Tacitus ‘all to be found here’.[[cite:cfc-davies1857]] Nododd hefyd fod Hafren "
        "wedi symud ei chwrs gymaint â hanner milltir yn y dyffryn hwn, fel na fyddai’r afonydd a adwaenai Caradog o reidrwydd "
        "yn rhedeg lle maent heddiw.[[cite:cfc-davies1857]]",
        "Yn yr ugeinfed ganrif cododd un o archaeolegwyr awyr mwyaf Prydain achos Cefn Carnedd. Yn 1961 dadleuodd J. K. S. St "
        "Joseph o Gaergrawnt, a gafodd lawer o wersylloedd Rhufeinig o’r awyr, mai cadarnle’r Ordoficiaid oedd y gaer ac mai "
        "hi a’r tir o’i hamgylch oedd safle gorchfygu Caradog yn 51 OC.[[cite:cfc-coflein-battle]] Nododd Montgomeryshire "
        "Collections yn 1963 ei fod yn cefnogi’r honiad ‘strongly’.[[cite:cfc-montcoll1963]] Mae Ymddiriedolaeth Archaeolegol "
        "Clwyd-Powys heddiw’n cyfrif Cefn Carnedd ymhlith y mannau y credir mai yno y bu’r frwydr.[[cite:cfc-cpat]]",
        "## Y Rhufeiniaid yng Nghaersŵs",
        "Beth bynnag a ddigwyddodd ar y sbardun yn 51 OC, daeth Rhufain yn ôl i’r basn i aros. Ni chwblhawyd concwest yr "
        "Ordoficiaid tan tua 78 OC, a chodwyd rhwydwaith o gaerau a ffyrdd i ddal eu tir. Codwyd caer Rufeinig gyntaf i’r "
        "dwyrain o bentref presennol Caersŵs ac yna, erbyn tua 75 OC, gaer newydd ger cymer Carno a Hafren, fawr mwy na "
        "milltir o Gefn Carnedd.[[cite:cfc-cpat,d11s-coflein-caersws]] Gorchuddiai tua 8 erw a safai yng nghalon rhwydwaith "
        "milwrol Rhufeinig canolbarth Cymru, â ffyrdd yn rhedeg allan i bob cyfeiriad.[[cite:d11s-coflein-caersws]] Wynebai’r "
        "gaer ar y bryn a’r gaer yn y dyffryn ei gilydd ar draws Hafren.",
        "## Prif Gaer yr Ordoficiaid",
        "Cyn i’r Rhufeiniaid ddod, Cefn Carnedd oedd prif le’r basn. Mae Ymddiriedolaeth Archaeolegol Clwyd-Powys yn awgrymu mai "
        "hi oedd canolfan un o grwpiau llwythol yr Ordoficiaid, a’i arweinydd yn dal grym dros fasn Caersŵs; mae’r caerau agosaf "
        "o faint tebyg 7 i 10 milltir i ffwrdd ar hyd Hafren i’r naill gyfeiriad a’r llall. Fel caerau tebyg yn y rhanbarth, "
        "roedd pobl yn byw ynddi mae’n debyg, bob hyn a hyn neu’n ddi-dor, o ddiwedd Oes yr Efydd tua 700 i 800 CC hyd y "
        "goncwest Rufeinig, pentref caerog o dai crwn ac adeiladau eraill.[[cite:cfc-cpat]] Ymddengys i’w phobl fyw’n bennaf ar "
        "eu gyrroedd, gan ddefnyddio porfeydd y dyffryn yn y gaeaf a phorfeydd y bryniau yn yr haf, gydag ambell gae ŷd.[[cite:cfc-cpat]]",
        "## Gweld Cefn Carnedd",
        "Mae sbardun hir, gwastad ei ben Cefn Carnedd yn hawdd ei adnabod o’r bryniau a’r lonydd o amgylch Caersŵs a Llandinam, "
        "yn sefyll uwchben cymer Hafren a Cherist. Nid yw ei chloddiau a’i ffosydd wedi’u cloddio, ac mae’r ffos ddwrlawn, y "
        "porth a losgwyd a’r ffynnon yn aros am yr archaeolegwyr a fydd yn eu hagor ryw ddydd.[[cite:cfc-coflein-fort,cfc-cpat]]",
        "Cefn Carnedd yw cadarnle’r Ordoficiaid yng nghalon canolbarth Cymru. Amgaeodd ei phobl y sbardun hir â rhagfuriau "
        "triphlyg, tynnu dŵr o’u ffynnon eu hunain a masnachu am halen o ymhell y tu hwnt i’r bryniau. Clywodd Edward Lhuyd y "
        "cof am frwydr waedlyd ar y rhos islaw, gwelodd Hartshorne a St Joseph ynddi safiad olaf Caradog, ac mae carreg losg "
        "ei phorth gorllewinol yn dal i orwedd yn y rhagfur. Beth bynnag a ddengys cloddiad yn y dyfodol, saif y bryn yn dyst i’r "
        "Brythoniaid a ddaliodd Hafren uchaf yn erbyn byddin fwyaf y byd.",
        "-> story-caradog.html | Y Brenin Caradog: y Brython a safodd yn erbyn Rhufain",
        "-> person-caratacus.html | Caradog (Caratacus), brenin y Brythoniaid",
        "-> battle-caradogs-last-stand.html | Safiad olaf Caradog",
        "-> place-caersws-roman-fort.html | Caer Rufeinig Caersŵs",
        "-> place-breiddin.html | Bryngaer y Breiddin",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
