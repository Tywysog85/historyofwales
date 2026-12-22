"""Caer Seion, Castell Caer Seion on Conwy Mountain (Mynydd y Dref): the ten-minute page for "The Royal Palaces of
Wales" (30 November 2026). Same format as src/place_long.py; the place id is "caerseion", so the page is
place-caerseion.html. Era: the Britons. The point of the page: the Britons of Gwynedd built strong towns in stone long
before Rome.

New sources, prefix csn- (all read 30 Nov 2026):
  csn-her       Heneb (Gwynedd) HER PRN 2816, read in full on Archwilio: the fort, the citadel, the round houses, the
                1951-2 dig (Griffiths and Hogg 1956), the 2008 re-evaluation (G. Smith) and its radiocarbon dates,
                Waddington 2013, the tradition linking the site with Maelgwn Gwynedd, the names.
  csn-coflein   Coflein NPRN 95279 (read for this page by the lead, as Coflein is blocked from the cloud).
  csn-keysites  Research Framework for the Archaeology of Wales, Key Sites Northwest Wales 2016 (PDF).
  csn-pennant   Thomas Pennant, Tours in Wales, 1883 edition, vol. 3, p. 116 (archive.org).
  csn-fenton    Richard Fenton, Tours in Wales (1804-1813), published 1917, pp. 202-203, 21 July 1810 (archive.org).
  csn-lewis     Samuel Lewis, A Topographical Dictionary of Wales (1849), Conway, on British History Online.
Note: the 2008 evaluation dated the fort to the centuries before about 200 BC and found nothing of the Roman years; the
2nd-4th century AD occupation in the Key Sites list belongs to its neighbour Braich y Dinas, Penmaenmawr, and the page
says so. Fenton's two words for the ruler are given as "the king" in the page's own words (kings are kings).
"""
from person_long_common import src

LONG, CITES = {}, {}

CITES["csn-her"] = src(
    "Heneb HER, Caer Seion", "CAH Heneb, Caer Seion",
    "Caer Seion Hillfort, Conwy Mountain (PRN 2816)",
    "Heneb, the Trust for Welsh Archaeology (Gwynedd), Historic Environment Record, on Archwilio",
    "Heneb, Ymddiriedolaeth Archaeoleg Cymru (Gwynedd), y Cofnod Amgylchedd Hanesyddol, ar Archwilio",
    "A large stone-walled fort on the summit of Conwy Mountain, a steep ridge rising to about 250 m on the edge of a drop "
    "to the coast, overlooking the mouth of the Conwy; a single stone rampart, about 3 to 4 m thick and without a ditch, "
    "encloses about six acres and over 50 round houses of 3 to 10 m across, many surviving only as platforms; the north "
    "side needs no rampart; a paved entrance on the south with a large gatepost hole; a later citadel of half an acre at "
    "the west end, walls nearly 5 m thick, deep outwork ditches, its own entrance and only six round houses; dug in June "
    "1951 and 1952 by a joint team of the Royal Commission (RCAHM) and the Ministry of Public Building and Works (MPBW) "
    "(Griffiths and Hogg 1956): two periods of building, both in the later pre-Roman Iron Age, with saddle querns, stone "
    "spindle whorls, rubbers and pounders and sling stones, but no rotary querns, pottery or coins; round house 1, with "
    "stone-faced walls 7.3 m across and a stone-paved floor, held five spindle whorls, three whetstones, a saddle quern, "
    "nine iron objects and 612 sling stones; round house 3 a complete quern, ten rubbing stones, four spindle whorls, "
    "nearly sixty sling stones and cattle and horse bones; round house 4 a paved floor, two hearths and 400 sling stones; "
    "Worlebury in Somerset the nearest parallel, ‘Conway Mountain belongs to the same culture’; earlier digs in 1909 and "
    "by Bezant Lowe (1912); the 2008 re-excavation of two of the old trenches (G. Smith) gave radiocarbon dates showing "
    "the fort in use about 400 to 200 BC, the rampart built before about 390 BC, and the later bank built after about "
    "400 to 360 BC over a soil dated 750 to 400 BC holding pottery presumably of the later Bronze Age; no Roman material, "
    "so it was not occupied in the Roman period, unlike most hillforts of the region; the citadel is like those of Garn "
    "Boduan and Carn Fadryn, once read as early medieval citadels, a reading the 2008 work has thrown doubt on; an "
    "ancient route along the coast follows the ridge; water probably from springs down the hillside; ridge and furrow, "
    "round houses on the slopes below and a settlement at Gwern Engan about half a mile to the south-west; traditional "
    "associations link the site with the 6th-century king Maelgwn Gwynedd; Caer Sion appears the older and more genuine "
    "name, Fenton’s Caer Lleion ‘a common mistake at the time’; inside Snowdonia National Park.",
    "Caer fawr â mur cerrig ar gopa Mynydd y Dref, Conwy, crib serth yn codi i tua 250 m ar ymyl dibyn i’r arfordir, yn "
    "edrych dros aber Conwy; mae un rhagfur cerrig, tua 3 i 4 m o drwch a heb ffos, yn amgáu tua chwe erw a thros 50 o "
    "dai crwn 3 i 10 m ar draws, llawer ohonynt yn llwyfannau’n unig; nid oes angen rhagfur ar yr ochr ogleddol; mynedfa "
    "balmantog ar y de gyda thwll postyn porth mawr; cadarnle diweddarach o hanner erw yn y pen gorllewinol, muriau bron "
    "5 m o drwch, ffosydd allanol dwfn, ei fynedfa ei hun a dim ond chwe thŷ crwn; fe’i cloddiwyd ym Mehefin 1951 a 1952 "
    "gan dîm ar y cyd o’r Comisiwn Brenhinol a’r Weinyddiaeth Adeiladau a Gweithfeydd Cyhoeddus (Griffiths a Hogg 1956): "
    "dau gyfnod o adeiladu, y ddau yn Oes yr Haearn ddiweddarach cyn y Rhufeiniaid, gyda breuanau cyfrwy, troellau "
    "gwerthyd o garreg, cerrig rhwbio a phwyo a cherrig ffon dafl, ond dim breuanau troi, crochenwaith na darnau arian; "
    "roedd yn nhŷ crwn 1, â muriau wyneb cerrig 7.3 m ar draws a llawr palmant, bum troell gwerthyd, tair carreg hogi, "
    "breuan gyfrwy, naw gwrthrych haearn a 612 o gerrig ffon dafl; yn nhŷ 3 freuan gyfan, deg carreg rwbio, pedair "
    "troell, bron drigain o gerrig ffon dafl ac esgyrn gwartheg a cheffylau; yn nhŷ 4 lawr palmant, dwy aelwyd a 400 o "
    "gerrig ffon dafl; Worlebury yng Ngwlad yr Haf yw’r gaer debycaf, ac mae Mynydd y Dref ‘o’r un diwylliant’; bu cloddio "
    "cynharach yn 1909 a chan Bezant Lowe (1912); rhoddodd ailgloddio dwy o’r hen ffosydd yn 2008 (G. Smith) ddyddiadau "
    "radiocarbon yn dangos y gaer ar waith tua 400 i 200 CC, y rhagfur wedi’i godi cyn tua 390 CC, a’r clawdd diweddarach "
    "wedi’i godi wedi tua 400 i 360 CC dros bridd o 750 i 400 CC â chrochenwaith o ddiwedd Oes yr Efydd yn ôl pob tebyg; "
    "dim deunydd Rhufeinig, felly ni thrigwyd ynddi yn y cyfnod Rhufeinig, yn wahanol i’r rhan fwyaf o fryngaerau’r fro; "
    "mae’r cadarnle’n debyg i rai Garn Boduan a Charn Fadryn, a ddehonglwyd gynt yn gadarnleoedd yr Oesoedd Canol cynnar, "
    "dehongliad y bwriodd gwaith 2008 amheuaeth arno; mae hen ffordd ar hyd yr arfordir yn dilyn y grib; dŵr o ffynhonnau "
    "i lawr y llethr yn ôl pob tebyg; grwn a rhych, tai crwn ar y llethrau islaw ac anheddiad yng Ngwern Engan tua hanner "
    "milltir i’r de-orllewin; mae cysylltiadau traddodiadol yn cysylltu’r safle â’r brenin Maelgwn Gwynedd o’r 6ed ganrif; Caer "
    "Sion yw’r enw hŷn a mwy dilys yn ôl pob golwg, a Chaer Lleion Fenton yn ‘gamgymeriad cyffredin ar y pryd’; o fewn "
    "Parc Cenedlaethol Eryri.",
    url="https://archwilio.org.uk/her/chi3/report/page.php?watprn=GAT2816")

CITES["csn-coflein"] = src(
    "Coflein", "Coflein", "Castell Caer Seion, Conwy Mountain (NPRN 95279)",
    "Royal Commission on the Ancient and Historical Monuments of Wales, Coflein",
    "Comisiwn Brenhinol Henebion Cymru, Coflein",
    "Castell Caer Seion is a stone walled fort excavated in 1951 on the summit of Conwy Mountain. It extends over an area "
    "approximately 330m from west south-west to east north-east by 100m, having a ‘citadel’, approximately 65m from east "
    "to west by 30m, at the western end. There are some 24 circular structures ranging from approximately 3.0m to 10m "
    "diameter located within the enclosures, with others without.",
    "Caer â mur cerrig yw Castell Caer Seion, a gloddiwyd yn 1951, ar gopa Mynydd y Dref, Conwy. Mae’n ymestyn dros ardal "
    "tua 330m o’r gorllewin-dde-orllewin i’r dwyrain-gogledd-ddwyrain wrth 100m, gyda ‘chadarnle’, tua 65m o’r dwyrain i’r "
    "gorllewin wrth 30m, yn y pen gorllewinol. Mae tua 24 o adeiladau crwn rhwng tua 3.0m a 10m ar draws o fewn y "
    "cloddiau, ac eraill y tu allan.",
    url="https://coflein.gov.uk/en/site/95279/")

CITES["csn-keysites"] = src(
    "Key Sites Northwest Wales, 2016", "Safleoedd Allweddol y Gogledd-orllewin, 2016",
    "A Research Framework for the Archaeology of Wales: Key Sites Northwest Wales 2016, Later Bronze Age and Iron Age",
    "Research Framework for the Archaeology of Wales (archaeoleg.org.uk)",
    "Fframwaith Ymchwil Archaeoleg Cymru (archaeoleg.org.uk)",
    "Caer Seion, Conwy: a large hillfort with a small fort or ‘citadel’ at one end, dug in 1951–2, with evaluation "
    "trenches in 2008 whose dates suggest the main fort was in use sometime between 600 and 400 BC and that the small fort "
    "was built possibly soon after 410 to 360 BC; Braich y Dinas, Penmaenmawr, a very large hillfort destroyed by "
    "quarrying, had four stone walls and over 90, perhaps 150, round houses, and digging showed occupation in the 2nd to "
    "4th centuries AD; Tre’r Ceiri has a stone rampart and the foundations of about 150 huts.",
    "Caer Seion, Conwy: bryngaer fawr â chaer fach neu ‘gadarnle’ yn un pen, a gloddiwyd yn 1951–2, gyda ffosydd gwerthuso "
    "yn 2008 y mae eu dyddiadau’n awgrymu bod y brif gaer ar waith rywbryd rhwng 600 a 400 CC ac i’r gaer fach gael ei "
    "chodi efallai’n fuan wedi 410 i 360 CC; roedd gan Braich y Dinas, Penmaen-mawr, bryngaer fawr iawn a ddinistriwyd gan "
    "chwarela, bedwar mur cerrig a thros 90, efallai 150, o dai crwn, a dangosodd cloddio fod pobl yno yn yr 2il i’r 4edd "
    "ganrif OC; mae gan Dre’r Ceiri ragfur cerrig a sylfeini tua 150 o gytiau.",
    url="https://www.archaeoleg.org.uk/pdf/keysiteslaterbronzenorthwestwales2016.pdf")

CITES["csn-pennant"] = src(
    "Pennant, Tours in Wales", "Pennant, Tours in Wales",
    "Tours in Wales, vol. 3 (1883 edition), p. 116",
    "Thomas Pennant; on the Internet Archive", "Thomas Pennant; ar yr Internet Archive",
    "Above Sychnant he was shown a lofty hill over Conwy marsh: ‘On its summit is Castell Caer Lleion, a British post, "
    "surrounded with ditches, and strong ramparts of stones; an additional defence to the country, besides that of "
    "Penmaen Mawr’; from the quay at Conwy he saw across the river ‘the bifurcated hill of Diganwy, a fortress’.",
    "Uwchben Sychnant dangoswyd iddo fryn uchel dros forfa Conwy: ar ei gopa mae Castell Caer Lleion, ‘a British post’, "
    "â ffosydd o’i gwmpas a rhagfuriau cryfion o gerrig, amddiffynfa arall i’r wlad heblaw Penmaen-mawr; o’r cei yng "
    "Nghonwy gwelodd dros yr afon fryn deufforch Degannwy, ‘a fortress’.",
    url="https://archive.org/details/toursinwales03penn")

CITES["csn-fenton"] = src(
    "Fenton, Tours in Wales", "Fenton, Tours in Wales",
    "Tours in Wales (1804–1813), pp. 202–203 (journal for 21 July 1810)",
    "Richard Fenton, published 1917; on the Internet Archive", "Richard Fenton, cyhoeddwyd 1917; ar yr Internet Archive",
    "On 21 July 1810 he climbed to ‘that ancient fortification on the summit of the hills above Conway Marsh’, Castell "
    "Caer Lleion, ‘perhaps one of the earliest of the British fortresses, as well as the strongest’; he entered by an "
    "opening in the stone rampart facing the Vale of Llanrwst; on the steep sides one rampart of stones, stronger works "
    "at the easier end, a line of stones along the precipice above the marsh; at the more strongly walled end ‘a part "
    "detached from the main Camp, a sort of Praetorium’, which he took to be where the king who held command lived; the "
    "view of ‘unrivalled beauty’ over the Conwy estuary, Beaumaris bay to Anglesey, the Creuddyn and the river up to "
    "Gwydir; he believed it was the place called Caer Gyffin; he saw part of the dry wall still entire in the rampart.",
    "Ar 21 Gorffennaf 1810 dringodd at ‘that ancient fortification on the summit of the hills above Conway Marsh’, Castell "
    "Caer Lleion, ‘perhaps one of the earliest of the British fortresses, as well as the strongest’; aeth i mewn drwy fwlch "
    "yn y rhagfur cerrig yn wynebu Dyffryn Llanrwst; ar yr ochrau serth un rhagfur o gerrig, gwaith cryfach yn y pen "
    "hawsaf, llinell o gerrig ar hyd y dibyn uwchben y morfa; yn y pen cryfaf ei fur ‘a part detached from the main Camp, "
    "a sort of Praetorium’, lle tybiai y trigai’r brenin a oedd yn ben; golygfa ‘of unrivalled beauty’ dros aber Conwy, "
    "bae Biwmares i Fôn, y Creuddyn a’r afon i fyny at Wydir; credai mai hwn oedd y lle a elwid Caer Gyffin; gwelodd ran o’r "
    "mur sych yn gyfan o hyd yn y rhagfur.",
    url="https://archive.org/details/toursinwales180400fentrich")

CITES["csn-lewis"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "Conway, or Aber-Conway (Aber-Conwy), in A Topographical Dictionary of Wales",
    "Samuel Lewis, London, 1849; British History Online", "Samuel Lewis, Llundain, 1849; British History Online",
    "The place was anciently called Caer Gyfin and is supposed to have risen from the ruins of the Roman station "
    "Conovium in the neighbouring parish of Caerhên; the river’s name is thought to come from cyn, ‘chief’, and wy, "
    "‘river’; in 1185 Llewelyn ab Iorwerth founded a Cistercian monastery here; Edward I began a strong castle near the "
    "site of the monastery in 1283 and moved the monks to Maenan; the town walls, towers and five gates remain; the "
    "corporation owns the town mountain, Mynydd y Dre.",
    "Caer Gyfin oedd enw’r lle gynt, a thybir iddo godi o adfeilion y gaer Rufeinig Conovium ym mhlwyf cyfagos Caerhun; "
    "credir bod enw’r afon yn dod o cyn, ‘pennaf’, a wy, ‘afon’; yn 1185 sefydlodd Llywelyn ab Iorwerth fynachlog "
    "Sistersaidd yma; dechreuodd Edward I gastell cryf ger safle’r fynachlog yn 1283 a symud y mynachod i Faenan; mae "
    "muriau’r dref, eu tyrau a phum porth yn aros; y gorfforaeth biau mynydd y dref, Mynydd y Dre.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp253-262")

LONG["caerseion"] = dict(
    en=[
        "High on Conwy Mountain, on the ridge the town still calls Mynydd y Dref, lies Caer Seion, a hillfort walled in "
        "stone. Its rampart, its walled citadel and the stone footings of dozens of round houses were all raised by the "
        "Britons of the Conwy coast hundreds of years before the first Roman soldier set foot in Gwynedd.[[cite:csn-her,csn-coflein,csn-keysites]]",
        "|| Built | Iron Age, in use about 400 to 200 BC[[cite:csn-her,csn-keysites]]",
        "|| Encloses | About six acres, with a citadel of half an acre[[cite:csn-her,rp-her-seion]]",
        "|| Houses | Over 50 round houses, 3 to 10 metres across[[cite:csn-her,csn-coflein]]",
        "|| Dug | 1951–2 and again in 2008[[cite:csn-her,csn-keysites]]",
        "## A Town of Stone on the Mountain",
        "There is an old idea that the Britons before Rome lived only in huts of wattle and mud, and that building in stone "
        "came to this island with the legions. Caer Seion answers it. On a steep ridge that rises to about 250 metres above "
        "the sea, on the very edge of the drop to the coast and looking down on the mouth of the Conwy, the people of this "
        "shore built a wall of stone around the summit and filled the space inside with houses.[[cite:csn-her]] The "
        "Royal Commission calls it plainly ‘a stone walled fort’, and the radiocarbon dates of 2008 show that it was "
        "standing and lived in by about 400 to 200 BC, long before Rome had even crossed the Channel.[[cite:csn-coflein,csn-her]] "
        "I call it a town on purpose: this was not a refuge for a night of danger, but a place where families lived, "
        "ground their corn, spun their wool and kept their cattle, behind a wall that their own hands had raised.[[cite:csn-her]]",
        "The ridge was well chosen. The northern side, facing the sea, is so steep that no rampart was needed there at all, "
        "and the other sides are steep and rocky too, with no easy way to the top. An ancient route along the north Wales "
        "coast followed this ridge, because further west the hill falls almost sheer into the sea and there was no lower "
        "way round. Whoever held the summit held the road.[[cite:csn-her]]",
        "The travellers of the eighteenth century saw it at once for what it was. Thomas Pennant, joining the turnpike "
        "road above Sychnant, had the hill pointed out to him, and he set down what he was told and what he saw:[[cite:csn-pennant]]",
        "> On its summit is Castell Caer Lleion, a British post, surrounded with ditches, and strong ramparts of stones; an "
        "additional defence to the country, besides that of Penmaen Mawr. | Thomas Pennant, Tours in Wales",
        "## The Wall and the Gate",
        "The main fort is ringed by a single rampart of stone, faced on both sides and about three to four metres thick, "
        "running round three sides of the ridge and taking in the natural crags along the north. It has no ditch beside it: "
        "the slope of the mountain did that work. Inside it lie about six acres.[[cite:csn-her]] Measured end to end, the "
        "Royal Commission gives the whole fort as some 330 metres from west-south-west to east-north-east and about 100 "
        "metres across, a little over a fifth of a mile long.[[cite:csn-coflein]]",
        "The way in was at the south-west end. On the ground today it looks like a simple gap in the wall, but the 1951 "
        "dig found a paved entranceway there, and beside it at least one great posthole, the socket for the timbers of a "
        "strong gate.[[cite:csn-her]] Richard Fenton, who climbed up on 21 July 1810, came in by what he took to be the old "
        "road, through an opening in the stone rampart facing the Vale of Llanrwst. Even along the cliff above Conwy "
        "marsh, he noticed, the edge of the fort was marked by a line of stones, and in one stretch of the rampart on that "
        "side he saw the dry-stone wall still standing entire.[[cite:csn-fenton]]",
        "Fenton was in no doubt about what he had found. He called it ‘perhaps one of the earliest of the British "
        "fortresses, as well as the strongest’, and he thought that every traveller should be sent to see it, since not one "
        "in a hundred ever was.[[cite:csn-fenton]]",
        "## The Citadel",
        "At the western end of the ridge stands the strongest part of the whole place, a small walled enclosure of about "
        "half an acre that the archaeologists call the citadel.[[cite:csn-her,rp-her-seion]] The Royal Commission gives it "
        "as about 65 metres from east to west by 30 metres.[[cite:csn-coflein]] Its walls are of stone, nearly five metres "
        "thick in places, with great upright slabs, or orthostats, lining the entrance. On the easier approach along the "
        "ridge it was guarded by deep ditches and a large bank thrown up outside the wall.[[cite:csn-her]]",
        "The citadel was built later than the main fort, and it stood apart from it. A bank and ditch, as well as a wall, "
        "cut it off from the larger enclosure, so that no one could walk into it from the old town. It had its own "
        "entrance, reached from a small annexe on the south side and guarded by an outwork, whereas the first gate had "
        "none. Inside there were only six round houses.[[cite:csn-her]] This was a place for a few, and a place made "
        "very hard to reach.",
        "Fenton saw it in just that way. At the end ‘fortified by stronger and redoubled rampart’, he wrote, there "
        "appeared to be ‘a part detached from the main Camp, a sort of Praetorium’, and he took it to be the quarters of "
        "the king who held command of the fort.[[cite:csn-fenton]] A praetorium was the general’s house at the heart of a "
        "Roman camp, and Fenton reached for the word because he could see that the inner fort was the seat of whoever "
        "ruled the mountain. Two centuries later that is still the plainest way to read it: a stronghold within a "
        "stronghold, kept for the household at the top.",
        "## Houses of Stone",
        "Within the main wall the Britons built more than fifty round houses, from about three metres to ten metres across. "
        "Many survive only as platforms and terraces cut into the slope, but several are still clearly ringed with stone "
        "walling.[[cite:csn-her]] The Royal Commission counts some 24 circular buildings within the walls and more outside "
        "them, and the Gwynedd record notes yet more round houses on the slopes just below the fort.[[cite:csn-coflein,csn-her]] "
        "Stone and clay houses of this kind are the mark of the north-west, and a study of the round houses of Wales finds "
        "that most stone-walled houses of the Iron Age here probably went on being lived in into the Roman years.[[cite:rr-roundhouse]]",
        "The best of them were well made. Round house 1, built against the town wall just inside the gate, had walls faced "
        "with upright stones about 7.3 metres across, a doorway on the west marked by postholes, and a floor paved with "
        "stone. On that floor the diggers found a layer of dark earth with fire-cracked stones, five spindle whorls (one "
        "unfinished), three whetstones, a saddle quern, nine iron objects including a knife, and no fewer than 612 sling "
        "stones, more than half of them stacked in a heap against the wall.[[cite:csn-her]] The excavators thought it "
        "might have been a guardroom by the gate; others have seen in its richness the sign of a house of special "
        "standing.[[cite:csn-her]]",
        "Round house 3, near the entrance of the citadel, was built on a base of orthostats about 6.7 metres across, with a "
        "paved floor and a stone-lined hearth in the middle. It held a complete quernstone, ten rubbing stones, four stone "
        "spindle whorls, nearly sixty sling stones and the bones of cattle and horses. Round house 4, about six metres "
        "across, had a stone-paved floor, two hearths from two periods of living, and 400 sling stones.[[cite:csn-her]] "
        "These are not shelters thrown up in a hurry. They are homes with paved floors, stone hearths and doorways framed "
        "in timber, lived in for long enough to be rebuilt.",
        "## The Dig of 1951",
        "In June 1951 a joint team from the Royal Commission on Ancient Monuments and the Ministry of Public Building and "
        "Works dug into Caer Seion, and the work went on in 1952. W. E. Griffiths and A. H. A. Hogg published it in 1956.[[cite:csn-her]] "
        "They found two periods of fortification, both in the later part of the Iron Age before the Romans, and each "
        "with a large and a small enclosure. The houses changed little between the two, and everything in them pointed "
        "to a date before Rome: saddle querns for grinding grain, spindle whorls of stone, rubbers and pounders, and sling "
        "stones.[[cite:csn-her,rp-her-seion]]",
        "Just as telling was what they did not find. There were no rotary querns, no pottery and no coins, the things that "
        "turn up again and again on the farms and forts of this coast in the Roman years. The houses of the inner fort, "
        "too, were round like those of the outer, whereas the settlements of Roman times and after usually have some "
        "rectangular buildings among them.[[cite:csn-her]] The diggers looked for parallels across Britain and found the "
        "nearest at Worlebury, on the Somerset coast, and they judged that ‘Conway Mountain belongs to the same culture’.[[cite:csn-her]] "
        "Caer Seion had been dug into before, in 1909 and by W. Bezant Lowe in the early 1900s, and he too had found "
        "fire-cracked stones and sling stones in its houses.[[cite:csn-her]]",
        "## What 2008 Showed",
        "In 2008 George Smith of the Gwynedd Archaeological Trust reopened two of the old trenches, to find something that "
        "could be dated. Charcoal from them gave three radiocarbon dates which showed the fort in use about 400 to 200 BC, "
        "with its later phase built within or soon after that time.[[cite:csn-her]] Under round house 1 a layer of charcoal "
        "lay against the rampart wall; it was dated to about 390 to 200 BC, and since it was laid down after the wall was "
        "built, the stone rampart must have been standing before about 390 BC.[[cite:csn-her]]",
        "The ditch and bank outside the citadel told the same story. They were built on top of an old soil dated to about "
        "750 to 400 BC, which held fragments of pottery that are probably of the later Bronze Age, and a posthole beneath "
        "gave a date of about 410 to 360 BC, so the citadel’s outer works belong to the later Iron Age.[[cite:csn-her]] "
        "The Research Framework for the Archaeology of Wales sums it up: the main fort was in use sometime between 600 and "
        "400 BC, and the small fort was built possibly soon after 410 to 360 BC.[[cite:csn-keysites]]",
        "So the stone walls of Caer Seion were raised some four and a half centuries before the Romans built their fort at "
        "Segontium, in AD 77.[[cite:csn-her,g37-museum-segontium]] The record is clear, too, that there was no Roman-period "
        "material from either enclosure: unlike most hillforts in the region, Caer Seion was probably left before Rome "
        "came, in the late Iron Age.[[cite:csn-her]] Its great neighbour along the coast, Braich y Dinas above Penmaenmawr, "
        "was different. That vast fort of four stone walls and over ninety round houses was lived in right through the "
        "second to fourth centuries AD, before it was lost to quarrying in the twentieth century.[[cite:csn-keysites]]",
        "## Stone Forts of the North",
        "Caer Seion does not stand alone. All along the mountains of Gwynedd the Britons built in stone. Tre’r Ceiri, on "
        "the eastern peak of Yr Eifl in Llŷn, is one of the best preserved hillforts in Britain, its single rampart still "
        "up to 3.5 metres high with a walk along the top, and inside it some 158 huts and other buildings. Its people went "
        "on living there until at least the fourth century AD.[[cite:lp-trerceiri-coflein,csn-keysites]]",
        "Garn Boduan, above Nefyn, has two stone-walled ramparts and about 170 round huts, with a small fort on the summit; "
        "Carn Fadryn, deeper in Llŷn, crowns its peak with an Iron Age hillfort and a later stone castle of the sons of "
        "Owain Gwynedd.[[cite:hf-coflein-boduan,hf-inv-boduan,hf-coflein-fadryn]] Both have a small strong enclosure set "
        "beside a larger fort, like the citadel of Caer Seion, and the record of Caer Seion names them as its closest "
        "match in Caernarfonshire.[[cite:csn-her,rp-her-seion]] At Garn Boduan the summit fort has been dated to the end "
        "of Roman times or after, which is why such citadels have been read as strongholds of the age after Rome; "
        "at Caer Seion the 2008 work showed the citadel was older still.[[cite:hf-inv-boduan,csn-her]]",
        "Up the Conwy valley, Pen y Gaer above Llanbedr-y-cennin has an inner rampart built entirely of stone and, outside "
        "it, fields of pointed stones set in the ground to break a charge.[[cite:hf-her-penygaer,rp-her-penygaer]] Across "
        "the Menai, on Holyhead Mountain, Caer y Twr encloses about 17 acres behind a great stone wall still up to 3.3 "
        "metres high, with a walkway on its inner side.[[cite:lp-caerytwr-coflein,pl-cadw-caerytwr]] Seen together, they "
        "are the work of a people who knew stone, who could quarry it, lay it dry and face it true, and who did so on the "
        "highest and hardest ground in the land.",
        "## The People of the Mountain",
        "The finds of Caer Seion bring its people close. The saddle querns and rubbing stones were for grinding grain into "
        "flour; the spindle whorls, some left unfinished, tell of wool being spun at the hearth; the whetstones kept iron "
        "blades sharp; and the bones of cattle and horses speak of herds grazing the slopes below.[[cite:csn-her]] The "
        "great heaps of sling stones, hundreds in a single house, show how the town would have been held.[[cite:csn-her]]",
        "The summit itself is poor heathland, but off the ridge the land is fertile, and the old furrows of ploughing can "
        "be traced on the lower slopes to the west. There are scattered houses on the hillside below the fort, a ditched "
        "enclosure to the south-east, and about half a mile to the south-west a large settlement at Gwern Engan, dug in "
        "1911, whose finds are like those of the fort. Water would probably have come from springs some way down the "
        "hillside.[[cite:csn-her]] This was a whole countryside of farms and fields, with its walled town on the height "
        "above.",
        "## Across the River to Degannwy",
        "From the south-east end of the fort the view opens over the whole mouth of the Conwy. Fenton wrote of ‘a view of "
        "unrivalled beauty’: the estuary, the bay of Beaumaris out to Anglesey, the Creuddyn with its woods and headlands, "
        "and the river glittering in its course up to Gwydir, with Conwy castle and town below.[[cite:csn-fenton]] Pennant, "
        "from the quay at Conwy, looked the other way, across the river to ‘the bifurcated hill of Diganwy, a fortress’.[[cite:csn-pennant]]",
        "Degannwy, the twin-peaked rock on the far bank, had its own stronghold of the Britons on the western peak before "
        "the Romans came, and things of Roman times were found there too.[[cite:lp-deganwy-coflein,g05-coflein-deganwy]] In "
        "the sixth century it was Arx Decantorum, the seat of Maelgwn Gwynedd, great-grandson of Cunedda, king of most of "
        "north-west Wales with Anglesey, and by tradition his favourite stronghold.[[cite:g05-coflein-deganwy,ps-maelgwn]] "
        "Gwynedd tradition ties Caer Seion to him as well: the record of the fort notes that traditional associations "
        "link it with the sixth-century king Maelgwn Gwynedd.[[cite:csn-her]] From one hilltop to the other, across the "
        "tide, the two strongholds of the Conwy face each other still.",
        "## Conwy Below",
        "The town that grew below the mountain has its own long memory. Samuel Lewis, writing in 1849, recorded that the "
        "place was anciently called Caer Gyfin, and that it was supposed to have risen from the ruins of the Roman station "
        "of Conovium, in the neighbouring parish of Caerhun. He gave the name of the river as thought to come from cyn, "
        "‘chief’, and wy, ‘river’.[[cite:csn-lewis]] Fenton, standing on the summit in 1810, had strong reasons, he said, "
        "to believe that the fort itself was the place called Caer Gyffin.[[cite:csn-fenton]]",
        "The abbey’s own chronicle records that the Cistercian abbey of Aberconwy was founded on 24 July 1186, and that Llywelyn ab Iorwerth gave it wide liberties and ample possessions and was buried before its high altar.[[cite:cw-register]] When Edward I came, he "
        "began his great castle near the site of the monastery in 1283 and moved the monks up the valley to Maenan; the "
        "town walls with their towers and five gates still stand.[[cite:csn-lewis]] Degannwy was not raised again: Edward "
        "chose to build at Conwy instead.[[cite:g05-cadw-deganwy]] Through all of it the mountain stayed with the town. In "
        "Lewis’s day the corporation of Conwy still owned ‘the town mountain, Mynydd y Dre’, and the stone fort on its top.[[cite:csn-lewis]]",
        "## The Names",
        "The fort has gone by more than one name. In Cymraeg (Welsh) it is Caer Seion, or Castell Caer Seion, and the "
        "Gwynedd record judges that Caer Sion appears to be the older and more genuine form.[[cite:csn-her]] Pennant and "
        "Fenton both wrote Castell Caer Lleion, and it is also found as Caer Leion; the record calls Fenton’s Caer Lleion "
        "‘a common mistake at the time’.[[cite:csn-pennant,csn-fenton,csn-her]] The hill is Mynydd y Dref, the town "
        "mountain, which Lewis wrote as Mynydd y Dre in 1849, and on English maps Conwy Mountain.[[cite:csn-lewis,csn-coflein]]",
        "## Visiting Caer Seion",
        "Caer Seion lies within Eryri, Snowdonia National Park, on open hill above the town.[[cite:csn-her]] Most of its "
        "houses now show only as shallow hollows in the ground, though several are still clearly ringed with stone walling, "
        "and the citadel keeps its place at the western end of the ridge.[[cite:csn-her]] Stand at that end and you can see "
        "why the household at the top chose it: the cliffs to the sea on one side, the whole estuary on the other, and the "
        "old coast road running along the ridge beneath.[[cite:csn-her,csn-fenton]]",
        "Long before Maelgwn ruled from Degannwy, long before Llywelyn’s abbey and Edward’s castle rose by the river, the "
        "Britons of Gwynedd had walled this mountain in stone and built their homes behind it. Caer Seion is a proud "
        "beginning for the story of the kings of Wales: a town of stone that was already old when Rome came, on a hill "
        "that looks across the water to the court of the greatest king of the age that followed.[[cite:csn-her,csn-keysites,ps-maelgwn]]",
        "-> place-deganwy.html | Degannwy, the seat of Maelgwn Gwynedd",
        "-> town-conwy.html | Conwy, the town below the mountain",
        "-> place-trerceiri.html | Tre’r Ceiri, the stone town of Yr Eifl",
        "-> place-caerytwr.html | Caer y Twr on Holyhead Mountain",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd, king of Gwynedd",
        "-> story-hillforts.html | The hill forts of Wales",
        "-> royal-palaces.html | The Royal Palaces of Wales",
    ],
    cy=[
        "Yn uchel uwchben Conwy, ar y grib y mae’r dref yn dal i’w galw’n Fynydd y Dref, mae Caer Seion, bryngaer "
        "â muriau o gerrig. Cododd Brythoniaid arfordir Conwy ei rhagfur, ei chadarnle caerog a sylfeini cerrig dwsinau o dai "
        "crwn gannoedd o flynyddoedd cyn i’r milwr Rhufeinig cyntaf roi ei droed yng Ngwynedd.[[cite:csn-her,csn-coflein,csn-keysites]]",
        "|| Codwyd | Oes yr Haearn, ar waith tua 400 i 200 CC[[cite:csn-her,csn-keysites]]",
        "|| Yn amgáu | Tua chwe erw, gyda chadarnle o hanner erw[[cite:csn-her,rp-her-seion]]",
        "|| Tai | Dros 50 o dai crwn, 3 i 10 metr ar draws[[cite:csn-her,csn-coflein]]",
        "|| Cloddiwyd | 1951–2 ac eto yn 2008[[cite:csn-her,csn-keysites]]",
        "## Tref o Gerrig ar y Mynydd",
        "Mae hen syniad mai mewn cytiau o blethwaith a mwd yn unig y trigai’r Brythoniaid cyn y Rhufeiniaid, ac mai gyda’r "
        "llengoedd y daeth adeiladu mewn carreg i’r ynys hon. Mae Caer Seion yn ateb hynny. Ar grib serth sy’n codi i tua 250 "
        "metr uwchben y môr, ar union ymyl y dibyn i’r arfordir ac yn edrych i lawr ar aber Conwy, cododd pobl y glannau hyn "
        "fur o gerrig o gwmpas y copa a llenwi’r tir y tu mewn â thai.[[cite:csn-her]] Mae’r Comisiwn Brenhinol yn ei galw’n "
        "blaen yn ‘gaer â mur cerrig’, a dengys dyddiadau radiocarbon 2008 ei bod yn sefyll a bod pobl yn byw ynddi erbyn tua "
        "400 i 200 CC, ymhell cyn i Rufain hyd yn oed groesi’r Sianel.[[cite:csn-coflein,csn-her]] Rwy’n ei galw’n dref yn "
        "fwriadol: nid lloches am noson o berygl oedd hon, ond lle y trigai teuluoedd, yn malu eu hŷd, yn nyddu eu gwlân ac "
        "yn cadw eu gwartheg, y tu ôl i fur a gododd eu dwylo eu hunain.[[cite:csn-her]]",
        "Dewiswyd y grib yn dda. Mae’r ochr ogleddol, sy’n wynebu’r môr, mor serth fel nad oedd angen rhagfur yno o gwbl, "
        "ac mae’r ochrau eraill yn serth a chreigiog hefyd, heb ffordd hawdd i’r copa. Dilynai hen ffordd ar hyd arfordir y "
        "gogledd y grib hon, oherwydd ymhellach i’r gorllewin mae’r bryn yn disgyn bron yn syth i’r môr ac nid oedd ffordd is "
        "o’i gwmpas. Pwy bynnag a ddaliai’r copa, a ddaliai’r ffordd.[[cite:csn-her]]",
        "Gwelodd teithwyr y ddeunawfed ganrif ar unwaith beth ydoedd. Dangoswyd y bryn i Thomas Pennant wrth iddo ymuno â’r "
        "ffordd dyrpeg uwchben Sychnant, a chofnododd yr hyn a ddywedwyd wrtho a’r hyn a welodd:[[cite:csn-pennant]]",
        "> Ar ei gopa mae Castell Caer Lleion, amddiffynfa Frythonig, â ffosydd o’i hamgylch a rhagfuriau cryfion o gerrig; "
        "amddiffynfa ychwanegol i’r wlad, heblaw un Penmaen-mawr. | Thomas Pennant, Tours in Wales",
        "## Y Mur a’r Porth",
        "Mae un rhagfur o gerrig o gwmpas y brif gaer, ag wyneb ar y ddwy ochr a thua thri i bedwar metr o drwch, yn rhedeg "
        "o gwmpas tair ochr y grib ac yn cynnwys y clogwyni naturiol ar hyd y gogledd. Nid oes ffos wrth ei ymyl: llethr y "
        "mynydd a wnâi’r gwaith hwnnw. Y tu mewn iddo mae tua chwe erw.[[cite:csn-her]] O un pen i’r llall, rhydd y Comisiwn "
        "Brenhinol y gaer gyfan yn tua 330 metr o’r gorllewin-dde-orllewin i’r dwyrain-gogledd-ddwyrain a thua 100 metr ar "
        "draws, ychydig dros bumed ran o filltir o hyd.[[cite:csn-coflein]]",
        "Roedd y fynedfa yn y pen de-orllewinol. Ar y tir heddiw mae’n edrych fel bwlch syml yn y mur, ond cafodd cloddio "
        "1951 fynedfa balmantog yno, ac wrth ei hochr o leiaf un twll postyn mawr, y soced ar gyfer coed porth cryf.[[cite:csn-her]] "
        "Daeth Richard Fenton, a ddringodd yno ar 21 Gorffennaf 1810, i mewn ar hyd yr hyn a dybiai oedd yr hen ffordd, drwy "
        "fwlch yn y rhagfur cerrig yn wynebu Dyffryn Llanrwst. Hyd yn oed ar hyd y clogwyn uwchben morfa Conwy, sylwodd, roedd "
        "ymyl y gaer wedi’i nodi â llinell o gerrig, ac mewn un darn o’r rhagfur ar yr ochr honno gwelodd y mur sych yn dal "
        "yn gyfan.[[cite:csn-fenton]]",
        "Nid oedd amheuaeth gan Fenton beth a gawsai. Galwodd hi ‘efallai’n un o’r cynharaf o gaerau’r Brythoniaid, yn ogystal "
        "â’r gryfaf’, a chredai y dylid anfon pob teithiwr i’w gweld, gan nad oedd un o bob cant erioed wedi gwneud.[[cite:csn-fenton]]",
        "## Y Cadarnle",
        "Ym mhen gorllewinol y grib saif rhan gryfaf y lle i gyd, clostir bach â mur o tua hanner erw y mae’r archaeolegwyr yn "
        "ei alw’n gadarnle.[[cite:csn-her,rp-her-seion]] Rhydd y Comisiwn Brenhinol ef yn tua 65 metr o’r dwyrain i’r "
        "gorllewin wrth 30 metr.[[cite:csn-coflein]] Mae ei furiau o gerrig, bron bum metr o drwch mewn mannau, gyda slabiau "
        "mawr ar eu sefyll, neu orthostatau, yn leinio’r fynedfa. Ar y ffordd hawsaf ato ar hyd y grib fe’i gwarchodid gan "
        "ffosydd dwfn a chlawdd mawr wedi’i daflu i fyny y tu allan i’r mur.[[cite:csn-her]]",
        "Codwyd y cadarnle’n ddiweddarach na’r brif gaer, a safai ar wahân iddi. Torrai clawdd a ffos, yn ogystal â mur, ef "
        "i ffwrdd o’r clostir mwyaf, fel na allai neb gerdded i mewn iddo o’r hen dref. Roedd ganddo ei fynedfa ei hun, o "
        "atodiad bach ar yr ochr ddeheuol ac wedi’i gwarchod gan wrthglawdd, tra nad oedd gan y porth cyntaf yr un. Y tu mewn "
        "nid oedd ond chwe thŷ crwn.[[cite:csn-her]] Lle i’r ychydig oedd hwn, a lle a wnaed yn anodd iawn ei gyrraedd.",
        "Felly’n union y gwelodd Fenton ef. Yn y pen ‘a gadarnhawyd â rhagfur cryfach a dwbl’, ysgrifennodd, ymddangosai fod "
        "‘rhan ar wahân i’r prif Wersyll, math o Praetorium’, a thybiodd mai trigfan y brenin a oedd yn ben ar y gaer "
        "ydoedd.[[cite:csn-fenton]] Tŷ’r cadfridog yng nghanol gwersyll Rhufeinig oedd praetorium, a chydiodd Fenton yn y gair "
        "am y gallai weld mai’r gaer fewnol oedd sedd pwy bynnag a reolai’r mynydd. Dwy ganrif yn ddiweddarach dyna’r ffordd "
        "blaenaf o’i darllen o hyd: cadarnle o fewn cadarnle, wedi’i gadw i’r teulu ar y brig.",
        "## Tai o Gerrig",
        "O fewn y prif fur cododd y Brythoniaid fwy na hanner cant o dai crwn, o tua thri metr i ddeg metr ar draws. Mae "
        "llawer yn goroesi fel llwyfannau a therasau wedi’u torri i’r llethr yn unig, ond mae sawl un yn dal â chylch amlwg o "
        "furiau cerrig.[[cite:csn-her]] Mae’r Comisiwn Brenhinol yn cyfrif tua 24 o adeiladau crwn o fewn y muriau a rhagor "
        "y tu allan iddynt, a noda cofnod Gwynedd ragor eto o dai crwn ar y llethrau ychydig islaw’r gaer.[[cite:csn-coflein,csn-her]] "
        "Tai o gerrig a chlai fel hyn yw nod y gogledd-orllewin, a chaiff astudiaeth o dai crwn Cymru fod y rhan fwyaf o dai "
        "muriau cerrig Oes yr Haearn yma wedi parhau i gael eu defnyddio i’r blynyddoedd Rhufeinig yn ôl pob tebyg.[[cite:rr-roundhouse]]",
        "Roedd y gorau ohonynt wedi’u gwneud yn dda. Roedd gan dŷ crwn 1, a godwyd yn erbyn mur y dref ychydig y tu mewn i’r "
        "porth, furiau ag wyneb o gerrig ar eu sefyll tua 7.3 metr ar draws, drws ar y gorllewin wedi’i nodi gan dyllau "
        "pyst, a llawr wedi’i balmantu â cherrig. Ar y llawr hwnnw cafodd y cloddwyr haen o bridd tywyll â cherrig wedi’u "
        "cracio gan dân, pum troell gwerthyd (un heb ei gorffen), tair carreg hogi, breuan gyfrwy, naw gwrthrych haearn gan "
        "gynnwys cyllell, a dim llai na 612 o gerrig ffon dafl, dros eu hanner wedi’u pentyrru yn erbyn y mur.[[cite:csn-her]] "
        "Tybiai’r cloddwyr mai gwarchodfa wrth y porth ydoedd efallai; gwelodd eraill yn ei gyfoeth arwydd o dŷ o statws "
        "arbennig.[[cite:csn-her]]",
        "Codwyd tŷ crwn 3, ger mynedfa’r cadarnle, ar sylfaen o orthostatau tua 6.7 metr ar draws, gyda llawr palmant ac "
        "aelwyd â leinin cerrig yn y canol. Ynddo roedd breuan gyfan, deg carreg rwbio, pedair troell gwerthyd o garreg, bron "
        "drigain o gerrig ffon dafl ac esgyrn gwartheg a cheffylau. Roedd gan dŷ crwn 4, tua chwe metr ar draws, lawr palmant, "
        "dwy aelwyd o ddau gyfnod o fyw, a 400 o gerrig ffon dafl.[[cite:csn-her]] Nid llochesau a godwyd ar frys yw’r rhain. "
        "Cartrefi ydynt â lloriau palmant, aelwydydd cerrig a drysau â fframiau pren, y bu pobl yn byw ynddynt yn ddigon hir "
        "i’w hailgodi.",
        "## Cloddio 1951",
        "Ym Mehefin 1951 cloddiodd tîm ar y cyd o’r Comisiwn Brenhinol Henebion a’r Weinyddiaeth Adeiladau a Gweithfeydd "
        "Cyhoeddus i mewn i Gaer Seion, a pharhaodd y gwaith yn 1952. Cyhoeddodd W. E. Griffiths ac A. H. A. Hogg yr "
        "hanes yn 1956.[[cite:csn-her]] Cawsant ddau gyfnod o gadarnhau, y ddau yn rhan olaf Oes yr Haearn cyn y Rhufeiniaid, "
        "a chlostir mawr a bach ym mhob un. Ychydig a newidiodd y tai rhwng y ddau, ac roedd popeth ynddynt yn pwyntio at "
        "ddyddiad cyn Rhufain: breuanau cyfrwy i falu grawn, troellau gwerthyd o garreg, cerrig rhwbio a phwyo, a cherrig "
        "ffon dafl.[[cite:csn-her,rp-her-seion]]",
        "Yr un mor arwyddocaol oedd yr hyn na chawsant. Nid oedd breuanau troi, crochenwaith na darnau arian, y pethau sy’n "
        "ymddangos dro ar ôl tro ar ffermydd a chaerau’r arfordir hwn yn y blynyddoedd Rhufeinig. Roedd tai’r gaer fewnol "
        "hefyd yn grwn fel rhai’r gaer allanol, tra bo gan aneddiadau’r cyfnod Rhufeinig a wedyn rai adeiladau petryal yn eu "
        "plith fel arfer.[[cite:csn-her]] Chwiliodd y cloddwyr am gaerau tebyg ledled Prydain a chael y nesaf yn Worlebury, ar "
        "arfordir Gwlad yr Haf, a barnu bod Mynydd y Dref ‘o’r un diwylliant’.[[cite:csn-her]] Roedd rhai wedi cloddio i "
        "Gaer Seion o’r blaen, yn 1909 a chan W. Bezant Lowe ar ddechrau’r 1900au, ac roedd yntau hefyd wedi cael cerrig "
        "wedi’u cracio gan dân a cherrig ffon dafl yn ei thai.[[cite:csn-her]]",
        "## Yr Hyn a Ddangosodd 2008",
        "Yn 2008 ailagorodd George Smith o Ymddiriedolaeth Archaeolegol Gwynedd ddwy o’r hen ffosydd, i gael rhywbeth y gellid "
        "ei ddyddio. Rhoddodd siarcol ohonynt dri dyddiad radiocarbon a ddangosodd fod y gaer ar waith tua 400 i 200 CC, a’i "
        "chyfnod diweddarach wedi’i godi yn ystod yr amser hwnnw neu’n fuan wedyn.[[cite:csn-her]] O dan dŷ crwn 1 gorweddai "
        "haen o siarcol yn erbyn mur y rhagfur; fe’i dyddiwyd i tua 390 i 200 CC, a chan iddi gael ei gosod wedi codi’r mur, "
        "rhaid bod y rhagfur cerrig yn sefyll cyn tua 390 CC.[[cite:csn-her]]",
        "Adroddai’r ffos a’r clawdd y tu allan i’r cadarnle yr un stori. Fe’u codwyd ar ben hen bridd a ddyddiwyd i tua 750 i "
        "400 CC, a oedd yn cynnwys darnau o grochenwaith o ddiwedd Oes yr Efydd yn ôl pob tebyg, a rhoddodd twll postyn oddi "
        "tano ddyddiad o tua 410 i 360 CC, felly perthyn gwaith allanol y cadarnle i Oes yr Haearn ddiweddarach.[[cite:csn-her]] "
        "Mae Fframwaith Ymchwil Archaeoleg Cymru yn ei grynhoi: roedd y brif gaer ar waith rywbryd rhwng 600 a 400 CC, a "
        "chodwyd y gaer fach efallai’n fuan wedi 410 i 360 CC.[[cite:csn-keysites]]",
        "Felly codwyd muriau cerrig Caer Seion tua phedair canrif a hanner cyn i’r Rhufeiniaid godi eu caer yn Segontium, yn "
        "77 OC.[[cite:csn-her,g37-museum-segontium]] Mae’r cofnod yn glir hefyd nad oedd deunydd o’r cyfnod Rhufeinig yn y "
        "naill glostir na’r llall: yn wahanol i’r rhan fwyaf o fryngaerau’r fro, gadawyd Caer Seion yn ôl pob tebyg cyn i "
        "Rufain ddod, yn Oes yr Haearn ddiweddar.[[cite:csn-her]] Roedd ei chymydog mawr ar hyd yr arfordir, Braich y Dinas "
        "uwchben Penmaen-mawr, yn wahanol. Bu pobl yn byw yn y gaer anferth honno o bedwar mur cerrig a thros naw deg o dai "
        "crwn drwy’r ail i’r bedwaredd ganrif OC, cyn ei cholli i’r chwareli yn yr ugeinfed ganrif.[[cite:csn-keysites]]",
        "## Caerau Cerrig y Gogledd",
        "Nid yw Caer Seion ar ei phen ei hun. Ar hyd mynyddoedd Gwynedd adeiladodd y Brythoniaid mewn carreg. Mae Tre’r Ceiri, "
        "ar gopa dwyreiniol yr Eifl yn Llŷn, yn un o’r bryngaerau sydd yn y cyflwr gorau ym Mhrydain, ei hunig ragfur yn dal "
        "hyd at 3.5 metr o uchder gyda llwybr ar hyd ei ben, a’r tu mewn iddi tua 158 o gytiau ac adeiladau eraill. Parhaodd "
        "ei phobl i fyw yno hyd y bedwaredd ganrif OC o leiaf.[[cite:lp-trerceiri-coflein,csn-keysites]]",
        "Mae gan Garn Boduan, uwchben Nefyn, ddau ragfur â muriau cerrig a thua 170 o gytiau crwn, gyda chaer fach ar y copa; "
        "mae Carn Fadryn, yn ddyfnach yn Llŷn, yn coroni ei chopa â bryngaer o Oes yr Haearn a chastell cerrig diweddarach "
        "meibion Owain Gwynedd.[[cite:hf-coflein-boduan,hf-inv-boduan,hf-coflein-fadryn]] Mae gan y ddwy glostir bach cryf "
        "wrth ymyl caer fwy, fel cadarnle Caer Seion, ac mae cofnod Caer Seion yn eu henwi’n debycaf iddi yn Sir "
        "Gaernarfon.[[cite:csn-her,rp-her-seion]] Yng Ngarn Boduan dyddiwyd caer y copa i ddiwedd y cyfnod Rhufeinig neu wedi "
        "hynny, a dyna pam y darllenwyd cadarnleoedd fel hyn yn gaerau’r oes wedi Rhufain; yng Nghaer Seion "
        "dangosodd gwaith 2008 fod y cadarnle’n hŷn eto.[[cite:hf-inv-boduan,csn-her]]",
        "I fyny Dyffryn Conwy, mae gan Ben y Gaer uwchben Llanbedr-y-cennin ragfur mewnol wedi’i godi’n gyfan gwbl o gerrig "
        "ac, y tu allan iddo, lleiniau o gerrig pigfain wedi’u gosod yn y ddaear i dorri rhuthr.[[cite:hf-her-penygaer,rp-her-penygaer]] "
        "Dros y Fenai, ar Fynydd Twr, mae Caer y Twr yn amgáu tua 17 erw y tu ôl i fur cerrig mawr sy’n dal hyd at 3.3 metr o "
        "uchder, gyda llwybr ar ei ochr fewnol.[[cite:lp-caerytwr-coflein,pl-cadw-caerytwr]] O’u gweld gyda’i gilydd, gwaith "
        "pobl a adwaenai garreg ydynt, a allai ei chloddio, ei gosod yn sych a’i hwynebu’n gywir, ac a wnaeth hynny ar dir "
        "uchaf a garwaf y wlad.",
        "## Pobl y Mynydd",
        "Mae darganfyddiadau Caer Seion yn dod â’i phobl yn agos. I falu grawn yn flawd yr oedd y breuanau cyfrwy a’r cerrig "
        "rhwbio; mae’r troellau gwerthyd, rhai heb eu gorffen, yn sôn am nyddu gwlân wrth yr aelwyd; cadwai’r cerrig hogi "
        "lafnau haearn yn finiog; ac mae esgyrn y gwartheg a’r ceffylau’n sôn am yrroedd yn pori’r llethrau islaw.[[cite:csn-her]] "
        "Mae’r pentyrrau mawr o gerrig ffon dafl, cannoedd mewn un tŷ, yn dangos sut y byddid wedi amddiffyn y dref.[[cite:csn-her]]",
        "Rhostir tlawd yw’r copa ei hun, ond oddi ar y grib mae’r tir yn ffrwythlon, a gellir olrhain hen rychau aredig ar y "
        "llethrau isaf i’r gorllewin. Mae tai gwasgaredig ar y llethr islaw’r gaer, clostir â ffos i’r de-ddwyrain, a thua "
        "hanner milltir i’r de-orllewin anheddiad mawr yng Ngwern Engan, a gloddiwyd yn 1911, y mae ei ddarganfyddiadau’n "
        "debyg i rai’r gaer. Deuai dŵr yn ôl pob tebyg o ffynhonnau beth ffordd i lawr y llethr.[[cite:csn-her]] Cefn "
        "gwlad cyfan o ffermydd a chaeau oedd hwn, a’i dref gaerog ar yr uchelder uwch ei ben.",
        "## Dros yr Afon i Ddegannwy",
        "O ben de-ddwyreiniol y gaer mae’r olygfa’n agor dros aber Conwy i gyd. Ysgrifennodd Fenton am ‘olygfa o harddwch "
        "digymar’: yr aber, bae Biwmares allan at Fôn, y Creuddyn â’i goedydd a’i bentiroedd, a’r afon yn disgleirio ar ei "
        "thaith i fyny at Wydir, gyda chastell a thref Conwy islaw.[[cite:csn-fenton]] Edrychodd Pennant, o’r cei yng "
        "Nghonwy, y ffordd arall, dros yr afon at ‘fryn deufforch Degannwy, caer’.[[cite:csn-pennant]]",
        "Roedd gan Ddegannwy, y graig ddau gopa ar y lan bellaf, ei chadarnle Brythonig ei hun ar y copa gorllewinol cyn i’r "
        "Rhufeiniaid ddod, a chafwyd yno bethau o’r cyfnod Rhufeinig hefyd.[[cite:lp-deganwy-coflein,g05-coflein-deganwy]] Yn y "
        "chweched ganrif dyma Arx Decantorum, sedd Maelgwn Gwynedd, gor-ŵyr Cunedda, brenin y rhan fwyaf o ogledd-orllewin "
        "Cymru gyda Môn, ac yn ôl traddodiad ei hoff gadarnle.[[cite:g05-coflein-deganwy,ps-maelgwn]] Mae traddodiad Gwynedd yn "
        "clymu Caer Seion wrtho hefyd: noda cofnod y gaer fod cysylltiadau traddodiadol yn ei chysylltu â’r brenin Maelgwn "
        "Gwynedd o’r chweched ganrif.[[cite:csn-her]] O un copa i’r llall, dros y llanw, mae dau gadarnle Conwy’n wynebu’i "
        "gilydd o hyd.",
        "## Conwy Islaw",
        "Mae gan y dref a dyfodd islaw’r mynydd ei chof hir ei hun. Cofnododd Samuel Lewis, gan ysgrifennu yn 1849, mai Caer "
        "Gyfin oedd enw’r lle gynt, a thybid iddo godi o adfeilion y gaer Rufeinig Conovium, ym mhlwyf cyfagos Caerhun. "
        "Credid, meddai, fod enw’r afon yn dod o cyn, ‘pennaf’, a wy, ‘afon’.[[cite:csn-lewis]] Roedd gan Fenton, yn sefyll ar "
        "y copa yn 1810, resymau cryfion, meddai, dros gredu mai’r gaer ei hun oedd y lle a elwid Caer Gyffin.[[cite:csn-fenton]]",
        "Mae cronicl yr abaty ei hun yn cofnodi i abaty Sistersaidd Aberconwy gael ei sefydlu ar 24 Gorffennaf 1186, ac i Lywelyn ab Iorwerth roi iddo ryddid helaeth ac eiddo eang a chael ei gladdu o flaen ei allor fawr.[[cite:cw-register]] Pan ddaeth Edward I, "
        "dechreuodd ei gastell mawr ger safle’r fynachlog yn 1283 a symud y mynachod i fyny’r dyffryn i Faenan; mae muriau’r "
        "dref â’u tyrau a’u pum porth yn sefyll o hyd.[[cite:csn-lewis]] Ni chodwyd Degannwy eto: dewisodd Edward adeiladu yng "
        "Nghonwy yn lle hynny.[[cite:g05-cadw-deganwy]] Drwy’r cyfan arhosodd y mynydd gyda’r dref. Yn nyddiau Lewis roedd "
        "corfforaeth Conwy yn dal i berchen ‘mynydd y dref, Mynydd y Dre’, a’r gaer gerrig ar ei gopa.[[cite:csn-lewis]]",
        "## Yr Enwau",
        "Bu mwy nag un enw ar y gaer. Yn Gymraeg Caer Seion yw hi, neu Gastell Caer Seion, ac mae cofnod Gwynedd yn barnu mai "
        "Caer Sion yw’r ffurf hŷn a mwy dilys yn ôl pob golwg.[[cite:csn-her]] Ysgrifennodd Pennant a Fenton ill dau Gastell "
        "Caer Lleion, ac fe’i ceir hefyd fel Caer Leion; geilw’r cofnod Gaer Lleion Fenton yn ‘gamgymeriad cyffredin ar y "
        "pryd’.[[cite:csn-pennant,csn-fenton,csn-her]] Mynydd y Dref yw’r bryn, mynydd y dref, a ysgrifennodd Lewis fel Mynydd y Dre yn "
        "1849, ac ar fapiau Saesneg Conwy Mountain.[[cite:csn-lewis,csn-coflein]]",
        "## Ymweld â Chaer Seion",
        "Mae Caer Seion o fewn Parc Cenedlaethol Eryri, ar fryn agored uwchben y dref.[[cite:csn-her]] Pantiau bas yn y "
        "ddaear yn unig yw’r rhan fwyaf o’i thai bellach, er bod cylch amlwg o furiau cerrig o gwmpas sawl un o hyd, ac mae’r "
        "cadarnle’n cadw’i le ym mhen gorllewinol y grib.[[cite:csn-her]] Safwch yn y pen hwnnw ac fe welwch pam y dewisodd y "
        "teulu ar y brig ef: y clogwyni i’r môr ar un ochr, yr aber gyfan ar y llall, a’r hen ffordd ar hyd yr arfordir yn "
        "rhedeg ar hyd y grib islaw.[[cite:csn-her,csn-fenton]]",
        "Ymhell cyn i Faelgwn deyrnasu o Ddegannwy, ymhell cyn i abaty Llywelyn a chastell Edward godi wrth yr afon, roedd "
        "Brythoniaid Gwynedd wedi amgylchynu’r mynydd hwn â mur o gerrig ac wedi codi eu cartrefi y tu ôl iddo. Mae Caer "
        "Seion yn ddechrau balch i stori brenhinoedd Cymru: tref o gerrig a oedd eisoes yn hen pan ddaeth Rhufain, ar fryn "
        "sy’n edrych dros y dŵr at lys brenin mwyaf yr oes a ddilynodd.[[cite:csn-her,csn-keysites,ps-maelgwn]]",
        "-> place-deganwy.html | Degannwy, sedd Maelgwn Gwynedd",
        "-> town-conwy.html | Conwy, y dref islaw’r mynydd",
        "-> place-trerceiri.html | Tre’r Ceiri, tref gerrig yr Eifl",
        "-> place-caerytwr.html | Caer y Twr ar Fynydd Twr",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd, brenin Gwynedd",
        "-> story-hillforts.html | Bryngaerau Cymru",
        "-> royal-palaces.html | Llysoedd Brenhinol Cymru",
    ],
)
