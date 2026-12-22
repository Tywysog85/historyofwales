"""Five-minute top-ups, batch b31c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_c("f31c-lewis-llangan", ("Lewis, 1849", "Lewis, 1849"), "Llangan (Llan-Gan), Carmarthenshire, and Llangan (Llan-Ganna), Glamorgan, in A Topographical Dictionary of Wales",
   ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online", "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online"),
   ("Llangan in Carmarthenshire: on the banks of the Taf in the parish stood Tŷ Gwyn ar Daf, the occasional residence of Hywel Dda, who about 940 called there a national council to make the laws, staying with his whole court through Lent in prayer; Whitland Abbey grew up near the site; in 1837 a farmyard pond on part of the abbey site was drained and the bases of clustered pillars of the abbey church were found; no trace of the palace, chiefly a hunting seat, could be seen; the church of St Canna was built in 1820, with a nave and chancel. Llangan in Glamorgan: 3½ miles west-north-west of Cowbridge, separated on the north by the Ewenny from Coychurch and on the north-east by a stream called the Canna from St Mary Hill; limestone worked and lead ore once mined, the exhausted mine of Tewgoed on ‘the red vein’; the small neat church is dedicated to St Canna, mother of St Crallo, founder of Coychurch; in the churchyard the stone head of a cross carved like those of Coychurch and Llanilltud, thought to have been raised by Samson in honour of Illtud; in front of the church a fine cross on four steps, its capital carved with the Nativity, Baptism, Transfiguration, Crucifixion, Resurrection and Ascension, which escaped the destruction of such monuments in Cromwell’s time.",
    "Llangan yn Sir Gaerfyrddin: ar lan Taf yn y plwyf safai Tŷ Gwyn ar Daf, cartref achlysurol Hywel Dda, a alwodd yno tua 940 gyngor cenedlaethol i lunio’r cyfreithiau, gan aros yno gyda’i holl lys drwy’r Grawys mewn gweddi; tyfodd Abaty Hendy-gwyn gerllaw’r safle; yn 1837 sychwyd pwll mewn buarth ar ran o safle’r abaty a chafwyd bonion colofnau clwm eglwys yr abaty; nid oedd ôl o’r llys, a oedd yn bennaf yn dŷ hela; codwyd eglwys Sant Canna yn 1820, gyda chorff a changell. Llangan ym Morgannwg: 3½ milltir i’r gorllewin-ogledd-orllewin o’r Bont-faen, wedi’i gwahanu ar y gogledd gan afon Ewenni oddi wrth Langrallo ac ar y gogledd-ddwyrain gan nant o’r enw Canna oddi wrth Lanfair-y-mynydd; gweithid calchfaen a buwyd yn cloddio mwyn plwm, gyda gwaith Tewgoed, a oedd wedi darfod, ar ‘y wythïen goch’; cysegrwyd yr eglwys fechan dwt i Sant Canna, mam Sant Crallo, sylfaenydd Llangrallo; yn y fynwent pen croes garreg wedi’i cherfio fel croesau Llangrallo a Llanilltud, y credid i Samson ei chodi er anrhydedd i Illtud; o flaen yr eglwys croes hardd ar bedwar gris, a’i phen wedi’i gerfio â’r Geni, y Bedydd, y Gweddnewidiad, y Croeshoeliad, yr Atgyfodiad a’r Esgyniad, a ddihangodd rhag dinistr cofebau o’r fath yn oes Cromwell."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp24-36")

_c("f31c-lewis-llanstinan", ("Lewis, 1849", "Lewis, 1849"), "Llanstinan (Llan-Stinan), in A Topographical Dictionary of Wales",
   ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online", "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online"),
   ("A parish in the hundred of Dewisland, Pembrokeshire, 2½ miles south of Fishguard, with 170 people; its name a contraction of that of the saint, Justinian, to whom the church is dedicated; on the road from Haverfordwest to Fishguard, bounded on the north by Fishguard, from which the Western Cleddau, whose source is close by, divides it; rich crops of wheat, barley and oats, and woods that grow luxuriantly; a slate quarry employed two or three men.",
    "Plwyf yng nghantref Pebidiog, Sir Benfro, 2½ milltir i’r de o Abergwaun, gyda 170 o bobl; talfyriad o enw’r sant, Iestinian, y cysegrwyd yr eglwys iddo, yw ei enw; ar y ffordd o Hwlffordd i Abergwaun, a’i ffin ogleddol ag Abergwaun, a gwahenir ef oddi wrthi gan Gleddau Wen, sy’n tarddu gerllaw; cnydau cyfoethog o wenith, haidd a cheirch, a choed yn tyfu’n doreithiog; rhoddai chwarel lechi waith i ddau neu dri."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp98-111")

_c("f31c-coflein-stinan", ("Coflein", "Coflein"), "St Justinian’s Chapel, Porthstinian (NPRN 94100)",
   ("Coflein, the national record of the historic environment of Wales (Royal Commission)", "Coflein, cofnod cenedlaethol amgylchedd hanesyddol Cymru (y Comisiwn Brenhinol)"),
   ("The ruined chapel stands west of St Davids above Ramsey Sound and the lifeboat station; it was a stopping place for medieval pilgrims, whose offerings went to the cathedral; banks recorded in 2002 may be the remains of two concentric enclosures around it; St Justinian’s Well (NPRN 32504) lies about 40 m to the south-east.",
    "Saif adfail y capel i’r gorllewin o Dyddewi uwchben Swnt Dewi a’r orsaf bad achub; roedd yn fan aros i bererinion yr Oesoedd Canol, a âi eu rhoddion i’r eglwys gadeiriol; gall cloddiau a gofnodwyd yn 2002 fod yn weddillion dau glostir, un o fewn y llall, o’i gwmpas; mae Ffynnon Stinan (NPRN 32504) tua 40 m i’r de-ddwyrain."),
   "https://coflein.gov.uk/en/site/94100/")


# ---------------------------------------------------------------- Pwll Melyn, 1405
ADD["battle:pwllmelyn"] = dict(
    en=[
        "## The Abbot of Llantarnam",
        "The march to Woodbury Hill was the answer of a people who had lost brave men at Usk, and not all of those men had borne arms for a living. Adam of Usk names the abbot of Llanthony among the fallen, and the house of Llantarnam, near Caerleon, remembers a loss of its own. Llantarnam was a Cistercian abbey, a daughter of Strata Florida, founded on 22 July 1179 by Hywel ab Iorwerth, lord of Caerleon. Its monks stood by Owain Glyndŵr’s rising, and in 1405 their abbot, John ap Hywel, was killed in the attack on Usk Castle.[[cite:g09-monwales-llantarnam]]",
        "The White Monks of Gwent had stood by the rising and, in the end, given it their abbot. Their house lasted until 27 August 1536, when it was closed in the first wave of suppressions.[[cite:g09-monwales-llantarnam]]",
        "## The Castle and the Town",
        "The castle that Gruffudd attacked was already old in 1405. It is first recorded in 1138, when the Cymry (the Welsh) took it for a time from the de Clare family. Its first stone keep was probably built about 1174 by Richard ‘Strongbow’ de Clare, and William Marshal and later de Clares added towers, a hall and a chapel. Later it passed to the Mortimers, and later still to the Beaufort estate.[[cite:g43-cadw-uskcastle]]",
        "Below the castle stood the priory of St Mary, where Richard de Clare had settled Benedictine nuns before 1135. It was famed for its shrine of St Radegund, a popular place of pilgrimage, and the nave and north aisle of the priory church still serve the town as its parish church.[[cite:g09-monwales-usk]]",
        "The town is older than both. Under its southern streets lie the remains of a great Roman fortress, built about AD 55, probably by the Twentieth Legion, as a base for the conquest of south Wales. It covered 48 acres. The men of Gwent who fought on the hills above Usk in 1405 stood where the Silures had once faced the legions.[[cite:g37-mw-usk]]",
        "## Adam of Usk and the End of the Rising",
        "Adam of Usk, who told the story of the battle, lived to see the end of the war. After years abroad he landed at Barmouth, hid in the hills and caves, and found shelter as a poor chaplain with his lord of Powys at Welshpool, until the king’s grace let him go home to his own country.[[cite:g46-usk-exile]]",
        "His chronicle closes the story of Owain with words of wonder. Under 1415 he writes that Owain died after four years hidden from the king and the realm, and was buried by his followers in the night. When his grave was found, he was laid in the earth a second time, ‘and where his body was bestowed may no man know’.[[cite:g20-usk-1415]]",
        "So Pwll Melyn was not the end of the story. Gruffudd was taken and Tudur fell, but Owain himself was never captured, and the same chronicler who wrote of the yellow pool wrote last of a prince whose resting place no enemy ever found.[[cite:g20-usk-1415]]",
    ],
    cy=[
        "## Abad Llantarnam",
        "Ateb pobl a gollasai wŷr dewr ym Mrynbuga oedd yr ymdaith i Woodbury Hill, ac nid milwyr wrth eu galwedigaeth oedd pob un o’r gwŷr hynny. Mae Adda o Frynbuga yn enwi abad Llanddewi Nant Hodni ymhlith y meirw, ac mae tŷ Llantarnam, ger Caerllion, yn cofio colled o’i eiddo’i hun. Abaty Sistersaidd oedd Llantarnam, merch i Ystrad Fflur, a sefydlwyd ar 22 Gorffennaf 1179 gan Hywel ab Iorwerth, arglwydd Caerllion. Safodd ei fynaich gyda gwrthryfel Owain Glyndŵr, ac yn 1405 lladdwyd eu habad, John ap Hywel, yn yr ymosodiad ar Gastell Brynbuga.[[cite:g09-monwales-llantarnam]]",
        "Roedd Mynaich Gwyn Gwent wedi sefyll gyda’r gwrthryfel ac, yn y diwedd, wedi rhoi iddo eu habad. Parhaodd eu tŷ hyd 27 Awst 1536, pan gaewyd ef yn y don gyntaf o ddiddymiadau.[[cite:g09-monwales-llantarnam]]",
        "## Y castell a’r dref",
        "Roedd y castell yr ymosododd Gruffudd arno eisoes yn hen yn 1405. Fe’i cofnodir gyntaf yn 1138, pan gipiodd y Cymry ef am gyfnod oddi ar deulu de Clare. Codwyd ei orthwr carreg cyntaf tua 1174 gan Richard ‘Strongbow’ de Clare, mae’n debyg, ac ychwanegodd William Marshal a’r de Clare diweddarach dyrau, neuadd a chapel. Yn ddiweddarach aeth i’r Mortimeriaid, ac wedyn i ystad Beaufort.[[cite:g43-cadw-uskcastle]]",
        "Islaw’r castell safai priordy’r Santes Fair, lle gosododd Richard de Clare leianod Benedictaidd cyn 1135. Roedd yn enwog am gysegrfa’r Santes Radegund, cyrchfan boblogaidd i bererinion, ac mae corff ac ystlys ogleddol eglwys y priordy yn dal i wasanaethu’r dref yn eglwys y plwyf.[[cite:g09-monwales-usk]]",
        "Mae’r dref yn hŷn na’r ddau. Dan ei strydoedd deheuol mae olion caer Rufeinig fawr, a godwyd tua 55 OC, gan yr Ugeinfed Leng mae’n debyg, yn ganolfan i oresgyn de Cymru. Roedd yn 48 erw. Safai gwŷr Gwent a ymladdodd ar y bryniau uwchben Brynbuga yn 1405 lle bu’r Silwriaid unwaith yn wynebu’r llengoedd.[[cite:g37-mw-usk]]",
        "## Adda o Frynbuga a diwedd y gwrthryfel",
        "Bu Adda o Frynbuga, a adroddodd hanes y frwydr, fyw i weld diwedd y rhyfel. Wedi blynyddoedd dramor glaniodd yn Abermaw, ymguddiodd yn y bryniau a’r ogofâu, a chafodd loches yn gaplan tlawd gyda’i arglwydd o Bowys yn y Trallwng, nes i ras y brenin adael iddo fynd adref i’w wlad ei hun.[[cite:g46-usk-exile]]",
        "Mae ei gronicl yn cloi hanes Owain â geiriau o ryfeddod. Dan 1415 mae’n ysgrifennu i Owain farw wedi pedair blynedd ynghudd rhag y brenin a’r deyrnas, ac iddo gael ei gladdu gan ei ddilynwyr liw nos. Pan gafwyd hyd i’w fedd, rhoddwyd ef yn y pridd eilwaith, ac na ŵyr neb lle y gosodwyd ei gorff.[[cite:g20-usk-1415]]",
        "Felly nid Pwll Melyn oedd diwedd yr hanes. Daliwyd Gruffudd a syrthiodd Tudur, ond ni ddaliwyd Owain ei hun erioed, a’r un croniclydd a ysgrifennodd am y pwll melyn a ysgrifennodd yn olaf am dywysog na chafodd yr un gelyn hyd i’w orweddfan.[[cite:g20-usk-1415]]",
    ],
)

# ---------------------------------------------------------------- Geraint fab Erbin
ADD["person:geraint-fab-erbin"] = dict(
    en=[
        "## Geraint at Arthur’s Court",
        "From the bay of Gerrans the story of Geraint turns back to Arthur. Culhwch and Olwen names Gereint son of Erbin among Arthur’s warriors, and makes him the father of Cadwy. Not every scholar sets his last battle at Portsmouth, either: others favour Langport, in the Somerset lands where Erbin’s family belonged.[[cite:g65-wcd-geraint]]",
        "## The Oldest Pages of His Romance",
        "The romance of Geraint was known long before it was copied into the great books of the fourteenth century. Peniarth MS 6, written in the second half of the thirteenth century, keeps two fragments of Geraint ap Erbin beside the earliest fragments of Branwen and Manawydan, and it is kept today at the National Library of Wales.[[cite:nlw-pen6]]",
        "Its story answers to Erec et Enide of Chrétien de Troyes, and its heroine won a lasting place in Welsh poetry. The poets of the Middle Ages often speak of Enid, and Dafydd ap Gwilym could pay the woman he loved no higher praise than to call her a second Enid. A later triad counts her among the Three Splendid Maidens. Her father’s name, Ynywl, is found nowhere else.[[cite:g65-wcd-enid]]",
        "## The Sons of Geraint",
        "Geraint’s line did not end at Llongborth. The pedigrees of the saints give him sons who carried his name into Wales, among them Cyngar, Iestyn, Selyf and Cado.[[cite:sp-selyf-lbs]] Selyf was the father of Saint Cybi of Caergybi, and Cyngar founded churches in Somerset, in Morgannwg and, in his old age, in Môn.[[cite:f13a-lbs-cyngar]]",
        "Iestyn founded Llaniestyn in Llŷn, close to a church of his nephew Cybi, and probably followed Cybi to Môn, where at another Llaniestyn a carved slab of the fourteenth century shows him as a hermit with his staff. He may also have founded St Just-in-Roseland, near Gerrans, his father’s church, and Dingerein, the royal seat.[[cite:sp-iestyn-lbs]]",
        "So the king who fell at Llongborth, praised by the poets and honoured as a saint in Cornwall, became the forefather of saints whose churches stand from the Tamar to the Menai, and the hero of a romance that the Cymry and their poets have loved for seven hundred years.[[cite:sp-iestyn-lbs]]",
    ],
    cy=[
        "## Geraint yn llys Arthur",
        "O fae Gerrans mae hanes Geraint yn troi’n ôl at Arthur. Mae Culhwch ac Olwen yn enwi Gereint fab Erbin ymhlith rhyfelwyr Arthur, ac yn ei wneud yn dad i Gadwy. Nid yw pob ysgolhaig yn gosod ei frwydr olaf yn Portsmouth chwaith: mae eraill yn ffafrio Langport, yn nhiroedd Gwlad yr Haf lle perthynai teulu Erbin.[[cite:g65-wcd-geraint]]",
        "## Tudalennau hynaf ei ramant",
        "Roedd rhamant Geraint yn adnabyddus ymhell cyn ei chopïo i lyfrau mawr y bedwaredd ganrif ar ddeg. Mae Llawysgrif Peniarth 6, a ysgrifennwyd yn ail hanner y drydedd ganrif ar ddeg, yn cadw dau ddarn o Geraint ab Erbin wrth ochr y darnau cynharaf o Franwen a Manawydan, ac fe’i cedwir heddiw yn Llyfrgell Genedlaethol Cymru.[[cite:nlw-pen6]]",
        "Mae ei stori’n cyfateb i Erec et Enide gan Chrétien de Troyes, ac enillodd ei harwres le parhaol ym marddoniaeth Cymru. Mae beirdd yr Oesoedd Canol yn sôn am Enid yn aml, ac ni allai Dafydd ap Gwilym roi uwch clod i’r ferch a garai na’i galw’n ail Enid. Mae triawd diweddarach yn ei chyfrif ymhlith Tair Rhiain Ardderchog. Ni cheir enw ei thad, Ynywl, yn unman arall.[[cite:g65-wcd-enid]]",
        "## Meibion Geraint",
        "Ni ddaeth llinach Geraint i ben yn Llongborth. Mae achau’r saint yn rhoi iddo feibion a ddug ei enw i Gymru, yn eu plith Cyngar, Iestyn, Selyf a Chado.[[cite:sp-selyf-lbs]] Selyf oedd tad Sant Cybi o Gaergybi, a sefydlodd Cyngar eglwysi yng Ngwlad yr Haf, ym Morgannwg ac, yn ei henaint, ym Môn.[[cite:f13a-lbs-cyngar]]",
        "Sefydlodd Iestyn Laniestyn yn Llŷn, yn agos at eglwys i’w nai Cybi, ac mae’n debyg iddo ddilyn Cybi i Fôn, lle mae llechfaen gerfiedig o’r bedwaredd ganrif ar ddeg mewn Llaniestyn arall yn ei ddangos yn feudwy â’i ffon. Efallai iddo sefydlu hefyd St Just-in-Roseland, ger Gerrans, eglwys ei dad, a Dingerein, y llys brenhinol.[[cite:sp-iestyn-lbs]]",
        "Felly daeth y brenin a syrthiodd yn Llongborth, a folwyd gan y beirdd ac a anrhydeddwyd yn sant yng Nghernyw, yn hynafiad i saint y saif eu heglwysi o Afon Tamar hyd y Fenai, ac yn arwr rhamant y bu’r Cymry a’u beirdd yn ei charu ers saith can mlynedd.[[cite:sp-iestyn-lbs]]",
    ],
)

# ---------------------------------------------------------------- Cyngar
ADD["person:cyngar"] = dict(
    en=[
        "## Congresbury After Cyngar",
        "Cyngar’s abbey at Congresbury lived on long after the West Saxon king refounded it, and in the ninth century it came into the hands of a Welshman. Asser, who came ‘out of the furthest coasts of Western Wales’ to serve King Alfred, writes that on Christmas Eve the king gave him ‘Congresbury and Banwell’, with everything in them, and later Exeter with its whole diocese in Wessex and in Cornwall.[[cite:g10-asser-cook]]",
        "## Llandochau and the Court at Dinas Powys",
        "In Morgannwg, Cyngar’s church at Llandochau grew up in a land of kings. In the same eastern Vale stands the hillfort of Dinas Powys, lived in from about 480 or 500 until about 650. It was an elite residence, most likely of the local rulers, with great banks and ditches, imported pottery and glass, regular feasting, and craftsmen making brooches. The monasteries of Llandochau and Llancarfan are thought to have begun at about the same time.[[cite:dpf-msr]]",
        "Leslie Alcock, who dug there in the 1950s, saw Dinas Powys as the court and hall of a ruler of the young kingdom of Glywysing, a princely household that brought wine and pottery from the Mediterranean.[[cite:dpf-antiquity]] So Cyngar’s church rose close to a royal household, just as his Life records that it rose with the leave of a king of Morgannwg.",
        "## The Church of St Cyngar at Llangefni",
        "In Môn, where Cyngar ended his days with Cybi, Llangefni grew in time into one of the best market towns of the island. Towards the end of the eighteenth century it was only two or three houses, but its central place and its market, founded in 1785, made it a busy town, with six great cattle markets before Christmas.[[cite:g23-lewis-llangefni]]",
        "Its church of St Cyngar was built anew in 1824. It is thirty-three yards long and ten wide, with a lofty embattled tower and pinnacles, and it stands on land given by Lord Bulkeley, who also gave £300 towards the work.[[cite:t3a-lewis-llangefni]] A mile from the town is Tregarnedd, once the home of Ednyfed Fychan, the chief counsellor of Llywelyn the Great and forefather of the Tudors.[[cite:g23-lewis-llangefni]]",
        "So the son of Geraint, who began his work beside the marshes of Somerset, is remembered still in the heart of Môn, where his name stands over the church of a market town that the old saint could never have pictured.[[cite:t3a-lewis-llangefni]]",
    ],
    cy=[
        "## Congresbury wedi Cyngar",
        "Parhaodd abaty Cyngar yn Congresbury ymhell wedi i frenin Wessex ei ailsefydlu, ac yn y nawfed ganrif daeth i ddwylo Cymro. Mae Asser, a ddaeth o eithaf glannau Gorllewin Cymru i wasanaethu’r Brenin Alfred, yn adrodd i’r brenin roi iddo ar Noswyl y Nadolig Congresbury a Banwell, a’r cyfan oedd ynddynt, ac yn ddiweddarach Caerwysg a’i holl esgobaeth yn Wessex ac yng Nghernyw.[[cite:g10-asser-cook]]",
        "## Llandochau a’r llys yn Ninas Powys",
        "Ym Morgannwg tyfodd eglwys Cyngar yn Llandochau mewn gwlad o frenhinoedd. Yn yr un rhan o ddwyrain y Fro saif bryngaer Dinas Powys, y bu pobl yn byw ynddi o tua 480 neu 500 hyd tua 650. Cartref i’r uchelwyr ydoedd, i’r rheolwyr lleol yn fwyaf tebyg, gyda chloddiau a ffosydd mawr, crochenwaith a gwydr o dramor, gwleddoedd cyson, a chrefftwyr yn gwneud tlysau. Credir i fynachlogydd Llandochau a Llancarfan ddechrau tua’r un pryd.[[cite:dpf-msr]]",
        "Gwelai Leslie Alcock, a fu’n cloddio yno yn y 1950au, Ddinas Powys yn llys a neuadd un o reolwyr teyrnas ifanc Glywysing, aelwyd dywysogaidd a ddygai win a chrochenwaith o Fôr y Canoldir.[[cite:dpf-antiquity]] Felly cododd eglwys Cyngar yn agos at aelwyd frenhinol, yn union fel y dywed ei Fuchedd iddi godi drwy ganiatâd un o frenhinoedd Morgannwg.",
        "## Eglwys Sant Cyngar yn Llangefni",
        "Ym Môn, lle treuliodd Cyngar ei ddyddiau olaf gyda Chybi, tyfodd Llangefni ymhen amser yn un o drefi marchnad gorau’r ynys. Tua diwedd y ddeunawfed ganrif nid oedd ond dau neu dri o dai, ond gwnaeth ei lle canolog a’i marchnad, a sefydlwyd yn 1785, hi’n dref brysur, gyda chwe marchnad wartheg fawr cyn y Nadolig.[[cite:g23-lewis-llangefni]]",
        "Codwyd ei heglwys, eglwys Sant Cyngar, o’r newydd yn 1824. Mae’n dair llath ar ddeg ar hugain o hyd a deg o led, gyda thŵr uchel bylchog a phinaclau, ac mae’n sefyll ar dir a roddodd yr Arglwydd Bulkeley, a roddodd hefyd £300 at y gwaith.[[cite:t3a-lewis-llangefni]] Filltir o’r dref mae Tregarnedd, cartref Ednyfed Fychan gynt, prif gynghorwr Llywelyn Fawr a hynafiad y Tuduriaid.[[cite:g23-lewis-llangefni]]",
        "Felly mae mab Geraint, a ddechreuodd ei waith ger corsydd Gwlad yr Haf, yn dal i gael ei gofio yng nghanol Môn, lle saif ei enw uwchben eglwys tref farchnad na allai’r hen sant fyth fod wedi’i dychmygu.[[cite:t3a-lewis-llangefni]]",
    ],
)

# ---------------------------------------------------------------- Morgan Mwynfawr
ADD["person:morgan-mwynfawr"] = dict(
    en=[
        "## The Land of Seven Cantrefs",
        "The church Morgan enriched stood at the heart of a realm that kept its freedom for centuries. J. E. Lloyd wrote that Morgannwg kept its independence under its own princes until the eve of the Norman Conquest, with its own bishop at Llandaf. It was reputed a land of seven cantrefs, among them Gorfynydd, Penychen, the Cantref Breiniol, Gwynllŵg, Gwent Is Coed and Gwent Uwch Coed, each with its fertile ‘bro’ along the coast.[[cite:dpf-lloyd-glywysing]]",
        "## The Wye Border",
        "To the east, the border of Morgan’s kingdom ran along a great river. Lloyd writes that Tewdrig, father of King Meurig, was said to have been mortally wounded fighting the English at the ford of Tintern on the Wye, and that the Wye most probably formed the border between the two peoples for a long way from its mouth. Merthyr Tewdrig, or Mathern, became one of the rich manors of the bishop of Llandaf in Gwent.[[cite:g29-lloyd-tewdrig]]",
        "## A King in the Charters",
        "The dates of Morgan’s reign rest on the charters of Llandaf. Lloyd placed him about 730, but Peter Bartrum’s Welsh Classical Dictionary notes that Wendy Davies dates the charters that name him to about 670 to 710. Either way, he stands in the Book of Llandaf and in the pedigrees as the king who followed his grandfather Meurig and was followed by his son Ithel.[[cite:b3a-wcd-morgan665]]",
        "## A Royal Seat in the Vale",
        "The kings of Glywysing had strong places of their own. At Dinas Powys, in the Vale near Cardiff, Leslie Alcock dug a small fort with four great banks and ditches in the 1950s. He saw it as the court and hall of a ruler of Glywysing, a princely household that brought wine and pottery from the Mediterranean and kept craftsmen making fine things of bronze and gold.[[cite:dpf-antiquity]] It was lived in until about 650, so its lords belong to the generations before Morgan.[[cite:dpf-msr]]",
        "Morgan’s kingdom rose on the foundations those older kings had laid. Through him the whole of it, from the Tywi to beyond the Wye, came to bear the name of Morgannwg, the land of Morgan, and Glamorgan bears it still.[[cite:dpf-lloyd-glywysing]]",
    ],
    cy=[
        "## Gwlad y saith cantref",
        "Safai’r eglwys a gyfoethogodd Morgan yng nghanol teyrnas a gadwodd ei rhyddid am ganrifoedd. Ysgrifennodd J. E. Lloyd i Forgannwg gadw ei hannibyniaeth dan ei thywysogion ei hun hyd at drothwy’r Goresgyniad Normanaidd, gyda’i hesgob ei hun yn Llandaf. Fe’i cyfrifid yn wlad o saith cantref, yn eu plith Gorfynydd, Penychen, y Cantref Breiniol, Gwynllŵg, Gwent Is Coed a Gwent Uwch Coed, pob un â’i ‘fro’ ffrwythlon ar hyd yr arfordir.[[cite:dpf-lloyd-glywysing]]",
        "## Ffin Gwy",
        "I’r dwyrain rhedai ffin teyrnas Morgan ar hyd afon fawr. Mae Lloyd yn adrodd y dywedid i Dewdrig, tad y Brenin Meurig, gael ei glwyfo’n angheuol yn ymladd â’r Saeson wrth ryd Tyndyrn ar Wy, ac mai Gwy, yn fwyaf tebyg, oedd y ffin rhwng y ddwy bobl am bellter mawr o’i haber. Daeth Merthyr Tewdrig, neu Matharn, yn un o faenorau cyfoethog esgob Llandaf yng Ngwent.[[cite:g29-lloyd-tewdrig]]",
        "## Brenin yn y siarteri",
        "Mae dyddiadau teyrnasiad Morgan yn dibynnu ar siarteri Llandaf. Gosododd Lloyd ef tua 730, ond mae Welsh Classical Dictionary Peter Bartrum yn nodi bod Wendy Davies yn dyddio’r siarteri sy’n ei enwi i tua 670 hyd 710. Y naill ffordd neu’r llall, saif yn Llyfr Llandaf ac yn yr achau fel y brenin a ddilynodd ei daid Meurig ac a ddilynwyd gan ei fab Ithel.[[cite:b3a-wcd-morgan665]]",
        "## Llys brenhinol yn y Fro",
        "Roedd gan frenhinoedd Glywysing eu cadarnleoedd eu hunain. Yn Ninas Powys, yn y Fro ger Caerdydd, bu Leslie Alcock yn cloddio caer fechan â phedwar clawdd a ffos mawr yn y 1950au. Gwelai hi’n llys a neuadd un o reolwyr Glywysing, aelwyd dywysogaidd a ddygai win a chrochenwaith o Fôr y Canoldir ac a gadwai grefftwyr yn gwneud pethau cain o efydd ac aur.[[cite:dpf-antiquity]] Bu pobl yn byw yno hyd tua 650, felly perthyn ei harglwyddi i’r cenedlaethau cyn Morgan.[[cite:dpf-msr]]",
        "Cododd teyrnas Morgan ar y sylfeini a osododd y brenhinoedd hŷn hynny. Drwyddo ef daeth y cyfan ohoni, o Dywi hyd y tu hwnt i Wy, i ddwyn yr enw Morgannwg, gwlad Morgan, ac mae Morgannwg yn ei ddwyn o hyd.[[cite:dpf-lloyd-glywysing]]",
    ],
)

# ---------------------------------------------------------------- Math
ADD["person:math"] = dict(
    en=[
        "## The Road of the Swine",
        "The war between north and south that Gruffydd studied began with a journey that left its mark on the map of Wales. Gwydion drove Pryderi’s swine north: the first night to the upper part of Ceredigion, to a place still called Mochdref; then through Maelienydd to another Mochdref between Ceri and Arwystli; then to the commote in Powys called Mochnant; then to the cantref of Rhos, to a third Mochdref; and at last to the highest town of Arllechwedd, where they made a sty.[[cite:f27b-guest-math]]",
        "When Pryderi came after them with the men of the twenty-one cantrefs, Math’s host stood in the maenors of Penardd and Coed Alun in Arfon. The men of the south fled to Nant Call and Dôl Pen Maen, and gave hostages.[[cite:f27b-guest-math]]",
        "## The Naming of Dylan",
        "Math’s justice is matched by his care for the children of his house. When a fine yellow-haired boy was born at his court of Caer Dathyl, Math said, ‘I will cause this one to be baptized, and Dylan is the name I will give him.’[[cite:pxb-math-guest]] The Book of Taliesin remembers Dylan too, and asks, in W. J. Gruffydd’s translation, ‘Whence is the angry noise of the waves on the shore avenging Dylan?’[[cite:f23c-wcd-dylan]]",
        "## Other Versions of Math’s Story",
        "The Fourth Branch is not the only witness to Math. Bartrum notes that he is named in two poems of the Book of Taliesin, and that the tract called Hanesyn Hen seems to have known another version, in which Math was the father of Lleu, Dylan and Blodeuwedd.[[cite:g69-wcd-math]] A note in the margin of a manuscript calls Arianrhod the beloved of Math son of Mathonwy, old king of Gwynedd, and genealogies of the fifteenth and sixteenth centuries make Math the father of her sons.[[cite:f28b-wcd-arianrhod]]",
        "These other threads show how large Math stood in the memory of the poets and genealogists of Gwynedd. Whatever the version, he is the old lord of Gwynedd at Caer Dathyl, whose wisdom and enchantment hold his land together when younger men put it in danger.[[cite:g69-wcd-math]]",
    ],
    cy=[
        "## Ffordd y moch",
        "Dechreuodd y rhyfel rhwng y gogledd a’r de a astudiodd Gruffydd â thaith a adawodd ei hôl ar fap Cymru. Gyrrodd Gwydion foch Pryderi tua’r gogledd: y noson gyntaf i ran uchaf Ceredigion, i le a elwir o hyd yn Mochdref; yna drwy Faelienydd i Fochdref arall rhwng Ceri ac Arwystli; yna i’r cwmwd ym Mhowys a elwir Mochnant; yna i gantref Rhos, i drydedd Mochdref; ac yn olaf i dref uchaf Arllechwedd, lle gwnaethant dwlc.[[cite:f27b-guest-math]]",
        "Pan ddaeth Pryderi ar eu hôl gyda gwŷr yr un cantref ar hugain, safai llu Math ym maenorau Penardd a Choed Alun yn Arfon. Ffodd gwŷr y de i Nant Call a Dôl Pen Maen, a rhoesant wystlon.[[cite:f27b-guest-math]]",
        "## Enwi Dylan",
        "Mae cyfiawnder Math yn cyd-fynd â’i ofal am blant ei dŷ. Pan aned bachgen penfelyn braf yn ei lys yng Nghaer Dathyl, dywedodd Math y parai ei fedyddio, ac mai Dylan fyddai’r enw a roddai arno.[[cite:pxb-math-guest]] Mae Llyfr Taliesin yn cofio Dylan hefyd, ac yn gofyn, yng nghyfieithiad Saesneg W. J. Gruffydd, o ble daw sŵn dig y tonnau ar y lan sy’n dial am Ddylan.[[cite:f23c-wcd-dylan]]",
        "## Fersiynau eraill o hanes Math",
        "Nid y Bedwaredd Gainc yw’r unig dyst i Fath. Mae Bartrum yn nodi ei fod wedi’i enwi mewn dwy gerdd yn Llyfr Taliesin, a bod y traethawd a elwir Hanesyn Hen fel petai’n gwybod am fersiwn arall, lle roedd Math yn dad i Leu, Dylan a Blodeuwedd.[[cite:g69-wcd-math]] Mae nodyn ar ymyl llawysgrif yn galw Arianrhod yn gariad i Fath fab Mathonwy, hen frenin Gwynedd, ac mae achau’r bymthegfed a’r unfed ganrif ar bymtheg yn gwneud Math yn dad i’w meibion.[[cite:f28b-wcd-arianrhod]]",
        "Mae’r edafedd eraill hyn yn dangos mor fawr y safai Math yng nghof beirdd ac achyddion Gwynedd. Beth bynnag y fersiwn, ef yw hen arglwydd Gwynedd yng Nghaer Dathyl, y mae ei ddoethineb a’i hud yn cadw’i wlad ynghyd pan fo gwŷr iau yn ei rhoi mewn perygl.[[cite:g69-wcd-math]]",
    ],
)

# ---------------------------------------------------------------- Selyf
ADD["person:selyf"] = dict(
    en=[
        "## The Brothers of Selyf",
        "The Selyf of Cornwall, unlike his namesake of Powys, is remembered through his kin more than his wars, and he did not stand alone among the sons of Geraint. His brother Iestyn founded Llaniestyn in Llŷn and another Llaniestyn in Môn, where a carved slab of the fourteenth century shows him as a hermit, its letters beginning ‘Hic iacet Sanctus Yestinus’.[[cite:sp-iestyn-lbs]] His brother Cyngar founded Congresbury in Somerset and Llandochau in Morgannwg, and went with Cybi to Môn in his old age.[[cite:f13a-lbs-cyngar]]",
        "Iestyn seems to have left Cornwall at the same time as Cybi, in the struggle within the royal house that the Life of Saint Cybi hints at. He may be the Justin of Plestin in Brittany, which takes its name from him.[[cite:sp-iestyn-lbs]]",
        "## Cystennin Gorneu",
        "The family looked back to a Cornish king. The early pedigrees of the saints run Cybi’s line from Selyf to Geraint, to Erbin and to Cystennin Gorneu, and Egerton Phillimore believed that Cystennin Gorneu was the Constantine, king of Domnonia, of whom Gildas wrote. In Wales Llangystennin in Caernarfonshire seems to be his church, and not far off stands Llangernyw, ‘the church of the Cornishman’.[[cite:sp-custennin-gorneu-lbs2]]",
        "## His Son’s Churches in Wales",
        "Selyf’s greatest gift to Wales, in the end, was his own son. Cybi left Cornwall with ten disciples, and King Edelig gave him two sites for churches on the Usk, one of them Llangybi. He founded a church at Llangybi in Llŷn, where his staff brought out a spring that bears his name to this day, and at last Maelgwn Gwynedd gave him a fortress at the far end of Môn, which became Caergybi.[[cite:g63-lbs-cybi]]",
        "There Cybi settled within the walls of a Roman fort, and the clas he founded lasted through the Middle Ages as a collegiate church, with twelve prebendaries in the sixteenth century.[[cite:ps-cybi]] Holy Island is called Ynys Gybi after him.[[cite:g63-lbs-cybi]] So the king who ruled between the Tamar and the Lynher is remembered most of all in Môn, through the son who chose the kingdom of heaven over his father’s throne.",
    ],
    cy=[
        "## Brodyr Selyf",
        "Yn wahanol i’w enw o Bowys, cofir Selyf Cernyw drwy ei deulu yn fwy na’i ryfeloedd, ac nid oedd ar ei ben ei hun ymhlith meibion Geraint. Sefydlodd ei frawd Iestyn Laniestyn yn Llŷn a Llaniestyn arall ym Môn, lle mae llechfaen gerfiedig o’r bedwaredd ganrif ar ddeg yn ei ddangos yn feudwy, a’i llythrennau’n dechrau ‘Hic iacet Sanctus Yestinus’.[[cite:sp-iestyn-lbs]] Sefydlodd ei frawd Cyngar Congresbury yng Ngwlad yr Haf a Llandochau ym Morgannwg, ac aeth gyda Chybi i Fôn yn ei henaint.[[cite:f13a-lbs-cyngar]]",
        "Ymddengys i Iestyn adael Cernyw yr un pryd â Chybi, yn yr ymrafael o fewn y tŷ brenhinol y mae Buchedd Sant Cybi yn awgrymu amdano. Efallai mai ef yw Justin Plestin yn Llydaw, sy’n dwyn ei enw.[[cite:sp-iestyn-lbs]]",
        "## Cystennin Gorneu",
        "Edrychai’r teulu’n ôl at frenin o Gernyw. Mae achau cynnar y saint yn olrhain llinach Cybi o Selyf i Geraint, i Erbin ac i Gystennin Gorneu, a chredai Egerton Phillimore mai Cystennin Gorneu oedd y Custennin, brenin Dyfnaint, yr ysgrifennodd Gildas amdano. Yng Nghymru ymddengys mai Llangystennin yn Sir Gaernarfon yw ei eglwys, a heb fod ymhell saif Llangernyw, ‘eglwys y Cernyw’.[[cite:sp-custennin-gorneu-lbs2]]",
        "## Eglwysi ei fab yng Nghymru",
        "Rhodd fwyaf Selyf i Gymru, yn y diwedd, oedd ei fab ei hun. Gadawodd Cybi Gernyw gyda deg disgybl, a rhoddodd y Brenin Edelig iddo ddau safle i eglwysi ar Wysg, un ohonynt yn Llangybi. Sefydlodd eglwys yn Llangybi yn Llŷn, lle tynnodd ei ffon ffynnon sy’n dwyn ei enw hyd heddiw, ac yn y diwedd rhoddodd Maelgwn Gwynedd iddo gaer ym mhen draw Môn, a ddaeth yn Gaergybi.[[cite:g63-lbs-cybi]]",
        "Yno ymsefydlodd Cybi o fewn muriau caer Rufeinig, a pharhaodd y clas a sefydlodd drwy’r Oesoedd Canol yn eglwys golegol, gyda deuddeg prebendari yn yr unfed ganrif ar bymtheg.[[cite:ps-cybi]] Gelwir Ynys Gybi ar ei ôl.[[cite:g63-lbs-cybi]] Felly cofir y brenin a reolai rhwng Tamar a Lynher yn fwy na dim ym Môn, drwy’r mab a ddewisodd deyrnas nefoedd yn hytrach na gorsedd ei dad.",
    ],
)

# ---------------------------------------------------------------- Cadog at Llancarfan
ADD["event:Cadog at Llancarfan"] = dict(
    en=[
        "## The First Site and Castell Cadog",
        "Long before Iolo, the land around Llancarfan kept the marks of its founder. Lifris tells how Cadog threw up a great mound of earth to make a graveyard, and made four broad paths over the rising ground about his cell. His first site was probably not where the church stands now but a little to the south, in a field called ‘The Cumery’, where there are traces of old buildings. For a refuge in time of war he chose a hilltop, now Llanfeithin, and raised a round mound with a castle called Castell Cadog.[[cite:t3e-lbs-cadoc-llancarfan]]",
        "Llanfeithin also keeps the name of his first teacher. Tathan, who taught Cadog at Caerwent, is called Meuthi in the Life of Cadog, and as Meuthi he was the patron of the lost Llanfeithin in the parish of Llancarfan.[[cite:ps-tathan]]",
        "## The Saints Who Learnt There",
        "Llancarfan drew scholars from both sides of the sea. Finnian of Clonard spent many years studying in Britain and made a friendship with Cadog, who built a chapel in his honour near Llancarfan.[[cite:lr2-lbs-cadoc]] The family of Saint Malo lived near Llancarfan, and his Life says that he was born in the monastery on the eve of Easter, was baptised by the abbot and brought up in his care, and later sailed to Brittany to become bishop of Alet.[[cite:ps-malo]]",
        "Gildas worked there too. He made a copy of the Gospels at Llancarfan, and Caradog of Llancarfan wrote about 1150 that it still remained in Cadog’s church, ‘covered all over with gold and silver’, and that the Cymry (the Welsh) used it for taking oaths. The Life says that Cadog fed every day a hundred clergy, a hundred soldiers, a hundred workmen, a hundred poor men and as many widows.[[cite:t3e-lbs-cadoc-llancarfan]]",
        "## Raids and the Masters of Llancarfan",
        "Such riches drew raiders. Brut y Tywysogion records that in 987 the pagans laid waste Llanbadarn, Menevia, Llanilltud, Llancarfan and Llandudoch.[[cite:t3e-brut-llandudoch]] Yet the house rose again. In the days of Bishop Herewald, after the Normans came, Lifris, master of Llancarfan, witnessed a grant in the Book of Llandaf beside the archdeacon of Gwent.[[cite:lm-ll-edulf]]",
        "So the school Cadog founded in the sixth century was still a home of learned men five hundred years later, and it was there, at Llancarfan, that his own Life was written down by its master.[[cite:lm-ll-edulf]]",
    ],
    cy=[
        "## Y safle cyntaf a Chastell Cadog",
        "Ymhell cyn Iolo, cadwai’r tir o gwmpas Llancarfan olion ei sylfaenydd. Mae Lifris yn adrodd i Gadog godi twmpath mawr o bridd i wneud mynwent, a gwneud pedwar llwybr llydan dros y tir uchel o amgylch ei gell. Nid lle saif yr eglwys heddiw oedd ei safle cyntaf, mae’n debyg, ond ychydig i’r de, mewn cae o’r enw ‘The Cumery’, lle mae olion hen adeiladau. Yn lloches adeg rhyfel dewisodd ben bryn, Llanfeithin heddiw, a chododd domen gron gyda chastell a elwid Castell Cadog.[[cite:t3e-lbs-cadoc-llancarfan]]",
        "Mae Llanfeithin hefyd yn cadw enw ei athro cyntaf. Gelwir Tathan, a ddysgodd Gadog yng Nghaerwent, yn Meuthi ym Muchedd Cadog, ac fel Meuthi ef oedd nawddsant Llanfeithin goll ym mhlwyf Llancarfan.[[cite:ps-tathan]]",
        "## Y saint a ddysgodd yno",
        "Denai Llancarfan ysgolheigion o ddwy ochr y môr. Treuliodd Ffinian o Clonard flynyddoedd lawer yn astudio ym Mhrydain a daeth yn gyfaill i Gadog, a gododd gapel er anrhydedd iddo ger Llancarfan.[[cite:lr2-lbs-cadoc]] Roedd teulu Sant Malo yn byw ger Llancarfan, ac mae ei Fuchedd yn dweud iddo gael ei eni yn y fynachlog ar noswyl y Pasg, ei fedyddio gan yr abad a’i fagu dan ei ofal, a hwylio’n ddiweddarach i Lydaw i fod yn esgob Alet.[[cite:ps-malo]]",
        "Bu Gildas yn gweithio yno hefyd. Gwnaeth gopi o’r Efengylau yn Llancarfan, ac ysgrifennodd Caradog o Lancarfan tua 1150 ei fod yn dal yn eglwys Cadog, wedi’i orchuddio drosto ag aur ac arian, a bod y Cymry’n ei ddefnyddio i dyngu llwon. Dywed y Fuchedd fod Cadog yn bwydo bob dydd gant o glerigwyr, cant o filwyr, cant o weithwyr, cant o dlodion a’r un nifer o wragedd gweddwon.[[cite:t3e-lbs-cadoc-llancarfan]]",
        "## Cyrchoedd ac athrawon Llancarfan",
        "Denai cyfoeth o’r fath ysbeilwyr. Mae Brut y Tywysogion yn cofnodi i’r paganiaid ddiffeithio Llanbadarn, Mynyw, Llanilltud, Llancarfan a Llandudoch yn 987.[[cite:t3e-brut-llandudoch]] Eto cododd y tŷ drachefn. Yn nyddiau’r Esgob Herewald, wedi dyfod y Normaniaid, bu Lifris, athro Llancarfan, yn dyst i rodd yn Llyfr Llandaf wrth ochr archddiacon Gwent.[[cite:lm-ll-edulf]]",
        "Felly roedd yr ysgol a sefydlodd Cadog yn y chweched ganrif yn dal yn gartref i wŷr dysgedig bum can mlynedd yn ddiweddarach, ac yno, yn Llancarfan, yr ysgrifennwyd ei Fuchedd ei hun gan ei hathro.[[cite:lm-ll-edulf]]",
    ],
)

# ---------------------------------------------------------------- Cofiwch Dryweryn across Wales
ADD["event:Cofiwch Dryweryn across Wales"] = dict(
    en=[
        "## Saved for the Nation",
        "The book gathered the memories, but the old wall itself still needed saving. In August 2019 the farmers who owned the land sold the original wall to Dr Dilys Davies, a clinical psychologist, who said that a charity would be set up to look after it.[[cite:dv-wm-sold-2019]] A petition to the Senedd asked that the mural be made a designated Welsh landmark and given official protected status in Wales.[[cite:dv-senedd-petition]] A fund to repair and protect it had already been started in 2009.[[cite:dv-pcw-elan]]",
        "## Stone by Stone",
        "In March 2020 came the news that the wall, which had stood beside the A487 for almost sixty years, would be rebuilt and repainted to protect it for the future, with a board to tell the story of Tryweryn and of the wall.[[cite:dv-wm-rebuild-2020]] The wall is the ruined gable of the cottage of Troed-y-rhiw, and the national record counts it among the few surviving examples of protest painting from the drowning. That record keeps photographs from 2002, from April 2019 after the damage and the repairs, and from September 2020, when the stonemasons were at work.[[cite:dv-coflein-cofiwch]]",
        "The work began in September, after the wall had been spoiled once more in June, and it ended when an artist gave the repaired wall its final coat of paint.[[cite:dv-nation-restored]] That artist was Ruth Jên, a local painter, who recreated the words as Meic Stephens had first painted them in the 1960s.[[cite:dv-cambrian-restored]]",
        "## Why the Wall Matters",
        "The wall matters because Wales still remembers what it stands for. Thirty-five of the thirty-six members of Parliament for Wales had opposed the Tryweryn Bill of 1957, and the fight to save Capel Celyn lasted eight years.[[cite:g15-bbc-tryweryn-pics]] Dafydd Wigley has said that Tryweryn drove the growth of Plaid Cymru and was a factor in Gwynfor Evans’s victory in the by-election of 1966.[[cite:g15-walesonline-tryweryn2016]] In 2005 Liverpool City Council voted unanimously to apologise, and the First Minister, Rhodri Morgan, welcomed it.[[cite:bbc-tryweryn-2005]]",
        "So the little wall at Llanrhystud, painted with a small brush on a dark autumn night, now stands rebuilt stone by stone, and carries the memory of Capel Celyn to every traveller on the coast road and, through its hundred daughters, to every corner of Wales.[[cite:pcw-cofiwch]]",
    ],
    cy=[
        "## Wedi’i achub i’r genedl",
        "Casglodd y llyfr yr atgofion, ond roedd angen achub yr hen wal ei hun o hyd. Ym mis Awst 2019 gwerthodd y ffermwyr oedd biau’r tir y wal wreiddiol i Dr Dilys Davies, seicolegydd clinigol, a ddywedodd y sefydlid elusen i ofalu amdani.[[cite:dv-wm-sold-2019]] Gofynnodd deiseb i’r Senedd am wneud y murlun yn dirnod Cymreig dynodedig a rhoi statws gwarchodedig swyddogol iddo yng Nghymru.[[cite:dv-senedd-petition]] Roedd cronfa i’w thrwsio a’i gwarchod eisoes wedi’i dechrau yn 2009.[[cite:dv-pcw-elan]]",
        "## Carreg wrth garreg",
        "Ym mis Mawrth 2020 daeth y newydd y byddai’r wal, a safai wrth yr A487 ers bron i drigain mlynedd, yn cael ei hailgodi a’i hailbeintio i’w gwarchod i’r dyfodol, gyda bwrdd i adrodd hanes Tryweryn a’r wal.[[cite:dv-wm-rebuild-2020]] Talcen adfeiliedig bwthyn Troed-y-rhiw yw’r wal, ac mae’r cofnod cenedlaethol yn ei chyfrif ymhlith yr ychydig enghreifftiau sydd wedi goroesi o baentio protest o gyfnod y boddi. Mae’r cofnod hwnnw’n cadw lluniau o 2002, o Ebrill 2019 wedi’r difrod a’r atgyweirio, ac o Fedi 2020, pan oedd y seiri maen wrth eu gwaith.[[cite:dv-coflein-cofiwch]]",
        "Dechreuodd y gwaith ym mis Medi, wedi i’r wal gael ei difwyno unwaith eto ym mis Mehefin, a daeth i ben pan roddodd artist y got olaf o baent ar y wal a drwsiwyd.[[cite:dv-nation-restored]] Yr artist honno oedd Ruth Jên, arlunydd lleol, a ail-greodd y geiriau fel y peintiodd Meic Stephens hwy gyntaf yn y 1960au.[[cite:dv-cambrian-restored]]",
        "## Pam mae’r wal yn bwysig",
        "Mae’r wal yn bwysig am fod Cymru’n dal i gofio’r hyn y mae’n sefyll drosto. Roedd 35 o’r 36 o aelodau seneddol Cymru wedi gwrthwynebu Mesur Tryweryn yn 1957, a pharhaodd y frwydr i achub Capel Celyn wyth mlynedd.[[cite:g15-bbc-tryweryn-pics]] Mae Dafydd Wigley wedi dweud mai Tryweryn a yrrodd dwf Plaid Cymru a’i fod yn un rheswm dros fuddugoliaeth Gwynfor Evans yn isetholiad 1966.[[cite:g15-walesonline-tryweryn2016]] Yn 2005 pleidleisiodd Cyngor Dinas Lerpwl yn unfrydol i ymddiheuro, a chroesawodd y Prif Weinidog, Rhodri Morgan, hynny.[[cite:bbc-tryweryn-2005]]",
        "Felly mae’r wal fach yn Llanrhystud, a beintiwyd â brwsh bach ar noson dywyll o hydref, bellach wedi’i hailgodi garreg wrth garreg, ac yn cludo cof Capel Celyn i bob teithiwr ar ffordd yr arfordir ac, drwy ei chant o ferched, i bob cwr o Gymru.[[cite:pcw-cofiwch]]",
    ],
)

# ---------------------------------------------------------------- Caratacus’s last stand
ADD["event:Caratacus’s last stand"] = dict(
    en=[
        "## The Hammer-Men",
        "Whatever Geoffrey later told of Caradog’s kin, the people among whose hills he made his last stand were real enough, and among the fiercest in Britain. J. E. Lloyd placed the Ordovices in Montgomery, Radnor and the nearby parts of Merioneth and Denbigh, as fierce against Rome as the Silures and among the last to lay down their arms. Their name comes from the root ord-, ‘mallet’ or ‘hammer’: they were the hammer-men.[[cite:g31-lloyd-tribes]]",
        "## Ostorius Comes West",
        "The Roman general had come to Wales before. Ostorius Scapula took command in AD 47 and marched against the Decangi, coming almost to the shores of the Irish Sea, but they would not be drawn into the open field.[[cite:g37-lloyd-conquest]] Tacitus says that his march was turned back when feuds broke out among the Brigantes.[[cite:ro-annals12]] Lloyd took the Decangi to be the people of Tegeingl, in northern Flintshire, where lead was smelted in Roman times, and pigs of lead stamped ‘Deceangi’ have been found near Chester.[[cite:g43-lloyd-decangi]]",
        "Caradog, Lloyd tells, spent some three years among the Silures and the Ordovices, organising the resistance, before the day of the last stand.[[cite:g43-lloyd-caratacus]]",
        "## A King’s Gold",
        "Caradog was a king with coins of his own. In 2019 a gold stater was found near Newbury inscribed CVNO and CARAT, showing that the CARA of the silver coins was Caratacus, son of Cunobelinus. It sold for £88,000, a record for a coin of Iron Age Britain. His silver coins show a head in a lion skin and an eagle.[[cite:cn-atg-caratacus]]",
        "## The War Did Not End",
        "The battle in the hills of the Ordovices ended Caradog’s war, but not the war of his people. Out of pity for so great a king, Tacitus says, the Britons were all the more eager for vengeance. They fell on the camp-prefect and the cohorts left to build forts among the Silures, and killed the prefect, eight centurions and the bravest of the soldiers.[[cite:b3a-tac12-silures]] Ostorius, worn out with care, died, and the Britons rejoiced that a general who had lost no battle had been overcome by a campaign.[[cite:td2611e-tac-ann39]]",
    ],
    cy=[
        "## Gwŷr y morthwyl",
        "Beth bynnag a ddywedodd Sieffre’n ddiweddarach am dylwyth Caradog, roedd y bobl y safodd yn eu bryniau am y tro olaf yn ddigon real, ac ymhlith y ffyrnicaf ym Mhrydain. Gosododd J. E. Lloyd yr Ordofigiaid yn Sir Drefaldwyn, Sir Faesyfed a’r rhannau cyfagos o Feirionnydd a Dinbych, mor ffyrnig yn erbyn Rhufain â’r Silwriaid ac ymhlith yr olaf i roi eu harfau i lawr. Daw eu henw o’r gwreiddyn ord-, ‘gordd’ neu ‘morthwyl’: gwŷr y morthwyl oeddent.[[cite:g31-lloyd-tribes]]",
        "## Ostorius yn dod i’r gorllewin",
        "Roedd y cadfridog Rhufeinig wedi dod i Gymru o’r blaen. Cymerodd Ostorius Scapula yr awenau yn 47 OC a gorymdeithio yn erbyn y Decangi, gan ddod bron at lannau Môr Iwerddon, ond ni ellid eu denu i’r maes agored.[[cite:g37-lloyd-conquest]] Dywed Tacitus i’w ymdaith gael ei throi’n ôl pan dorrodd cynhennau allan ymhlith y Brigantes.[[cite:ro-annals12]] Credai Lloyd mai pobl Tegeingl, yng ngogledd Sir y Fflint, oedd y Decangi, lle toddid plwm yn oes y Rhufeiniaid, a chafwyd moch plwm â’r stamp ‘Deceangi’ ger Caer.[[cite:g43-lloyd-decangi]]",
        "Treuliodd Caradog, medd Lloyd, ryw dair blynedd ymhlith y Silwriaid a’r Ordofigiaid yn trefnu’r gwrthsafiad, cyn dydd y safiad olaf.[[cite:g43-lloyd-caratacus]]",
        "## Aur brenin",
        "Roedd Caradog yn frenin â’i ddarnau arian ei hun. Yn 2019 cafwyd stater aur ger Newbury â’r geiriau CVNO a CARAT arno, sy’n dangos mai Caratacus, mab Cunobelinus, oedd CARA y darnau arian. Fe’i gwerthwyd am £88,000, record am ddarn arian o Brydain Oes yr Haearn. Mae ei ddarnau arian yn dangos pen mewn croen llew ac eryr.[[cite:cn-atg-caratacus]]",
        "## Ni ddaeth y rhyfel i ben",
        "Daeth y frwydr ym mryniau’r Ordofigiaid â rhyfel Caradog i ben, ond nid rhyfel ei bobl. O dosturi dros frenin mor fawr, medd Tacitus, roedd y Brythoniaid yn fwy awyddus fyth i ddial. Ymosodasant ar swyddog y gwersyll a’r minteioedd a adawyd i godi caerau ymhlith y Silwriaid, a lladd y swyddog, wyth canwriad a’r dewraf o’r milwyr.[[cite:b3a-tac12-silures]] Bu farw Ostorius wedi ei lethu gan ofid, a llawenhaodd y Brythoniaid fod cadfridog na chollodd yr un frwydr wedi’i drechu gan ymgyrch.[[cite:td2611e-tac-ann39]]",
    ],
)

# ---------------------------------------------------------------- The first Gorsedd
ADD["event:The first Gorsedd"] = dict(
    en=[
        "## Midsummer on Primrose Hill",
        "Every Gorsedd in Wales, Brittany and Cornwall goes back to one midsummer day in London. On 21 June 1792, Alban Hefin, Iolo held his Gorsedd on Primrose Hill within a circle of small stones, with the Maen Llog at its centre. William Owen Pughe, Gwallter Mechain and David Samwell were among its members, and they wore green, blue and white ribbons.[[cite:g1a-pc-iolo]] The harpist Edward Jones, Bardd y Brenin, was there at both gorseddau held on Primrose Hill that year.[[cite:pv-bardd-dwb]]",
        "The second met on 22 September, which the Morning Chronicle called the autumnal equinox and ‘a Solemn Bardic Day’.[[cite:sn-museum-gorsedd]]",
        "## The First Gorsedd in Wales",
        "Three years later the Gorsedd came home. The first Gorsedd in Wales was held on Alban Eilir, 21 March 1795, on Stalling Down near Cowbridge, in Iolo’s own Vale of Glamorgan, and another was held there in 1995 for its two hundredth anniversary.[[cite:g08-pcw-iolo]] Iolo had learnt his love of the old learning in London among the Welsh societies, the Gwyneddigion above all, where he spent the years from 1773 to 1777, and it was with their members that the first circle had been made.[[cite:g1a-pc-iolo]]",
        "## Pebbles at the Ivy Bush",
        "At Carmarthen in 1819 Iolo, aged seventy-two, came from Merthyr and made a Gorsedd circle on the lawn of the Ivy Bush with a handful of pebbles from his pockets, admitting poets and druids with white, blue and green ribbons by rank. During the chairing a new rite took shape: poets standing either side of the chair sheathed and unsheathed a sword above the winner’s head. Iolo’s sword of 1819 is kept at St Fagans. Gwallter Mechain won the chair, for his elegy to Sir Thomas Picton, the hero of Waterloo.[[cite:ei-mw-pebbles]]",
        "The Carmarthen eisteddfod was the first of ten regional eisteddfodau that changed the whole movement.[[cite:ei-mw-pebbles]] From that handful of pebbles grew the Gorsedd that still stands at the heart of the National Eisteddfod, and that has made the stonemason of Flemingston one of the founders of the Welsh nation in the eyes of many.[[cite:g1a-pc-iolo]]",
    ],
    cy=[
        "## Canol haf ar Fryn y Briallu",
        "Mae pob Gorsedd yng Nghymru, Llydaw a Chernyw yn mynd yn ôl i un diwrnod o ganol haf yn Llundain. Ar 21 Mehefin 1792, Alban Hefin, cynhaliodd Iolo ei Orsedd ar Fryn y Briallu o fewn cylch o gerrig mân, a’r Maen Llog yn ei ganol. Roedd William Owen Pughe, Gwallter Mechain a David Samwell ymhlith ei haelodau, a gwisgent rubanau gwyrdd, glas a gwyn.[[cite:g1a-pc-iolo]] Roedd y telynor Edward Jones, Bardd y Brenin, yn bresennol yn y ddwy orsedd a gynhaliwyd ar Fryn y Briallu y flwyddyn honno.[[cite:pv-bardd-dwb]]",
        "Cyfarfu’r ail ar 22 Medi, a alwodd y Morning Chronicle yn gyhydnos yr hydref ac yn ‘a Solemn Bardic Day’.[[cite:sn-museum-gorsedd]]",
        "## Yr Orsedd gyntaf yng Nghymru",
        "Dair blynedd yn ddiweddarach daeth yr Orsedd adref. Cynhaliwyd yr Orsedd gyntaf yng Nghymru ar Alban Eilir, 21 Mawrth 1795, ar Fynydd y Fforest ger y Bont-faen, ym Mro Morgannwg Iolo ei hun, a chynhaliwyd un arall yno yn 1995 i ddathlu dau can mlynedd.[[cite:g08-pcw-iolo]] Roedd Iolo wedi dysgu caru’r hen ddysg yn Llundain ymhlith y cymdeithasau Cymreig, y Gwyneddigion yn anad neb, lle treuliodd y blynyddoedd o 1773 hyd 1777, a chyda’u haelodau hwy y gwnaed y cylch cyntaf.[[cite:g1a-pc-iolo]]",
        "## Cerrig mân yr Ivy Bush",
        "Yng Nghaerfyrddin yn 1819 daeth Iolo, yn ddeuddeg a thrigain oed, o Ferthyr a gwneud cylch Gorsedd ar lawnt yr Ivy Bush â llond llaw o gerrig mân o’i bocedi, gan dderbyn beirdd a derwyddon â rubanau gwyn, glas a gwyrdd yn ôl eu gradd. Yn ystod y cadeirio daeth defod newydd i fod: safai beirdd bob ochr i’r gadair gan wain a dadweinio cleddyf uwch pen yr enillydd. Cedwir cleddyf Iolo o 1819 yn Sain Ffagan. Gwallter Mechain a enillodd y gadair, am ei farwnad i Syr Thomas Picton, arwr Waterloo.[[cite:ei-mw-pebbles]]",
        "Eisteddfod Caerfyrddin oedd y gyntaf o ddeg eisteddfod ranbarthol a newidiodd y mudiad cyfan.[[cite:ei-mw-pebbles]] O’r llond llaw hwnnw o gerrig mân y tyfodd yr Orsedd sy’n dal i sefyll yng nghanol yr Eisteddfod Genedlaethol, ac a wnaeth saer maen Trefflemin, yng ngolwg llawer, yn un o sylfaenwyr cenedl y Cymry.[[cite:g1a-pc-iolo]]",
    ],
)

# ---------------------------------------------------------------- Aelhaearn
ADD["person:aelhaearn"] = dict(
    en=[
        "## The Stone of Aliortus",
        "The calendars keep his day, but Llanaelhaearn keeps a memorial older than any of them. Inside the church, in the north transept, stands a roughly hewn pillar stone, 1.37 metres high, cut with the words ALIORTVS ELMETIACO HIC IACET, thought to mean ‘Aliortus of Elmet lies here’. The words are thought to date from the fifth or early sixth century. The stone was found when the churchyard was extended, and set in the church about 1865.[[cite:p3c-coflein-aliortus]]",
        "## Under Tre’r Ceiri",
        "Above the village rises Tre’r Ceiri, on the easternmost of the three peaks of Yr Eifl, one of the best kept Iron Age hillforts in Britain. A single rampart still stands up to 3.5 metres high, with a walk along its top, two main gateways and three small ones, one leading down to a spring. Inside are some 158 huts and other buildings. It was built in the later Iron Age and used until at least the fourth century AD, perhaps even into the early Middle Ages.[[cite:lp-trerceiri-coflein]]",
        "Thomas Pennant called it ‘the most perfect and magnificent, as well as the most artfully constructed British post I ever beheld’, and its first name, Tre’r Caeri, meant ‘town of the fortresses’.[[cite:lp-trerceiri-coflein]] The people of the district called its huts cyttiau Gwyddelod, and when Sabine Baring-Gould dug there in 1903 he found coloured glass beads and a bronze brooch thickly plated with gold.[[cite:hf-bg-trerceiri]]",
        "## The Church at Guilsfield",
        "Far to the east, his church at Cegidfa has its own long story. The dedication to Aelhaearn, the shape of the churchyard and its setting all point to an early foundation. In 1254 it was a chapel under Llandrinio, worth £2, but by 1291 it was a church of its own, worth £20. Its font is early, perhaps of the twelfth century, and pieces of the medieval rood screen survive. G. E. Street restored it in 1879, and about twenty-two old yews stand in its raised churchyard.[[cite:t3e-cpat-guilsfield]] The earliest datable poem of Lewis Glyn Cothi is his elegy of 1447 for Sir Gruffudd Fychan of Guilsfield.[[cite:pg-lewys-dwb]]",
        "## The House of Cyndrwyn",
        "Aelhaearn’s family belonged to the great days of Powys. The Lives of the British Saints tell that Cyndrwyn’s son was the valiant Cynddylan, who followed him as prince, that the sons of Cyndrwyn fell defending the town of Tren, and that their sons, robbed of their inheritance, turned to the life of religion.[[cite:sp-heledd-kin]] So the iron-browed disciple of Beuno, whose churches stand from the Severn to Llŷn, was of the same royal house as Cynddylan of Powys.[[cite:sp-heledd-kin]]",
    ],
    cy=[
        "## Carreg Aliortus",
        "Mae’r calendrau’n cadw ei ddydd, ond mae Llanaelhaearn yn cadw cofeb hŷn na’r un ohonynt. Yn yr eglwys, yn y transept gogleddol, saif maen hir wedi’i naddu’n fras, 1.37 metr o uchder, â’r geiriau ALIORTVS ELMETIACO HIC IACET arno, y credir eu bod yn golygu ‘Yma y gorwedd Aliortus o Elfed’. Credir bod y geiriau’n perthyn i’r bumed ganrif neu ddechrau’r chweched. Cafwyd y garreg pan helaethwyd y fynwent, a’i gosod yn yr eglwys tua 1865.[[cite:p3c-coflein-aliortus]]",
        "## Dan Dre’r Ceiri",
        "Uwchben y pentref cyfyd Tre’r Ceiri, ar y dwyreiniaf o dri chopa’r Eifl, un o’r bryngaerau Oes yr Haearn sydd wedi’u cadw orau ym Mhrydain. Mae un rhagfur yn dal i sefyll hyd at 3.5 metr o uchder, â llwybr ar ei ben, dwy brif fynedfa a thair fechan, un yn arwain i lawr at ffynnon. Oddi mewn mae tua 158 o gytiau ac adeiladau eraill. Fe’i codwyd yn niwedd Oes yr Haearn a’i defnyddio hyd at y bedwaredd ganrif OC o leiaf, ac efallai hyd at ddechrau’r Oesoedd Canol.[[cite:lp-trerceiri-coflein]]",
        "Galwodd Thomas Pennant hi ‘the most perfect and magnificent, as well as the most artfully constructed British post I ever beheld’, ac ystyr ei henw cyntaf, Tre’r Caeri, oedd ‘tref y caerau’.[[cite:lp-trerceiri-coflein]] Galwai pobl yr ardal ei chytiau yn gytiau Gwyddelod, a phan fu Sabine Baring-Gould yn cloddio yno yn 1903 cafodd fwclis gwydr lliw a thlws efydd wedi’i blatio’n drwchus ag aur.[[cite:hf-bg-trerceiri]]",
        "## Yr eglwys yng Nghegidfa",
        "Ymhell i’r dwyrain, mae gan ei eglwys yng Nghegidfa ei hanes hir ei hun. Mae’r cysegriad i Aelhaearn, siâp y fynwent a’i lleoliad i gyd yn awgrymu sefydliad cynnar. Yn 1254 capel dan Landrinio ydoedd, gwerth £2, ond erbyn 1291 roedd yn eglwys ar ei phen ei hun, gwerth £20. Mae ei bedyddfaen yn gynnar, o’r ddeuddegfed ganrif efallai, ac mae darnau o’r groglen ganoloesol wedi goroesi. Adferodd G. E. Street hi yn 1879, a saif tua dwy ywen ar hugain yn ei mynwent uchel.[[cite:t3e-cpat-guilsfield]] Cerdd gynharaf Lewys Glyn Cothi y gellir ei dyddio yw ei farwnad yn 1447 i Syr Gruffudd Fychan o Gegidfa.[[cite:pg-lewys-dwb]]",
        "## Tŷ Cyndrwyn",
        "Perthynai teulu Aelhaearn i ddyddiau mawr Powys. Mae The Lives of the British Saints yn adrodd mai mab Cyndrwyn oedd y dewr Gynddylan, a’i dilynodd yn dywysog, i feibion Cyndrwyn syrthio’n amddiffyn tref Tren, ac i’w meibion hwythau, wedi’u hamddifadu o’u hetifeddiaeth, droi at fywyd crefydd.[[cite:sp-heledd-kin]] Felly roedd disgybl ael-haearn Beuno, y saif ei eglwysi o Hafren hyd Llŷn, o’r un tŷ brenhinol â Chynddylan Powys.[[cite:sp-heledd-kin]]",
    ],
)

# ---------------------------------------------------------------- The 1868 election
ADD["event:The 1868 election"] = dict(
    en=[
        "## The Reform Act of 1867",
        "Henry Richard’s long years in Parliament began with a new law. Many of the old Chartist demands were taken into the Reform Acts of 1867 and 1884.[[cite:g47-tna-chartism]] The campaign for the Act of 1867 was led by the Reform League, whose secretary from 1865 to 1869 was George Howell, who as a small boy near Pontypool had watched the Chartists march to Newport.[[cite:nr-chase]] In Merthyr in 1868 the turnout was 85.4 per cent.[[cite:ib-merthyr1868]]",
        "## Caernarfonshire Changes Hands",
        "The new spirit was felt in the north too. In Caernarfonshire Thomas Love Duncombe Jones-Parry of Madryn, a Liberal, won 1,968 votes against 1,815 for George Douglas-Pennant, a Conservative, on a turnout of 78 per cent.[[cite:ov-ljp2-ukpe]] Douglas-Pennant had sat for the county only since a by-election of 14 August 1866.[[cite:g49-hop-gdp]] Jones-Parry, born on 6 January 1832, went on to win the Caernarfon Boroughs in 1882 and again in 1885.[[cite:ov-ljp2-dwb]] It has been called ‘the famous election of 1868’, and the Douglas-Pennants won the seat back in 1874.[[cite:ov-ljp2-penrhyn]]",
        "Among those who took a leading part in that election was William John Parry of Bethesda, who helped to create the North Wales Quarrymen’s Union in 1874 and was its first secretary. At the National Eisteddfod of 1882 he read a paper proposing councils of their own for Wales and Scotland, thought so bold that it was not printed until 1917.[[cite:tb10-dwb-wjparry]]",
        "## The Secret Ballot",
        "After the election the call went up for the vote to be cast in secret. The publisher Thomas Gee sent a correspondent round Wales during the election of 1868 to expose the eviction of tenants who had voted against their landlords, and he pressed for the secret ballot. It was adopted in 1872.[[cite:g48-ruthin-gee]]",
        "From then on a tenant could mark his paper as his conscience told him, and no landlord could see how he had voted. The tenants of Cardiganshire and Carmarthenshire who stood firm in 1868 had helped to win that freedom for every voter in Wales, and the Member for Merthyr spoke for them in the Commons for twenty years.[[cite:ib-cragoe]]",
    ],
    cy=[
        "## Deddf Ddiwygio 1867",
        "Dechreuodd blynyddoedd hir Henry Richard yn y Senedd â deddf newydd. Cymerwyd llawer o hen ofynion y Siartwyr i mewn i Ddeddfau Diwygio 1867 a 1884.[[cite:g47-tna-chartism]] Arweiniwyd yr ymgyrch dros Ddeddf 1867 gan y Reform League, a’i hysgrifennydd o 1865 hyd 1869 oedd George Howell, a welsai’r Siartwyr yn gorymdeithio i Gasnewydd pan oedd yn fachgen bach ger Pont-y-pŵl.[[cite:nr-chase]] Ym Merthyr yn 1868 pleidleisiodd 85.4 y cant.[[cite:ib-merthyr1868]]",
        "## Sir Gaernarfon yn newid dwylo",
        "Teimlwyd yr ysbryd newydd yn y gogledd hefyd. Yn Sir Gaernarfon enillodd Thomas Love Duncombe Jones-Parry o Fadryn, Rhyddfrydwr, 1,968 o bleidleisiau yn erbyn 1,815 i George Douglas-Pennant, Ceidwadwr, gyda 78 y cant yn pleidleisio.[[cite:ov-ljp2-ukpe]] Dim ond ers isetholiad 14 Awst 1866 yr oedd Douglas-Pennant wedi eistedd dros y sir.[[cite:g49-hop-gdp]] Aeth Jones-Parry, a aned ar 6 Ionawr 1832, ymlaen i ennill Bwrdeistrefi Caernarfon yn 1882 ac eto yn 1885.[[cite:ov-ljp2-dwb]] Fe’i galwyd yn ‘etholiad enwog 1868’, ac enillodd y Douglas-Penantiaid y sedd yn ôl yn 1874.[[cite:ov-ljp2-penrhyn]]",
        "Ymhlith y rhai a fu’n flaenllaw yn yr etholiad hwnnw roedd William John Parry o Fethesda, a helpodd i greu Undeb Chwarelwyr Gogledd Cymru yn 1874 ac a fu’n ysgrifennydd cyntaf iddo. Yn Eisteddfod Genedlaethol 1882 darllenodd bapur yn cynnig cynghorau i Gymru a’r Alban eu hunain, a gyfrifid mor feiddgar fel na chafodd ei argraffu tan 1917.[[cite:tb10-dwb-wjparry]]",
        "## Y bleidlais gudd",
        "Wedi’r etholiad codwyd y galw am fwrw’r bleidlais yn gudd. Anfonodd y cyhoeddwr Thomas Gee ohebydd o amgylch Cymru adeg etholiad 1868 i ddatgelu troi allan denantiaid a bleidleisiodd yn erbyn eu meistri tir, a phwysodd am y bleidlais gudd. Fe’i mabwysiadwyd yn 1872.[[cite:g48-ruthin-gee]]",
        "O hynny ymlaen gallai tenant farcio’i bapur fel y dywedai ei gydwybod, ac ni allai’r un meistr tir weld sut y pleidleisiodd. Roedd tenantiaid Ceredigion a Sir Gaerfyrddin a safodd yn gadarn yn 1868 wedi helpu i ennill y rhyddid hwnnw i bob pleidleisiwr yng Nghymru, a siaradodd yr Aelod dros Ferthyr drostynt yn Nhŷ’r Cyffredin am ugain mlynedd.[[cite:ib-cragoe]]",
    ],
)

# ---------------------------------------------------------------- Elis Gruffydd
ADD["person:elis-gruffydd"] = dict(
    en=[
        "## The Campaigns of His Youth",
        "The stories that might have been lost were saved by a man who had seen much of the world. Before he settled in Calais, Elis had seen war in many lands. The historian Prys Morgan lists his campaigns: Venlo in Gelderland in 1511, Cadiz under Lord Darcy the same year, Fuenterrabía in Navarre in 1512, and Thérouanne and Tournai from 1513 to about 1518.[[cite:g2a-hunter]]",
        "## The Book of 1527",
        "In London he made a book of his own. ‘The Book of Elis Gruffydd’ was written in 1527, and he signed it as from Gronant Uchaf in Flintshire, ‘in London in the mansion of Sir Robert Wingfield’. Its poetry fills 104 of its 266 large pages, with poems by Dafydd ap Gwilym, Iolo Goch, Guto’r Glyn and Lewis Glyn Cothi among them, and it holds a pedigree from Adam to Brutus, a short chronicle of the twenty-four greatest kings and a Seven Sages that Elis seems to have put into Cymraeg himself.[[cite:g2a-hunter]]",
        "## A Captain Leading His Readers",
        "His chronicle, of nearly 2,500 large pages, is the longest narrative work ever written in Cymraeg. He called himself an unlearned man, yet compared himself to a ship’s captain leading his readers into unknown waters. He drew on medieval Welsh histories, printed English chronicles and the stories of his youth, and its later parts may be called the first autobiography in Cymraeg.[[cite:g2a-nation-elis]]",
        "He wrote as a careful historian, citing ‘my author’ and ‘as the author Geoffrey shows’, and dated events by the age of the world before or after the coming of Christ.[[cite:g2a-hunter]] In his telling of Taliesin, the weir of Gwyddno stands on the Conwy near the sea, and the night of the great haul is All Hallows’ eve.[[cite:g65-wcd-elffin]]",
        "## Home to Flintshire",
        "In 1552 he sent his great work home. Its last words send the book to Tomas son of Tomas son of Siôn son of Gruffudd Fychan, at Pantyllongdy in Gwespyr, in the parish of Llanasa in Tegeingl.[[cite:g2a-hunter]] So the soldier of Calais, after a lifetime abroad, gave his chronicle back to the parish where he was born, and from Flintshire it came at last to the National Library of Wales.[[cite:g2a-nation-elis]]",
    ],
    cy=[
        "## Ymgyrchoedd ei ieuenctid",
        "Achubwyd y straeon a allasai fod wedi’u colli gan ŵr a welsai lawer o’r byd. Cyn ymsefydlu yng Nghalais roedd Elis wedi gweld rhyfel mewn sawl gwlad. Mae’r hanesydd Prys Morgan yn rhestru ei ymgyrchoedd: Venlo yn Gelderland yn 1511, Cadiz dan yr Arglwydd Darcy yr un flwyddyn, Fuenterrabía yn Navarra yn 1512, a Thérouanne a Tournai o 1513 hyd tua 1518.[[cite:g2a-hunter]]",
        "## Llyfr 1527",
        "Yn Llundain gwnaeth lyfr ei hun. Ysgrifennwyd ‘Llyfr Elis Gruffydd’ yn 1527, a llofnododd ef fel un o’r Gronant Uchaf yn Sir y Fflint, ‘yn Llundain ym mhlas Syr Robert Wingfield’. Mae ei farddoniaeth yn llenwi 104 o’i 266 o dudalennau mawr, gyda cherddi gan Ddafydd ap Gwilym, Iolo Goch, Guto’r Glyn a Lewys Glyn Cothi yn eu plith, ac mae’n cynnwys ach o Adda hyd Brutus, cronicl byr o’r pedwar brenin ar hugain mwyaf a Saith Doethion Rhufain y mae’n ymddangos i Elis ei hun ei throi i’r Gymraeg.[[cite:g2a-hunter]]",
        "## Capten yn arwain ei ddarllenwyr",
        "Ei gronicl, o bron i 2,500 o dudalennau mawr, yw’r gwaith naratif hiraf a ysgrifennwyd erioed yn Gymraeg. Galwai ei hun yn ddyn annysgedig, ac eto cymharai ei hun â chapten llong yn arwain ei ddarllenwyr i ddyfroedd dieithr. Tynnodd ar hanesion Cymraeg yr Oesoedd Canol, croniclau Saesneg printiedig a straeon ei ieuenctid, a gellir galw ei rannau olaf yn hunangofiant cyntaf y Gymraeg.[[cite:g2a-nation-elis]]",
        "Ysgrifennai fel hanesydd gofalus, gan ddyfynnu ‘fy awdur’ ac ‘fel y dengys yr awdur Sieffre’, a dyddiai ddigwyddiadau yn ôl oed y byd cyn neu wedi dyfodiad Crist.[[cite:g2a-hunter]] Yn ei fersiwn ef o hanes Taliesin, saif cored Gwyddno ar Gonwy ger y môr, a Nos Calan Gaeaf yw noson y ddalfa fawr.[[cite:g65-wcd-elffin]]",
        "## Adref i Sir y Fflint",
        "Yn 1552 anfonodd ei waith mawr adref. Mae ei eiriau olaf yn anfon y llyfr at Domas fab Tomas fab Siôn fab Gruffudd Fychan, ym Mhantyllongdy yng Ngwesbyr, ym mhlwyf Llanasa yn Nhegeingl.[[cite:g2a-hunter]] Felly rhoddodd milwr Calais, wedi oes dramor, ei gronicl yn ôl i’r plwyf lle cafodd ei eni, ac o Sir y Fflint daeth o’r diwedd i Lyfrgell Genedlaethol Cymru.[[cite:g2a-nation-elis]]",
    ],
)

# ---------------------------------------------------------------- Stinan
ADD["person:stinan"] = dict(
    en=[
        "## Ynys Dewi",
        "The island where Stinan lived and died has carried more than one name. The English name Ramsey is Norse: the Norse names of the islands off the south coast, Ramsey, Caldey, Grassholm and Gateholm, seem to mark a Viking trade route between Dublin and the Severn. In Cymraeg it is Ynys Dewi, St David’s island.[[cite:b3d-fj-norse]]",
        "That name binds the hermit’s island to the saint whose soul-friend he was. The Life records that Dewi gave Justinian land on the mainland for his disciples, and that the body Dewi carried from Porth Stinan lay at last in the same church where Dewi himself was later buried.[[cite:sp-stinan-lbs]]",
        "## The Chapel Above the Sound",
        "Capel Stinan was more than a place to pray for a safe crossing. The national record of Wales describes its ruins west of St Davids, above Ramsey Sound, with the lifeboat station below, and notes that in the Middle Ages it was a stopping place for pilgrims, whose offerings went to the cathedral. Banks found in 2002 may be what is left of two enclosures, one inside the other, around the chapel, and Saint Justinian’s Well lies about 40 metres to the south-east.[[cite:f31c-coflein-stinan]]",
        "## Llanstinan by the Cleddau",
        "Inland, his church of Llanstinan lies in the hundred of Dewisland, two and a half miles south of Fishguard, on the road from Haverfordwest. Samuel Lewis, writing in 1849, took its name for a shortened form of the saint’s, Justinian, to whom the church is dedicated. The parish is bounded on the north by Fishguard, from which the Western Cleddau divides it, and the river rises close by.[[cite:f31c-lewis-llanstinan]]",
        "Lewis found it a parish of rich crops of wheat, barley and oats, where woods grew in great luxuriance and a slate quarry gave work to two or three men.[[cite:f31c-lewis-llanstinan]] So the hermit from Brittany is remembered at both ends of Dewisland: on the cliffs facing his island, where the pilgrims prayed, and in a quiet parish by a river, far from the sea that he crossed for Christ.[[cite:f31c-lewis-llanstinan]]",
    ],
    cy=[
        "## Ynys Dewi",
        "Bu mwy nag un enw ar yr ynys lle bu Stinan fyw a marw. Enw Llychlynnaidd yw’r enw Saesneg Ramsey: ymddengys fod enwau Llychlynnaidd yr ynysoedd oddi ar yr arfordir deheuol, Ramsey, Caldey, Grassholm a Gateholm, yn nodi llwybr masnach y Llychlynwyr rhwng Dulyn a Hafren. Yn Gymraeg Ynys Dewi yw hi.[[cite:b3d-fj-norse]]",
        "Mae’r enw hwnnw’n clymu ynys y meudwy wrth y sant yr oedd yn beriglor iddo. Mae’r Fuchedd yn adrodd i Ddewi roi tir i Iestinian ar y tir mawr i’w ddisgyblion, ac i’r corff a gariodd Dewi o Borth Stinan orwedd yn y diwedd yn yr un eglwys lle claddwyd Dewi ei hun yn ddiweddarach.[[cite:sp-stinan-lbs]]",
        "## Y capel uwchben y Swnt",
        "Roedd Capel Stinan yn fwy na lle i weddïo am groesiad diogel. Mae cofnod cenedlaethol Cymru yn disgrifio’i adfeilion i’r gorllewin o Dyddewi, uwchben Swnt Dewi, a’r orsaf bad achub islaw, ac yn nodi ei fod yn yr Oesoedd Canol yn fan aros i bererinion, a âi eu rhoddion i’r eglwys gadeiriol. Gall cloddiau a gafwyd yn 2002 fod yn weddillion dau glostir, un o fewn y llall, o gwmpas y capel, a saif Ffynnon Stinan tua 40 metr i’r de-ddwyrain.[[cite:f31c-coflein-stinan]]",
        "## Llanstinan ger Cleddau",
        "Yn y berfeddwlad mae ei eglwys, Llanstinan, yng nghantref Pebidiog, ddwy filltir a hanner i’r de o Abergwaun, ar y ffordd o Hwlffordd. Credai Samuel Lewis, yn ysgrifennu yn 1849, mai ffurf fer ar enw’r sant, Iestinian, y cysegrwyd yr eglwys iddo, oedd ei henw. Ffin ogleddol y plwyf yw Abergwaun, a Chleddau Wen yn ei wahanu oddi wrthi, ac mae’r afon yn tarddu gerllaw.[[cite:f31c-lewis-llanstinan]]",
        "Cafodd Lewis yno blwyf o gnydau cyfoethog o wenith, haidd a cheirch, lle tyfai coed yn doreithiog a lle rhoddai chwarel lechi waith i ddau neu dri.[[cite:f31c-lewis-llanstinan]] Felly cofir y meudwy o Lydaw ym mhen draw Pebidiog bob ochr: ar y clogwyni sy’n wynebu ei ynys, lle gweddïai’r pererinion, ac mewn plwyf tawel ger afon, ymhell o’r môr a groesodd er mwyn Crist.[[cite:f31c-lewis-llanstinan]]",
    ],
)

# ---------------------------------------------------------------- Dryslwyn, 1287
ADD["battle:dryslwyn1287"] = dict(
    en=[
        "## The Three Castles of the Tywi",
        "The castle Rhys held so stoutly was one of a family of Welsh strongholds. The historian J. E. Morris wrote that the group of three, Dryslwyn, Dinefwr and Carreg Cennen, ‘must have been designed by one man, or by the members of one family’. Dryslwyn and Dinefwr look at each other four miles apart, each on its steep hill on the north bank of the Tywi, and Carreg Cennen signals across to both from five miles south-east of Dinefwr.[[cite:dn-morris-three]]",
        "The siege cost the king’s men dearly. Among those who died before Dryslwyn in August 1287 was Sir John de Bonvillars, a Savoyard knight of the king’s household and constable of Harlech, and his wife Agnes took on his duties at Harlech until 1290.[[cite:ha-tay-bonv]]",
        "## The Borough on the Hill",
        "Below the castle, on the lower summit, stood a town. Roman finds from the hill hint at a far older settlement. The walled borough had two gates, and by the middle of the 1300s there were thirty-four burgages inside its walls and fourteen more outside, in Briggestrete. It was abandoned by the 1600s, and its streets now lie under the grass of the hill.[[cite:t3e-coflein-dryslwyn]]",
        "## Owain Glyndŵr at Dryslwyn",
        "More than a century after the siege, Dryslwyn welcomed another Welsh leader. On Wednesday 4 July 1403, when all Carmarthenshire, Kidwelly, Carnwyllion and Is Cennen had joined Owain Glyndŵr, he slept that night in Dryslwyn castle, and on the Friday Carmarthen was taken.[[cite:b3h-wylie-1403]] Cadw records that Owain took the castle in 1403 and held it for some three years, so that the walls of Rhys Gryg’s line served a prince of Wales once more.[[cite:g19-cadw-dryslwyn]]",
        "## The Castle Today",
        "The castle has since been dug by archaeologists and its remains made safe for visitors.[[cite:e5-coflein-dryslwyn]] Its ruins still crown the hill above the Tywi where Rhys Gryg built it, where Maredudd ap Rhys died on 27 July 1271, and where his son Rhys ap Maredudd made the stand that kept the name of Dryslwyn alive.[[cite:t3e-lloyd-dryslwyn-1271]]",
    ],
    cy=[
        "## Tri chastell Tywi",
        "Roedd y castell a ddaliodd Rhys mor gadarn yn un o deulu o gadarnleoedd Cymreig. Ysgrifennodd yr hanesydd J. E. Morris fod y grŵp o dri, Dryslwyn, Dinefwr a Charreg Cennen, ‘must have been designed by one man, or by the members of one family’. Mae Dryslwyn a Dinefwr yn edrych ar ei gilydd bedair milltir ar wahân, pob un ar ei fryn serth ar lan ogleddol Tywi, ac mae Carreg Cennen yn galw ar draws at y ddau o bum milltir i’r de-ddwyrain o Ddinefwr.[[cite:dn-morris-three]]",
        "Costiodd y gwarchae’n ddrud i wŷr y brenin. Ymhlith y rhai a fu farw o flaen Dryslwyn ym mis Awst 1287 roedd Syr John de Bonvillars, marchog o Safwy yn nheulu’r brenin a chwnstabl Harlech, ac ymgymerodd ei wraig Agnes â’i ddyletswyddau yn Harlech hyd 1290.[[cite:ha-tay-bonv]]",
        "## Y fwrdeistref ar y bryn",
        "Islaw’r castell, ar y copa isaf, safai tref. Mae darganfyddiadau Rhufeinig o’r bryn yn awgrymu anheddiad llawer hŷn. Roedd gan y fwrdeistref furiog ddau borth, ac erbyn canol y 1300au roedd pedair bwrdais ar ddeg ar hugain o fewn ei muriau a phedair ar ddeg arall y tu allan, yn Briggestrete. Fe’i gadawyd yn wag erbyn y 1600au, a gorwedd ei strydoedd bellach dan laswellt y bryn.[[cite:t3e-coflein-dryslwyn]]",
        "## Owain Glyndŵr yn Nryslwyn",
        "Dros ganrif wedi’r gwarchae, croesawodd Dryslwyn arweinydd Cymreig arall. Ddydd Mercher 4 Gorffennaf 1403, pan oedd holl Sir Gaerfyrddin, Cydweli, Carnwyllion ac Is Cennen wedi ymuno ag Owain Glyndŵr, cysgodd y noson honno yng nghastell Dryslwyn, ac ar y dydd Gwener cipiwyd Caerfyrddin.[[cite:b3h-wylie-1403]] Mae Cadw’n cofnodi i Owain gipio’r castell yn 1403 a’i ddal am ryw dair blynedd, fel bod muriau llinach Rhys Gryg yn gwasanaethu tywysog Cymru unwaith eto.[[cite:g19-cadw-dryslwyn]]",
        "## Y castell heddiw",
        "Bu archaeolegwyr yn cloddio’r castell ers hynny, a gwnaed ei weddillion yn ddiogel i ymwelwyr.[[cite:e5-coflein-dryslwyn]] Mae ei adfeilion yn dal i goroni’r bryn uwchben Tywi lle’i codwyd gan Rys Gryg, lle bu farw Maredudd ap Rhys ar 27 Gorffennaf 1271, a lle gwnaeth ei fab Rhys ap Maredudd y safiad a gadwodd enw Dryslwyn yn fyw.[[cite:t3e-lloyd-dryslwyn-1271]]",
    ],
)

# ---------------------------------------------------------------- Gildas writes
ADD["event:Gildas writes"] = dict(
    en=[
        "## Britain in Gildas’s Eyes",
        "The monks of Rhuys kept his body, but his book kept his voice, and before he rebuked the kings he described the island. Britain, he wrote, ‘is eight hundred miles long and two hundred broad’, ‘famous for eight and twenty cities’, with ‘two noble rivers, the Thames and the Severn’. He held that the island, stiff with cold and far from the visible sun, received the light of Christ in the last years of Tiberius Caesar.[[cite:gildas-8]]",
        "## The Martyrs of the City of Legions",
        "Gildas also kept the memory of the first martyrs of Wales. In the great persecution, he wrote, God lit ‘the brilliant lamps of holy martyrs’, among them St Alban of Verulam, and Aaron and Julius, citizens of the City of Legions, that is Caerleon.[[cite:ro-gildas-10]]",
        "## Maximus and the Men Who Sailed",
        "He wrote too of Maximus, Macsen Wledig, who was raised up as emperor in Britain. Hugh Williams notes from the old chroniclers that Maximus reached Rome early in 388 and was put to death near Aquileia on 28 August that year.[[cite:fin4-gildas-maximus]] Gildas tells of the men who went with him and never returned, and of the Britons who sailed beyond the seas.[[cite:gildas-giles]]",
        "## Gildas Among the Saints",
        "Gildas was remembered across the Irish Sea as a teacher. The Catalogue of the Saints of Ireland, of about 730, says that the Irish saints received a way of celebrating Mass ‘from holy men of Britain, to wit, from St. David and St. Gildas and St. Docus’.[[cite:te2711t-we-intro]] In Wales his son Gwenog is recorded as the founder of the church of Llanwenog.[[cite:b3c-morgan-llanwenog]] At Llancarfan Gildas made a copy of the Gospels that was still kept there about 1150, covered all over with gold and silver.[[cite:t3e-lbs-cadoc-llancarfan]]",
        "So the monk who wrote On the Ruin of Britain left behind him not ruin but learning, in the churches and schools of Wales, Ireland and Brittany, and the one history of his age written by a Briton who lived through it.[[cite:te2711t-we-intro]]",
    ],
    cy=[
        "## Prydain yng ngolwg Gildas",
        "Mynaich Rhuys a gadwodd ei gorff, ond ei lyfr a gadwodd ei lais, a chyn ceryddu’r brenhinoedd disgrifiodd yr ynys. Mae Prydain, meddai, yn wyth can milltir o hyd a dau gant o led, yn enwog am wyth ddinas ar hugain, ac mae ganddi ddwy afon fonheddig, Tafwys a Hafren. Daliai i’r ynys, a oedd yn fferru gan oerfel ac ymhell o’r haul gweladwy, dderbyn goleuni Crist ym mlynyddoedd olaf Tiberius Cesar.[[cite:gildas-8]]",
        "## Merthyron Dinas y Llengoedd",
        "Cadwodd Gildas hefyd gof am ferthyron cyntaf Cymru. Yn yr erledigaeth fawr, meddai, cyneuodd Duw lampau disglair merthyron sanctaidd, yn eu plith Sant Alban o Verulam, ac Aaron a Julius, dinasyddion Dinas y Llengoedd, sef Caerllion.[[cite:ro-gildas-10]]",
        "## Macsen a’r gwŷr a hwyliodd",
        "Ysgrifennodd hefyd am Facsen Wledig, a godwyd yn ymerawdwr ym Mhrydain. Mae Hugh Williams yn nodi o’r hen groniclwyr i Facsen gyrraedd Rhufain yn gynnar yn 388 a chael ei roi i farwolaeth ger Aquileia ar 28 Awst y flwyddyn honno.[[cite:fin4-gildas-maximus]] Mae Gildas yn sôn am y gwŷr a aeth gydag ef ac na ddychwelodd byth, ac am y Brythoniaid a hwyliodd dros y moroedd.[[cite:gildas-giles]]",
        "## Gildas ymhlith y saint",
        "Cofid Gildas dros Fôr Iwerddon fel athro. Mae Catalog Saint Iwerddon, o tua 730, yn dweud i saint Iwerddon dderbyn dull o ddathlu’r Offeren gan wŷr sanctaidd Prydain, sef gan Sant Dewi, Sant Gildas a Sant Docus.[[cite:te2711t-we-intro]] Yng Nghymru cofnodir ei fab Gwenog yn sylfaenydd eglwys Llanwenog.[[cite:b3c-morgan-llanwenog]] Yn Llancarfan gwnaeth Gildas gopi o’r Efengylau a gedwid yno o hyd tua 1150, wedi’i orchuddio drosto ag aur ac arian.[[cite:t3e-lbs-cadoc-llancarfan]]",
        "Felly gadawodd y mynach a ysgrifennodd Ddinistr Prydain ar ei ôl nid dinistr ond dysg, yn eglwysi ac ysgolion Cymru, Iwerddon a Llydaw, a’r unig hanes o’i oes a ysgrifennwyd gan Frython a fu fyw drwyddi.[[cite:te2711t-we-intro]]",
    ],
)

# ---------------------------------------------------------------- Hywel goes to Rome
ADD["event:Hywel goes to Rome"] = dict(
    en=[
        "## The Lent at Tŷ Gwyn",
        "What Hywel saw abroad bore fruit at home. The Dictionary of Welsh Biography says that after his pilgrimage to Rome in 928 the legal customs of Wales were set in order, probably about 945 at Whitland, Tŷ Gwyn ar Daf, in work credited to Blegywryd and his fellows.[[cite:k3-hywel-dwb]] The prologue to the lawbooks tells how Hywel called men from every cantref to Tŷ Gwyn ar Daf to set the law in order.[[cite:laws-jenkins]]",
        "Samuel Lewis, writing in 1849, placed the white house on the Taf in the parish of Llangan, and told how the king stayed there with his whole court through Lent, in prayer, to ask for divine wisdom on their counsels. Of the house itself, which he took to be chiefly a hunting seat, no trace could be seen in his day.[[cite:f31c-lewis-llangan]]",
        "## The Court in the Laws",
        "The laws show the court Hywel knew. They name twenty-four officers and their places in the hall: the edling facing the king across the fire, the judge of the court by the pillar, the priest of the household and the pencerdd beside them, and the penteulu with the household troop at the far end.[[cite:ct-laws]] The household bard sat near the penteulu at the three chief feasts, and before battle he was to sing ‘Unbeniaeth Prydain’, the monarchy of Britain.[[cite:stv-laws]]",
        "## Chief and Glory of All the Britons",
        "After Idwal Foel died in 942, Hywel held most of Wales.[[cite:k3-hywel-dwb]] At his death Brut y Tywysogion called him ‘Howel the Good, son of king Cadell, chief and glory of all the Britons’.[[cite:ki-brut-early]]",
        "At Whitland today the Hywel Dda Centre has the Prologue to the lawbooks etched into its front windows, and keeps a facsimile of the fourteenth-century ‘Boston Manuscript’ of the laws, which came home to Wales after two centuries in America.[[cite:bk3-hywelcentre]] So the pilgrim king who walked the long road to Rome is remembered above all as the lawgiver of Wales.[[cite:k3-hywel-dwb]]",
    ],
    cy=[
        "## Y Grawys yn Nhŷ Gwyn",
        "Dygodd yr hyn a welodd Hywel dramor ffrwyth gartref. Dywed y Bywgraffiadur Cymreig i arferion cyfreithiol Cymru gael eu trefnu wedi ei bererindod i Rufain yn 928, yn Hendy-gwyn, Tŷ Gwyn ar Daf, tua 945 mae’n debyg, mewn gwaith a briodolir i Flegywryd a’i gymdeithion.[[cite:k3-hywel-dwb]] Mae rhagymadrodd y llyfrau cyfraith yn adrodd i Hywel alw gwŷr o bob cantref i Dŷ Gwyn ar Daf i roi trefn ar y gyfraith.[[cite:laws-jenkins]]",
        "Gosododd Samuel Lewis, yn ysgrifennu yn 1849, y tŷ gwyn ar Daf ym mhlwyf Llangan, ac adroddodd i’r brenin aros yno gyda’i holl lys drwy’r Grawys, mewn gweddi, i ofyn am ddoethineb ddwyfol ar eu cynghorion. O’r tŷ ei hun, a gymerai ef yn bennaf yn dŷ hela, nid oedd ôl i’w weld yn ei ddydd.[[cite:f31c-lewis-llangan]]",
        "## Y llys yn y cyfreithiau",
        "Mae’r cyfreithiau’n dangos y llys a adwaenai Hywel. Enwant bedwar swyddog ar hugain a’u lleoedd yn y neuadd: yr edling yn wynebu’r brenin dros y tân, ynad llys wrth y golofn, offeiriad teulu a’r pencerdd wrth eu hochr, a’r penteulu gyda gosgordd y teulu yn y pen pellaf.[[cite:ct-laws]] Eisteddai bardd teulu ger y penteulu ar y tair prif ŵyl, a chyn brwydr roedd i ganu ‘Unbeniaeth Prydain’.[[cite:stv-laws]]",
        "## Pen a moliant y Brytaniaid oll",
        "Wedi marw Idwal Foel yn 942, daliai Hywel y rhan fwyaf o Gymru.[[cite:k3-hywel-dwb]] Adeg ei farw galwodd Brut y Tywysogion ef yn ben a moliant yr holl Frytaniaid.[[cite:ki-brut-early]]",
        "Yn Hendy-gwyn heddiw mae gan Ganolfan Hywel Dda Ragymadrodd y llyfrau cyfraith wedi’i ysgythru ar ei ffenestri blaen, ac mae’n cadw copi o ‘Lawysgrif Boston’ o’r bedwaredd ganrif ar ddeg, a ddaeth adref i Gymru wedi dwy ganrif yn America.[[cite:bk3-hywelcentre]] Felly cofir y brenin pererin a gerddodd y ffordd hir i Rufain yn fwy na dim fel deddfwr Cymru.[[cite:k3-hywel-dwb]]",
    ],
)

# ---------------------------------------------------------------- Gutun Owain
ADD["person:gutun-owain"] = dict(
    en=[
        "## The Records of Strata Florida",
        "Gutun’s years among the White Monks, at Basingwerk and at Valle Crucis, gave him a deep knowledge of the oldest chronicles of Wales. He is the authority for the account that Caradog of Llancarfan ended his chronicle in 1156, and that afterwards the acts of the princes were set down year by year at Strata Florida and at Conwy, the two records being compared about every third year by the bards of the two abbeys.[[cite:ai-brut]]",
        "The editor of the chronicle for the Rolls Series called him historian and herald bard to the abbeys of Basingwerk and Strata Florida, and noted that Henry VII named him in the commission on the pedigree of his grandfather, Owain Tudur.[[cite:bk3b-ithel-preface]]",
        "## Madog and the Ten Ships",
        "Later writers turned to Gutun’s notes for the voyage of Madog ab Owain Gwynedd. The account in Hakluyt, printed again by John Williams in 1791, says that in the year 1170 Madog went back to the land he had found with ten sails, ‘as I find noted by Guttun Owen’.[[cite:rd-jw1791]]",
        "## The Englyn of Drudwas",
        "His pages also kept old verses that might otherwise have been lost. An englyn on Drudwas son of Tryffin, slain by the birds of Llwch Gwin, is found in manuscripts of the seventeenth century, but Gutun Owain had given its first stanza earlier, in a slightly different form.[[cite:td2711t-wcd]] Peniarth MS 27, of the late fifteenth century, which keeps the gnomic poems called the Bidiau, may be in Gutun’s hand too.[[cite:g2a-jackson]]",
        "## A Book From Troy to the Princes",
        "The Black Book of Basingwerk, the National Library tells, was copied at Valle Crucis, and pages 89 to 308 are in Gutun’s own hand, with his continuation of the chronicle running to 1461. It holds Ystoria Dared, Brut y Brenhinedd, Brenhinedd y Saesson and Brut y Tywysogion.[[cite:nlw-basingwerk]] So in one book of his making, the whole story of the Britons, from the fall of Troy to the princes of Wales, came down to the age of Henry Tudor.[[cite:nlw-basingwerk]]",
    ],
    cy=[
        "## Cofnodion Ystrad Fflur",
        "Rhoddodd blynyddoedd Gutun ymhlith y Mynaich Gwyn, yn Ninas Basing ac yng Nglyn y Groes, wybodaeth ddofn iddo o groniclau hynaf Cymru. Ef yw’r awdurdod dros yr hanes i Garadog o Lancarfan orffen ei gronicl yn 1156, ac i weithredoedd y tywysogion wedyn gael eu cofnodi flwyddyn wrth flwyddyn yn Ystrad Fflur ac yng Nghonwy, a’r ddau gofnod yn cael eu cymharu tua phob trydedd flwyddyn gan feirdd y ddau abaty.[[cite:ai-brut]]",
        "Galwodd golygydd y cronicl i’r Rolls Series ef yn hanesydd a bardd herodr i abatai Dinas Basing ac Ystrad Fflur, a nododd i Harri VII ei enwi yn y comisiwn ar ach ei daid, Owain Tudur.[[cite:bk3b-ithel-preface]]",
        "## Madog a’r deg llong",
        "Trodd awduron diweddarach at nodiadau Gutun am fordaith Madog ab Owain Gwynedd. Dywed yr hanes yn Hakluyt, a argraffwyd eto gan John Williams yn 1791, i Fadog fynd yn ôl yn y flwyddyn 1170 i’r wlad a gafodd â deg hwyl, ‘as I find noted by Guttun Owen’.[[cite:rd-jw1791]]",
        "## Englyn Drudwas",
        "Cadwodd ei dudalennau hefyd hen benillion a allasai fod wedi’u colli. Ceir englyn am Ddrudwas fab Tryffin, a laddwyd gan adar Llwch Gwin, mewn llawysgrifau o’r ail ganrif ar bymtheg, ond roedd Gutun Owain wedi rhoi ei bennill cyntaf yn gynharach, ar ffurf ychydig yn wahanol.[[cite:td2711t-wcd]] Efallai fod Llawysgrif Peniarth 27, o ddiwedd y bymthegfed ganrif, sy’n cadw’r cerddi gwirebol a elwir y Bidiau, yn llaw Gutun hefyd.[[cite:g2a-jackson]]",
        "## Llyfr o Droea hyd y tywysogion",
        "Copïwyd Llyfr Du Basing, medd y Llyfrgell Genedlaethol, yng Nglyn y Groes, ac mae tudalennau 89 hyd 308 yn llaw Gutun ei hun, a’i barhad o’r cronicl yn rhedeg hyd 1461. Mae’n cynnwys Ystoria Dared, Brut y Brenhinedd, Brenhinedd y Saesson a Brut y Tywysogion.[[cite:nlw-basingwerk]] Felly mewn un llyfr o’i waith daeth holl hanes y Brythoniaid, o gwymp Troea hyd dywysogion Cymru, i lawr hyd oes Harri Tudur.[[cite:nlw-basingwerk]]",
    ],
)

# ---------------------------------------------------------------- Canna
ADD["person:canna"] = dict(
    en=[
        "## Mother and Son by the Ewenny",
        "In Glamorgan her church still lies where her story places it, beside her son’s. Samuel Lewis, in 1849, found the parish of Llangan, or Llan-Ganna, three and a half miles west-north-west of Cowbridge, separated on the north by the river Ewenny from Coychurch, and on the north-east by a stream called the Canna from St Mary Hill. Its church, a small neat building, was dedicated to St Canna, the mother of St Crallo, the founder of Coychurch.[[cite:f31c-lewis-llangan]]",
        "The parish had other riches. Its limestone was worked, and lead ore was once mined in it; the valuable mine of Tewgoed, worked out by Lewis’s day, lay on a vein called, from its colour, ‘the red vein’.[[cite:f31c-lewis-llangan]]",
        "## The Crosses of Llangan",
        "In the churchyard is the stone head of a cross, carved like the crosses at Coychurch and Llanilltud Fawr, and in Lewis’s day it was believed to have been raised by Samson, the pupil and successor of Illtud, in honour of his master. In front of the church stands a fine cross on four steps, its head carved with the Nativity, the Baptism, the Transfiguration, the Crucifixion, the Resurrection and the Ascension of Christ. It came safely through the time of Cromwell, when such crosses were commonly destroyed.[[cite:f31c-lewis-llangan]]",
        "## Llangan and the White House on the Taf",
        "Her church in the west stands on famous ground. In the parish of Llangan in Carmarthenshire, on the banks of the Taf, stood Tŷ Gwyn ar Daf, the white house on the Taf, where Hywel Dda gathered his great council to set the laws of Wales in order. The abbey of Whitland grew up near the site, and in 1837, when a farmyard pond on part of the abbey site was drained, the bases of clustered pillars of the abbey church came to light.[[cite:f31c-lewis-llangan]]",
        "The church of St Canna there was built anew in 1820, with a nave and a chancel.[[cite:f31c-lewis-llangan]] So the daughter of Brittany who came over with Cadfan gave her name to the parish where the laws of Hywel were made, to a quiet church beside her son’s in the Vale, and to the streets of Cardiff from Treganna to Pontcanna.[[cite:f31c-lewis-llangan]]",
    ],
    cy=[
        "## Mam a mab ger Ewenni",
        "Ym Morgannwg mae ei heglwys yn dal lle mae ei hanes yn ei gosod, wrth ochr eglwys ei mab. Cafodd Samuel Lewis, yn 1849, blwyf Llangan, neu Langanna, dair milltir a hanner i’r gorllewin-ogledd-orllewin o’r Bont-faen, wedi’i wahanu ar y gogledd gan afon Ewenni oddi wrth Langrallo, ac ar y gogledd-ddwyrain gan nant o’r enw Canna oddi wrth Lanfair-y-mynydd. Roedd ei eglwys, adeilad bach twt, wedi’i chysegru i Santes Canna, mam Sant Crallo, sylfaenydd Llangrallo.[[cite:f31c-lewis-llangan]]",
        "Roedd gan y plwyf gyfoeth arall. Gweithid ei galchfaen, a buwyd yn cloddio mwyn plwm ynddo; gorweddai gwaith gwerthfawr Tewgoed, a oedd wedi darfod erbyn dydd Lewis, ar wythïen a elwid, o’i lliw, ‘y wythïen goch’.[[cite:f31c-lewis-llangan]]",
        "## Croesau Llangan",
        "Yn y fynwent mae pen croes garreg, wedi’i cherfio fel croesau Llangrallo a Llanilltud Fawr, a chredid yn nydd Lewis mai Samson, disgybl ac olynydd Illtud, a’i cododd er anrhydedd i’w athro. O flaen yr eglwys saif croes hardd ar bedwar gris, a’i phen wedi’i gerfio â Geni, Bedydd, Gweddnewidiad, Croeshoeliad, Atgyfodiad ac Esgyniad Crist. Daeth yn ddiogel drwy oes Cromwell, pan ddinistrid croesau o’r fath yn gyffredin.[[cite:f31c-lewis-llangan]]",
        "## Llangan a’r Tŷ Gwyn ar Daf",
        "Saif ei heglwys yn y gorllewin ar dir enwog. Ym mhlwyf Llangan yn Sir Gaerfyrddin, ar lan Taf, safai Tŷ Gwyn ar Daf, lle casglodd Hywel Dda ei gyngor mawr i roi trefn ar gyfreithiau Cymru. Tyfodd abaty Hendy-gwyn ger y safle, ac yn 1837, pan sychwyd pwll mewn buarth ar ran o safle’r abaty, daeth bonion colofnau clwm eglwys yr abaty i’r golwg.[[cite:f31c-lewis-llangan]]",
        "Codwyd eglwys Santes Canna yno o’r newydd yn 1820, gyda chorff a changell.[[cite:f31c-lewis-llangan]] Felly rhoddodd y ferch o Lydaw a ddaeth drosodd gyda Chadfan ei henw i’r plwyf lle gwnaed cyfreithiau Hywel, i eglwys dawel wrth ochr eglwys ei mab yn y Fro, ac i strydoedd Caerdydd o Dreganna i Bontcanna.[[cite:f31c-lewis-llangan]]",
    ],
)

# ---------------------------------------------------------------- Efnysien
ADD["person:efnysien"] = dict(
    en=[
        "## The Wedding at Aberffraw",
        "The trouble that Efnysien made, and at last mended, began at a feast held under the open sky. Branwen was given to Matholwch at Aberffraw, and ‘they were not within a house, but under tents. No house could ever contain Bendigeid Vran.’[[cite:g11-guest-branwen]] When Efnysien had maimed the Irish horses, Bendigeidfran paid for them with horses and then with colts, so that the commote was called Talebolion, and he added a cauldron in which a slain man was made whole by the next day, though he could not speak.[[cite:lg5-branwen]]",
        "## Where the Cauldron Came From",
        "So the cauldron that Efnysien would one day break was first given as a payment of peace for his own deed. It had come from Ireland in the first place, from Llasar Llaes Gyfnewid and his wife Cymidei Cymeinfoll, who escaped from the Iron House there.[[cite:lg5-branwen]]",
        "## The Seven Who Came Home",
        "Efnysien’s sacrifice won the men of Britain what victory there was, but few came home. The seven who escaped were Pryderi, Manawydan, Glifieu son of Taran, Taliesin, Ynawg, Gruddieu son of Muriel and Heilyn son of Gwyn Hen.[[cite:lg5-branwen]] At Aber Alaw Branwen cried, ‘woe is me that I was ever born; two islands have been destroyed because of me!’, and there her heart broke.[[cite:g11-guest-branwen]]",
        "By the river Alaw in Môn a Bronze Age round barrow is called Bedd Branwen. When a burial urn was found there in 1813, some clergymen likened the place to her grave in the Mabinogion, and digging in 1967 found eight more urns.[[cite:lg-beddbranwen-coflein]]",
        "## The Oldest Pages",
        "Efnysien’s deeds were copied long before the White Book of Rhydderch was made. The earliest fragments of Branwen are in Peniarth MS 6, of the second half of the thirteenth century.[[cite:nlw-pen6]] The fragment has old spellings such as stryw, ‘ruse’, once taken as a sign that the Four Branches go back before the Normans, though scholars now say such spellings may not settle the date on their own.[[cite:g11-parker-branwen]] In every copy the stormy brother of Branwen ends as he does at the breaking of the cauldron, giving his own heart for the men of the Island of the Mighty.[[cite:lg5-branwen]]",
    ],
    cy=[
        "## Y briodas yn Aberffraw",
        "Dechreuodd yr helynt a wnaeth Efnysien, ac a unionodd yn y diwedd, mewn gwledd dan yr awyr agored. Rhoddwyd Branwen i Fatholwch yn Aberffraw, ac nid mewn tŷ yr oeddynt ond mewn pebyll, gan na allai’r un tŷ erioed gynnwys Bendigeidfran.[[cite:g11-guest-branwen]] Wedi i Efnysien anafu’r meirch Gwyddelig, talodd Bendigeidfran amdanynt â meirch ac yna ag ebolion, fel y galwyd y cwmwd yn Dalebolion, ac ychwanegodd bair y deuai gŵr a laddwyd ohono’n holliach erbyn trannoeth, er na allai siarad.[[cite:lg5-branwen]]",
        "## O ble daeth y pair",
        "Felly rhoddwyd y pair a dorrai Efnysien ryw ddydd yn gyntaf yn iawndal heddwch am ei weithred ei hun. O Iwerddon y daethai’n wreiddiol, gan Lasar Llaes Gyfnewid a’i wraig Cymidei Cymeinfoll, a ddihangodd o’r Tŷ Haearn yno.[[cite:lg5-branwen]]",
        "## Y saith a ddaeth adref",
        "Enillodd aberth Efnysien i wŷr Prydain y fuddugoliaeth a gafwyd, ond ychydig a ddaeth adref. Y saith a ddihangodd oedd Pryderi, Manawydan, Glifieu fab Taran, Taliesin, Ynawg, Gruddieu fab Muriel a Heilyn fab Gwyn Hen.[[cite:lg5-branwen]] Yn Aber Alaw llefodd Branwen mai gwae hi o’i geni, gan fod dwy ynys wedi’u difetha o’i hachos, ac yno torrodd ei chalon.[[cite:g11-guest-branwen]]",
        "Ger afon Alaw ym Môn gelwir crug crwn o Oes yr Efydd yn Fedd Branwen. Pan gafwyd wrn claddu yno yn 1813, cymharodd rhai clerigwyr y lle â’i bedd yn y Mabinogion, a chafodd cloddio yn 1967 wyth wrn arall.[[cite:lg-beddbranwen-coflein]]",
        "## Y tudalennau hynaf",
        "Copïwyd gweithredoedd Efnysien ymhell cyn gwneud Llyfr Gwyn Rhydderch. Mae’r darnau cynharaf o Franwen yn Llawysgrif Peniarth 6, o ail hanner y drydedd ganrif ar ddeg.[[cite:nlw-pen6]] Mae gan y darn hen sillafiadau fel stryw, ‘ystryw’, a gymerid unwaith yn arwydd fod y Pedair Cainc yn hŷn na’r Normaniaid, er bod ysgolheigion yn dweud bellach na all sillafiadau o’r fath setlo’r dyddiad ar eu pen eu hunain.[[cite:g11-parker-branwen]] Ym mhob copi mae brawd tymhestlog Branwen yn gorffen fel y gwna wrth dorri’r pair, yn rhoi ei galon ei hun dros wŷr Ynys y Cedyrn.[[cite:lg5-branwen]]",
    ],
)
