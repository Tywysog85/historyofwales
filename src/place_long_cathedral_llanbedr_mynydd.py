"""Eglwys Sant Pedr, Llanbedr-ar-fynydd, St Peter's, Peterston-super-Montem: the ten-minute page (Ifan, 29 November 2026:
"a page on Llanbedr yn y Mynydd (Peterston-super-Montem) church, one of the first, if not the first, Churches in
Britain - evidence?"). Same format as src/place_long.py; the place id is "llanbedr-mynydd" (src/places2.py), so the page
is place-llanbedr-mynydd.html. The long read story-first-home (src/firsthome.py), place-mynydd-y-gaer and
story-wilson-blackett link here.

New sources, prefix llb-: Samuel Lewis, Topographical Dictionary of Wales (1849), Peterstone-super-Montem; the
Seintiadur (Database of Welsh Saints) site 1900; the Free St George's blog visit (2009). Coflein NPRN 307634 is
fh-coflein-llanbad (src/firsthome.py). Older keys reused: lr3-ebk-mynydd (the 1990 dig), mg-coflein-coedcae,
lm-iolo-founders, lm-iolo-catalogue, lr2-lbs-eurgain, lr2-llandaf-lucius, ro-gildas-10.
House rules (EDITORIAL.md): the evidence told proudly and honestly; never "myth"; never "Celts"; miles."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["llb-lewis"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "Peterstone-super-Montem: in A Topographical Dictionary of Wales, pp. 318–324",
    "Samuel Lewis, 1849, on British History Online", "Samuel Lewis, 1849, ar British History Online",
    "A chapelry in the parish of Coychurch, about eight miles north-east by east of Bridgend, with 166 inhabitants; ‘called "
    "in Welsh Llanbedr-ar-Vynydd, “the church of St. Peter on the mountain,”’ on the confines of the hundreds of Ogmore "
    "and Cowbridge, at some distance from the mother church; it occupies the southern slope of the mountain called "
    "Mynydd-y-Rhiw, and the river Ely partly bounds it on the north; the chapel is dedicated to St Peter and annexed to the "
    "rectory of Coychurch; a Sunday school, established in 1847, is held in the chapel.",
    "Capelaeth ym mhlwyf Llangrallo, tua wyth milltir i’r gogledd-ddwyrain o Ben-y-bont ar Ogwr, gyda 166 o drigolion; "
    "‘Llanbedr-ar-Vynydd’ yn Gymraeg, eglwys Sant Pedr ar y mynydd, ar ffiniau cantrefi Ogwr a’r Bont-faen, ymhell o’r "
    "fam-eglwys; ar lethr deheuol Mynydd-y-Rhiw, ac afon Elái’n ffin iddi i’r gogledd; y capel wedi’i gysegru i Sant Pedr "
    "ac yn rhan o reithoriaeth Llangrallo; ysgol Sul, a sefydlwyd yn 1847, yn cyfarfod yn y capel.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp318-324")

CITES["llb-seintiadur"] = src(
    "Seintiadur, site 1900", "Seintiadur, safle 1900",
    "Church of St Peter, Peterston-super-Montem (Database of Welsh Saints, site 1900)",
    "The Seintiadur, the database of the saints of Wales", "Y Seintiadur, cronfa ddata saint Cymru",
    "The old church of St Peter at grid reference SS 9932 8531, of which ruins remain; it was replaced by a building to the "
    "south in the new community of Brynna, also dedicated to Peter; the dedication is recorded by Browne Willis, Parochiale "
    "Anglicanum (1733), p. 200, John Ecton, Thesaurus Rerum Ecclesiasticarum (1754), p. 510, and A. W. Wade-Evans, "
    "‘Parochiale Wallicanum’, Y Cymmrodor (1910), p. 69; the place-name in Richard Morgan, Place-Names of Glamorgan (2018), p. 176.",
    "Hen eglwys Sant Pedr yng nghyfeirnod SS 9932 8531, ac mae adfeilion ohoni’n aros; daeth adeilad i’r de, yng nghymuned "
    "newydd Brynna, yn ei lle, hithau hefyd wedi’i chysegru i Bedr; cofnodir y cysegriad gan Browne Willis (1733), John "
    "Ecton (1754) ac A. W. Wade-Evans, ‘Parochiale Wallicanum’ (1910); yr enw lle yn Richard Morgan, Place-Names of "
    "Glamorgan (2018), t. 176.",
    url="https://seintiadur.saints.wales/en/chwilio.php?func=safle&siteid=1900")

CITES["llb-visit"] = src(
    "The church of Peterston-super-Montem", "Eglwys Llanbedr-ar-fynydd",
    "The Church of Peterston-super-Montem (a visit with photographs, April 2009)",
    "Free St George’s blog, 2009", "Blog Free St George’s, 2009",
    "The old church of Peterston-super-Montem, ‘vulgarly known as Llambad, a corruption of the Welsh Llanbedr, St. Peter’s "
    "Church’, on the top of the mountain; a nave and chancel with a south porch that is a later addition, its walls not "
    "keyed into the church; benches in the porch hold old grave-slabs, all of the eighteenth century, the earliest "
    "apparently of 1716; in the chancel, the remains of a cupboard for the elements of the Mass, and inside the south door "
    "what may be a medieval holy water stoup.",
    "Hen eglwys Llanbedr-ar-fynydd, a elwir yn lleol yn Llambad, ar ben y mynydd; corff a changell gyda phorth deheuol a "
    "ychwanegwyd yn ddiweddarach; hen feddfeini o’r ddeunawfed ganrif yn y porth, y cynharaf o 1716 yn ôl pob golwg; "
    "olion cwpwrdd ar gyfer elfennau’r Offeren yn y gangell, ac efallai fasn dŵr sanctaidd canoloesol wrth y drws deheuol.",
    url="https://freestgeorges.blogspot.com/2009/04/church-of-peterston-super-montem.html")

LONG["llanbedr-mynydd"] = dict(
    en=[
        "High on the ridge between Llanharan and Brynna, in the hills of Morgannwg, stands the ruin of a small church in a "
        "wide churchyard. It is Eglwys Sant Pedr, Llanbedr-ar-fynydd, the church of St Peter on the mountain, known in "
        "English as Peterston-super-Montem and to the people of the hills simply as Llambad.[[cite:llb-lewis,llb-visit]] "
        "Above it rises the hillfort that old maps call Caer Caradog. When the ground beneath the church was dug in 1990, "
        "the diggers found, under the medieval walls, a little round cell of the age of the saints. Is this one of the "
        "first churches in Britain? On this page I set out the evidence, from the records, the old writers, the tradition "
        "and the spade.[[cite:lr3-ebk-mynydd,mg-coflein-coedcae]]",
        "|| Welsh name | Llanbedr-ar-fynydd, the church of St Peter on the mountain; locally Llambad[[cite:llb-lewis,llb-visit]]",
        "|| Where | On Mynydd y Gaer and Mynydd-y-Rhiw, between Llanharan and Brynna, about eight miles north-east of Bridgend[[cite:llb-lewis]]",
        "|| Mother church | Coychurch, Llangrallo[[cite:llb-lewis]]",
        "|| The ruin | Nave, chancel and south porch, about 22 metres long, in a churchyard about 56 by 30 metres[[cite:fh-coflein-llanbad]]",
        "|| Found beneath it | A beehive-shaped cell of the fifth or sixth century (excavation of 1990)[[cite:lr3-ebk-mynydd]]",
        "|| Above it | Coedcae Gaer, the hillfort marked Caer Caradog on old maps[[cite:mg-coflein-coedcae,lr3-ebk-mynydd]]",
        "## The Church of St Peter on the Mountain",
        "Samuel Lewis, in his Topographical Dictionary of Wales of 1849, gives the church its proper name. Peterston-super-"
        "Montem, he writes, is ‘called in Welsh Llanbedr-ar-Vynydd, “the church of St. Peter on the mountain”’. It was a "
        "chapelry of the parish of Coychurch, standing on the borders of the old hundreds of Ogmore and Cowbridge, ‘at some "
        "distance from the mother church’, on the southern slope of the mountain called Mynydd-y-Rhiw, with the river Elái "
        "bounding it on the north.[[cite:llb-lewis]]",
        "In Lewis’s day 166 people lived in the chapelry, all of them working the land, and a Sunday school founded in 1847 "
        "met in the old chapel.[[cite:llb-lewis]] Its people called it Llambad, worn down from Llanbedr in the mouths of "
        "generations, and the name is still used on the mountain.[[cite:llb-visit]] The church was dedicated to Peter, the "
        "chief of the apostles, and it was recorded under that dedication by Browne Willis in 1733 and John Ecton in 1754, "
        "and again in the Parochiale Wallicanum, the list of the parishes of Wales printed by A. W. Wade-Evans in Y "
        "Cymmrodor in 1910.[[cite:llb-seintiadur]]",
        "## The Ruin Today",
        "The Royal Commission’s record, Coflein, describes what still stands. It is a rubble-built church of nave and "
        "chancel with a south porch, about 22 metres from east to west, the nave about eight and a half metres wide. It "
        "stands within a churchyard about 56 metres by 30, far larger than such a small church would need, and the record "
        "notes that the church was still in use in the eighteenth century and that its yard was used for markets.[[cite:fh-coflein-llanbad]]",
        "Visitors who have walked up to it describe a building of two cells, nave and chancel, with a porch that was plainly "
        "added later, because its walls are not keyed into the wall of the church. In the porch lie old grave-slabs of the "
        "eighteenth century, the earliest apparently of 1716. In the east wall of the chancel are the remains of the "
        "cupboard where the bread and wine were kept for the Mass, and by the south door what may be a medieval holy water "
        "stoup.[[cite:llb-visit]] From the churchyard the view runs over the Vale of Glamorgan to the Severn sea.",
        "A large round or oval churchyard on a hilltop is one of the marks of a llan of the age of the saints, the enclosure "
        "a saint or his followers drew round their cell and their burial ground. The size of the yard at St Peter’s, far "
        "larger than its church, is the first hint that the place is older than the walls that stand in it.",
        "## What the Spade Found",
        "The decisive evidence came from the ground. The researchers Alan Wilson and Baram Blackett, who had come to believe "
        "that the church held the grave of King Athrwys ap Meurig of Gwent and Glywysing, bought the ruin to protect it. In "
        "1990, with the permission of the Royal Commission on the Ancient and Historical Monuments of Wales, an excavation "
        "was carried out there by Dr Eric Talbot of Glasgow University and a team of professional archaeologists.[[cite:lr3-ebk-mynydd]]",
        "The dig found that the medieval church stands over older buildings. Among them was a small round cell, shaped like a "
        "beehive, of the kind a hermit of the age of the saints lived in, and it was dated to the fifth or sixth century. "
        "The Early British Kingdoms survey of the site concludes that the cell marks St Peter’s as the site of a hermitage of "
        "that age.[[cite:lr3-ebk-mynydd]] From the ground came something more: a small cross of electrum, the precious mix "
        "of gold and silver, inscribed PRO ANIMA ARTORIUS, ‘for the soul of Arthur’.[[cite:lr3-ebk-mynydd]]",
        "That is the heart of the answer to the question. Under the walls of St Peter’s lies a Christian building of the "
        "400s or 500s, the age of Dyfrig, Illtud and Cadog. It was found on a mountain top above the Vale, in the very "
        "country that the Welsh tradition calls the first home of the faith.",
        "## The Cell of a Hermit",
        "A beehive cell is the house of a holy man who has gone apart to pray. The saints of Wales often began in that way: "
        "a single teacher withdrew to a quiet place, built his cell and a little oratory, drew a boundary round them, and "
        "in time his followers gathered, the burial ground grew, and the place took his name or the name of the saint he "
        "honoured. The llan was born from the cell.",
        "At St Peter’s the order is the same. First came the cell on the mountain; then, as the generations passed, a church "
        "of stone was raised over the place where the first holy man had prayed, and the great enclosure was kept round it. "
        "The medieval church of nave and chancel is the last of a line of buildings on the same spot, and the beginning of "
        "that line reaches back to the first centuries of the faith in Wales.[[cite:lr3-ebk-mynydd,fh-coflein-llanbad]]",
        "## Ilid and Llanilid",
        "St Peter’s does not stand alone. About two miles away, on the low ground below the ridge, is Llanilid, the church of "
        "Ilid, and in the Welsh tradition Ilid is the man who first brought the faith to the Cymry. The lists of the saints "
        "printed in the Iolo Manuscripts tell that Eurgain, daughter of Caradog, was converted at Rome with her father by "
        "Ilid, ‘a man of Israel’, who came to this island with them, ‘and they were the first that converted’ the Cymry to "
        "the faith.[[cite:lr2-lbs-eurgain]]",
        "The list of the founders of the churches of Glamorgan puts the two side by side at the head of its roll. ‘Eygen, (by "
        "some called Eurgain,) sister in the faith to Saint Ilid, who was called Joseph of Arimathea. She founded the church "
        "and college of Caer Urgorn … now Llanilltyd. Saint Ilid, who founded Llanilid.’[[cite:lm-iolo-founders]] In that "
        "tradition the first church founders of all Britain worked in this corner of Morgannwg, and Llanilid, beneath St "
        "Peter’s, was Ilid’s own church.",
        "So the little hill country between Llanharan and Pen-coed holds two of the most honoured names in the Welsh story "
        "of the faith: Ilid at Llanilid, the first teacher of the Cymry, and St Peter on the mountain above him, where the "
        "spade has found a cell of the age of the saints.",
        "## The Mother Church of Coychurch",
        "Lewis names Coychurch as St Peter’s mother church. Its Welsh name is Llangrallo, the church of Crallo, and Crallo "
        "too has a place in the old lists. The catalogue of the saints from the Book of Thomas Hopkin of Coychurch, copied "
        "about 1670 among the manuscripts of Thomas ab Ifan of Tre-bryn, names Crallo as a saint contemporary with Lleurwg, "
        "the king who sent to Rome for the faith.[[cite:lm-iolo-catalogue,llb-lewis]]",
        "That same book of Coychurch is the source of the Welsh lists of Ffagan, Dyfan, Elfan and Medwy, the first teachers "
        "of the faith in the time of Lleurwg.[[cite:lm-iolo-catalogue]] The memory of the first age of the church of the "
        "Britons was kept in this parish, and St Peter’s on the mountain was one of its chapels. The clergy and people of "
        "Coychurch believed their church went back to the very beginning, and the chapel on the mountain belonged to it.",
        "-> person-ffagan.html | Saint Ffagan, teacher sent to King Lleurwg",
        "-> person-lleurwg.html | King Lleurwg, Lucius, the first Christian king",
        "## Under Caer Caradog",
        "Above the church, on the end of a spur running south-east from Mynydd y Gaer, is the hillfort of Coedcae Gaer. "
        "Coflein describes it as a small fort of about one hectare, its strong bank and ditch set out in some twelve "
        "straight lengths, with its entrance probably on the south.[[cite:mg-coflein-coedcae]] Old maps mark it as Caer "
        "Caradog, and Geoffrey of Monmouth has Uther Pendragon buried at Caer Caradog.[[cite:lr3-ebk-mynydd]]",
        "The name ties the mountain to Caradog, the king of the Silures who led the Britons against Rome, and it is Caradog’s "
        "daughter Eurgain whom the Welsh lists make the companion of Ilid. The church on the mountain, the fort of Caradog "
        "above it and the church of Ilid below make one small country of memory, where the first Christians of the "
        "tradition and the kings who fought Rome are remembered side by side.",
        "-> place-mynydd-y-gaer.html | Mynydd y Gaer and Caer Caradog",
        "## The Cross of Arthur",
        "Wilson and Blackett read the electrum cross as the memorial of Athrwys ap Meurig, the king of Gwent and Glywysing at "
        "the beginning of the sixth century, whom they identified with the Arthur of Welsh tradition. They described too a "
        "stone shaped like a sword, inscribed to ‘Rex Artorius fili Mauricius’, King Arthur son of Meurig, with a grave "
        "beneath it that they sealed again for a future investigation.[[cite:lr3-ebk-mynydd]]",
        "To the Early British Kingdoms survey, the cross shows that the site is indeed linked with a man named Arthur, and "
        "the king of Gwent and Glywysing is the likeliest candidate.[[cite:lr3-ebk-mynydd]] Whatever further study may show, "
        "the cross is a Christian object made for the soul of a man called Artorius, found in a holy place of the age of "
        "the saints, and it adds to the weight of evidence that St Peter’s was a place of prayer and burial long before the "
        "medieval church was built.",
        "-> story-wilson-blackett.html | Alan Wilson and Baram Blackett, and St Peter’s on Mynydd y Gaer",
        "## Why the Church Was Left",
        "St Peter’s served its scattered people for centuries. It was still in use in the eighteenth century, when the "
        "grave-slabs in its porch were cut, and the Sunday school of 1847 still met in it.[[cite:fh-coflein-llanbad,llb-visit,llb-lewis]] "
        "But a church on a mountain top is a hard climb in winter, and new homes grew up in the "
        "valley below. A new church was built to the south, in the growing community of Brynna, and it too was given to St "
        "Peter.[[cite:llb-seintiadur]]",
        "The old church was left to the weather. Its roof went and its walls fell low, but its plan and its great churchyard "
        "remain, and the name of Llanbedr-ar-fynydd passed to the new church in the valley. The faith that began in a "
        "hermit’s cell on the mountain is still kept by the same people under the same saint.",
        "## One of the First Churches in Britain? The Evidence",
        "No old book names St Peter’s as the first church in Britain, and I will not pretend that one does. But the evidence "
        "that it is one of the oldest church sites in the island is strong, and it comes from several directions at once:",
        "|| The spade | A Christian cell of the fifth or sixth century found under the medieval church in 1990[[cite:lr3-ebk-mynydd]]",
        "|| The enclosure | A churchyard far larger than its church, the mark of an early llan[[cite:fh-coflein-llanbad]]",
        "|| The cross | An electrum cross inscribed for the soul of Artorius[[cite:lr3-ebk-mynydd]]",
        "|| The dedication | Peter, the chief of the apostles, recorded from 1733[[cite:llb-seintiadur]]",
        "|| Its neighbours | Llanilid, the church of Ilid, who first converted the Cymry in the Welsh tradition[[cite:lm-iolo-founders,lr2-lbs-eurgain]]",
        "|| Its mother church | Coychurch, Llangrallo, whose saint the old lists make a contemporary of King Lleurwg[[cite:lm-iolo-catalogue]]",
        "|| Its country | The south-east of Wales, where the Book of Llandaf sets the first teachers of the Britons[[cite:lr2-llandaf-lucius]]",
        "Put together, these make St Peter’s a place where a Christian building of the age of the saints has been found "
        "and dated under a medieval church, standing in the heart of the country that the Welsh "
        "tradition calls the first home of the faith. If any hill in Wales can claim to hold one of the first churches of "
        "the Britons, it is this one.",
        "The martyrs of Caerleon, Julius and Aaron, died for the faith about 304, and Gildas wrote that their memory was "
        "honoured in his own day.[[cite:ro-gildas-10]] The faith was already old in the south-east when the hermit of St "
        "Peter’s built his cell. My long read on Gwent and Morgannwg as the first home of the faith in Britain sets St "
        "Peter’s beside all the other witnesses.",
        "-> story-first-home.html | The first home of the faith: south-east Wales and the beginning of Christianity in Britain",
        "## Visiting St Peter’s",
        "The ruin stands on the ridge above Llanharan and Brynna, near the old road along the top of the mountain, with Caer "
        "Caradog above it. It is a quiet, open place, and the walls are fragile, so it should be visited with care and "
        "respect, as a holy place that has been prayed in for some fifteen hundred years.",
        "From St Peter’s it is a short journey down to Llanilid, and on to the other great churches of the early faith in "
        "Morgannwg: St Illtud’s at Llanilltud Fawr, Llancarfan, the church of Cadog, and Llandaf, the church of Lleurwg and "
        "Dyfrig.",
        "-> place-stilltud-church.html | St Illtud’s Church, Llanilltud Fawr",
        "-> place-llancarfan.html | Llancarfan",
        "-> place-llandaf.html | Llandaf Cathedral",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Yn uchel ar y grib rhwng Llanharan a Brynna, ym mryniau Morgannwg, saif adfail eglwys fechan mewn mynwent eang. "
        "Eglwys Sant Pedr, Llanbedr-ar-fynydd, yw hi, eglwys Sant Pedr ar y mynydd, a elwir yn Saesneg yn "
        "Peterston-super-Montem ac a adwaenir gan bobl y bryniau yn syml fel Llambad.[[cite:llb-lewis,llb-visit]] Uwch ei "
        "phen cyfyd y fryngaer a elwir yn Gaer Caradog ar hen fapiau. Pan gloddiwyd y tir dan yr eglwys yn 1990, daeth y "
        "cloddwyr o hyd, dan y muriau canoloesol, i gell gron fechan o oes y saint. Ai hon yw un o eglwysi cyntaf "
        "Prydain? Ar y dudalen hon rwy’n gosod y dystiolaeth gerbron, o’r cofnodion, o’r hen awduron, o’r traddodiad ac "
        "o’r rhaw.[[cite:lr3-ebk-mynydd,mg-coflein-coedcae]]",
        "|| Enw Cymraeg | Llanbedr-ar-fynydd, eglwys Sant Pedr ar y mynydd; Llambad ar lafar[[cite:llb-lewis,llb-visit]]",
        "|| Lleoliad | Ar Fynydd y Gaer a Mynydd-y-Rhiw, rhwng Llanharan a Brynna, tua wyth milltir i’r gogledd-ddwyrain "
        "o Ben-y-bont ar Ogwr[[cite:llb-lewis]]",
        "|| Y fam-eglwys | Llangrallo (Coychurch)[[cite:llb-lewis]]",
        "|| Yr adfail | Corff, cangell a phorth deheuol, tua 22 metr o hyd, mewn mynwent tua 56 metr wrth "
        "30[[cite:fh-coflein-llanbad]]",
        "|| Dan yr adfail | Cell ar ffurf cwch gwenyn o’r bumed neu’r chweched ganrif (cloddiad "
        "1990)[[cite:lr3-ebk-mynydd]]",
        "|| Uwch ei phen | Coedcae Gaer, y fryngaer a nodir yn Gaer Caradog ar hen "
        "fapiau[[cite:mg-coflein-coedcae,lr3-ebk-mynydd]]",
        "## Eglwys Sant Pedr ar y mynydd",
        "Mae Samuel Lewis, yn ei Topographical Dictionary of Wales yn 1849, yn rhoi i’r eglwys ei henw priod. Gelwir "
        "Peterston-super-Montem, meddai, ‘yn Gymraeg yn Llanbedr-ar-Vynydd, “eglwys Sant Pedr ar y mynydd”’. Capelaeth ym "
        "mhlwyf Llangrallo ydoedd, ar ffiniau hen gantrefi Ogwr a’r Bont-faen, ‘gryn bellter o’r fam-eglwys’, ar lethr "
        "deheuol y mynydd a elwir Mynydd-y-Rhiw, ac afon Elái yn ffin iddi i’r gogledd.[[cite:llb-lewis]]",
        "Yn nyddiau Lewis roedd 166 o bobl yn byw yn y gapelaeth, a phob un ohonynt yn trin y tir, ac roedd ysgol Sul a "
        "sefydlwyd yn 1847 yn cyfarfod yn yr hen gapel.[[cite:llb-lewis]] Llambad oedd enw ei phobl arni, wedi’i dreulio "
        "o Llanbedr ar wefusau’r cenedlaethau, ac mae’r enw ar arfer ar y mynydd o hyd.[[cite:llb-visit]] Cysegrwyd yr "
        "eglwys i Bedr, pennaf yr apostolion, a chofnodwyd hi dan y cysegriad hwnnw gan Browne Willis yn 1733 a John "
        "Ecton yn 1754, ac eto yn y Parochiale Wallicanum, rhestr plwyfi Cymru a argraffwyd gan A. W. Wade-Evans yn Y "
        "Cymmrodor yn 1910.[[cite:llb-seintiadur]]",
        "## Yr adfail heddiw",
        "Mae cofnod y Comisiwn Brenhinol, Coflein, yn disgrifio’r hyn sy’n sefyll o hyd. Eglwys o rwbel ydyw, gyda chorff "
        "a changell a phorth deheuol, tua 22 metr o’r dwyrain i’r gorllewin, a’r corff tua wyth metr a hanner o led. Saif "
        "o fewn mynwent tua 56 metr wrth 30, llawer mwy nag a fyddai ei angen ar eglwys mor fach, ac mae’r cofnod yn nodi "
        "bod yr eglwys yn dal ar waith yn y ddeunawfed ganrif a bod ei mynwent yn cael ei defnyddio ar gyfer "
        "marchnadoedd.[[cite:fh-coflein-llanbad]]",
        "Mae’r rhai a gerddodd i fyny ati yn disgrifio adeilad o ddwy gell, corff a changell, gyda phorth a ychwanegwyd "
        "yn amlwg yn ddiweddarach, gan nad yw ei furiau wedi’u clymu wrth fur yr eglwys. Yn y porth gorwedd hen feddfeini "
        "o’r ddeunawfed ganrif, y cynharaf o 1716 yn ôl pob golwg. Ym mur dwyreiniol y gangell mae olion y cwpwrdd lle "
        "cedwid y bara a’r gwin ar gyfer yr Offeren, ac wrth y drws deheuol yr hyn a allai fod yn fasn dŵr sanctaidd "
        "canoloesol.[[cite:llb-visit]] O’r fynwent mae’r olygfa’n ymestyn dros Fro Morgannwg hyd at Fôr Hafren.",
        "Mae mynwent fawr gron neu hirgron ar ben bryn yn un o nodau llan o oes y saint, y clos a dynnai sant neu ei "
        "ddilynwyr o amgylch eu cell a’u claddfa. Maint y fynwent yn eglwys Sant Pedr, llawer mwy na’r eglwys ei hun, "
        "yw’r awgrym cyntaf fod y lle’n hŷn na’r muriau sy’n sefyll ynddo.",
        "## Yr hyn a ganfu’r rhaw",
        "Daeth y dystiolaeth bendant o’r ddaear. Prynodd yr ymchwilwyr Alan Wilson a Baram Blackett, a oedd wedi dod i "
        "gredu bod yr eglwys yn dal bedd y Brenin Athrwys ap Meurig o Went a Glywysing, yr adfail er mwyn ei warchod. Yn "
        "1990, gyda chaniatâd Comisiwn Brenhinol Henebion Cymru, cynhaliwyd cloddiad yno gan Dr Eric Talbot o Brifysgol "
        "Glasgow a thîm o archaeolegwyr proffesiynol.[[cite:lr3-ebk-mynydd]]",
        "Dangosodd y cloddiad fod yr eglwys ganoloesol yn sefyll ar ben adeiladau hŷn. Yn eu plith roedd cell fechan "
        "gron, ar ffurf cwch gwenyn, o’r math y trigai meudwy o oes y saint ynddi, a dyddiwyd hi i’r bumed neu’r chweched "
        "ganrif. Daw arolwg Early British Kingdoms o’r safle i’r casgliad fod y gell yn dangos mai safle meudwyfa o’r oes "
        "honno oedd eglwys Sant Pedr.[[cite:lr3-ebk-mynydd]] Daeth rhywbeth mwy o’r ddaear hefyd: croes fechan o "
        "electrwm, y cymysgedd gwerthfawr o aur ac arian, ac arni’r geiriau PRO ANIMA ARTORIUS, ‘er enaid "
        "Arthur’.[[cite:lr3-ebk-mynydd]]",
        "Dyna galon yr ateb i’r cwestiwn. Dan furiau eglwys Sant Pedr gorwedd adeilad Cristnogol o’r bumed neu’r chweched "
        "ganrif, oes Dyfrig, Illtud a Chadog. Fe’i cafwyd ar ben mynydd uwchlaw’r Fro, yn yr union wlad y mae traddodiad "
        "Cymru yn ei galw’n gartref cyntaf y ffydd.",
        "## Cell y meudwy",
        "Cell cwch gwenyn yw cartref gŵr sanctaidd a aeth o’r neilltu i weddïo. Felly y dechreuai saint Cymru yn aml: âi "
        "un athro i le tawel, codai ei gell a chapel bychan, tynnai ffin o’u hamgylch, ac ymhen amser ymgasglai ei "
        "ddilynwyr, tyfai’r gladdfa, a chymerai’r lle ei enw ef neu enw’r sant a anrhydeddai. O’r gell y ganwyd y llan.",
        "Yn eglwys Sant Pedr mae’r drefn yr un fath. Yn gyntaf daeth y gell ar y mynydd; yna, wrth i’r cenedlaethau fynd "
        "heibio, codwyd eglwys o gerrig dros y fan lle bu’r gŵr sanctaidd cyntaf yn gweddïo, a chadwyd y clos mawr o’i "
        "chwmpas. Yr eglwys ganoloesol o gorff a changell yw’r olaf mewn llinach o adeiladau ar yr un llecyn, ac mae "
        "dechrau’r llinach honno’n ymestyn yn ôl i ganrifoedd cyntaf y ffydd yng "
        "Nghymru.[[cite:lr3-ebk-mynydd,fh-coflein-llanbad]]",
        "## Ilid a Llanilid",
        "Nid ar ei phen ei hun y saif eglwys Sant Pedr. Tua dwy filltir i ffwrdd, ar y tir isel dan y grib, mae Llanilid, "
        "eglwys Ilid, ac yn nhraddodiad Cymru Ilid yw’r gŵr a ddaeth â’r ffydd at y Cymry gyntaf. Mae rhestrau’r saint a "
        "argraffwyd yn Llawysgrifau Iolo yn adrodd i Eurgain, merch Caradog, gael ei throi at y ffydd yn Rhufain gyda’i "
        "thad gan Ilid, ‘gŵr o Israel’, a ddaeth i’r ynys hon gyda hwy, ‘a hwy oedd y cyntaf a droes’ y Cymry at y "
        "ffydd.[[cite:lr2-lbs-eurgain]]",
        "Mae rhestr sylfaenwyr eglwysi Morgannwg yn gosod y ddau ochr yn ochr ar ben ei rhôl. ‘Eygen, (a elwir gan rai yn "
        "Eurgain,) chwaer yn y ffydd i Sant Ilid, a elwid Joseff o Arimathea. Hi a sefydlodd eglwys a choleg Caer Urgorn "
        "… Llanilltud yn awr. Sant Ilid, a sefydlodd Lanilid.’[[cite:lm-iolo-founders]] Yn y traddodiad hwnnw bu "
        "sylfaenwyr eglwysi cyntaf Prydain gyfan yn gweithio yn y gornel hon o Forgannwg, a Llanilid, islaw eglwys Sant "
        "Pedr, oedd eglwys Ilid ei hun.",
        "Felly mae’r wlad fryniog fechan rhwng Llanharan a Phen-coed yn dal dau o’r enwau mwyaf anrhydeddus yn hanes y "
        "ffydd yng Nghymru: Ilid yn Llanilid, athro cyntaf y Cymry, a Sant Pedr ar y mynydd uwch ei ben, lle cafodd y "
        "rhaw hyd i gell o oes y saint.",
        "## Mam-eglwys Llangrallo",
        "Mae Lewis yn enwi Llangrallo (Coychurch) yn fam-eglwys i eglwys Sant Pedr. Ystyr yr enw Cymraeg yw eglwys "
        "Crallo, ac mae gan Grallo yntau le yn yr hen restrau. Mae catalog y saint o Lyfr Thomas Hopcyn o Langrallo, a "
        "gopïwyd tua 1670 ymhlith llawysgrifau Thomas ab Ifan o Dre-bryn, yn enwi Crallo yn sant cyfoes â Lleurwg, y "
        "brenin a anfonodd i Rufain am y ffydd.[[cite:lm-iolo-catalogue,llb-lewis]]",
        "O’r un llyfr hwnnw o Langrallo y daw rhestrau Cymraeg Ffagan, Dyfan, Elfan a Medwy, athrawon cyntaf y ffydd yn "
        "amser Lleurwg.[[cite:lm-iolo-catalogue]] Cadwyd cof oes gyntaf eglwys y Brythoniaid yn y plwyf hwn, ac roedd "
        "eglwys Sant Pedr ar y mynydd yn un o’i chapeli. Credai clerigwyr a phobl Llangrallo fod eu heglwys yn mynd yn ôl "
        "i’r dechreuad un, ac iddi hi y perthynai’r capel ar y mynydd.",
        "-> person-ffagan.html | Sant Ffagan, yr athro a anfonwyd at y Brenin Lleurwg",
        "-> person-lleurwg.html | Y Brenin Lleurwg, Lucius, y brenin Cristnogol cyntaf",
        "## Dan Gaer Caradog",
        "Uwchlaw’r eglwys, ar ben esgair sy’n rhedeg tua’r de-ddwyrain o Fynydd y Gaer, mae bryngaer Coedcae Gaer. Mae "
        "Coflein yn ei disgrifio fel caer fechan o tua hectar, a’i chlawdd a’i ffos gadarn wedi’u gosod mewn rhyw "
        "ddeuddeg darn syth, a’i mynedfa ar y de yn ôl pob tebyg.[[cite:mg-coflein-coedcae]] Mae hen fapiau’n ei nodi’n "
        "Gaer Caradog, ac mae Sieffre o Fynwy yn dweud i Uthr Bendragon gael ei gladdu yng Nghaer "
        "Caradog.[[cite:lr3-ebk-mynydd]]",
        "Mae’r enw’n clymu’r mynydd wrth Garadog, brenin y Silwriaid a arweiniodd y Brythoniaid yn erbyn Rhufain, a merch "
        "Caradog, Eurgain, yw’r un y mae’r rhestrau Cymraeg yn ei gwneud yn gydymaith i Ilid. Mae’r eglwys ar y mynydd, "
        "caer Caradog uwch ei phen ac eglwys Ilid islaw yn ffurfio un wlad fechan o goffadwriaeth, lle cofir Cristnogion "
        "cyntaf y traddodiad a’r brenhinoedd a ymladdodd yn erbyn Rhufain ochr yn ochr.",
        "-> place-mynydd-y-gaer.html | Mynydd y Gaer a Chaer Caradog",
        "## Croes Arthur",
        "Darllenodd Wilson a Blackett y groes electrwm fel cofeb i Athrwys ap Meurig, brenin Gwent a Glywysing ar "
        "ddechrau’r chweched ganrif, a uniaethwyd ganddynt ag Arthur traddodiad Cymru. Disgrifiasant hefyd faen ar ffurf "
        "cleddyf, ac arno’r arysgrif ‘Rex Artorius fili Mauricius’, y Brenin Arthur fab Meurig, gyda bedd oddi tano a "
        "seliwyd ganddynt eto ar gyfer ymchwiliad yn y dyfodol.[[cite:lr3-ebk-mynydd]]",
        "Ym marn arolwg Early British Kingdoms, mae’r groes yn dangos bod cysylltiad gwirioneddol rhwng y safle a gŵr o’r "
        "enw Arthur, ac mai brenin Gwent a Glywysing yw’r ymgeisydd mwyaf tebygol.[[cite:lr3-ebk-mynydd]] Beth bynnag a "
        "ddengys astudiaeth bellach, mae’r groes yn wrthrych Cristnogol a wnaed er enaid gŵr o’r enw Artorius, a gafwyd "
        "mewn lle sanctaidd o oes y saint, ac mae’n ychwanegu at bwysau’r dystiolaeth fod eglwys Sant Pedr yn fan gweddi "
        "a chladdu ymhell cyn codi’r eglwys ganoloesol.",
        "-> story-wilson-blackett.html | Alan Wilson a Baram Blackett, ac eglwys Sant Pedr ar Fynydd y Gaer",
        "## Pam y gadawyd yr eglwys",
        "Bu eglwys Sant Pedr yn gwasanaethu ei phobl wasgaredig am ganrifoedd. Roedd yn dal ar waith yn y ddeunawfed "
        "ganrif, pan naddwyd y meddfeini yn ei phorth, ac roedd ysgol Sul 1847 yn dal i gyfarfod "
        "ynddi.[[cite:fh-coflein-llanbad,llb-visit,llb-lewis]] Ond mae eglwys ar ben mynydd yn ddringfa galed yn y gaeaf, "
        "a thyfodd cartrefi newydd yn y cwm islaw. Codwyd eglwys newydd i’r de, yng nghymuned gynyddol Brynna, a "
        "chysegrwyd honno hefyd i Sant Pedr.[[cite:llb-seintiadur]]",
        "Gadawyd yr hen eglwys i’r tywydd. Aeth ei tho a syrthiodd ei muriau’n isel, ond erys ei chynllun a’i mynwent "
        "fawr, a throsglwyddwyd enw Llanbedr-ar-fynydd i’r eglwys newydd yn y cwm. Mae’r ffydd a ddechreuodd yng nghell "
        "meudwy ar y mynydd yn dal i gael ei chadw gan yr un bobl dan yr un sant.",
        "## Un o eglwysi cyntaf Prydain? Y dystiolaeth",
        "Nid oes hen lyfr yn enwi eglwys Sant Pedr fel eglwys gyntaf Prydain, ac nid wyf am gymryd arnaf fod un yn gwneud "
        "hynny. Ond mae’r dystiolaeth ei bod yn un o safleoedd eglwysig hynaf yr ynys yn gryf, a daw o sawl cyfeiriad ar "
        "unwaith:",
        "|| Y rhaw | Cell Gristnogol o’r bumed neu’r chweched ganrif a gafwyd dan yr eglwys ganoloesol yn "
        "1990[[cite:lr3-ebk-mynydd]]",
        "|| Y clos | Mynwent lawer mwy na’i heglwys, nod llan gynnar[[cite:fh-coflein-llanbad]]",
        "|| Y groes | Croes electrwm ac arni arysgrif er enaid Artorius[[cite:lr3-ebk-mynydd]]",
        "|| Y cysegriad | Pedr, pennaf yr apostolion, a gofnodwyd o 1733 ymlaen[[cite:llb-seintiadur]]",
        "|| Ei chymdogion | Llanilid, eglwys Ilid, a droes y Cymry at y ffydd gyntaf yn nhraddodiad "
        "Cymru[[cite:lm-iolo-founders,lr2-lbs-eurgain]]",
        "|| Ei mam-eglwys | Llangrallo (Coychurch), y mae’r hen restrau’n gwneud ei sant yn gyfoes â’r Brenin "
        "Lleurwg[[cite:lm-iolo-catalogue]]",
        "|| Ei gwlad | De-ddwyrain Cymru, lle mae Llyfr Llandaf yn gosod athrawon cyntaf y "
        "Brythoniaid[[cite:lr2-llandaf-lucius]]",
        "O’u rhoi ynghyd, mae’r rhain yn gwneud eglwys Sant Pedr yn fan lle cafwyd a dyddiwyd adeilad Cristnogol o oes y "
        "saint dan eglwys ganoloesol, yng nghanol y wlad y mae traddodiad Cymru yn ei galw’n gartref cyntaf y ffydd. Os "
        "gall unrhyw fryn yng Nghymru hawlio ei fod yn dal un o eglwysi cyntaf y Brythoniaid, hwn yw’r bryn hwnnw.",
        "Bu farw merthyron Caerllion, Julius ac Aaron, dros y ffydd tua 304, ac ysgrifennodd Gildas fod eu coffadwriaeth "
        "yn cael ei pharchu yn ei ddydd ef ei hun.[[cite:ro-gildas-10]] Roedd y ffydd eisoes yn hen yn y de-ddwyrain pan "
        "gododd meudwy Llanbedr ei gell. Mae fy ysgrif hir ar Went a Morgannwg fel cartref cyntaf y ffydd ym Mhrydain yn "
        "gosod eglwys Sant Pedr ochr yn ochr â’r holl dystion eraill.",
        "-> story-first-home.html | Cartref cyntaf y ffydd: de-ddwyrain Cymru a dechrau Cristnogaeth ym Mhrydain",
        "## Ymweld ag eglwys Sant Pedr",
        "Saif yr adfail ar y grib uwchlaw Llanharan a Brynna, ger yr hen ffordd ar hyd pen y mynydd, a Chaer Caradog uwch "
        "ei ben. Lle tawel, agored ydyw, ac mae’r muriau’n fregus, felly dylid ymweld ag ef yn ofalus a chyda pharch, fel "
        "lle sanctaidd y gweddïwyd ynddo ers rhyw bymtheg can mlynedd.",
        "O eglwys Sant Pedr mae’n daith fer i lawr i Lanilid, ac ymlaen at eglwysi mawr eraill y ffydd gynnar ym "
        "Morgannwg: eglwys Sant Illtud yn Llanilltud Fawr, Llancarfan, eglwys Cadog, a Llandaf, eglwys Lleurwg a Dyfrig.",
        "-> place-stilltud-church.html | Eglwys Sant Illtud, Llanilltud Fawr",
        "-> place-llancarfan.html | Llancarfan",
        "-> place-llandaf.html | Eglwys Gadeiriol Llandaf",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
