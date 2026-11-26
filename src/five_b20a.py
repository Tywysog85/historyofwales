"""Five-minute top-ups, batch b20a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)",
         "Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)")
LLOYD = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, 1911",
         "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, 1911")
LBS = ("S. Baring-Gould and J. Fisher, The Lives of the British Saints, 1907–1913",
       "S. Baring-Gould a J. Fisher, The Lives of the British Saints, 1907–1913")
WCD = ("P. C. Bartrum, A Welsh Classical Dictionary, National Library of Wales, 1993",
       "P. C. Bartrum, A Welsh Classical Dictionary, Llyfrgell Genedlaethol Cymru, 1993")

# ================================================================ people/edeyrn
_c("f20a-lewis-llanedarn", ("Lewis 1849", "Lewis 1849"), "Llanedarn (Llan-Edeyrn)", LEWIS,
   ("Llanedarn, a parish in the hundred of Kibbor, Glamorgan, on the banks of the Romney, 4 miles from Cardiff, with 354 "
    "people; about 2,550 acres, arable and pasture, low ground rising on the north into a wooded ridge, with views of Llandaf "
    "cathedral to the west and Cardiff and the Bristol Channel to the south; the living united to St Mellon’s, the "
    "impropriation vested in the Chapter of Llandaf; the church, a small simple structure, dedicated to St Edeyrn, ‘who, it "
    "is stated, established a Christian society here, amounting in number to 300 persons’.",
    "Llanedarn, plwyf yng nghwmwd Cibwyr, Morgannwg, ar lan afon Rhymni, 4 milltir o Gaerdydd, gyda 354 o bobl; tua 2,550 "
    "erw o dir âr a phorfa, tir isel yn codi i’r gogledd yn grib goediog, gyda golwg ar eglwys gadeiriol Llandaf i’r "
    "gorllewin a Chaerdydd a Môr Hafren i’r de; y fywoliaeth ynghlwm wrth Lanfihangel Llaneirwg, a’r degwm gan Gabidwl "
    "Llandaf; yr eglwys, adeilad bach syml, wedi’i chysegru i Sant Edeyrn, a sefydlodd yno, meddir, gymdeithas Gristnogol o "
    "300 o bobl."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp1-14")
_c("f20a-lbs-edeyrn", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. II, pp. 407–410: S. Edeyrn (Faustus, Germanus, Lobineau, Roscarrock)", LBS,
   ("It has been assumed that the Faustus of Nennius and Edeyrn are the same, but it is impossible to fit Faustus, Bishop of "
    "Riez, with Edeyrn; Nennius seems to have thought Riez was a river, which he calls Renis; Faustus was elected abbot of "
    "Lérins in 434 and was born at least as early as 400; the Germanus who contended with Gwrtheyrn was not the Bishop of "
    "Auxerre, who died in 448, but Germanus the Armorican, who died Bishop of Man in 474, the contest about 462–3; Edeyrn may "
    "be admitted as son of Gwrtheyrn, taken up by Germanus and given a clerical education, founding a church on the Rumney "
    "and dying about 522; in Brittany he is never represented as a bishop, which goes far to show he was not identified "
    "with Faustus; Lobineau conjectured that he was Eternus, Bishop of Domnachmor in Ireland, a contemporary of St Patrick, "
    "on the similarity of the name and nothing else; Nicolas Roscarrock gives him on 11 November but calls him a son of Caw "
    "and puts his church in Anglesey, meaning Bodedern, a foundation of Edern ab Beli; there was no son of Caw of that name.",
    "Tybiwyd mai’r un oedd Faustus Nennius ac Edeyrn, ond ni ellir cysoni Faustus, esgob Riez, ag Edeyrn; ymddengys i "
    "Nennius dybio mai afon oedd Riez, a’i galw’n Renis; etholwyd Faustus yn abad Lérins yn 434, a ganed ef erbyn 400 fan "
    "bellaf; nid esgob Auxerre (bu farw 448) oedd y Garmon a ddaeth wyneb yn wyneb â Gwrtheyrn ond Garmon o Lydaw, a fu "
    "farw’n esgob Manaw yn 474, tua 462–3; gellir derbyn mai mab Gwrtheyrn oedd Edeyrn, a gymerwyd gan Garmon a’i addysgu’n "
    "glerigwr, a sefydlodd eglwys ar Rymni a bu farw tua 522; yn Llydaw ni ddangosir ef byth yn esgob, arwydd na "
    "uniaethwyd ef â Faustus; tybiodd Lobineau mai Eternus, esgob Domnachmor yn Iwerddon yn oes Padrig, ydoedd, ar sail "
    "tebygrwydd yr enw yn unig; rhydd Nicolas Roscarrock ef ar 11 Tachwedd ond geilw ef yn fab i Gaw a rhoi ei eglwys ym Môn, "
    "gan olygu Bodedern, sefydliad Edern ab Beli; nid oedd mab i Gaw o’r enw hwnnw."),
   "https://archive.org/details/livesofbritishsa02bariuoft")

ADD["person:edeyrn"] = dict(
    en=[
        "## The Parish on the Rhymni",
        "Far from the forests of Brittany, his first church still stands where the old tradition placed it. Samuel Lewis, "
        "describing the parish in 1849, called it Llanedarn, or Llan-Edeyrn, in the hundred of Cibwyr in Glamorgan, on the "
        "banks of the Rhymni about four miles from Cardiff. It then had 354 people.[[cite:f20a-lewis-llanedarn]]",
        "The parish covered about 2,550 acres of field and pasture. The land lay low by the river but rose on the north into "
        "a wooded ridge, and from there a traveller could see the cathedral of Llandaf to the west, and Cardiff and the "
        "Bristol Channel to the south.[[cite:f20a-lewis-llanedarn]]",
        "Lewis found the church a small, simple building, dedicated to Saint Edeyrn, who, he wrote, was said to have set up a "
        "Christian community there of three hundred people. So the memory of the cor had come down to the nineteenth "
        "century in the parish itself. The living was joined to that of St Mellons, across the river in Monmouthshire, and "
        "the Chapter of Llandaf held its tithes.[[cite:f20a-lewis-llanedarn]]",
        "## Edeyrn and Faustus",
        "The son of Gwrtheyrn whom Garmon taught has a Latin name in the Historia Brittonum, Faustus, and some writers made "
        "him the same man as Faustus, the famous bishop of Riez in Provence. Baring-Gould and Fisher, who wrote the Lives of "
        "the British Saints, showed that the dates will not allow it.[[cite:f20a-lbs-edeyrn]]",
        "Faustus of Riez was chosen abbot of Lérins in AD 434, and so he must have been born by about AD 400 at the latest. The "
        "two authors thought that the writer of the Historia had taken Riez, the bishop’s city, for a river, and so called "
        "it Renis.[[cite:f20a-lbs-edeyrn]]",
        "They held too that the Garmon who met Gwrtheyrn was not the bishop of Auxerre, who died in AD 448, but Germanus the "
        "Armorican, who died bishop of Man in AD 474, and they set that meeting about AD 462 or 463. On that reckoning Edeyrn "
        "could have been taken up by Garmon as a boy, given a clerical education, and lived on to found his church on the "
        "Rhymni, dying about AD 522.[[cite:f20a-lbs-edeyrn]]",
        "Brittany gives its own answer. There Edern is never shown as a bishop, and the two authors took that as a strong "
        "sign that the Bretons never thought of him as Faustus of Riez.[[cite:f20a-lbs-edeyrn]]",
        "## Other Guesses",
        "Other writers tried other names. The historian Lobineau thought that Edeyrn might be Eternus, a bishop of "
        "Domnachmor in Ireland in the time of Saint Patrick, but the Lives of the British Saints notes that this rested on "
        "the likeness of the names and on nothing else.[[cite:f20a-lbs-edeyrn]]",
        "Nicolas Roscarrock, who gathered the lives of the saints, also kept his feast on 11 November, but he made him a son "
        "of Caw and put his church in Anglesey. He was thinking of Bodedern, which was founded by Edern ab Beli, and there "
        "was no son of Caw of that name.[[cite:f20a-lbs-edeyrn]]",
        "These mix-ups show how easily the two names ran together, Edeyrn of the Rhymni and Edern of Môn and Llŷn, and why "
        "the old spelling of the name matters so much.[[cite:sp-edeyrn-edern]]",
        "## Remembered on Both Shores",
        "So the saint of Llanedeyrn has been claimed by many writers and by more than one land. Yet the plainest witnesses "
        "are the places themselves: a small church on the Rhymni that kept his name and the memory of his three hundred, "
        "and the Breton parishes where he still rides his stag.[[cite:f20a-lewis-llanedarn]][[cite:sp-edeyrn-lbs]]",
    ],
    cy=[
        "## Y plwyf ar lan Rhymni",
        "Ymhell o goedwigoedd Llydaw, mae ei eglwys gyntaf yn sefyll o hyd lle rhoddodd yr hen draddodiad hi. Wrth ddisgrifio’r "
        "plwyf yn 1849, galwodd Samuel Lewis hi’n Llanedarn, neu Lan-Edeyrn, yng nghwmwd Cibwyr ym Morgannwg, ar lan afon "
        "Rhymni tua phedair milltir o Gaerdydd. Roedd 354 o bobl yn byw yno bryd hynny.[[cite:f20a-lewis-llanedarn]]",
        "Roedd y plwyf yn cynnwys tua 2,550 erw o dir âr a phorfa. Gorweddai’r tir yn isel wrth yr afon ond codai i’r "
        "gogledd yn grib goediog, ac oddi yno gallai teithiwr weld eglwys gadeiriol Llandaf i’r gorllewin, a Chaerdydd a "
        "Môr Hafren i’r de.[[cite:f20a-lewis-llanedarn]]",
        "Cafodd Lewis yr eglwys yn adeilad bach syml, wedi’i chysegru i Sant Edeyrn, a sefydlodd yno, meddai, gymdeithas "
        "Gristnogol o dri chant o bobl. Felly roedd cof am y côr wedi para hyd y bedwaredd ganrif ar bymtheg yn y plwyf ei "
        "hun. Roedd y fywoliaeth ynghlwm wrth Lanfihangel Llaneirwg, dros yr afon yn sir Fynwy, a Chabidwl Llandaf oedd "
        "biau’r degwm.[[cite:f20a-lewis-llanedarn]]",
        "## Edeyrn a Faustus",
        "Mae gan y mab i Wrtheyrn a ddysgwyd gan Garmon enw Lladin yn yr Historia Brittonum, Faustus, a gwnaeth rhai "
        "awduron ef yr un dyn â Faustus, esgob enwog Riez yn Provence. Dangosodd Baring-Gould a Fisher, awduron Lives of the "
        "British Saints, nad yw’r dyddiadau’n caniatáu hynny.[[cite:f20a-lbs-edeyrn]]",
        "Dewiswyd Faustus o Riez yn abad Lérins yn 434 OC, felly rhaid ei fod wedi’i eni erbyn tua 400 OC fan bellaf. Tybiai’r ddau "
        "awdur fod awdur yr Historia wedi camgymryd Riez, dinas yr esgob, am afon, ac felly ei galw’n Renis.[[cite:f20a-lbs-edeyrn]]",
        "Daliai’r ddau hefyd nad esgob Auxerre, a fu farw yn 448 OC, oedd y Garmon a gyfarfu â Gwrtheyrn, ond Garmon o Lydaw, a "
        "fu farw’n esgob Manaw yn 474 OC, a rhoesant y cyfarfod hwnnw tua 462 neu 463 OC. Ar y cyfrif hwnnw gallai Garmon fod wedi "
        "cymryd Edeyrn yn fachgen, rhoi addysg clerigwr iddo, ac yntau wedi byw i sefydlu ei eglwys ar Rymni, a marw tua "
        "522 OC.[[cite:f20a-lbs-edeyrn]]",
        "Mae gan Lydaw ei hateb ei hun. Yno ni ddangosir Edern byth yn esgob, a chymerodd y ddau awdur hynny’n arwydd cryf "
        "na feddyliodd y Llydawiaid erioed amdano fel Faustus o Riez.[[cite:f20a-lbs-edeyrn]]",
        "## Dyfaliadau eraill",
        "Rhoddodd awduron eraill gynnig ar enwau eraill. Tybiodd yr hanesydd Lobineau mai Eternus, esgob Domnachmor yn "
        "Iwerddon yn oes Sant Padrig, oedd Edeyrn, ond noda Lives of the British Saints mai ar debygrwydd yr enwau yn unig "
        "y safai hynny, ac ar ddim arall.[[cite:f20a-lbs-edeyrn]]",
        "Cadwai Nicolas Roscarrock, a gasglodd fucheddau’r saint, ei ŵyl ar 11 Tachwedd hefyd, ond gwnaeth ef yn fab i Gaw a "
        "rhoi ei eglwys ym Môn. Meddwl am Fodedern yr oedd, a sefydlwyd gan Edern ab Beli, ac nid oedd mab i Gaw o’r enw "
        "hwnnw.[[cite:f20a-lbs-edeyrn]]",
        "Mae’r cymysgu hwn yn dangos mor hawdd y rhedai’r ddau enw i’w gilydd, Edeyrn Rhymni ac Edern Môn a Llŷn, a pham "
        "mae hen sillafiad yr enw mor bwysig.[[cite:sp-edeyrn-edern]]",
        "## Ei gofio ar y ddwy lan",
        "Felly mae llawer o awduron a mwy nag un wlad wedi hawlio sant Llanedeyrn. Eto’r tystion plaenaf yw’r lleoedd eu "
        "hunain: eglwys fach ar Rymni a gadwodd ei enw a’r cof am ei dri chant, a’r plwyfi yn Llydaw lle mae’n marchogaeth "
        "ei garw o hyd.[[cite:f20a-lewis-llanedarn]][[cite:sp-edeyrn-lbs]]",
    ],
)

# ================================================================ battles/llandinam
_c("f20a-lloyd2-arwystli", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, p. 493 and notes 24–25", LLOYD,
   ("Hywel ab Ieuaf, of the house of Trahaearn, was under-king in Arwystli; ‘Hywel ab Ieuaf ab Owain ap Trahaearn’ "
    "acknowledged Madog ap Maredudd as his overlord, as the Trefeglwys charter (‘Madawc Rex Powissentium’) shows; Madog "
    "gave Cyfeiliog in 1149 to his nephews Owain and Meurig, yet was reckoned overlord of the whole, his dominions said to "
    "extend from Pulford (near Chester) to the extreme point of Arwystli, or, as Gwalchmai phrased it, ‘From Plynlimmon’s "
    "top to the gates of Chester’.",
    "Hywel ab Ieuaf, o dŷ Trahaearn, oedd is-frenin Arwystli; cydnabu Hywel ab Ieuaf ab Owain ap Trahaearn Fadog ap "
    "Maredudd yn arglwydd arno, fel y dengys siarter Trefeglwys (‘Madawc Rex Powissentium’); rhoddodd Madog Gyfeiliog yn "
    "1149 i’w neiaint Owain a Meurig, ond fe’i cyfrifid yn arglwydd ar y cyfan, a dywedid bod ei dir yn ymestyn o Hyfordd "
    "ger Caer hyd eithaf Arwystli, neu, yng ngeiriau Gwalchmai, o ben Pumlumon hyd byrth Caer."),
   "https://archive.org/details/historyofwalesfr02lloyuoft")
_c("f20a-lloyd2-1162", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, p. 510 and notes 37–38", LLOYD,
   ("Cynddelw’s elegy on Madog bears witness to Owain Gwynedd’s aggressions: ‘If my noble master were alive, Gwynedd would "
    "not now be encamped in the heart of Edeyrnion’; in 1162 Owain held Cyfeiliog and its castle of Tafolwern; Hywel ab "
    "Ieuaf of Arwystli took the castle by surprise, but was driven out by the prince of Gwynedd, who ravaged Hywel’s lands "
    "as far as Llandinam, defeated him with great slaughter in a pitched battle and refortified the castle; Owain’s motto "
    "towards the English government was still ‘Quieta non movere’, a diplomatic correctness the aim of his whole policy; "
    "the annals have ‘Walwern’, the Red Book ‘daualuern’, in modern form Tafolwern, possibly truly the ‘dywalwern’ of "
    "Cynddelw.",
    "Mae marwnad Cynddelw i Fadog yn tystio i ymosodiadau Owain Gwynedd: pe bai ei arglwydd yn fyw, ni fyddai Gwynedd yn "
    "gwersylla yng nghanol Edeirnion; yn 1162 roedd Cyfeiliog a chastell Tafolwern gan Owain; cipiodd Hywel ab Ieuaf o "
    "Arwystli y castell yn ddirybudd, ond gyrrwyd ef allan gan dywysog Gwynedd, a anrheithiodd ei dir hyd Landinam, ei "
    "drechu mewn brwydr a chadarnhau’r castell eto; arwyddair Owain tuag at lywodraeth Lloegr oedd ‘Quieta non movere’; "
    "‘Walwern’ yw’r ffurf yn yr anodau, ‘daualuern’ yn y Llyfr Coch, Tafolwern heddiw, efallai ‘dywalwern’ Cynddelw."),
   "https://archive.org/details/historyofwalesfr02lloyuoft")
_c("f20a-lloyd2-1185", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, pp. 566 and 598–599", LLOYD,
   ("In Arwystli the house of Trahaearn ap Caradog had kept its ancient position, and the cantref was not yet absorbed in "
    "Powys; on the death of Hywel ab Ieuaf in 1185 he was succeeded by his son Owain, known from one of the hamlets of "
    "Arwystli as ‘Owain o’r Brithdir’; Welsh princes desired to end their days and be buried at Strata Florida, a sanctuary "
    "they now regarded as wholly their own; in 1175 Cadell ap Gruffydd died as an inmate of the abbey, and ten years later "
    "Hywel ab Ieuaf of Arwystli was laid to rest within its walls.",
    "Yn Arwystli roedd tŷ Trahaearn ap Caradog wedi cadw ei hen safle, ac nid oedd y cantref eto wedi’i lyncu gan Bowys; "
    "pan fu farw Hywel ab Ieuaf yn 1185 dilynwyd ef gan ei fab Owain, a elwid ar ôl un o drefgorddau Arwystli yn ‘Owain o’r "
    "Brithdir’; dymunai tywysogion Cymru orffen eu dyddiau a’u claddu yn Ystrad Fflur, cysegr a ystyrient yn eiddo iddynt "
    "hwy eu hunain; yn 1175 bu farw Cadell ap Gruffudd yn yr abaty, a deng mlynedd wedyn claddwyd Hywel ab Ieuaf o "
    "Arwystli o fewn ei furiau."),
   "https://archive.org/details/historyofwalesfr02lloyuoft")
_c("f20a-lewis-llandinam", ("Lewis 1849", "Lewis 1849"), "Llandinam (Llan-Dinam)", LEWIS,
   ("Llandinam, a parish in the hundred of Llanidloes, Montgomeryshire, 6½ miles from Llanidloes on the road to Newtown; "
    "bounded on the south-west by Llandinam mountain, on the border of Radnorshire, 1,800 feet high; the village on the "
    "south-eastern bank of the Severn, which flows smoothly along a narrow but highly cultivated vale bounded by hanging "
    "woods; the church, dedicated to St Llonio, who lived in the sixth century, an ancient structure with a square "
    "embattled tower, said to have been partly built with the materials of the ruined fortifications of Caersws; three "
    "British encampments in the parish, the most perfect, the ‘Moat’, about a mile from the Roman station at Caersws.",
    "Llandinam, plwyf yng nghwmwd Llanidloes, sir Drefaldwyn, 6½ milltir o Lanidloes ar y ffordd i’r Drenewydd; yn ffinio "
    "i’r de-orllewin â mynydd Llandinam, ar ffin sir Faesyfed, 1,800 troedfedd o uchder; y pentref ar lan dde-ddwyreiniol "
    "Hafren, sy’n llifo’n llyfn drwy ddyffryn cul ond wedi’i amaethu’n dda rhwng coedwigoedd crog; yr eglwys, wedi’i "
    "chysegru i Sant Llonio o’r chweched ganrif, adeilad hynafol â thŵr sgwâr bylchog, a godwyd yn rhannol, meddir, â "
    "cherrig hen amddiffynfeydd Caersws; tri gwersyll hynafol yn y plwyf, a’r gorau, y ‘Moat’, tua milltir o’r orsaf "
    "Rufeinig yng Nghaersws."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp524-536")

ADD["battle:llandinam1162"] = dict(
    en=[
        "## The House of Trahaearn",
        "The lord whom Owain beat on the Severn came of an old and proud line. Hywel ab Ieuaf was the son of Ieuaf ab Owain "
        "ap Trahaearn, of the house of Trahaearn, and he held Arwystli as an under-king, taking Madog ap Maredudd of Powys "
        "as his overlord.[[cite:f20a-lloyd2-arwystli]]",
        "A charter of Trefeglwys, a church in Arwystli, shows it plainly, for it opens with the words ‘Madawc Rex "
        "Powissentium’, Madog, king of the men of Powys. In Madog’s day his rule was said to reach from Pulford near Chester "
        "to the furthest point of Arwystli, or, as his poet Gwalchmai put it in Lloyd’s English, ‘From Plynlimmon’s top to "
        "the gates of Chester’.[[cite:f20a-lloyd2-arwystli]]",
        "## Powys Without Madog",
        "So long as Madog lived, Arwystli and Cyfeiliog looked to Powys, and his death in 1160 changed everything. His poet "
        "Cynddelw mourned him, and the elegy bears witness to how quickly Owain Gwynedd moved: ‘If my noble master were "
        "alive, Gwynedd would not now be encamped in the heart of Edeyrnion.’[[cite:f20a-lloyd2-1162]]",
        "Lloyd sums up the year 1162 in a few lines. Owain held Cyfeiliog and its castle of Tafolwern. Hywel of the "
        "neighbouring cantref took the castle by surprise, but the prince of Gwynedd drove him out, ravaged his lands as far "
        "as Llandinam, beat him in a pitched battle and fortified the castle again.[[cite:f20a-lloyd2-1162]]",
        "The castle’s own name comes down in more than one form. Some texts of the annals write Walwern, the Red Book has "
        "daualuern, which is Tafolwern in modern Cymraeg, and Lloyd thought the true form might be the dywalwern of "
        "Cynddelw’s verse.[[cite:f20a-lloyd2-1162]]",
        "Through all this Owain kept a careful peace with the English crown. ‘Quieta non movere’, do not stir what is at "
        "rest, was still his motto towards the king, Lloyd wrote, and correctness was the aim of his whole policy.[[cite:f20a-lloyd2-1162]]",
        "## Hywel’s Long Rule",
        "Hywel lost the battle on the Severn, but he did not lose Arwystli. He held the cantref until his death in 1185, and "
        "Arwystli kept its own line; it was not yet swallowed up by Powys. His son Owain followed him, known from one of the "
        "hamlets of Arwystli as Owain o’r Brithdir.[[cite:f20a-lloyd2-1185]]",
        "Hywel was laid to rest at Strata Florida, the abbey in Ceredigion where the princes of Wales now wished to end "
        "their days and be buried, in a sanctuary they had come to see as wholly their own. Ten years before him, Cadell ap "
        "Gruffudd had died within its walls.[[cite:f20a-lloyd2-1185]]",
        "## Llandinam and Its Church",
        "Llandinam itself, where Owain’s men gathered their spoil, lies in one of the loveliest stretches of the upper "
        "Severn. Samuel Lewis in 1849 described the village on the south-east bank of the river, which flowed smoothly "
        "through a narrow, well-farmed vale between hanging woods, with Llandinam mountain rising to 1,800 feet on the "
        "border of Radnorshire.[[cite:f20a-lewis-llandinam]]",
        "Its church is dedicated to Saint Llonio, who lived in the sixth century. Lewis called it an ancient building with a "
        "square embattled tower, said to have been built partly with stone from the old fort at Caersws, and he counted "
        "three ancient camps in the parish, the best of them, the Moat, about a mile from the Roman station at "
        "Caersws.[[cite:f20a-lewis-llandinam]]",
        "The church, the river and the hanging woods were all there in 1162, when the men of Arwystli came down the valley "
        "after the cattle of their country, and Owain Gwynedd turned to meet them on the bank of the Severn.[[cite:ch2-brut-1161]]",
    ],
    cy=[
        "## Tŷ Trahaearn",
        "Daethai’r arglwydd a drechodd Owain ar lan Hafren o hen linach falch. Mab i Ieuaf ab Owain ap Trahaearn oedd Hywel "
        "ab Ieuaf, o dŷ Trahaearn, a daliai Arwystli yn is-frenin, gan gydnabod Madog ap Maredudd o Bowys yn arglwydd "
        "arno.[[cite:f20a-lloyd2-arwystli]]",
        "Mae siarter Trefeglwys, eglwys yn Arwystli, yn dangos hynny’n blaen, oherwydd mae’n agor â’r geiriau ‘Madawc Rex "
        "Powissentium’, Madog, brenin gwŷr Powys. Yn nyddiau Madog dywedid bod ei deyrnas yn cyrraedd o Hyfordd ger Caer hyd "
        "eithaf Arwystli, neu, yng ngeiriau ei fardd Gwalchmai, o ben Pumlumon hyd byrth Caer.[[cite:f20a-lloyd2-arwystli]]",
        "## Powys heb Fadog",
        "Tra bu Madog fyw, edrychai Arwystli a Chyfeiliog at Bowys, a newidiodd ei farwolaeth yn 1160 y cyfan. Galarodd ei "
        "fardd Cynddelw amdano, ac mae’r farwnad yn tystio mor gyflym y symudodd Owain Gwynedd: pe bai ei arglwydd bonheddig "
        "yn fyw, meddai, ni fyddai Gwynedd yn gwersylla yng nghanol Edeirnion.[[cite:f20a-lloyd2-1162]]",
        "Mae Lloyd yn crynhoi blwyddyn 1162 mewn ychydig linellau. Roedd Cyfeiliog a’i chastell, Tafolwern, gan Owain. "
        "Cipiodd Hywel o’r cantref cyfagos y castell yn ddirybudd, ond gyrrodd tywysog Gwynedd ef allan, anrheithio ei dir "
        "hyd Landinam, ei drechu mewn brwydr a chadarnhau’r castell eto.[[cite:f20a-lloyd2-1162]]",
        "Daw enw’r castell ei hun i lawr mewn mwy nag un ffurf. Walwern sydd gan rai o destunau’r anodau, daualuern sydd yn "
        "y Llyfr Coch, sef Tafolwern yn Gymraeg heddiw, a thybiai Lloyd mai’r ffurf gywir efallai oedd dywalwern cerdd "
        "Cynddelw.[[cite:f20a-lloyd2-1162]]",
        "Drwy hyn i gyd cadwodd Owain heddwch gofalus â choron Lloegr. ‘Quieta non movere’, peidio â chyffroi’r hyn sy’n "
        "llonydd, oedd ei arwyddair tuag at y brenin o hyd, ysgrifennodd Lloyd, a chywirdeb oedd nod ei holl "
        "bolisi.[[cite:f20a-lloyd2-1162]]",
        "## Teyrnasiad hir Hywel",
        "Collodd Hywel y frwydr ar lan Hafren, ond ni chollodd Arwystli. Daliodd y cantref hyd ei farw yn 1185, a chadwodd "
        "Arwystli ei llinach ei hun; nid oedd eto wedi’i llyncu gan Bowys. Dilynwyd ef gan ei fab Owain, a elwid ar ôl un o "
        "drefgorddau Arwystli yn Owain o’r Brithdir.[[cite:f20a-lloyd2-1185]]",
        "Claddwyd Hywel yn Ystrad Fflur, yr abaty yng Ngheredigion lle dymunai tywysogion Cymru bellach orffen eu dyddiau a’u "
        "claddu, mewn cysegr a welent yn eiddo iddynt hwy eu hunain. Deng mlynedd o’i flaen, bu farw Cadell ap Gruffudd o "
        "fewn ei furiau.[[cite:f20a-lloyd2-1185]]",
        "## Llandinam a’i heglwys",
        "Mae Llandinam ei hun, lle casglodd gwŷr Owain eu hysbail, yn un o rannau harddaf Hafren uchaf. Yn 1849 disgrifiodd "
        "Samuel Lewis y pentref ar lan dde-ddwyreiniol yr afon, a lifai’n llyfn drwy ddyffryn cul, wedi’i amaethu’n dda, "
        "rhwng coedwigoedd crog, a mynydd Llandinam yn codi i 1,800 troedfedd ar ffin sir Faesyfed.[[cite:f20a-lewis-llandinam]]",
        "Mae’r eglwys wedi’i chysegru i Sant Llonio, a oedd yn byw yn y chweched ganrif. Galwodd Lewis hi’n adeilad hynafol "
        "â thŵr sgwâr bylchog, a godwyd yn rhannol, meddid, â cherrig yr hen gaer yng Nghaersws, a rhifodd dri gwersyll "
        "hynafol yn y plwyf, a’r gorau ohonynt, y Moat, tua milltir o’r orsaf Rufeinig yng Nghaersws.[[cite:f20a-lewis-llandinam]]",
        "Roedd yr eglwys, yr afon a’r coedwigoedd crog i gyd yno yn 1162, pan ddaeth gwŷr Arwystli i lawr y dyffryn ar ôl "
        "gwartheg eu gwlad, a throdd Owain Gwynedd i’w cyfarfod ar lan Hafren.[[cite:ch2-brut-1161]]",
    ],
)

# ================================================================ people/thomas-bushell
_c("f20a-dnb-bushell", ("DNB", "DNB"), "Bushell, Thomas (1594–1674), by W. W., Dictionary of National Biography, vol. VIII",
   ("Dictionary of National Biography, ed. Leslie Stephen, vol. VIII, 1886",
    "Dictionary of National Biography, gol. Leslie Stephen, cyf. VIII, 1886"),
   ("At fifteen Bushell entered the service of Sir Francis Bacon and later was his seal-bearer; Bacon imparted to him ‘many "
    "secrets in discovering and extracting minerals’, and Bushell said his mining processes came from his master’s theories, "
    "set out in his ‘Abridgment of the Lord Chancellor Bacon’s Philosophical Theory in Mineral Prosecutions’ (1650); at Road "
    "Enstone near Woodstock he found a spring and a rock and made waterworks, cisterns, pipes between the rocks and a house "
    "with a room for banqueting; Charles I visited and was entertained with artificial thunder, lightning, rain, hail, "
    "drums, organs and birds singing; in 1636 the rock was presented to Queen Henrietta in a masque with verses by Bushell; "
    "he then obtained the royal mines in Wales; soon after, a great deluge of water broke in; after nigh four years night "
    "and day, with 600 families at work and about £7,000 spent, he ‘reaped the harvest of my hope’, recovered drowned mines "
    "and opened new branches of old mines he said the Romans had worked, at Talibont, Geginan, the Daren and others; he "
    "conveyed air through the mountain with pipe and bellows and refined ore with turf and sea-coal; he said he worked to "
    "enrich his king and country and give work to the poorest, wrote ‘The Miner’s Contemplative Prayer’, and was certainly "
    "more than a mere adventurer; Charles I’s letter of June 1645 lists his services: Derbyshire miners raised as a life "
    "guard, the mint at Shrewsbury and Oxford when the Tower mint officers forsook their attendance, a hundred tons of lead "
    "shot, twenty-six pieces of ordnance, the clothing of the life guard and three regiments; he held Lundy for the King and "
    "with the royal sanction surrendered it on 24 February 1647; the Protector renewed his lease of the royal mines, "
    "confirmed in February 1658 by Richard Cromwell.",
    "Yn bymtheg oed aeth Bushell i wasanaeth Syr Francis Bacon, ac yn ddiweddarach cludai ei sêl; dysgodd Bacon iddo lawer o "
    "gyfrinachau darganfod a chloddio mwynau, a dywedai Bushell mai o syniadau ei feistr y daeth ei ddulliau, a "
    "gyhoeddodd yn 1650; yn Road Enstone ger Woodstock gwnaeth weithiau dŵr o gwmpas ffynnon a chraig, gyda thŷ ac ystafell "
    "wledda; ymwelodd Siarl I, a chafodd sioe o daranau a mellt, glaw, cenllysg, drymiau, organau ac adar yn canu; yn "
    "1636 cyflwynwyd y graig i’r Frenhines Henrietta mewn masg; cafodd wedyn fwyngloddiau brenhinol Cymru; daeth "
    "llifogydd mawr i’r gweithiau; ar ôl bron pedair blynedd, 600 o deuluoedd a thua £7,000, adferodd fwyngloddiau a "
    "foddwyd ac agor gwythiennau newydd yn Nhal-y-bont, Goginan, y Darren ac eraill; dygodd awyr drwy’r mynydd â phibell a "
    "megin, a phuro’r mwyn â mawn a glo; mynnai ei fod yn gweithio i gyfoethogi’r brenin a’r wlad a rhoi gwaith i’r "
    "tlotaf; mae llythyr Siarl I, Mehefin 1645, yn rhestru ei wasanaeth: mwynwyr Swydd Derby yn osgordd, y bathdy yn "
    "Amwythig a Rhydychen, can tunnell o fwledi plwm, chwe darn ar hugain o ynnau, a dillad i’r osgordd a thair catrawd; "
    "daliodd Ynys Wair i’r brenin a’i hildio â chaniatâd y brenin ar 24 Chwefror 1647; adnewyddodd yr Amddiffynnydd ei "
    "brydles, a chadarnhaodd Richard Cromwell hi yn Chwefror 1658."),
   "https://archive.org/details/dictionaryofnati08stepuoft")

ADD["person:thomas-bushell"] = dict(
    en=[
        "## Bacon’s Pupil",
        "Everything Bushell did in the Welsh hills began with what he learned as a boy. He entered Bacon’s household at the "
        "age of fifteen and later served as his seal-bearer, and Bacon, seeing the bent of his clever servant, taught him "
        "what Bushell called ‘many secrets in discovering and extracting minerals’.[[cite:f20a-dnb-bushell]]",
        "Bushell always said that his ways of mining came from his master’s ideas, and he was grateful all his life. In 1650 "
        "he set them out in print, in a little book called Mr. Bushell’s Abridgment of the Lord Chancellor Bacon’s "
        "Philosophical Theory in Mineral Prosecutions.[[cite:f20a-dnb-bushell]]",
        "## The Rock at Enstone",
        "At Road Enstone near Woodstock, in Oxfordshire, Bushell found a spring and a rock of strange shape, and around them "
        "he made his famous waterworks: cisterns, pipes laid between the rocks, and a house built over them with a fine "
        "room for banquets.[[cite:f20a-dnb-bushell]]",
        "Charles I heard of the rock and came to see it, and Bushell greeted him with a show of artificial thunder and "
        "lightning, rain and hail, drums and organs and singing birds. On a later royal visit, in 1636, the rock was "
        "presented to Queen Henrietta Maria in a kind of masque, with verses by Bushell himself. Soon afterwards the King "
        "granted him the royal mines of Wales.[[cite:f20a-dnb-bushell]]",
        "## Six Hundred Families",
        "In Cardiganshire the work was hard from the very start. Soon after Bushell took over the mines a great flood of "
        "water broke into them. His enemies laughed at him and his friends pitied him, he wrote, but after nearly four years "
        "of work night and day, with six hundred families at work and about £7,000 spent, he was brought, in his own words, "
        "to ‘reap the harvest of my hope’.[[cite:f20a-dnb-bushell]]",
        "He won back several drowned mines and opened new branches of old ones at Talybont, Goginan and the Darren, among "
        "others, which he believed the Romans had worked before him. He carried fresh air through the mountain for hundreds "
        "of fathoms with pipe and bellows, a way, he said, never used before, and he saved wood by refining his ore with turf "
        "and sea-coal.[[cite:f20a-dnb-bushell]]",
        "He said that he worked the mines to enrich his king and his country and to give work to the poorest people, and he "
        "wrote a Miner’s Contemplative Prayer for the men in their lonely workings underground. The Dictionary of National "
        "Biography judged that he was certainly more than a mere adventurer.[[cite:f20a-dnb-bushell]]",
        "## The King’s Thanks",
        "When the war came, his service went far beyond the mint. In June 1645 Charles I wrote to him listing his ‘manie true "
        "services’: he had raised Derbyshire miners as the King’s life guard, brought the mint to Shrewsbury and Oxford to pay "
        "the army when the officers of the Tower mint left their posts, found a hundred tons of lead shot and twenty-six "
        "pieces of ordnance, and clothed the life guard and three regiments more.[[cite:f20a-dnb-bushell]]",
        "He also held Lundy Island for the King, and gave it up, with the King’s leave, on 24 February 1647. Later the "
        "Protector renewed his lease of the royal mines, and in 1658 Richard Cromwell confirmed his rights.[[cite:f20a-dnb-bushell]]",
        "So the man who first came to Wales to drain its drowned mines stayed true to the silver of Ceredigion all his life, "
        "and the coins of his mint, with the feathers of Wales and his little open book, are still the best record of his "
        "work.[[cite:sv-coincraft]]",
    ],
    cy=[
        "## Disgybl Bacon",
        "Dechreuodd popeth a wnaeth Bushell ym mryniau Cymru â’r hyn a ddysgodd yn fachgen. Aeth i deulu Bacon yn bymtheg oed "
        "ac wedyn ef oedd yn cludo ei sêl, a dysgodd Bacon, o weld dawn ei was clyfar, yr hyn a alwai Bushell yn ‘many "
        "secrets in discovering and extracting minerals’.[[cite:f20a-dnb-bushell]]",
        "Mynnai Bushell bob amser mai o syniadau ei feistr y daeth ei ffyrdd o gloddio, a bu’n ddiolchgar ar hyd ei oes. Yn "
        "1650 cyhoeddodd hwy mewn llyfr bach o’r enw Mr. Bushell’s Abridgment of the Lord Chancellor Bacon’s Philosophical "
        "Theory in Mineral Prosecutions.[[cite:f20a-dnb-bushell]]",
        "## Y graig yn Enstone",
        "Yn Road Enstone ger Woodstock, yn swydd Rydychen, cafodd Bushell ffynnon a chraig o siâp rhyfedd, ac o’u cwmpas "
        "gwnaeth ei weithiau dŵr enwog: cronfeydd, pibellau rhwng y creigiau, a thŷ uwch eu pennau ag ystafell braf i "
        "wledda.[[cite:f20a-dnb-bushell]]",
        "Clywodd Siarl I am y graig a daeth i’w gweld, a chroesawodd Bushell ef â sioe o daranau a mellt, glaw a chenllysg, "
        "drymiau ac organau ac adar yn canu. Ar ymweliad brenhinol arall, yn 1636, cyflwynwyd y graig i’r Frenhines Henrietta "
        "Maria mewn math o fasg, gyda phenillion gan Bushell ei hun. Yn fuan wedyn rhoddodd y brenin fwyngloddiau brenhinol "
        "Cymru iddo.[[cite:f20a-dnb-bushell]]",
        "## Chwe chant o deuluoedd",
        "Yn sir Aberteifi roedd y gwaith yn galed o’r dechrau. Yn fuan ar ôl i Bushell gymryd y mwyngloddiau torrodd llif "
        "mawr o ddŵr i mewn iddynt. Chwarddai ei elynion am ei ben a thosturiai ei gyfeillion wrtho, meddai, ond ar ôl bron "
        "pedair blynedd o waith ddydd a nos, gyda chwe chant o deuluoedd wrth y gwaith a thua £7,000 wedi’i wario, daeth, "
        "yn ei eiriau ei hun, i ‘reap the harvest of my hope’.[[cite:f20a-dnb-bushell]]",
        "Adferodd sawl mwynglawdd a foddwyd ac agor gwythiennau newydd o hen weithiau yn Nhal-y-bont, Goginan a’r Darren, "
        "ymhlith eraill, a gredai a weithiwyd gan y Rhufeiniaid o’i flaen. Dygodd awyr iach drwy’r mynydd am gannoedd o "
        "wrhydau â phibell a megin, ffordd na ddefnyddiwyd erioed o’r blaen, meddai, ac arbedodd goed drwy buro’r mwyn â "
        "mawn a glo.[[cite:f20a-dnb-bushell]]",
        "Dywedai ei fod yn gweithio’r mwyngloddiau i gyfoethogi ei frenin a’i wlad ac i roi gwaith i’r bobl dlotaf, a "
        "lluniodd weddi i’r mwynwr, The Miner’s Contemplative Prayer, i’r dynion yn eu gweithfeydd unig dan ddaear. Barnodd "
        "y Dictionary of National Biography ei fod yn sicr yn fwy na mentrwr yn unig.[[cite:f20a-dnb-bushell]]",
        "## Diolch y brenin",
        "Pan ddaeth y rhyfel, aeth ei wasanaeth ymhell y tu hwnt i’r bathdy. Ym Mehefin 1645 ysgrifennodd Siarl I ato gan "
        "restru ei ‘manie true services’: roedd wedi codi mwynwyr Swydd Derby yn osgordd i’r brenin, dod â’r bathdy i Amwythig "
        "a Rhydychen i dalu’r fyddin pan adawodd swyddogion bathdy’r Tŵr eu gwaith, cael can tunnell o fwledi plwm a chwe "
        "darn ar hugain o ynnau mawr, a dilladu’r osgordd a thair catrawd arall.[[cite:f20a-dnb-bushell]]",
        "Daliodd hefyd Ynys Wair i’r brenin, a’i hildio, â chaniatâd y brenin, ar 24 Chwefror 1647. Yn ddiweddarach "
        "adnewyddodd yr Amddiffynnydd ei brydles ar y mwyngloddiau brenhinol, ac yn 1658 cadarnhaodd Richard Cromwell ei "
        "hawliau.[[cite:f20a-dnb-bushell]]",
        "Felly bu’r dyn a ddaeth i Gymru gyntaf i sychu ei mwyngloddiau boddedig yn ffyddlon i arian Ceredigion ar hyd ei "
        "oes, a darnau arian ei fathdy, gyda phlu Cymru a’i lyfr bach agored, yw’r cofnod gorau o’i waith o hyd.[[cite:sv-coincraft]]",
    ],
)

# ================================================================ people/ceiriog
_c("f20a-dwb-ceiriog", ("DWB", "Y Bywgraffiadur"), "HUGHES, JOHN (CEIRIOG) (Ceiriog; 1832–1887), poet, by David Gwenallt Jones",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Before Manchester he had written lyrics for Baner Cymru and Y Greal and edited the poetry column of Y Greal; his 1852 "
    "prize poem ‘Paul o flaen Agrippa’ was a Biblical poem in the Miltonian style like so many Welsh poems of the first half "
    "of the nineteenth century, and Creuddynfab taught him to change his style; R. J. Derfel objected to English surnames, "
    "added ‘Derfel’ to his own name and besought John Hughes to follow his example, but he was content to insert ‘Ceiriog’ "
    "between ‘John’ and ‘Hughes’; he sought out the history of the tunes and the harpists and collected nursery rhymes; in "
    "Y Bardd a’r Cerddor he listed 1,195 airs and maintained there were between sixty and 100 anonymous airs, and wrote "
    "‘Awgrymiadau Ynghylch Ysgrifenu Caneuon a Geiriau i Gerddoriaeth’ on adapting words to melodies; it is quite "
    "impossible to understand his poetry without his love of collecting old melodies; he did not understand the technique "
    "of music; he was buried at Llanwnog; his work, first published in separate booklets, was collected into two volumes "
    "(Wrexham) and a third (Liverpool, 1888); sources include Llyfrbryf (Isaac Foulkes), John Ceiriog Hughes ei fywyd, ei "
    "athrylith, a’i waith (Liverpool 1887).",
    "Cyn Manceinion roedd wedi ysgrifennu telynegion i Baner Cymru a’r Greal a golygu colofn farddoniaeth y Greal; cerdd "
    "Feiblaidd yn null Milton oedd ‘Paul o flaen Agrippa’ (1852), a Chreuddynfab a’i dysgodd i newid ei arddull; gwrthwynebai "
    "R. J. Derfel gyfenwau Saesneg ac ychwanegu ‘Derfel’ at ei enw, ac erfyn ar John Hughes i’w ddilyn, ond bodlonodd yntau "
    "ar roi ‘Ceiriog’ rhwng ‘John’ a ‘Hughes’; chwiliodd hanes yr alawon a’r telynorion a chasglu hwiangerddi; yn Y Bardd "
    "a’r Cerddor rhestrodd 1,195 o alawon, gan ddal bod rhwng trigain a chant o alawon dienw, ac ysgrifennu ‘Awgrymiadau "
    "Ynghylch Ysgrifenu Caneuon a Geiriau i Gerddoriaeth’; amhosibl deall ei farddoniaeth heb ei gariad at gasglu hen "
    "alawon; nid oedd yn deall techneg cerddoriaeth; claddwyd ef yn Llanwnnog; casglwyd ei waith yn ddwy gyfrol (Wrecsam) "
    "a thrydedd (Lerpwl, 1888); ymhlith y ffynonellau mae Llyfrbryf (Isaac Foulkes), John Ceiriog Hughes ei fywyd, ei "
    "athrylith, a’i waith (Lerpwl 1887)."),
   "https://biography.wales/article/s-HUGH-CEI-1832")
_c("f20a-lewis-llanarmon", ("Lewis 1849", "Lewis 1849"), "Llanarmon-Dyfryn-Ceriog", LEWIS,
   ("Llanarmon Dyffryn Ceiriog, a parish in the hundred of Chirk, Denbighshire, 9 miles from Oswestry, with 354 people; "
    "about 10,000 acres, of which 8,300 common or inferior land; the upper part very hilly, covered with heath, where many "
    "thousands of sheep are kept; the lower part very productive, all kinds of grain freely produced; the river Ceiriog "
    "crosses the parish, fed by the brooks Rhyd Wilym, Cwmeger and Llawenog; fairs three times a year; the church "
    "dedicated to St Germanus, and about forty yards west of it, within the churchyard, a large tumulus said to be the "
    "sepulchre of Germanus.",
    "Llanarmon Dyffryn Ceiriog, plwyf yng nghwmwd y Waun, sir Ddinbych, 9 milltir o Groesoswallt, gyda 354 o bobl; tua "
    "10,000 erw, 8,300 ohonynt yn dir comin neu wael; y rhan uchaf yn fryniog iawn ac yn rhostir, lle cedwir miloedd lawer "
    "o ddefaid; y rhan isaf yn ffrwythlon iawn, pob math o ŷd yn tyfu; afon Ceiriog yn croesi’r plwyf, a nentydd Rhyd "
    "Wilym, Cwmeger a Llawenog yn ei bwydo; ffeiriau dair gwaith y flwyddyn; yr eglwys wedi’i chysegru i Garmon, a thua "
    "deugain llath i’r gorllewin, yn y fynwent, domen fawr y dywedir mai bedd Garmon ydyw."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp473-478")
_c("f20a-lewis-llanwnnog", ("Lewis 1849", "Lewis 1849"), "Llanwnnog (Llan-Wynnog)", LEWIS,
   ("Llanwnnog, a parish in the hundred of Llanidloes, Montgomeryshire, 6½ miles from Newtown, with 1,716 people; its "
    "name from the dedication of its church to St Gwynnog, a member of the congregation of Catwg, about the middle of the "
    "sixth century; on the bank of the Severn, which separates it from Llandinam; among its high hills three lakes, Llyn "
    "Mawr, Llyn Tarw and Llyn Du; the Carno brook runs through the parish and falls into the Severn near Caersws.",
    "Llanwnnog, plwyf yng nghwmwd Llanidloes, sir Drefaldwyn, 6½ milltir o’r Drenewydd, gyda 1,716 o bobl; daw’r enw o "
    "gysegru’r eglwys i Sant Gwynnog, aelod o gynulleidfa Catwg tua chanol y chweched ganrif; ar lan Hafren, sy’n ei "
    "gwahanu oddi wrth Landinam; ymhlith ei bryniau uchel mae tri llyn, Llyn Mawr, Llyn Tarw a Llyn Du; rhed nant Carno "
    "drwy’r plwyf i Hafren ger Caersws."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp157-165")

ADD["person:ceiriog"] = dict(
    en=[
        "## A Name of His Own",
        "Before the songs, there was the name. It came to him through R. J. Derfel, who objected to English surnames and had "
        "added the name Derfel to his own, so that he became Robert Jones Derfel. Derfel begged John Hughes to do the same, "
        "and Hughes was content to set the name of his home valley, Ceiriog, between his first name and his "
        "surname.[[cite:f20a-dwb-ceiriog]]",
        "Even before he left home he had not only written lyrics for Baner Cymru and Y Greal but edited the poetry column of "
        "Y Greal. His prize poem of 1852, Paul o flaen Agrippa, was written in the Miltonic style of so many Welsh poems of the "
        "first half of the century, and it was Creuddynfab who taught him to leave that style behind.[[cite:f20a-dwb-ceiriog]]",
        "## The Craft of the Song",
        "In Y Bardd a’r Cerddor he wrote an essay of advice, Awgrymiadau Ynghylch Ysgrifenu Caneuon a Geiriau i "
        "Gerddoriaeth, on the art of fitting words to a melody. He did not understand the technique of music, but he "
        "searched out the history of the old tunes and of the harpists who played them, and he collected nursery rhymes as "
        "well.[[cite:f20a-dwb-ceiriog]]",
        "Besides his list of 1,195 airs, he held that there were between sixty and a hundred airs whose makers were unknown. "
        "The Dictionary of Welsh Biography says that it is quite impossible to understand his poetry without remembering his "
        "love of collecting old melodies.[[cite:f20a-dwb-ceiriog]]",
        "## His Valley",
        "The valley that gave him his name was hill country. In 1849, the year he left for Manchester, Samuel Lewis described "
        "the parish of Llanarmon Dyffryn Ceiriog: about 10,000 acres, the upper part very hilly and covered with heath, where "
        "many thousands of sheep were kept, and the lower part rich land where every kind of grain grew. The river Ceiriog "
        "ran across it, fed by the brooks of Rhyd Wilym, Cwmeger and Llawenog.[[cite:f20a-lewis-llanarmon]]",
        "The church was dedicated to Saint Garmon, and about forty yards west of it, in the churchyard, stood a great mound "
        "that was said to be the grave of Garmon himself. Fairs were held in the parish three times a year.[[cite:f20a-lewis-llanarmon]]",
        "This was the country life of sheep, hills and small fields that Ceiriog learned to sing of, simply and naturally, "
        "when Creuddynfab turned him to love, country life and love of country.[[cite:f20a-lewis-llanarmon]][[cite:pi-ceir-dwb]]",
        "## Llanwnnog",
        "His life ended among the hills of Montgomeryshire, near the little line to the Van mines that he had run. He was "
        "buried at Llanwnnog, a parish on the Severn near Caersws, whose church takes its name from Saint Gwynnog, a member "
        "of the congregation of Cadog in the sixth century.[[cite:f20a-lewis-llanwnnog]][[cite:f20a-dwb-ceiriog]]",
        "Lewis described its high hills and three lakes, Llyn Mawr, Llyn Tarw and Llyn Du, and the Carno brook running down "
        "to meet the Severn near Caersws.[[cite:f20a-lewis-llanwnnog]]",
        "In the year of his death Isaac Foulkes, Llyfrbryf, published the first book of his life, John Ceiriog Hughes: ei "
        "fywyd, ei athrylith, a’i waith, at Liverpool. His work, first issued in separate booklets, was gathered into "
        "volumes, and from the valley of the Ceiriog to the hills above Caersws his songs travelled with the old airs he "
        "loved.[[cite:f20a-dwb-ceiriog]]",
    ],
    cy=[
        "## Enw iddo’i hun",
        "Cyn y caneuon, daeth yr enw. Daeth iddo drwy R. J. Derfel, a wrthwynebai gyfenwau Saesneg ac a ychwanegodd yr enw "
        "Derfel at ei enw ei hun, nes dod yn Robert Jones Derfel. Erfyniodd Derfel ar John Hughes i wneud yr un peth, a "
        "bodlonodd Hughes ar roi enw dyffryn ei gartref, Ceiriog, rhwng ei enw cyntaf a’i gyfenw.[[cite:f20a-dwb-ceiriog]]",
        "Hyd yn oed cyn gadael cartref roedd wedi ysgrifennu telynegion i Baner Cymru a’r Greal a golygu colofn "
        "farddoniaeth y Greal hefyd. Roedd ei gerdd fuddugol yn 1852, Paul o flaen Agrippa, yn null Milton fel cymaint o "
        "gerddi Cymraeg hanner cyntaf y ganrif, a Chreuddynfab a’i dysgodd i adael yr arddull honno.[[cite:f20a-dwb-ceiriog]]",
        "## Crefft y gân",
        "Yn Y Bardd a’r Cerddor ysgrifennodd ysgrif o gyngor, Awgrymiadau Ynghylch Ysgrifenu Caneuon a Geiriau i "
        "Gerddoriaeth, ar y grefft o roi geiriau ar alaw. Nid oedd yn deall techneg cerddoriaeth, ond chwiliodd hanes yr hen "
        "alawon a’r telynorion a’u canai, a chasglodd hwiangerddi hefyd.[[cite:f20a-dwb-ceiriog]]",
        "Heblaw ei restr o 1,195 o alawon, daliai fod rhwng trigain a chant o alawon nad oedd neb yn gwybod pwy a’u "
        "lluniodd. Dywed y Bywgraffiadur ei bod yn gwbl amhosibl deall ei farddoniaeth heb gofio ei gariad at gasglu hen "
        "alawon.[[cite:f20a-dwb-ceiriog]]",
        "## Ei ddyffryn",
        "Gwlad fryniog oedd y dyffryn a roddodd ei enw iddo. Yn 1849, y flwyddyn yr aeth i Fanceinion, disgrifiodd Samuel "
        "Lewis blwyf Llanarmon Dyffryn Ceiriog: tua 10,000 erw, y rhan uchaf yn fryniog iawn ac yn rhostir, lle cedwid "
        "miloedd lawer o ddefaid, a’r rhan isaf yn dir da lle tyfai pob math o ŷd. Rhedai afon Ceiriog ar ei draws, a nentydd "
        "Rhyd Wilym, Cwmeger a Llawenog yn ei bwydo.[[cite:f20a-lewis-llanarmon]]",
        "Roedd yr eglwys wedi’i chysegru i Sant Garmon, a thua deugain llath i’r gorllewin ohoni, yn y fynwent, safai tomen "
        "fawr y dywedid mai bedd Garmon ei hun ydoedd. Cynhelid ffeiriau yn y plwyf dair gwaith y flwyddyn.[[cite:f20a-lewis-llanarmon]]",
        "Dyma’r bywyd gwlad o ddefaid, bryniau a chaeau bach y dysgodd Ceiriog ganu amdano, yn syml ac yn naturiol, pan "
        "drodd Creuddynfab ef at gariad, bywyd gwlad a gwladgarwch.[[cite:f20a-lewis-llanarmon]][[cite:pi-ceir-dwb]]",
        "## Llanwnnog",
        "Daeth ei oes i ben ymhlith bryniau sir Drefaldwyn, ger y lein fach i fwyngloddiau’r Fan a fu dan ei ofal. Claddwyd "
        "ef yn Llanwnnog, plwyf ar lan Hafren ger Caersws, y daw enw ei eglwys oddi wrth Sant Gwynnog, aelod o gynulleidfa "
        "Cadog yn y chweched ganrif.[[cite:f20a-lewis-llanwnnog]][[cite:f20a-dwb-ceiriog]]",
        "Disgrifiodd Lewis ei fryniau uchel a’i dri llyn, Llyn Mawr, Llyn Tarw a Llyn Du, a nant Carno yn rhedeg i lawr i "
        "gyfarfod â Hafren ger Caersws.[[cite:f20a-lewis-llanwnnog]]",
        "Ym mlwyddyn ei farw cyhoeddodd Isaac Foulkes, Llyfrbryf, y llyfr cyntaf am ei fywyd, John Ceiriog Hughes: ei fywyd, "
        "ei athrylith, a’i waith, yn Lerpwl. Casglwyd ei waith, a ymddangosodd gyntaf mewn llyfrynnau, yn gyfrolau, ac o "
        "ddyffryn Ceiriog hyd y bryniau uwch Caersws teithiodd ei ganeuon gyda’r hen alawon a garai.[[cite:f20a-dwb-ceiriog]]",
    ],
)

# ================================================================ battles/dinas-newydd
_c("f20a-lloyd1-hywel", ("Lloyd", "Lloyd"), "A History of Wales, vol. I, pp. 334–337", LLOYD,
   ("Hywel’s visit to Rome in 928 (‘Higuel rex perrexit ad romam’) finds no true parallel in the life of any other Welsh "
    "prince; Cyngen of Powys and the Hywel of 886 died at Rome, but Hywel returned to rule with vigour and marked "
    "intelligence for twenty years and must have been in his prime; he made Alfred, who had twice visited Rome as a boy and "
    "kept the connection by gifts to the holy see, his model; about 926 or 927 Athelstan summoned the leading Welsh princes "
    "to Hereford, imposed a tribute of gold, silver, cattle, hunting dogs and hawks, and fixed the Wye as the boundary "
    "there; Idwal and Hywel ruled North and South Wales under Athelstan’s overlordship; in 942 Idwal, never easy under the "
    "English supremacy, seems to have revolted against the new king Edmund, and he and his brother Elisedd were slain; "
    "Hywel then became, as the codes term him, ‘by the grace of God ruler of all Wales’; English influence betrays itself even in the naming of his sons, for Edwin ap Hywel Dda bore an English name, possibly given out of compliment to the young son of Edward the Elder who perished in 933.",
    "Nid oes gwir gyfatebiaeth i daith Hywel i Rufain yn 928 ym mywyd unrhyw dywysog Cymreig arall; bu farw Cyngen o Bowys "
    "a Hywel 886 yn Rhufain, ond dychwelodd Hywel i deyrnasu’n egnïol ac yn ddeallus am ugain mlynedd; Alffred, a fu yn "
    "Rhufain ddwywaith yn fachgen, oedd ei batrwm; tua 926 neu 927 galwodd Athelstan brif dywysogion Cymru i Henffordd, "
    "gosod teyrnged o aur, arian, gwartheg, cŵn hela a hebogau, a gwneud Gwy yn ffin yno; teyrnasai Idwal a Hywel yn y "
    "gogledd a’r de dan Athelstan; yn 942 cododd Idwal yn erbyn y brenin newydd Edmund, a lladdwyd ef a’i frawd Elisedd; "
    "daeth Hywel wedyn, yng ngeiriau’r llyfrau cyfraith, yn rheolwr Cymru gyfan drwy ras Duw; dug mab Hywel, Edwin, enw Saesneg, efallai er clod i fab ifanc Edward yr Hynaf a fu farw yn 933."),
   "https://archive.org/details/historyofwalesfr01lloyuoft")

ADD["battle:dinasnewydd921"] = dict(
    en=[
        "## Hywel’s Road to Rome",
        "Seven years after the battle of the new fort, the king of the new Deheubarth made a journey that no other Welsh "
        "king of his age made and came home from. The Welsh Annals say simply, under AD 928, that King Hywel went to Rome, "
        "and Lloyd thought the date might well be right.[[cite:f20a-lloyd1-hywel]]",
        "Two Welsh kings before him had gone to Rome, Cyngen of Powys and a Hywel of AD 886, but both of them died there, so "
        "their journeys were made at the close of their lives. Hywel’s was different. He came home and ruled with vigour and "
        "marked intelligence for twenty years more, and he must have been in the prime of life when he went.[[cite:f20a-lloyd1-hywel]]",
        "Lloyd believed that Hywel took Alfred of Wessex as his model. Alfred had twice been to Rome as a boy and kept up the "
        "link with gifts to the Holy See, and Hywel followed him along the same road.[[cite:f20a-lloyd1-hywel]]",
        "## Hereford and the Wye",
        "At home the Welsh kings now faced a stronger English king. Athelstan followed Edward, and about AD 926 or 927 he "
        "summoned the leading Welsh kings to Hereford. There, the later account says, he laid on them a tribute of gold, "
        "silver, cattle, hunting dogs and hawks, and fixed the Wye as the boundary between the two peoples in that part of "
        "the land.[[cite:f20a-lloyd1-hywel]]",
        "Hywel answered with patience and skill. From AD 928 to 949 his name stands on every English charter that has Welsh "
        "witnesses, and always first among them, often with Idwal Foel and Morgan ab Owain of Morgannwg beside him. He led no "
        "army across the border, and he kept his fellow kings loyal to Athelstan even in AD 937, when the Scots, the Danes "
        "and the Britons of Strathclyde joined against Wessex.[[cite:b3c-lloyd-athelstan]]",
        "In those charters the names of the Welsh kings were often set before those of the English earls and thegns, and "
        "sometimes even before the bishops. English ways reached into Hywel’s own family too: one of his sons bore an "
        "English name, Edwin, given perhaps, Lloyd thought, as a compliment to the young son of Edward the Elder who died in "
        "AD 933.[[cite:b3c-lloyd-athelstan]][[cite:f20a-lloyd1-hywel]]",
        "## Ruler of All Wales",
        "For as long as Idwal Foel lived, the two grandsons of Rhodri ruled side by side, Idwal in the north and Hywel in "
        "the south. In AD 942 Idwal rose against the new English king Edmund, and he and his brother Elisedd both fell in "
        "battle.[[cite:f20a-lloyd1-hywel]]",
        "After that Hywel became what the law books call him, ‘by the grace of God ruler of all Wales’. The kingdom that "
        "took shape in the years of Dinas Newydd had grown into the rule of the king whose name the laws of Wales still "
        "bear.[[cite:f20a-lloyd1-hywel]]",
        "## The Opening of a Great Reign",
        "So the one line for AD 921 belongs to the opening of a great reign. Whatever new stronghold gave the battle its "
        "name, and whoever fought there, the years that followed it were the years of Hywel Dda, the king who went to Rome and came home to give his name to the laws.[[cite:b3c-ac-914]][[cite:f20a-lloyd1-hywel]]",
    ],
    cy=[
        "## Ffordd Hywel i Rufain",
        "Saith mlynedd ar ôl brwydr y gaer newydd, aeth brenin y Deheubarth newydd ar daith na wnaeth, ac na ddychwelodd "
        "ohoni, yr un brenin Cymreig arall yn ei oes. Dywed Annales Cambriae yn syml, dan 928 OC, fod y Brenin Hywel wedi "
        "mynd i Rufain, a thybiai Lloyd fod y dyddiad yn debyg o fod yn gywir.[[cite:f20a-lloyd1-hywel]]",
        "Roedd dau frenin o Gymru wedi mynd i Rufain o’i flaen, Cyngen o Bowys a Hywel o 886 OC, ond bu farw’r ddau yno, "
        "felly ar ddiwedd eu hoes y teithiasant. Roedd taith Hywel yn wahanol. Daeth adref a theyrnasu’n egnïol ac yn "
        "ddeallus am ugain mlynedd arall, a rhaid ei fod yn ei anterth pan aeth.[[cite:f20a-lloyd1-hywel]]",
        "Credai Lloyd mai Alffred o Wessex oedd patrwm Hywel. Roedd Alffred wedi bod yn Rhufain ddwywaith yn fachgen ac wedi "
        "cadw’r cysylltiad â rhoddion i’r Esgobaeth Sanctaidd, a dilynodd Hywel ef ar hyd yr un ffordd.[[cite:f20a-lloyd1-hywel]]",
        "## Henffordd a Gwy",
        "Gartref roedd brenhinoedd Cymru bellach yn wynebu brenin cryfach yn Lloegr. Dilynodd Athelstan Edward, a thua 926 "
        "neu 927 OC galwodd brif frenhinoedd Cymru i Henffordd. Yno, medd yr hanes diweddarach, gosododd arnynt deyrnged o "
        "aur, arian, gwartheg, cŵn hela a hebogau, a gwneud afon Gwy yn ffin rhwng y ddwy genedl yn y rhan honno o’r "
        "wlad.[[cite:f20a-lloyd1-hywel]]",
        "Atebodd Hywel ag amynedd a medr. O 928 hyd 949 OC mae ei enw ar bob siarter Saesneg sydd â thystion Cymreig, a "
        "hynny bob amser yn gyntaf, yn aml gydag Idwal Foel a Morgan ab Owain o Forgannwg wrth ei ochr. Ni arweiniodd fyddin "
        "dros y ffin, a chadwodd ei gyd-frenhinoedd yn deyrngar i Athelstan hyd yn oed yn 937 OC, pan ymunodd y Sgotiaid, y "
        "Daniaid a Brythoniaid Ystrad Clud yn erbyn Wessex.[[cite:b3c-lloyd-athelstan]]",
        "Yn y siarteri hynny gosodid enwau brenhinoedd Cymru’n aml o flaen enwau ieirll a thegnau Lloegr, ac weithiau hyd "
        "yn oed o flaen yr esgobion. Cyrhaeddodd ffyrdd Lloegr deulu Hywel ei hun hefyd: dug un o’i feibion enw Saesneg, "
        "Edwin, a roddwyd efallai, yn nhyb Lloyd, er clod i fab ifanc Edward yr Hynaf a fu farw yn 933 OC.[[cite:b3c-lloyd-athelstan]][[cite:f20a-lloyd1-hywel]]",
        "## Rheolwr Cymru gyfan",
        "Tra bu Idwal Foel fyw, teyrnasai dau ŵyr Rhodri ochr yn ochr, Idwal yn y gogledd a Hywel yn y de. Yn 942 OC cododd "
        "Idwal yn erbyn Edmund, brenin newydd Lloegr, a syrthiodd ef a’i frawd Elisedd mewn brwydr.[[cite:f20a-lloyd1-hywel]]",
        "Wedi hynny daeth Hywel yn yr hyn a’i gelwir yn y llyfrau cyfraith, rheolwr Cymru gyfan drwy ras Duw. Roedd y "
        "deyrnas a ffurfiwyd ym mlynyddoedd Dinas Newydd wedi tyfu’n deyrnas y brenin y mae cyfreithiau Cymru’n dwyn ei enw "
        "o hyd.[[cite:f20a-lloyd1-hywel]]",
        "## Dechrau teyrnasiad mawr",
        "Felly mae’r un llinell dan 921 OC yn perthyn i ddechrau teyrnasiad mawr. Pa gaer newydd bynnag a roddodd ei henw i’r "
        "frwydr, a phwy bynnag a ymladdodd yno, blynyddoedd Hywel Dda oedd y blynyddoedd a’i dilynodd, y brenin a aeth i Rufain ac a ddaeth adref i roi ei enw i’r cyfreithiau.[[cite:b3c-ac-914]][[cite:f20a-lloyd1-hywel]]",
    ],
)

# ================================================================ people/riothamus
_c("f20a-wcd-riothamus", ("Welsh Classical Dictionary", "Welsh Classical Dictionary"),
   "A Welsh Classical Dictionary: Riothamus; Mansuetus", WCD,
   ("Mansuetus, a ‘Bishop of the Britons’, attended the Council of Tours in A.D. 461; there is no sign he was a Briton of "
    "the Island, and it seems safe to conclude he represented the Britons of Armorica, the first tangible evidence of "
    "Britons there (Oman); Armorica was in the archbishopric of Tours; Gams lists for Vannes ‘461 Mansuetus, ep. sedis "
    "Britonum’ beside Paternus, the ordinary bishop of the city, so Mansuetus was perhaps bishop of the Britons near "
    "Vannes. Riothamus: in 469 Sidonius records that Arvandus was accused of treason for inciting the Visigoths against "
    "‘the Britanni situated beyond the Loire’; Anthemius sought these Britons’ aid and their king came with 12,000 men, a "
    "number which, even if exaggerated, shows a large colony already in Armorica; he reached Bourges and was there some "
    "time, as Sidonius wrote to him; the Visigoths defeated him at Déols in the Indre so that he was forced to fly; Gregory "
    "of Tours does not name him; he then disappears from history, but his countrymen remained in Armorica, as many later "
    "notices show; the mention of ships led Gibbon (Decline and Fall, ch. 36) to make him an insular Briton, but see De la "
    "Borderie, Histoire de Bretagne, and Oman. Riwal: the twelfth-century second Life of St Winnoc gives his genealogy, ‘Now this Riwalus, coming from the transmarine Britons with many ships, occupied the whole of Lesser Britain in the time of Clotharius, king of the Franks, the son of king Clodoveus. This Riwalus begat a son named Derochus and Derochus begat Riatham. Riatham begat Ionas, and Ionas begat Iudwalus’; Riwal was an early settler in the north of Brittany, later called Domnonée.",
    "Mynychodd Mansuetus, ‘Esgob y Brythoniaid’, Gyngor Tours yn 461 OC; nid oes arwydd mai Brython o’r Ynys ydoedd, ac "
    "mae’n ddiogel tybio mai cynrychioli Brythoniaid Armorica a wnâi, y dystiolaeth sicr gyntaf o Frythoniaid yno; roedd "
    "Armorica yn archesgobaeth Tours; rhestra Gams dan Vannes ‘461 Mansuetus, ep. sedis Britonum’ wrth ochr Paternus, "
    "esgob y ddinas. Riothamus: yn 469 cofnoda Sidonius gyhuddo Arvandus o frad am annog y Fisigothiaid yn erbyn y "
    "Brythoniaid y tu hwnt i Loire; ceisiodd Anthemius gymorth y Brythoniaid hyn a daeth eu brenin â 12,000 o wŷr, rhif "
    "sydd, hyd yn oed os yw’n ormod, yn dangos gwladfa fawr eisoes yn Armorica; cyrhaeddodd Bourges a bu yno beth amser; "
    "trechodd y Fisigothiaid ef yn Déols, Indre, a gorfu iddo ffoi; nid yw Gregori o Tours yn ei enwi; diflanna o’r hanes "
    "wedyn, ond arhosodd ei gydwladwyr yn Armorica; gwnaeth sôn am longau i Gibbon ei gyfrif yn Frython o’r Ynys, ond "
    "gweler De la Borderie ac Oman. Riwal: rhydd ail Fuchedd Sant Winnoc (y ddeuddegfed ganrif) ei ach: daeth Riwal o blith y Brythoniaid dros y môr gyda llawer o longau a meddiannu Llydaw gyfan yn amser Clothar fab Clovis; Riwal oedd tad Deroch, Deroch tad Riatham, Riatham tad Ionas, ac Ionas tad Iudwal; ymsefydlwr cynnar yng ngogledd Llydaw, Domnonée yn ddiweddarach."),
   "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000")

ADD["person:riothamus"] = dict(
    en=[
        "## The Bishop of the Britons",
        "Riothamus did not lead his men into an empty land. Eight years before, in AD 461, a bishop named Mansuetus, "
        "‘Bishop of the Britons’, sat at the Council of Tours. Bartrum’s Welsh Classical Dictionary, following Oman, takes "
        "him for the bishop of the Britons of Armorica, and calls this the first sure evidence of Britons settled "
        "there.[[cite:f20a-wcd-riothamus]]",
        "Armorica lay in the province of the archbishop of Tours. A later list of the bishops of Vannes names Mansuetus in "
        "AD 461 as bishop of the see of the Britons, beside Paternus, the bishop of the city, and Bartrum thought that "
        "Mansuetus may have served the Britons who lived round about Vannes.[[cite:f20a-wcd-riothamus]]",
        "## Twelve Thousand Men",
        "So when the emperor Anthemius looked for help against Euric in AD 469, there were Britons close at hand to answer "
        "him. Bartrum notes that the number Jordanes gives, twelve thousand men, even if it is too high, shows that a large "
        "colony of Britons was already settled in Armorica.[[cite:f20a-wcd-riothamus]][[cite:jordanes-mierow]]",
        "Riothamus reached Bourges, and Bartrum thought he stayed there for some time, since Sidonius wrote to him there. "
        "It was in the same year, AD 469, that Arvandus was accused of treason before Anthemius for urging the Visigoths to "
        "fall on ‘the Britanni situated beyond the Loire’.[[cite:f20a-wcd-riothamus]]",
        "## Déols",
        "The end came at Déols, in what is now the department of the Indre. There the Visigoths came up against Riothamus "
        "and beat him, and he was forced to withdraw. Gregory of Tours, who does not name him, remembered only that the "
        "Britons were driven from Bourges and that many of them were slain at the village of "
        "Déols.[[cite:f20a-wcd-riothamus]][[cite:g28-gregory]]",
        "After that Riothamus passes out of history. Yet his countrymen stayed on in Armorica, as many later records show, "
        "and the land around them was becoming Llydaw.[[cite:f20a-wcd-riothamus]]",
        "## Island Briton or Armorican?",
        "Scholars have long argued over where he came from. Because Jordanes speaks of ships and of landing, Edward Gibbon, "
        "in his Decline and Fall, made Riothamus a Briton of the island itself. Others, among them De la Borderie, the "
        "historian of Brittany, and Charles Oman, looked to Armorica instead.[[cite:f20a-wcd-riothamus]]",
        "Either way, he stood where the two Britains met, the island and the new land across the sea. A bishop of the "
        "Britons at Tours, a king of the Britons at Bourges, and a people who stayed on beyond the Loire: together they show "
        "how far the Britons had carried their name into Gaul in the years when Rome was failing.[[cite:f20a-wcd-riothamus]]",
        "## Riwal and His Line",
        "The Britons kept coming after him. A Life of Saint Winnoc, written in the twelfth century, tells of Riwal, who "
        "came ‘from the transmarine Britons with many ships’ and took the whole of Lesser Britain in the time of Clothar, "
        "king of the Franks, the son of Clovis.[[cite:f20a-wcd-riothamus]]",
        "The same Life gives his line: Riwal was the father of Deroch, Deroch of Riatham, Riatham of Ionas, and Ionas of "
        "Iudwal. Riwal settled in the north of Brittany, the land later called Domnonée, and the Riatham of this line bore "
        "the very name that Riothamus had made famous.[[cite:f20a-wcd-riothamus]]",
    ],
    cy=[
        "## Esgob y Brythoniaid",
        "Nid i wlad wag yr arweiniodd Riothamus ei wŷr. Wyth mlynedd ynghynt, yn 461 OC, eisteddai esgob o’r enw Mansuetus, "
        "‘Esgob y Brythoniaid’, yng Nghyngor Tours. Mae Welsh Classical Dictionary Bartrum, gan ddilyn Oman, yn ei gyfrif "
        "yn esgob Brythoniaid Armorica, ac yn galw hyn y dystiolaeth sicr gyntaf fod Brythoniaid wedi ymsefydlu "
        "yno.[[cite:f20a-wcd-riothamus]]",
        "Roedd Armorica yn nhalaith archesgob Tours. Mae rhestr ddiweddarach o esgobion Vannes yn enwi Mansuetus yn 461 OC "
        "yn esgob esgobaeth y Brythoniaid, wrth ochr Paternus, esgob y ddinas, a thybiai Bartrum efallai mai gwasanaethu’r "
        "Brythoniaid a drigai o gwmpas Vannes a wnâi Mansuetus.[[cite:f20a-wcd-riothamus]]",
        "## Deuddeng mil o wŷr",
        "Felly pan geisiodd yr ymerawdwr Anthemius gymorth yn erbyn Euric yn 469 OC, roedd Brythoniaid wrth law i’w ateb. "
        "Noda Bartrum fod y rhif a rydd Jordanes, deuddeng mil o wŷr, hyd yn oed os yw’n rhy uchel, yn dangos bod gwladfa "
        "fawr o Frythoniaid eisoes wedi ymsefydlu yn Armorica.[[cite:f20a-wcd-riothamus]][[cite:jordanes-mierow]]",
        "Cyrhaeddodd Riothamus Bourges, a thybiai Bartrum iddo aros yno beth amser, gan i Sidonius ysgrifennu ato yno. Yn yr "
        "un flwyddyn, 469 OC, y cyhuddwyd Arvandus o frad gerbron Anthemius am annog y Fisigothiaid i ymosod ar ‘the Britanni "
        "situated beyond the Loire’.[[cite:f20a-wcd-riothamus]]",
        "## Déols",
        "Daeth y diwedd yn Déols, yn yr hyn sydd heddiw’n département Indre. Yno daeth y Fisigothiaid yn erbyn Riothamus a’i "
        "drechu, a gorfu iddo gilio. Cofiai Gregori o Tours, nad yw’n ei enwi, yn unig fod y Brythoniaid wedi’u gyrru o "
        "Bourges a bod llawer ohonynt wedi’u lladd ym mhentref Déols.[[cite:f20a-wcd-riothamus]][[cite:g28-gregory]]",
        "Wedi hynny mae Riothamus yn diflannu o’r hanes. Eto arhosodd ei gydwladwyr yn Armorica, fel y dengys llawer o "
        "gofnodion diweddarach, ac roedd y wlad o’u cwmpas yn troi’n Llydaw.[[cite:f20a-wcd-riothamus]]",
        "## Brython o’r Ynys neu o Armorica?",
        "Bu ysgolheigion yn dadlau’n hir o ble y daeth. Am fod Jordanes yn sôn am longau ac am lanio, gwnaeth Edward Gibbon, "
        "yn ei Decline and Fall, Riothamus yn Frython o’r ynys ei hun. Edrychodd eraill, yn eu plith De la Borderie, "
        "hanesydd Llydaw, a Charles Oman, at Armorica yn hytrach.[[cite:f20a-wcd-riothamus]]",
        "Y naill ffordd neu’r llall, safai lle cyfarfu’r ddwy Brydain, yr ynys a’r wlad newydd dros y môr. Esgob y "
        "Brythoniaid yn Tours, brenin y Brythoniaid yn Bourges, a phobl a arhosodd y tu hwnt i Loire: gyda’i gilydd maent yn "
        "dangos mor bell y cariodd y Brythoniaid eu henw i Gâl yn y blynyddoedd pan oedd Rhufain yn methu.[[cite:f20a-wcd-riothamus]]",
        "## Riwal a’i linach",
        "Daliodd y Brythoniaid i ddod ar ei ôl. Mae Buchedd Sant Winnoc, a ysgrifennwyd yn y ddeuddegfed ganrif, yn sôn am "
        "Riwal, a ddaeth ‘from the transmarine Britons with many ships’ a meddiannu Llydaw gyfan yn amser Clothar, brenin y "
        "Ffranciaid, mab Clovis.[[cite:f20a-wcd-riothamus]]",
        "Mae’r un Fuchedd yn rhoi ei linach: Riwal oedd tad Deroch, Deroch tad Riatham, Riatham tad Ionas, ac Ionas tad "
        "Iudwal. Ymsefydlodd Riwal yng ngogledd Llydaw, y wlad a elwid wedyn yn Domnonée, ac roedd Riatham y llinach hon yn "
        "dwyn yr union enw a wnaethai Riothamus yn enwog.[[cite:f20a-wcd-riothamus]]",
    ],
)

# ================================================================ battles/st-davids-raided-by-the-english
_c("f20a-lloyd1-veil", ("Lloyd", "Lloyd"), "A History of Wales, vol. I, pp. 346–347", LLOYD,
   ("On the death of Maredudd ab Owain (999) his work was entirely undone; Gwynedd was regained by Cynan ap Hywel ab Ieuaf, "
    "a scion of Idwal the Bald, who ruled for six years (999–1005), ‘while a veil falls over the history of Deheubarth which "
    "suggests the beginning of a period of anarchy’; what is most noteworthy is the success of men out of the direct line of "
    "succession from Rhodri the Great in seizing royal authority in Gwynedd and Deheubarth; such a one was Aeddan ap "
    "Blegywryd, who, after a reign of uncertain length, fell to Llywelyn ap Seisyll in 1018.",
    "Pan fu farw Maredudd ab Owain (999) dadwnaed ei waith yn llwyr; adenillwyd Gwynedd gan Gynan ap Hywel ab Ieuaf, o "
    "linach Idwal Foel, a deyrnasodd chwe blynedd (999–1005), tra bo llen yn disgyn dros hanes Deheubarth, arwydd o "
    "ddechrau cyfnod o anhrefn; y peth mwyaf nodedig yw llwyddiant dynion y tu allan i linach uniongyrchol Rhodri Mawr i "
    "gipio awdurdod brenhinol; un felly oedd Aeddan ap Blegywryd, a syrthiodd, ar ôl teyrnasiad o hyd ansicr, i Lywelyn ap "
    "Seisyll yn 1018."),
   "https://archive.org/details/historyofwalesfr01lloyuoft")

ADD["battle:mynyw1012"] = dict(
    en=[
        "## The Most Famous King of the Britons",
        "To see why the church of Dewi lay open to raiders in 1012, it helps to look back a generation. From AD 986 to 999 "
        "Maredudd ab Owain held both North and South Wales, and, in Lloyd’s words, ‘opposed a bold front both to the English "
        "and to the Norse buccaneers’.[[cite:b3d-lloyd1-maredudd]]",
        "He led a raid into Maes Hyfaidd, by Radnor, and when the sea-rovers carried off his people he redeemed the captives "
        "with a large ransom. The Bruts call him ‘the most famous king of the Britons’, and Lloyd thought him not "
        "undeserving of the title.[[cite:b3d-lloyd1-maredudd]]",
        "Yet even his reign was a troubled one. Attacks came from abroad, and at home there were those who wished to put his "
        "nephew Edwin ab Einion in his place, or to win Gwynedd back for the sons of Meurig ab Idwal and the old line of the "
        "north.[[cite:b3d-lloyd1-maredudd]]",
        "## A Veil over Deheubarth",
        "When Maredudd died in AD 999, his work was undone. Gwynedd went back to the line of Idwal Foel, in Cynan ap Hywel, who "
        "ruled there for six years, while over Deheubarth, Lloyd wrote, ‘a veil falls’, a sign of the beginning of a time of "
        "great disorder.[[cite:f20a-lloyd1-veil]]",
        "In those years men from outside the old royal line of Rhodri Mawr took power in the south and in the north. One of "
        "them, Aeddan ap Blegywryd, ruled for some years, though nobody knows how many, until Llywelyn ap Seisyll overcame "
        "him in 1018.[[cite:f20a-lloyd1-veil]]",
        "The raid of Entris and Ubis on Mynyw fell in those dark years, when the history of Deheubarth is hidden from us, "
        "and the chronicle names no king of the south who came to the defence of the church.[[cite:f20a-lloyd1-veil]][[cite:b3d-brut-1011]]",
        "## Llywelyn ap Seisyll",
        "The man who brought order back to the south was Llywelyn ap Seisyll. Nothing is known of his father, but his mother "
        "Prawst was, by the pedigrees, a granddaughter of Anarawd, and he married Angharad, the daughter of King "
        "Maredudd.[[cite:b3d-lloyd1-princes]]",
        "By his own energy he won a commanding place in Wales. He overcame Aeddan, and at Abergwili in 1022 he beat Rhain, "
        "an Irishman who claimed to be a son of Maredudd. He died in 1023, but his rule, Lloyd wrote, ‘was long remembered "
        "by his fellow-countrymen’, and the Bruts tell of the prosperity of the Cymry in his day.[[cite:b3d-lloyd1-princes]]",
        "His son Gruffudd, Lloyd thought, drew both his ambition and a great advantage at the start from his father’s "
        "fame.[[cite:b3d-lloyd1-princes]]",
        "## The Annals Kept",
        "Through all these changes of kings, the clergy of Mynyw went on keeping their annals, and the Welsh chronicle of "
        "those years was built on them. The chronicle and pedigrees now in Harleian MS 3859 were put together in the reign of "
        "Owain ap Hywel Dda, Hywel’s son: the first pedigree is Owain’s own, running back through Rhodri Mawr and Maelgwn to "
        "Cunedda, and the second his mother’s, reaching back to Voteporix of Dyfed. Owain wished to show himself the one "
        "lawful heir of the old royal lines of north and south.[[cite:b3c-lloyd-annals]] It is through that careful record that the raid of Entris "
        "and Ubis is remembered at all, and the church that suffered it is the reason the raiders’ names were ever written "
        "down.[[cite:b3d-brut-1011]]",
    ],
    cy=[
        "## Brenin enwocaf y Brytaniaid",
        "I weld pam roedd eglwys Dewi yn agored i ysbeilwyr yn 1012, mae’n help edrych yn ôl genhedlaeth. O 986 hyd 999 OC "
        "daliai Maredudd ab Owain Ogledd a De Cymru, ac, yng ngeiriau Lloyd, safodd yn wrol yn erbyn y Saeson a môr-ladron y "
        "Gogledd fel ei gilydd.[[cite:b3d-lloyd1-maredudd]]",
        "Arweiniodd gyrch i Faes Hyfaidd, ger Maesyfed, a phan gipiodd y môr-ladron ei bobl prynodd y caethion yn ôl â "
        "phridwerth mawr. Geilw’r Brutiau ef yn ‘clotuorussaf vrenhin y brytanyeit’, a thybiai Lloyd ei fod yn haeddu’r "
        "teitl.[[cite:b3d-lloyd1-maredudd]]",
        "Eto bu ei deyrnasiad yntau’n un helbulus. Deuai ymosodiadau o’r tu allan, a gartref roedd rhai am roi ei nai Edwin "
        "ab Einion yn ei le, neu ennill Gwynedd yn ôl i feibion Meurig ab Idwal a hen linach y gogledd.[[cite:b3d-lloyd1-maredudd]]",
        "## Llen dros Ddeheubarth",
        "Pan fu farw Maredudd yn 999 OC, dadwnaed ei waith. Aeth Gwynedd yn ôl i linach Idwal Foel, yng Nghynan ap Hywel, a "
        "deyrnasodd yno chwe blynedd, tra bo llen, meddai Lloyd, yn disgyn dros Ddeheubarth, arwydd o ddechrau cyfnod o "
        "anhrefn mawr.[[cite:f20a-lloyd1-veil]]",
        "Yn y blynyddoedd hynny cipiodd dynion y tu allan i hen linach frenhinol Rhodri Mawr rym yn y de ac yn y gogledd. "
        "Teyrnasodd un ohonynt, Aeddan ap Blegywryd, am rai blynyddoedd, er na ŵyr neb faint, nes i Lywelyn ap Seisyll ei "
        "orchfygu yn 1018.[[cite:f20a-lloyd1-veil]]",
        "Yn y blynyddoedd tywyll hynny y daeth cyrch Entris ac Ybis ar Fynyw, pan yw hanes Deheubarth ynghudd rhagom, ac "
        "nid yw’r cronicl yn enwi’r un brenin o’r de a ddaeth i amddiffyn yr eglwys.[[cite:f20a-lloyd1-veil]][[cite:b3d-brut-1011]]",
        "## Llywelyn ap Seisyll",
        "Llywelyn ap Seisyll a ddaeth â threfn yn ôl i’r de. Ni wyddys dim am ei dad, ond roedd ei fam Prawst, yn ôl yr "
        "achau, yn wyres i Anarawd, a phriododd ef Angharad, merch y Brenin Maredudd.[[cite:b3d-lloyd1-princes]]",
        "Drwy ei egni ei hun enillodd le blaenllaw yng Nghymru. Gorchfygodd Aeddan, ac yn Abergwili yn 1022 trechodd Rhain, "
        "Gwyddel a honnai ei fod yn fab i Faredudd. Bu farw yn 1023, ond cofiwyd ei deyrnasiad, meddai Lloyd, yn hir gan ei "
        "gydwladwyr, ac mae’r Brutiau’n sôn am lwyddiant y Cymry yn ei ddydd.[[cite:b3d-lloyd1-princes]]",
        "Tynnodd ei fab Gruffudd, yn nhyb Lloyd, ei uchelgais a mantais fawr ar y cychwyn o enwogrwydd ei "
        "dad.[[cite:b3d-lloyd1-princes]]",
        "## Cadw’r anodau",
        "Drwy’r holl newid brenhinoedd hyn, daliodd clerigwyr Mynyw ati i gadw eu hanodau, ac arnynt hwy yr adeiladwyd "
        "cronicl Cymreig y blynyddoedd hynny. Lluniwyd y cronicl a’r achau sydd bellach yn llawysgrif Harley 3859 yn "
        "nheyrnasiad Owain ap Hywel Dda, mab Hywel: ach Owain ei hun yw’r gyntaf, yn mynd yn ôl drwy Rodri Mawr a Maelgwn at "
        "Gunedda, a’r ail ach ei fam, yn cyrraedd yn ôl at Voteporix o Ddyfed. Mynnai Owain ddangos mai ef oedd unig etifedd "
        "cyfreithlon hen linachau brenhinol y gogledd a’r de.[[cite:b3c-lloyd-annals]] Drwy’r cofnod gofalus hwnnw y cofir cyrch Entris ac "
        "Ybis o gwbl, a’r eglwys a’i dioddefodd yw’r rheswm yr ysgrifennwyd enwau’r ysbeilwyr erioed.[[cite:b3d-brut-1011]]",
    ],
)

# ================================================================ people/bertrand-russell
_c("f20a-mactutor-russell", ("MacTutor", "MacTutor"), "Bertrand Arthur William Russell, biography",
   ("MacTutor History of Mathematics, University of St Andrews", "MacTutor History of Mathematics, Prifysgol St Andrews"),
   ("Russell discovered the paradox that bears his name in May 1901, while working on his Principles of Mathematics "
    "(1903); it arose from the set of all sets which are not members of themselves, which, if it exists, is a member of "
    "itself if and only if it is not; to many mathematicians, including David Hilbert and Luitzen Brouwer, it appeared that "
    "no proof could be trusted, and much work in logic, set theory and the foundations of mathematics was prompted; his "
    "answer was the theory of types, arranging sentences into a hierarchy, first introduced in 1903 and maturely expressed "
    "in his 1908 article and in Principia Mathematica (1910, 1912, 1913), in which he and Whitehead gave detailed "
    "derivations of many major theorems in set theory and finite and transfinite arithmetic; his logicism held that all mathematical truths can be translated into logical truths and all mathematical proofs recast as logical proofs, and, like Frege, he identified numbers with classes of classes, so that 2 is the class of all two-membered classes; a fourth volume on geometry "
    "was planned but never completed; as a founder of analytic philosophy he showed how denoting phrases could be recast "
    "with first-order logic and stressed logical form; he became the third Earl Russell on his brother’s death in 1931; in "
    "1957 he was a prime organiser of the first Pugwash Conference, bringing together scientists concerned about the "
    "spread of nuclear weapons; in the 1950s and 1960s he became an inspiration to large numbers of idealistic youth, and "
    "remained a prominent public figure until his death at 97; his Autobiography appeared in three volumes, 1967–1969.",
    "Darganfu Russell y paradocs sy’n dwyn ei enw ym Mai 1901, wrth weithio ar The Principles of Mathematics (1903): set "
    "pob set nad yw’n aelod ohoni ei hun, sydd, os yw’n bod, yn aelod ohoni ei hun os nad yw, a dim ond os nad yw; i lawer "
    "o fathemategwyr, gan gynnwys Hilbert a Brouwer, ymddangosai na ellid ymddiried mewn unrhyw brawf; ei ateb oedd "
    "damcaniaeth teipiau, a gyflwynwyd yn 1903 ac a gafodd ei ffurf lawn yn 1908 ac yn Principia Mathematica; cynlluniwyd "
    "pedwaredd gyfrol ar geometreg ond ni orffennwyd hi; dangosodd sut i ail-lunio ymadroddion â rhesymeg; daeth yn drydydd "
    "Iarll Russell yn 1931; yn 1957 roedd yn un o brif drefnwyr Cynhadledd gyntaf Pugwash; yn y 1950au a’r 1960au "
    "ysbrydolodd lawer o bobl ifanc, a bu’n ffigur cyhoeddus amlwg hyd ei farw yn 97 oed; ymddangosodd ei Hunangofiant "
    "mewn tair cyfrol, 1967–1969."),
   "https://mathshistory.st-andrews.ac.uk/Biographies/Russell/")

ADD["person:bertrand-russell"] = dict(
    en=[
        "## The Paradox",
        "Before Principia Mathematica, Russell made the discovery that still bears his name. In May 1901, while he was "
        "working on The Principles of Mathematics, which came out in 1903, he found the paradox of the set of all sets that "
        "are not members of themselves: if such a set exists, it belongs to itself only if it does not.[[cite:f20a-mactutor-russell]]",
        "It seemed to shake the ground under the whole of mathematics. To many mathematicians, among them David Hilbert and "
        "Luitzen Brouwer, it seemed that no proof could be trusted if the logic beneath mathematics could contradict itself, "
        "and a great deal of work on logic and the foundations of mathematics in the years that followed began from "
        "it.[[cite:f20a-mactutor-russell]]",
        "Russell’s own answer was his theory of types, which set statements on a ladder of levels, so that a set could never "
        "be made to speak of itself. He first put it forward in 1903, and gave it its full form in an article of 1908 and in "
        "Principia.[[cite:f20a-mactutor-russell]]",
        "Behind Principia lay a bold idea. Every truth of mathematics, Russell held, could be written as a truth of logic, "
        "and every proof in mathematics as a proof in logic. Like Frege before him, he took numbers to be classes of "
        "classes, so that the number two is the class of all pairs.[[cite:f20a-mactutor-russell]] He and Whitehead built on "
        "the mathematical logic of Peano and Frege, and in 1908 he was made a Fellow of the Royal Society.[[cite:g51-nobel-russell]]",
        "## Logic for Philosophy",
        "He wanted logic to clear up the problems of philosophy as well as those of mathematics. He showed how a wide range "
        "of phrases that point to things could be rewritten with the tools of logic, and he taught that the logical form of "
        "a sentence can help to settle old puzzles.[[cite:f20a-mactutor-russell]]",
        "In Principia he and Whitehead worked out in detail many of the great theorems of set theory and of finite and "
        "transfinite arithmetic. A fourth volume, on geometry, was planned but never finished.[[cite:f20a-mactutor-russell]]",
        "## Earl Russell",
        "In 1931, on the death of his brother, he became the third Earl Russell.[[cite:f20a-mactutor-russell]] Cadw’s "
        "listing of Plas Penrhyn remembers him under that title, as philosopher, mathematician and social reformer, and the "
        "house is listed Grade II* partly because it was his last home.[[cite:g51-cadw-plaspenrhyn]]",
        "## Pugwash and the Committee of 100",
        "The manifesto of 1955 led on to a meeting of minds. In 1957 Russell was one of the chief organisers of the first "
        "Pugwash Conference, which brought together scientists troubled by the spread of nuclear weapons.[[cite:f20a-mactutor-russell]]",
        "In 1960 he set up the Committee of 100 to campaign against nuclear war.[[cite:pm-bru-cnd]] To great numbers of "
        "young people in the 1950s and 1960s he became an inspiration, MacTutor writes, and he remained a leading public "
        "figure until his death at the age of 97.[[cite:f20a-mactutor-russell]]",
        "His Autobiography came out in three volumes between 1967 and 1969, while his home was Plas Penrhyn above the "
        "estuary at Penrhyndeudraeth.[[cite:f20a-mactutor-russell]][[cite:g51-cadw-plaspenrhyn]] So the child born at "
        "Trellech ended his long life in Meirionnydd, and his ashes were scattered over the mountains of Wales.[[cite:g51-bbcarts-russell]]",
    ],
    cy=[
        "## Y paradocs",
        "Cyn Principia Mathematica, gwnaeth Russell y darganfyddiad sy’n dwyn ei enw o hyd. Ym Mai 1901, wrth weithio ar The "
        "Principles of Mathematics, a ymddangosodd yn 1903, daeth ar draws paradocs set pob set nad yw’n aelod ohoni ei hun: "
        "os yw set felly’n bod, mae’n perthyn iddi ei hun dim ond os nad yw’n perthyn.[[cite:f20a-mactutor-russell]]",
        "Ymddangosai fel petai’n siglo’r tir dan fathemateg gyfan. I lawer o fathemategwyr, yn eu plith David Hilbert a "
        "Luitzen Brouwer, ymddangosai na ellid ymddiried mewn unrhyw brawf os gallai’r rhesymeg dan fathemateg wrth-ddweud ei "
        "hun, a dechreuodd llawer iawn o waith ar resymeg a sylfeini mathemateg yn y blynyddoedd wedyn ohono.[[cite:f20a-mactutor-russell]]",
        "Ateb Russell ei hun oedd ei ddamcaniaeth teipiau, a osodai ddatganiadau ar ysgol o lefelau, fel na ellid byth wneud "
        "i set sôn amdani ei hun. Cyflwynodd hi gyntaf yn 1903, a rhoi ei ffurf lawn iddi mewn erthygl yn 1908 ac yn "
        "Principia.[[cite:f20a-mactutor-russell]]",
        "Y tu ôl i Principia roedd syniad beiddgar. Gellid ysgrifennu pob gwirionedd mathemategol, daliai Russell, yn "
        "wirionedd rhesymeg, a phob prawf mathemategol yn brawf rhesymeg. Fel Frege o’i flaen, cymerai mai dosbarthiadau o "
        "ddosbarthiadau yw rhifau, fel mai’r rhif dau yw dosbarth pob pâr.[[cite:f20a-mactutor-russell]] Adeiladodd ef a "
        "Whitehead ar resymeg fathemategol Peano a Frege, ac yn 1908 fe’i gwnaed yn Gymrawd y Gymdeithas "
        "Frenhinol.[[cite:g51-nobel-russell]]",
        "## Rhesymeg i athroniaeth",
        "Mynnai i resymeg glirio problemau athroniaeth yn ogystal â rhai mathemateg. Dangosodd sut y gellid ail-lunio llu o "
        "ymadroddion sy’n cyfeirio at bethau ag offer rhesymeg, a dysgodd y gall ffurf resymegol brawddeg helpu i ddatrys "
        "hen bosau.[[cite:f20a-mactutor-russell]]",
        "Yn Principia gweithiodd ef a Whitehead allan yn fanwl lawer o theoremau mawr damcaniaeth setiau a rhifyddeg "
        "feidraidd a thrawsfeidraidd. Cynlluniwyd pedwaredd gyfrol, ar geometreg, ond ni orffennwyd hi erioed.[[cite:f20a-mactutor-russell]]",
        "## Iarll Russell",
        "Yn 1931, pan fu farw ei frawd, daeth yn drydydd Iarll Russell.[[cite:f20a-mactutor-russell]] Mae rhestriad Cadw o "
        "Blas Penrhyn yn ei gofio dan y teitl hwnnw, yn athronydd, mathemategydd a diwygiwr cymdeithasol, ac mae’r tŷ wedi’i "
        "restru’n Radd II* yn rhannol am mai hwn oedd ei gartref olaf.[[cite:g51-cadw-plaspenrhyn]]",
        "## Pugwash a’r Pwyllgor 100",
        "Arweiniodd maniffesto 1955 at gyfarfod meddyliau. Yn 1957 roedd Russell yn un o brif drefnwyr Cynhadledd gyntaf "
        "Pugwash, a ddaeth â gwyddonwyr a boenai am ledaeniad arfau niwclear ynghyd.[[cite:f20a-mactutor-russell]]",
        "Yn 1960 sefydlodd y Pwyllgor 100 i ymgyrchu yn erbyn rhyfel niwclear.[[cite:pm-bru-cnd]] I nifer fawr o bobl ifanc "
        "yn y 1950au a’r 1960au daeth yn ysbrydoliaeth, medd MacTutor, a bu’n ffigur cyhoeddus blaenllaw hyd ei farw yn 97 "
        "oed.[[cite:f20a-mactutor-russell]]",
        "Ymddangosodd ei Hunangofiant mewn tair cyfrol rhwng 1967 a 1969, pan oedd ei gartref ym Mhlas Penrhyn uwchben yr "
        "aber ym Mhenrhyndeudraeth.[[cite:f20a-mactutor-russell]][[cite:g51-cadw-plaspenrhyn]] Felly gorffennodd y plentyn a "
        "aned yn Nhryleg ei oes hir ym Meirionnydd, a gwasgarwyd ei lwch dros fynyddoedd Cymru.[[cite:g51-bbcarts-russell]]",
    ],
)

# ================================================================ people/celer
_c("f20a-lewis-llangeler", ("Lewis 1849", "Lewis 1849"), "Llangeler (Llan-Geler)", LEWIS,
   ("Llangeler, a parish in the union of Newcastle Emlyn, Carmarthenshire, 5 miles from Newcastle Emlyn, with 1,747 people; "
    "on the north-western edge of the county and on the road from Carmarthen to Cardigan, bounded on the north by the "
    "Teifi, which divides it from Cardiganshire; undulating, embracing a portion of the fertile Vale of Teifi with its "
    "winding river, with brooks among the hills; a few hands in a slate quarry and two small factories; the tithes "
    "divided into two portions called the Grange and the Gwlâd; the rectory, after the foundation of St David’s College, "
    "Lampeter, appropriated to that college; the church, dedicated to St Celer, plain and neat, in good repair, sixty feet "
    "long and eighteen broad, with 360 sittings, many lately added; an ancient chapel of ease of St Mary, ‘Capel Mair’, "
    "entirely demolished; a monumental stone with an inscription in rude characters, said to be in the Welsh language, "
    "still remaining; about 6,414 acres; Llŷs Newydd an elegant mansion in grounds tastefully laid out; places of worship for Independents, Baptists and Calvinistic Methodists, and four Sunday schools, one, of the Church, in a schoolroom lately erected by subscription; near the church a spring called St Celer’s, formerly in great repute for its medicinal virtues.",
    "Llangeler, plwyf yn undeb Castellnewydd Emlyn, sir Gaerfyrddin, 5 milltir o Gastellnewydd Emlyn, gyda 1,747 o bobl; ar "
    "gwr gogledd-orllewinol y sir ac ar y ffordd o Gaerfyrddin i Aberteifi, a Theifi’n ffin iddo i’r gogledd; tir tonnog, "
    "yn cynnwys rhan o Ddyffryn Teifi ffrwythlon a’i afon droellog; ychydig yn gweithio mewn chwarel lechi a dwy ffatri "
    "fach; y degwm yn ddwy ran, y Grange a’r Gwlâd; y rheithoriaeth wedi’i rhoi i Goleg Dewi Sant, Llanbedr Pont Steffan; "
    "yr eglwys, i Sant Celer, yn blaen a thaclus, trigain troedfedd o hyd a deunaw o led, gyda 360 o seddau; hen gapel "
    "anwes i Fair, ‘Capel Mair’, wedi’i ddymchwel yn llwyr; maen coffa â llythrennau garw, yn Gymraeg meddir, yn aros; "
    "ger yr eglwys ffynnon Sant Celer, a fu gynt yn enwog am ei rhinwedd i iacháu."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp24-36")
_c("f20a-lbs-celer", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. II, pp. 102–103 and notes: S. Celer", LBS,
   ("Note 1: ‘There is a poem on the well by Gwynionydd in his Caniadau, Aberystwyth, 1867, p. 94.’ Note 8: there was a "
    "Celer, proconsul of Africa in 429, who is addressed by St Augustine in two epistles, and a Celer, captain of the "
    "body-guard to Anastasius, and consul in 508. Celer and Celert are forms of rare occurrence.",
    "Nodyn 1: mae cerdd i’r ffynnon gan Wynionydd yn ei Ganiadau, Aberystwyth, 1867, t. 94. Nodyn 8: roedd Celer yn "
    "broconswl Affrica yn 429 OC, yr ysgrifennodd Awstin Sant ddau lythyr ato, a Celer arall yn gapten gosgordd Anastasius ac "
    "yn gonswl yn 508. Ffurfiau prin yw Celer a Celert."),
   "https://archive.org/details/livesofbritishsa02bariuoft")

ADD["person:celer"] = dict(
    en=[
        "## The Parish in the Teifi Valley",
        "The people who came to Celer’s well came to a wide and lovely parish. When Samuel Lewis described Llangeler in "
        "1849 it had 1,747 people, and it lay in the north-west corner of Carmarthenshire, on the road from Carmarthen to "
        "Cardigan, five miles from Newcastle Emlyn.[[cite:f20a-lewis-llangeler]]",
        "The river Teifi divided it from Cardiganshire on the north. The land rose and fell in gentle hills, taking in part "
        "of the fertile Vale of Teifi with its winding river, and brooks ran among the hills. A few people worked in a slate "
        "quarry and in two small factories.[[cite:f20a-lewis-llangeler]]",
        "The parish covered about 6,414 acres, and in it stood Llysnewydd, a fine house set in well-laid-out grounds. Beside "
        "the parish church there were chapels of the Independents, the Baptists and the Calvinistic Methodists, and four "
        "Sunday schools, one of them, belonging to the Church, held in a schoolroom lately built by the gifts of the "
        "people.[[cite:f20a-lewis-llangeler]]",
        "The tithes of the parish were split into two portions, called the Grange and the Gwlâd, and after St David’s "
        "College was founded at Lampeter, the rectory was given to the college.[[cite:f20a-lewis-llangeler]]",
        "## The Church and Capel Mair",
        "Lewis found the church of Saint Celer a plain, neat building in good repair, sixty feet long and eighteen wide, "
        "with 360 sittings, many of them added in recent years. Near it was the spring called St Celer’s, which had once been "
        "in great repute for its healing virtues.[[cite:f20a-lewis-llangeler]]",
        "The parish had once had a chapel of ease as well, dedicated to Saint Mary and so called Capel Mair, but by 1849 it "
        "had been wholly pulled down. A memorial stone, carved with an inscription in rough letters and said to be in "
        "Cymraeg, still remained.[[cite:f20a-lewis-llangeler]]",
        "## The Well in Verse",
        "The well lived on in the poetry of the nineteenth century, long after the great summer gatherings that Lhuyd had "
        "described. The Lives of the British Saints notes a poem on Ffynnon Geler by the poet Gwynionydd, printed in his "
        "Caniadau at Aberystwyth in 1867.[[cite:sp-celer-lhuyd]][[cite:f20a-lbs-celer]]",
        "## A Rare Name",
        "Celer is a name found only rarely in Wales; Celer and Celert, the two authors note, are forms of rare occurrence. Yet it was a real name in the Roman world. The Lives of the British "
        "Saints notes a Celer who was proconsul of Africa in AD 429, to whom Saint Augustine wrote two letters, and another "
        "Celer who was captain of the bodyguard of the emperor Anastasius and consul in AD 508.[[cite:f20a-lbs-celer]]",
        "Nothing ties these men to the saint of Llangeler, and the authors did not claim that anything did. They show only "
        "that Celer was a true Latin name, borne by men of rank in the last years of the Western Empire.[[cite:f20a-lbs-celer]]",
        "## Kept in the Valley",
        "So the martyr of Llangeler is known to history through his church, his well and the people who came to it. The "
        "plain church by the Teifi, the spring beside it and the old name of the martyr’s church have kept his memory alive "
        "in the valley for more than seven hundred years.[[cite:f20a-lewis-llangeler]][[cite:sp-celer-lbs]]",
    ],
    cy=[
        "## Y plwyf yn Nyffryn Teifi",
        "I blwyf eang a hyfryd y deuai’r bobl at ffynnon Celer. Pan ddisgrifiodd Samuel Lewis Langeler yn 1849 roedd ganddo "
        "1,747 o bobl, ac roedd yng nghornel ogledd-orllewinol sir Gaerfyrddin, ar y ffordd o Gaerfyrddin i Aberteifi, bum "
        "milltir o Gastellnewydd Emlyn.[[cite:f20a-lewis-llangeler]]",
        "Gwahanai afon Teifi ef oddi wrth sir Aberteifi i’r gogledd. Codai a disgynnai’r tir yn fryniau tyner, gan gynnwys "
        "rhan o Ddyffryn Teifi ffrwythlon a’i afon droellog, a rhedai nentydd rhwng y bryniau. Gweithiai ychydig o bobl "
        "mewn chwarel lechi a dwy ffatri fach.[[cite:f20a-lewis-llangeler]]",
        "Roedd y plwyf yn cynnwys tua 6,414 erw, ac ynddo safai Llysnewydd, plasty braf mewn tiroedd wedi’u gosod yn dda. Ar "
        "wahân i eglwys y plwyf roedd capeli’r Annibynwyr, y Bedyddwyr a’r Methodistiaid Calfinaidd, a phedair ysgol Sul, "
        "ac un ohonynt, eiddo’r Eglwys, yn cyfarfod mewn ysgoldy a godwyd yn ddiweddar drwy roddion y bobl.[[cite:f20a-lewis-llangeler]]",
        "Roedd degwm y plwyf yn ddwy ran, y Grange a’r Gwlâd, ac wedi sefydlu Coleg Dewi Sant yn Llanbedr Pont Steffan, "
        "rhoddwyd y rheithoriaeth i’r coleg.[[cite:f20a-lewis-llangeler]]",
        "## Yr eglwys a Chapel Mair",
        "Cafodd Lewis eglwys Sant Celer yn adeilad plaen a thaclus mewn cyflwr da, trigain troedfedd o hyd a deunaw o led, "
        "gyda 360 o seddau, llawer ohonynt wedi’u hychwanegu’n ddiweddar. Gerllaw roedd y ffynnon a elwid yn ffynnon Sant "
        "Celer, a fu unwaith yn enwog am ei rhinwedd i iacháu.[[cite:f20a-lewis-llangeler]]",
        "Bu gan y plwyf gapel anwes hefyd, wedi’i gysegru i Fair ac felly’n cael ei alw’n Gapel Mair, ond erbyn 1849 roedd "
        "wedi’i dynnu i lawr yn llwyr. Roedd maen coffa, ag arysgrif mewn llythrennau garw y dywedid ei bod yn Gymraeg, yn "
        "aros o hyd.[[cite:f20a-lewis-llangeler]]",
        "## Y ffynnon mewn cân",
        "Bu’r ffynnon fyw ym marddoniaeth y bedwaredd ganrif ar bymtheg, ymhell ar ôl y cynulliadau haf mawr a ddisgrifiodd "
        "Lhuyd. Noda Lives of the British Saints gerdd i Ffynnon Geler gan y bardd Gwynionydd, a argraffwyd yn ei Ganiadau "
        "yn Aberystwyth yn 1867.[[cite:sp-celer-lhuyd]][[cite:f20a-lbs-celer]]",
        "## Enw prin",
        "Enw prin yng Nghymru yw Celer; ffurfiau anghyffredin yw Celer a Celert, medd y ddau awdur. Eto roedd yn enw go iawn yn y byd Rhufeinig. Noda Lives of the British Saints Celer "
        "a fu’n broconswl Affrica yn 429 OC, yr ysgrifennodd Awstin Sant ddau lythyr ato, a Celer arall a fu’n gapten gosgordd "
        "yr ymerawdwr Anastasius ac yn gonswl yn 508 OC.[[cite:f20a-lbs-celer]]",
        "Nid oes dim yn clymu’r dynion hyn wrth sant Llangeler, ac ni honnodd yr awduron fod dim. Dangosant yn unig fod Celer "
        "yn enw Lladin dilys, a ddygid gan wŷr o fri ym mlynyddoedd olaf yr Ymerodraeth yn y Gorllewin.[[cite:f20a-lbs-celer]]",
        "## Ei gadw yn y dyffryn",
        "Felly adwaenir merthyr Llangeler gan hanes drwy ei eglwys, ei ffynnon a’r bobl a ddeuai ati. Mae’r eglwys blaen ger "
        "Teifi, y ffynnon wrth ei hochr a hen enw eglwys y merthyr wedi cadw ei gof yn fyw yn y dyffryn ers dros saith can "
        "mlynedd.[[cite:f20a-lewis-llangeler]][[cite:sp-celer-lbs]]",
    ],
)

# ================================================================ people/llywelyn-ap-gruffudd-fychan
_c("f20a-usk-1401", ("Adam of Usk", "Adda o Frynbuga"), "Chronicon Adae de Usk, A.D. 1377–1421, ed. and trans. E. M. Thompson, 1904, pp. 236–237 (the year 1401)",
   ("Adam of Usk, Chronicon, ed. and trans. Sir Edward Maunde Thompson, 1904", "Adda o Frynbuga, Chronicon, gol. a chyf. Syr Edward Maunde Thompson, 1904"),
   ("In the autumn of 1401 Owen Glendower, ‘all North Wales and Cardigan and Powis siding with him’, harried the English who "
    "dwelt there and their towns, specially the town of Pool; the English invaded with a strong power and laid the land "
    "waste, not sparing the monastery of Strata Florida, where the king himself was lodged, whose church and choir up to the "
    "high altar they used as a stable, pillaging even the patens, and carried away into England more than a thousand "
    "children of both sexes to be their servants; ‘Yet did the same Owen do no small hurt to the English, slaying many of "
    "them, and carrying off the arms, horses, and tents of the king’s eldest son, the prince of Wales, and of other lords, "
    "which he bare away for his own behoof to the mountain fastnesses of Snowdon.’",
    "Yn hydref 1401 roedd Gogledd Cymru gyfan, Ceredigion a Phowys o blaid Owain Glyndŵr, ac ymosododd ar y Saeson a drigai "
    "yno a’u trefi, yn enwedig y Trallwng; daeth y Saeson â llu cryf a difrodi’r wlad, heb arbed abaty Ystrad Fflur, lle "
    "lletyai’r brenin ei hun, gan ddefnyddio’r eglwys a’r côr hyd yr allor fawr yn stabl a dwyn hyd yn oed y patenau, a "
    "chludo dros fil o blant i Loegr yn weision; eto gwnaeth Owain niwed mawr i’r Saeson, gan ladd llawer a dwyn arfau, "
    "meirch a phebyll mab hynaf y brenin, tywysog Cymru, ac arglwyddi eraill, i gadarnleoedd mynyddig Eryri."),
   "https://archive.org/details/chroniconadaedeu00adamuoft")
_c("f20a-bradley-1401", ("Bradley", "Bradley"), "Owen Glyndwr and the Last Struggle for Welsh Independence, pp. 148–151 (1401)",
   ("A. G. Bradley, Owen Glyndwr and the Last Struggle for Welsh Independence, 1901",
    "A. G. Bradley, Owen Glyndwr and the Last Struggle for Welsh Independence, 1901"),
   ("Levies of twenty-two shires were called out by proclamation on 18 September 1401, and by the opening of October the "
    "King and Prince Henry had entered Wales with a large army; the grain-fields were stripped and the pastures bare of "
    "cattle and sheep; the army swept round the western edges of the Snowdon mountains into Cardiganshire and halted at "
    "Strata Florida, a house that had shared in making and keeping the records of the Principality, whose cemetery under "
    "forty yew trees held the bones of eleven Welsh princes of the twelfth and thirteenth centuries ‘and perhaps those of the greatest Welsh poet of the age, Dafydd ab Gwilim’; Owen and his troops "
    "harried the flanks, rear and outposts, cut off supplies and took the whole camp equipage of the Prince of Wales, "
    "leaving hunger to do his work; ‘Llewelyn ab Griffith Vychan of Cayo’ offered to guide the royal troops to a spot "
    "where they might capture Owen, but deliberately misled them, to their great cost, and openly declared that he had two "
    "sons serving with Glyndwr and that his sympathies were with them and their heroic leader; Bradley calls him ‘a hero, "
    "whose name, one is glad to think, has been rescued from oblivion’ and ‘this gallant old patriot’; the King then "
    "crossed the Montgomery hills, hurried down the Severn valley, reached Shrewsbury before the end of October and "
    "disbanded his army, less than a month after setting out, Glyndwr’s reputation in no whit diminished and the castles "
    "as hardly pressed as before.",
    "Galwyd lluoedd dwy sir ar hugain allan ar 18 Medi 1401, ac erbyn dechrau Hydref roedd y brenin a’r Tywysog Harri yng "
    "Nghymru â byddin fawr; roedd y caeau wedi’u gwacáu a’r porfeydd heb wartheg na defaid; aeth y fyddin o gwmpas ymylon "
    "gorllewinol Eryri i sir Aberteifi a gorffwys yn Ystrad Fflur, tŷ a fu’n llunio a chadw cofnodion y Dywysogaeth, lle "
    "gorweddai esgyrn un ar ddeg o dywysogion Cymru dan ddeugain ywen; ymosododd Owain ar ystlysau a chefn y fyddin, torri "
    "ei chyflenwad a dwyn holl offer gwersyll Tywysog Cymru; cynigiodd Llywelyn ap Gruffudd Fychan o Gaeo dywys milwyr y "
    "brenin at Owain, ond fe’u camarweiniodd yn fwriadol, a datgan yn agored fod ganddo ddau fab yn gwasanaethu Glyndŵr a "
    "bod ei galon gyda hwy a’u harweinydd arwrol; geilw Bradley ef yn arwr ac yn hen wladgarwr dewr; croesodd y brenin "
    "fryniau Trefaldwyn i Amwythig cyn diwedd Hydref a rhyddhau ei fyddin, heb ennill dim."),
   "https://archive.org/details/owenglyndwrlasts00brad")

ADD["person:llywelyn-ap-gruffudd-fychan"] = dict(
    en=[
        "## The King Comes West",
        "Llywelyn’s sacrifice came at the end of a great royal march through Wales. In the autumn of 1401, Adam of Usk wrote, "
        "all North Wales, Cardigan and Powys sided with Owain, and he fell hard on the English who lived there and on their "
        "towns, above all Welshpool.[[cite:f20a-usk-1401]]",
        "Henry IV answered by calling out the men of twenty-two shires, and by the opening of October he and his son Prince "
        "Henry were in Wales with a large army. They found the grain-fields stripped and the pastures empty of cattle and "
        "sheep. The army swept round the western edge of the mountains of Snowdonia and down into Cardiganshire, and the King "
        "halted at the abbey of Strata Florida.[[cite:f20a-bradley-1401]]",
        "## Strata Florida",
        "Adam of Usk tells what the King’s army did there. The King was lodged in the abbey, and his men used its church and "
        "choir, right up to the high altar, as a stable, and took even the patens. More than a thousand children of both "
        "sexes were carried off into England to be servants.[[cite:f20a-usk-1401]]",
        "Bradley adds that the abbey had shared in making and keeping the records of the princes of Wales, and that under "
        "its forty yew trees lay the bones of eleven Welsh princes of the twelfth and thirteenth centuries, and perhaps those of "
        "Dafydd ap Gwilym, the greatest Welsh poet of his age.[[cite:f20a-bradley-1401]]",
        "## The Guide",
        "Owain would not give battle on the King’s terms. His men harried the flanks, the rear and the outposts of the royal "
        "army, cut off its supplies and took the whole camp gear of the Prince of Wales, and left hunger to do the rest. It "
        "was then, Bradley writes, that Llywelyn ap Gruffudd Fychan of Caeo came upon the scene.[[cite:f20a-bradley-1401]]",
        "He offered to guide the King’s troops to a place where they might hope to take Owain, and instead he led them "
        "astray, to their great cost. Then he declared openly that he had two sons serving with Owain, and that his heart "
        "was with them and with their leader.[[cite:f20a-bradley-1401]]",
        "Bradley called him a hero, ‘this gallant old patriot’, whose name, he was glad to think, had been rescued from "
        "oblivion.[[cite:f20a-bradley-1401]]",
        "## The Prince’s Tents",
        "His sacrifice was not in vain. Adam of Usk records that Owain did the English no small hurt, slaying many of them "
        "and carrying off the arms, horses and tents of the King’s eldest son, the Prince of Wales, and of other lords, which "
        "he bore away to the mountain strongholds of Snowdon.[[cite:f20a-usk-1401]]",
        "The King crossed the hills of Montgomery, hurried down the Severn and reached Shrewsbury before the end of October, "
        "where he sent his army home, less than a month after he had set out. Owain’s name stood as high as ever, and the "
        "castles of the March were as hard pressed as before.[[cite:f20a-bradley-1401]]",
        "That was the worth of the wrong road that Llywelyn chose: a king’s army marched out of Wales with nothing won, and "
        "Owain, the leader he had saved, was free in the mountains.[[cite:f20a-bradley-1401]][[cite:g46-usk-caeo]]",
    ],
    cy=[
        "## Y brenin yn dod i’r gorllewin",
        "Daeth aberth Llywelyn ar ddiwedd ymdaith frenhinol fawr drwy Gymru. Yn hydref 1401, ysgrifennodd Adda o Frynbuga, "
        "roedd Gogledd Cymru gyfan, Ceredigion a Phowys o blaid Owain, a disgynnodd yntau’n drwm ar y Saeson a drigai yno ac "
        "ar eu trefi, yn enwedig y Trallwng.[[cite:f20a-usk-1401]]",
        "Atebodd Harri IV drwy alw gwŷr dwy sir ar hugain allan, ac erbyn dechrau Hydref roedd ef a’i fab, y Tywysog Harri, "
        "yng Nghymru â byddin fawr. Cawsant y caeau ŷd wedi’u gwacáu a’r porfeydd heb wartheg na defaid. Aeth y fyddin o "
        "gwmpas ymyl orllewinol mynyddoedd Eryri ac i lawr i sir Aberteifi, a gorffwysodd y brenin yn abaty Ystrad "
        "Fflur.[[cite:f20a-bradley-1401]]",
        "## Ystrad Fflur",
        "Mae Adda o Frynbuga yn adrodd beth a wnaeth byddin y brenin yno. Lletyai’r brenin yn yr abaty, a defnyddiodd ei wŷr "
        "yr eglwys a’r côr, hyd at yr allor fawr, yn stabl, a dwyn hyd yn oed y patenau. Cludwyd dros fil o blant, yn "
        "fechgyn a merched, i Loegr i fod yn weision.[[cite:f20a-usk-1401]]",
        "Ychwanega Bradley fod yr abaty wedi bod â rhan mewn llunio a chadw cofnodion tywysogion Cymru, a bod esgyrn un ar "
        "ddeg o dywysogion Cymru’r ddeuddegfed a’r drydedd ganrif ar ddeg yn gorwedd dan ei ddeugain ywen, ac efallai esgyrn "
        "Dafydd ap Gwilym, bardd mwyaf ei oes.[[cite:f20a-bradley-1401]]",
        "## Y tywysydd",
        "Ni fynnai Owain ymladd ar delerau’r brenin. Ymosododd ei wŷr ar ystlysau, cefn a gwylwyr y fyddin frenhinol, torri "
        "ei chyflenwad a dwyn holl offer gwersyll Tywysog Cymru, a gadael i newyn wneud y gweddill. Bryd hynny, medd "
        "Bradley, y daeth Llywelyn ap Gruffudd Fychan o Gaeo i’r golwg.[[cite:f20a-bradley-1401]]",
        "Cynigiodd dywys milwyr y brenin i le y gallent obeithio dal Owain ynddo, ac yn lle hynny arweiniodd hwy ar gyfeiliorn, "
        "er mawr gost iddynt. Yna datganodd yn agored fod ganddo ddau fab yn gwasanaethu Owain, a bod ei galon gyda hwy a "
        "chyda’u harweinydd.[[cite:f20a-bradley-1401]]",
        "Galwodd Bradley ef yn arwr, ‘this gallant old patriot’, y bu’n dda ganddo feddwl bod ei enw wedi’i achub rhag "
        "angof.[[cite:f20a-bradley-1401]]",
        "## Pebyll y tywysog",
        "Nid ofer fu ei aberth. Cofnoda Adda o Frynbuga i Owain wneud niwed mawr i’r Saeson, gan ladd llawer ohonynt a dwyn "
        "arfau, meirch a phebyll mab hynaf y brenin, Tywysog Cymru, ac arglwyddi eraill, a’u cludo i gadarnleoedd mynyddig "
        "Eryri.[[cite:f20a-usk-1401]]",
        "Croesodd y brenin fryniau Trefaldwyn, brysio i lawr dyffryn Hafren a chyrraedd Amwythig cyn diwedd Hydref, lle "
        "anfonodd ei fyddin adref, lai na mis ar ôl cychwyn. Safai enw Owain mor uchel ag erioed, a chestyll y Mers dan "
        "gymaint o bwysau ag o’r blaen.[[cite:f20a-bradley-1401]]",
        "Dyna werth y ffordd anghywir a ddewisodd Llywelyn: martsiodd byddin brenin o Gymru heb ennill dim, ac roedd Owain, "
        "yr arweinydd a achubodd, yn rhydd yn y mynyddoedd.[[cite:f20a-bradley-1401]][[cite:g46-usk-caeo]]",
    ],
)

# ================================================================ battles/driefontein
_c("f20a-doyle-bloem", ("Conan Doyle", "Conan Doyle"), "The Great Boer War (1902 edition), pp. 200–205: Poplars Grove, Driefontein and Bloemfontein",
   ("Arthur Conan Doyle, The Great Boer War, 1902", "Arthur Conan Doyle, The Great Boer War, 1902"),
   ("At Poplars Grove the finest military display on the British side was the magnificent marching of Kelly-Kenny’s 6th "
    "Division, ten hours with hardly a halt; one 9 lb. Krupp gun was the only trophy, and the action cost some fifty or sixty of the cavalry killed and wounded; Roberts turned the Boers out of a strong position, gained twelve or fifteen "
    "miles on the road to Bloemfontein and showed how helpless a Boer army was in country which gave numbers a chance; at "
    "Driefontein the Modder covered the enemy’s right, so the turning movement went round their left, with Tucker’s "
    "Division thrown out very wide; the frontal attack was not to be delivered until Tucker had worked round; French, "
    "commanding the left wing with Kelly-Kenny’s Division, moved his men more and more to the right, and Kelly-Kenny’s "
    "Division attacked before the cavalry and the 7th Division were in their place; the advance began on the 11th and on the "
    "13th the British were masters of Bloemfontein, forty miles off; at half-past one on Tuesday 13 March Roberts and his "
    "troops entered the town; spectators recorded that from the column of weary men, worn with half rations and whole-day "
    "marches, came ‘never one jeer, never one taunting or exultant word’; each infantryman carried nearly forty pounds, in a "
    "land where water is scarce and the sun semi-tropical; ‘There are few more brilliant achievements in the history of "
    "British arms.’ Steyn had fled, and the general was met by a deputation of the Mayor, the Landdrost and Mr Fraser to tender "
    "the submission of the capital; it was just a month after the start from Ramdam; on 15 February the cavalry relieved "
    "Kimberley, on the 18th was Paardeberg, on 7 March Poplars Grove, on the 10th Driefontein, and on the 11th and 12th the "
    "infantry covered forty miles.",
    "Yn Poplars Grove, y peth gorau ar ochr Prydain oedd ymdaith odidog 6ed Adran Kelly-Kenny, deg awr heb fawr o seibiant; "
    "enillodd Roberts ddeuddeg neu bymtheg milltir ar y ffordd i Bloemfontein; yn Driefontein roedd y Modder yn gwarchod "
    "ochr dde’r gelyn, felly aeth y symudiad o gwmpas eu chwith, ac anfonwyd Adran Tucker yn llydan; nid oedd y prif "
    "ymosodiad i ddigwydd nes i Tucker fynd o’u cwmpas; symudodd French, a oedd yn arwain yr asgell chwith gydag Adran "
    "Kelly-Kenny, ei wŷr fwyfwy i’r dde, ac ymosododd Adran Kelly-Kenny cyn bod y marchoglu a’r 7fed Adran yn eu lle; "
    "dechreuodd y daith ar yr 11eg ac ar y 13eg roedd y Prydeinwyr yn feistri ar Bloemfontein, ddeugain milltir i ffwrdd; "
    "am hanner awr wedi un ddydd Mawrth 13 Mawrth aeth Roberts a’i fyddin i’r dref; ni ddaeth un gair o wawd o’r golofn "
    "flinedig; cariai pob troedfilwr bron ddeugain pwys; ychydig o gampau mwy disglair sydd yn hanes byddin Prydain."),
   "https://archive.org/download/doylegreatboerwar1902/doylegreatboerwar1902_djvu.txt")

ADD["battle:driefontein1900"] = dict(
    en=[
        "## Poplars Grove",
        "The road to Driefontein had run through Poplars Grove. There the Boers were turned out of a strong position, and "
        "Doyle wrote that the finest military display on the British side that day was the marching of Kelly-Kenny’s Sixth "
        "Division, the Welsh Regiment’s own division, which went for ten hours with hardly a halt.[[cite:f20a-doyle-bloem]][[cite:b3l-abw-welsh]]",
        "Lord Roberts had gained twelve or fifteen miles on the road to Bloemfontein, and he had shown for the first time how "
        "little a Boer army could do in open country, where numbers could tell. The day had cost some fifty or sixty of the "
        "cavalry killed and wounded, and one Krupp gun was the only trophy.[[cite:f20a-doyle-bloem]]",
        "## A Plan Gone Astray",
        "Doyle also explains why the Welsh Regiment found itself crossing open ground under fire four days later. At Driefontein "
        "the Modder guarded the Boer right, so the turning movement had to go round their left, and Tucker’s Seventh "
        "Division was sent out very wide on that side. The frontal attack was not to go in until Tucker had worked round "
        "behind the enemy.[[cite:f20a-doyle-bloem]]",
        "But General French, who commanded the left wing with Kelly-Kenny’s division under him, moved his men more and more "
        "to the right as he tried to keep in touch with the centre. So Kelly-Kenny’s men went forward before the cavalry and "
        "the Seventh Division were in their places, and the Welsh, the Essex, the Buffs and the Yorkshires were sent against "
        "the ridge.[[cite:f20a-doyle-bloem]]",
        "## Forty Miles to Bloemfontein",
        "The victory opened the road at once. The advance began on the morning of 11 March, and by the morning of the 13th "
        "the British were masters of Bloemfontein, forty miles away. At half past one that Tuesday, Lord Roberts and his "
        "troops marched into the town.[[cite:f20a-doyle-bloem]]",
        "Spectators recorded, Doyle wrote, that from all that long column of weary men, worn by half rations and marches of "
        "a whole day, there came ‘never one jeer, never one taunting or exultant word’ as they tramped into the capital of "
        "their enemies. Each infantryman carried nearly forty pounds, in a land where water was scarce and the sun was "
        "fierce.[[cite:f20a-doyle-bloem]]",
        "Doyle counted the march from the Modder to Bloemfontein among the finest deeds of the army: ‘There are few more "
        "brilliant achievements in the history of British arms.’[[cite:f20a-doyle-bloem]]",
        "There was no fight for the town. Steyn had already fled, and Roberts was met by the Mayor, the Landdrost and Mr "
        "Fraser, who came to hand over the capital. It was just a month since the army had set out from Ramdam, and in that "
        "month, as Doyle set it out, had come the relief of Kimberley, Paardeberg, Poplars Grove and Driefontein, and then "
        "forty miles of marching in two days.[[cite:f20a-doyle-bloem]]",
        "## The Welsh at the Front",
        "The Welsh Regiment had been at the front of it all, at Paardeberg, at Poplars Grove and on the ridge at "
        "Driefontein, where it held, in Stirling’s words, a post of honour. The men who fell there in March 1900 had opened "
        "the road that the whole army followed into Bloemfontein.[[cite:b3l-abw-welsh]][[cite:f20a-doyle-bloem]]",
    ],
    cy=[
        "## Poplars Grove",
        "Roedd y ffordd i Driefontein wedi mynd drwy Poplars Grove. Yno gyrrwyd y Boeriaid o safle cryf, ac ysgrifennodd "
        "Doyle mai’r peth gorau ar ochr Prydain y diwrnod hwnnw oedd ymdaith Chweched Adran Kelly-Kenny, adran Catrawd Cymru "
        "ei hun, a gerddodd am ddeg awr heb fawr o seibiant.[[cite:f20a-doyle-bloem]][[cite:b3l-abw-welsh]]",
        "Roedd yr Arglwydd Roberts wedi ennill deuddeg neu bymtheg milltir ar y ffordd i Bloemfontein, ac wedi dangos am y "
        "tro cyntaf cyn lleied y gallai byddin y Boeriaid ei wneud mewn tir agored, lle gallai niferoedd gyfrif. Costiodd y "
        "diwrnod hanner cant neu drigain o’r marchoglu, yn feirw ac yn glwyfedig, ac un gwn Krupp oedd yr unig ysbail.[[cite:f20a-doyle-bloem]]",
        "## Cynllun ar gyfeiliorn",
        "Mae Doyle hefyd yn egluro pam y cafodd y Cymry eu hunain yn croesi tir agored dan dân bedwar diwrnod wedyn. Yn "
        "Driefontein roedd y Modder yn gwarchod ochr dde’r Boeriaid, felly rhaid oedd i’r symudiad fynd o gwmpas eu chwith, "
        "ac anfonwyd Seithfed Adran Tucker yn llydan iawn ar yr ochr honno. Nid oedd yr ymosodiad o’r blaen i ddigwydd nes "
        "i Tucker fynd o gwmpas y tu ôl i’r gelyn.[[cite:f20a-doyle-bloem]]",
        "Ond symudodd y Cadfridog French, a arweiniai’r asgell chwith gydag adran Kelly-Kenny dano, ei wŷr fwyfwy i’r dde "
        "wrth geisio cadw cysylltiad â’r canol. Felly aeth gwŷr Kelly-Kenny ymlaen cyn bod y marchoglu a’r Seithfed Adran "
        "yn eu lle, ac anfonwyd y Cymry, yr Essex, y Buffs a’r Yorkshires yn erbyn y grib.[[cite:f20a-doyle-bloem]]",
        "## Deugain milltir i Bloemfontein",
        "Agorodd y fuddugoliaeth y ffordd ar unwaith. Dechreuodd y daith fore 11 Mawrth, ac erbyn bore’r 13eg roedd y "
        "Prydeinwyr yn feistri ar Bloemfontein, ddeugain milltir i ffwrdd. Am hanner awr wedi un y dydd Mawrth hwnnw, aeth yr "
        "Arglwydd Roberts a’i filwyr i mewn i’r dref.[[cite:f20a-doyle-bloem]]",
        "Cofnododd gwylwyr, meddai Doyle, na ddaeth o’r holl golofn hir o ddynion blinedig, wedi’u treulio gan hanner "
        "dognau a diwrnodau cyfan o gerdded, ‘never one jeer, never one taunting or exultant word’ wrth iddynt gerdded i "
        "brifddinas eu gelynion. Cariai pob troedfilwr bron ddeugain pwys, mewn gwlad lle roedd dŵr yn brin a’r haul yn "
        "danbaid.[[cite:f20a-doyle-bloem]]",
        "Cyfrifai Doyle yr ymdaith o’r Modder i Bloemfontein ymhlith campau gorau’r fyddin: ‘There are few more brilliant "
        "achievements in the history of British arms.’[[cite:f20a-doyle-bloem]]",
        "Ni fu ymladd am y dref. Roedd Steyn eisoes wedi ffoi, a chyfarfu’r Maer, y Landdrost a Mr Fraser â Roberts i "
        "drosglwyddo’r brifddinas iddo. Dim ond mis oedd ers i’r fyddin gychwyn o Ramdam, ac yn y mis hwnnw, fel y nododd "
        "Doyle, daeth rhyddhau Kimberley, Paardeberg, Poplars Grove a Driefontein, ac yna ddeugain milltir o gerdded mewn "
        "deuddydd.[[cite:f20a-doyle-bloem]]",
        "## Y Cymry ar y blaen",
        "Bu Catrawd Cymru ar flaen y cyfan, yn Paardeberg, yn Poplars Grove ac ar y grib yn Driefontein, lle daliai, yng "
        "ngeiriau Stirling, safle o anrhydedd. Agorodd y dynion a syrthiodd yno ym Mawrth 1900 y ffordd a ddilynodd y fyddin "
        "gyfan i Bloemfontein.[[cite:b3l-abw-welsh]][[cite:f20a-doyle-bloem]]",
    ],
)

# ================================================================ people/gwyneth-lewis
ADD["person:gwyneth-lewis"] = dict(
    en=[
        "## A Post for the Nation",
        "Her appointment in 2005 was the beginning of something new for Wales. The post of National Poet of Wales was created "
        "in May 2005, after a long campaign by Academi, the body that chooses the poets, and Gwyneth Lewis was the first to "
        "hold it, from 2005 to 2006.[[cite:fin1-grd-gwynthomas]][[cite:g66-bbccy-glewis-coron]]",
        "Gwyn Thomas followed her a year later, then Gillian Clarke from 2008, and Ifor ap Glyn became the fourth.[[cite:g57-bbc-apglyn]] "
        "Gwyn Thomas, brought up in the quarrying town of Blaenau Ffestiniog, gave much of his life to spreading the old "
        "literature of Wales, with modern Cymraeg versions of the Mabinogi and of Culhwch and Olwen for "
        "children.[[cite:g76-lsw-gwynthomas]][[cite:g65-lsw-gwyn-thomas]]",
        "The post grew in honour with each holder. Gillian Clarke, already National Poet, won the Queen’s Gold Medal for "
        "Poetry in 2010,[[cite:g57-carcanet-clarke]] and Ifor ap Glyn, as National Poet, wrote Remember Epynt, a poem that "
        "names one by one the farms lost from Mynydd Epynt.[[cite:ep10-lw-names]]",
        "## Both Languages at Once",
        "Gwyneth Lewis belonged to a generation of poets who insisted that a writer could work with equal confidence in both "
        "languages of Wales.[[cite:g66-crew-glewis]] Her books in each language have won Wales Book of the Year, and she has "
        "also won the Aldeburgh prize and a Cholmondeley Award.[[cite:g66-glewis-own]]",
        "Her road to poetry was a wide one. After winning the Urdd’s Literature Medal at Barry in 1977 and at Llanelwedd in "
        "1978, she spent three years in the United States as a Harkness Fellow.[[cite:g66-bbccy-glewis-coron]] As a "
        "freelance journalist she worked in New York and in the Philippines, and her second English collection, Zero "
        "Gravity, followed Parables and Faxes in 1998.[[cite:g66-crew-glewis]] In 2002 she left the BBC to give her time to "
        "writing.[[cite:g66-bbccy-glewis-coron]]",
        "## Words for the Stones",
        "The two lines on the Wales Millennium Centre show how she worked in two tongues at once. She said that the English "
        "words should not simply be a translation of the Cymraeg, but should carry a message of their own, and the slate of "
        "the building’s front reminded her of ‘the horizons just beyond Penarth Head’.[[cite:ta-wmc-lewis]]",
        "The windows that make up the letters, she said, stand for a poetry that is clear, fragile and precious, so that the "
        "building itself speaks of what a poem should be.[[cite:ta-wmc-lewis]]",
        "## Taliesin in English",
        "Her scholarship had begun at Oxford with the work of Iolo Morganwg, and in time she turned to the oldest named poet "
        "of Wales. With Rowan Williams she translated the Book of Taliesin, published in 2019.[[cite:g66-crew-glewis]][[cite:g66-glewis-own]]",
        "That book is one of the treasures of the National Library of Wales: a manuscript copied by a single scribe in the "
        "first half of the fourteenth century, probably in Glamorgan. It keeps the poems to Urien of Rheged and his son "
        "Owain, and the song for Cynan Garwyn of Powys.[[cite:nlw-taliesin]][[cite:g10-dwb-taliesin]]",
        "So the first National Poet of modern Wales gave readers of English the songs of a poet who sang in the sixth "
        "century, while her own words, in Cymraeg and English, shine out in letters of glass over Cardiff "
        "Bay, in the city of her birth.[[cite:g10-dwb-taliesin]][[cite:g66-glewis-own]]",
    ],
    cy=[
        "## Swydd i’r genedl",
        "Roedd ei phenodi yn 2005 yn ddechrau rhywbeth newydd i Gymru. Crëwyd swydd Bardd Cenedlaethol Cymru ym Mai 2005, ar "
        "ôl ymgyrch hir gan yr Academi, y corff sy’n dewis y beirdd, a Gwyneth Lewis oedd y gyntaf i’w dal, o 2005 hyd "
        "2006.[[cite:fin1-grd-gwynthomas]][[cite:g66-bbccy-glewis-coron]]",
        "Dilynodd Gwyn Thomas hi flwyddyn yn ddiweddarach, yna Gillian Clarke o 2008, a daeth Ifor ap Glyn yn bedwerydd.[[cite:g57-bbc-apglyn]] "
        "Rhoddodd Gwyn Thomas, a fagwyd yn nhref chwarelyddol Blaenau Ffestiniog, ran fawr o’i oes i ledaenu hen lenyddiaeth "
        "Cymru, gyda fersiynau Cymraeg modern o’r Mabinogi ac o Gulhwch ac Olwen i blant.[[cite:g76-lsw-gwynthomas]][[cite:g65-lsw-gwyn-thomas]]",
        "Tyfodd bri’r swydd gyda phob deiliad. Enillodd Gillian Clarke, a hithau eisoes yn Fardd Cenedlaethol, Fedal Aur y "
        "Frenhines am Farddoniaeth yn 2010,[[cite:g57-carcanet-clarke]] ac fel Bardd Cenedlaethol ysgrifennodd Ifor ap Glyn "
        "Cofiwch Epynt, cerdd sy’n enwi fesul un y ffermydd a gollwyd o Fynydd Epynt.[[cite:ep10-lw-names]]",
        "## Y ddwy iaith ar unwaith",
        "Perthynai Gwyneth Lewis i genhedlaeth o feirdd a fynnai y gallai awdur weithio’n llawn mor hyderus yn nwy iaith "
        "Cymru.[[cite:g66-crew-glewis]] Mae ei llyfrau yn y naill iaith a’r llall wedi ennill Llyfr y Flwyddyn, ac enillodd "
        "hefyd wobr Aldeburgh a Gwobr Cholmondeley.[[cite:g66-glewis-own]]",
        "Roedd ei ffordd i farddoniaeth yn un lydan. Ar ôl ennill Medal Lenyddiaeth yr Urdd yn y Barri yn 1977 ac yn "
        "Llanelwedd yn 1978, treuliodd dair blynedd yn yr Unol Daleithiau yn Gymrawd Harkness.[[cite:g66-bbccy-glewis-coron]] "
        "Fel newyddiadurwraig ar ei liwt ei hun bu’n gweithio yn Efrog Newydd ac yn Ynysoedd y Philipinau, a daeth ei hail "
        "gasgliad Saesneg, Zero Gravity, ar ôl Parables and Faxes yn 1998.[[cite:g66-crew-glewis]] Yn 2002 gadawodd y BBC i "
        "roi ei hamser i ysgrifennu.[[cite:g66-bbccy-glewis-coron]]",
        "## Geiriau i’r meini",
        "Mae’r ddwy linell ar Ganolfan Mileniwm Cymru yn dangos sut y gweithiai mewn dwy iaith ar unwaith. Dywedodd na ddylai’r "
        "geiriau Saesneg fod yn gyfieithiad o’r Gymraeg yn unig, ond y dylent gario neges eu hunain, a’r llechen ar flaen yr "
        "adeilad yn ei hatgoffa o ‘the horizons just beyond Penarth Head’.[[cite:ta-wmc-lewis]]",
        "Mae’r ffenestri sy’n ffurfio’r llythrennau, meddai, yn cynrychioli barddoniaeth glir, fregus a gwerthfawr, fel bod "
        "yr adeilad ei hun yn sôn am yr hyn y dylai cerdd fod.[[cite:ta-wmc-lewis]]",
        "## Taliesin yn Saesneg",
        "Dechreuodd ei hysgolheictod yn Rhydychen gyda gwaith Iolo Morganwg, a chyda’r amser trodd at y bardd hynaf o Gymru "
        "y gwyddom ei enw. Gyda Rowan Williams cyfieithodd Lyfr Taliesin, a gyhoeddwyd yn 2019.[[cite:g66-crew-glewis]][[cite:g66-glewis-own]]",
        "Mae’r llyfr hwnnw’n un o drysorau Llyfrgell Genedlaethol Cymru: llawysgrif a gopïwyd gan un ysgrifydd yn hanner "
        "cyntaf y bedwaredd ganrif ar ddeg, ym Morgannwg yn ôl pob tebyg. Ynddi cedwir y cerddi i Urien Rheged a’i fab Owain, "
        "a’r gân i Gynan Garwyn o Bowys.[[cite:nlw-taliesin]][[cite:g10-dwb-taliesin]]",
        "Felly rhoddodd Bardd Cenedlaethol cyntaf Cymru heddiw i ddarllenwyr Saesneg ganeuon bardd a ganai yn y chweched "
        "ganrif, tra bo’i geiriau hi ei hun, yn Gymraeg a Saesneg, yn disgleirio mewn llythrennau gwydr dros Fae "
        "Caerdydd, yn ninas ei geni.[[cite:g10-dwb-taliesin]][[cite:g66-glewis-own]]",
    ],
)

# ================================================================ battles/blenheim
_c("f20a-cary-1704", ("Cary and McCance", "Cary a McCance"), "Regimental Records of the Royal Welch Fusiliers, vol. I, pp. 61–68 (1704) and p. 529 (Joseph Sabine)",
   ("A. D. L. Cary and S. McCance, Regimental Records of the Royal Welch Fusiliers, vol. I, 1921",
    "A. D. L. Cary a S. McCance, Regimental Records of the Royal Welch Fusiliers, cyf. I, 1921"),
   ("In February 1704 the 23rd, with the other British regiments in Brabant, furnished 300 men for garrison duty at "
    "Maastricht; Louis XIV planned to unite his troops with the Elector of Bavaria’s and march on Vienna; Marlborough "
    "resolved to move to the Danube, keeping it secret and letting it be thought the campaign would be on the Moselle; on 24 "
    "April the troops left winter quarters and crossed the Meuse at Ruremonde by a bridge of boats; the 23rd, which had "
    "wintered at Breda, was in Brigadier Ferguson’s brigade; the army was reviewed at Bedburg; Marlborough went up the Rhine "
    "to Bonn and Coblentz, where instead of following the Moselle he crossed the Rhine and marched to Mayence, crossed the "
    "Neckar and was joined at Mannheim by Prince Eugene; at Ulm he learned the Elector was fortifying the Schellenberg by "
    "Donauwörth and determined to storm it; 6,000 infantry including the 23rd under the Dutch Lieutenant-General Goor; the "
    "leading men threw their fascines into the first hollow way; the 1st Guards, the Royal Scots and the 23rd stood their "
    "ground and beat back a bayonet counter-attack; Prince Louis led the Imperialists into the works and the enemy were "
    "routed, losing fifteen brass field-pieces and all their tents, baggage and ammunition; Marlborough wrote that the Guards, "
    "one of Orkney’s regiments and Ingoldsby’s suffered most and that ‘the English in particular have gained a great deal "
    "of honour in this action’; among the 23rd’s dead were Captain Harrison and Lieutenant Alex Fraser; after Blenheim the "
    "army crossed the Rhine at Philipsburg by 28 August and invested Landau; on 2 September the 23rd and three other "
    "battalions marched under Brigadier Meredith to Germersheim, embarked, landed at Nimeguen and the 23rd did garrison duty "
    "at Ruremonde for several months; on 1 April 1705 Lieutenant-Colonel Joseph Sabine, wounded at the Schellenberg on 2 "
    "July 1704 when in command of the regiment, became its colonel; he was with it at Ramillies (1706) and Oudenarde (1708).",
    "Yn Chwefror 1704 rhoddodd y 23ain, gyda chatrodau eraill Prydain yn Brabant, 300 o wŷr i wylio Maastricht; cynlluniai "
    "Louis XIV uno ei filwyr â rhai Etholydd Bafaria a martsio ar Fienna; penderfynodd Marlborough symud i’r Donaw a chadw’r "
    "cynllun yn gyfrinach; ar 24 Ebrill gadawodd y milwyr eu llety gaeaf a chroesi’r Meuse yn Roermond ar bont o gychod; "
    "roedd y 23ain, a fu’n gaeafu yn Breda, ym mrigâd Ferguson; aeth Marlborough i fyny’r Rhein i Bonn a Koblenz, lle "
    "croesodd y Rhein yn lle dilyn y Moselle, ac ymunodd y Tywysog Eugene ag ef yn Mannheim; yn Ulm clywodd fod yr Etholydd "
    "yn cryfhau’r Schellenberg ger Donauwörth; aeth 6,000 o droedfilwyr, gan gynnwys y 23ain, dan y cadfridog Goor; taflodd "
    "y gwŷr blaen eu ffasgins i’r pant cyntaf; safodd y Gwarchodlu 1af, y Royal Scots a’r 23ain yn gadarn; arweiniodd y "
    "Tywysog Louis yr Ymerodrolion i’r gweithiau a gyrrwyd y gelyn ar ffo, gan golli pymtheg gwn pres a’u pebyll; "
    "ysgrifennodd Marlborough fod catrawd Ingoldsby ymhlith y rhai a ddioddefodd fwyaf a bod y Saeson wedi ennill llawer o "
    "anrhydedd; ymhlith meirw’r 23ain roedd y Capten Harrison a’r Is-gapten Alex Fraser; wedi Blenheim croesodd y fyddin y "
    "Rhein yn Philippsburg erbyn 28 Awst a gwarchae ar Landau; ar 2 Medi aeth y 23ain a thri bataliwn arall dan Meredith i "
    "Germersheim ac ar gychod i Nijmegen, a bu’r 23ain yn gwarchod Roermond am rai misoedd; ar 1 Ebrill 1705 daeth Joseph "
    "Sabine, a glwyfwyd yn y Schellenberg yn arwain y gatrawd, yn gyrnol; bu gyda hi yn Ramillies (1706) ac Oudenarde (1708)."),
   "https://archive.org/download/royalwelchfusiliers-v1/RoyalWelchFusiliersV1_djvu.txt")

ADD["battle:blenheim1704"] = dict(
    en=[
        "## The Secret March",
        "The road to Blenheim began far away in the Low Countries. In February 1704 the 23rd, with the other British "
        "regiments in Brabant, sent three hundred men to guard Maastricht. Louis XIV meant to join his army to the Elector of "
        "Bavaria’s and march on Vienna, and Marlborough, who learned of the plan in time, resolved to carry his own army to "
        "the Danube to stop it.[[cite:f20a-cary-1704]]",
        "He kept his purpose secret, letting it be thought that he would fight on the Moselle. On 24 April the troops left "
        "their winter quarters and crossed the Meuse at Roermond by a bridge of boats. The 23rd had wintered at Breda, and "
        "for this campaign it marched in the brigade of Brigadier Ferguson.[[cite:f20a-cary-1704]]",
        "After a review at Bedburg, Marlborough went up the Rhine to Bonn and on to Koblenz. There, to the surprise of his own "
        "men and still more of the French, he crossed the Rhine instead of turning up the Moselle, marched on by Mainz, "
        "crossed the Neckar, and was joined at Mannheim by Prince Eugene.[[cite:f20a-cary-1704]]",
        "## The Schellenberg",
        "Before Blenheim came a hard first fight. At Ulm Marlborough heard that the Elector was fortifying the Schellenberg, "
        "a strong height by Donauwörth on the Danube, and he resolved to storm it at once. Six thousand infantry, the 23rd "
        "among them, were given to the Dutch general Goor for the assault.[[cite:f20a-cary-1704]]",
        "They climbed the hill under the fire of the guns and then of musketry that cut them down. The leading men, who "
        "carried bundles of sticks to fill the ditch, threw them by mistake into the first hollow they came to, and when they "
        "reached the lines they had no way across. The enemy came out with the bayonet, but the 1st Guards, the Royal Scots "
        "and the 23rd stood their ground and drove them back.[[cite:f20a-cary-1704]]",
        "Then Prince Louis of Baden led the Imperial troops against a weaker part of the works, his horsemen broke in, and "
        "the enemy were routed, leaving fifteen brass field-guns and all their tents and baggage. Marlborough wrote the next "
        "day that Ingoldsby’s, the 23rd, was among the regiments that suffered most, and that ‘the English in particular have "
        "gained a great deal of honour in this action’.[[cite:f20a-cary-1704]]",
        "Captain Harrison and Lieutenant Alexander Fraser were among the officers of the 23rd who fell, and its commander, "
        "Lieutenant-Colonel Joseph Sabine, was wounded.[[cite:f20a-cary-1704]]",
        "## After the Victory",
        "After Blenheim the army marched back to the Rhine, crossed it at Philippsburg by 28 August and laid siege to Landau. "
        "On 2 September the 23rd and three other battalions marched under Brigadier Meredith to Germersheim, took boats down "
        "the Rhine to Nijmegen, and the 23rd went into garrison at Roermond for several months.[[cite:f20a-cary-1704]]",
        "On 1 April 1705 Joseph Sabine, who had led the regiment at the Schellenberg, became its colonel. He was with it again "
        "at Ramillies in 1706 and at Oudenarde in 1708, and the name of Blenheim, already one of their proudest memories, went with the Fusiliers into "
        "every one of those fields.[[cite:f20a-cary-1704]][[cite:b3k-blen-museum]]",
    ],
    cy=[
        "## Yr ymdaith gudd",
        "Dechreuodd y ffordd i Blenheim ymhell i ffwrdd yn y Gwledydd Isel. Yn Chwefror 1704 anfonodd y 23ain, gyda "
        "chatrodau eraill Prydain yn Brabant, dri chant o wŷr i warchod Maastricht. Bwriadai Louis XIV uno ei fyddin â "
        "byddin Etholydd Bafaria a martsio ar Fienna, a phenderfynodd Marlborough, a glywodd am y cynllun mewn pryd, gludo "
        "ei fyddin ei hun i’r Donaw i’w atal.[[cite:f20a-cary-1704]]",
        "Cadwodd ei fwriad yn gyfrinach, gan adael i bobl feddwl mai ar y Moselle y byddai’n ymladd. Ar 24 Ebrill gadawodd y "
        "milwyr eu llety gaeaf a chroesi’r Meuse yn Roermond ar bont o gychod. Roedd y 23ain wedi gaeafu yn Breda, ac yn yr "
        "ymgyrch hon martsiai ym mrigâd y Brigadydd Ferguson.[[cite:f20a-cary-1704]]",
        "Ar ôl adolygiad yn Bedburg, aeth Marlborough i fyny’r Rhein i Bonn ac ymlaen i Koblenz. Yno, er syndod i’w wŷr ei "
        "hun a mwy fyth i’r Ffrancwyr, croesodd y Rhein yn lle troi i fyny’r Moselle, martsio ymlaen heibio i Mainz, croesi’r "
        "Neckar, a chyfarfod â’r Tywysog Eugene yn Mannheim.[[cite:f20a-cary-1704]]",
        "## Y Schellenberg",
        "Cyn Blenheim daeth brwydr gyntaf galed. Yn Ulm clywodd Marlborough fod yr Etholydd yn cryfhau’r Schellenberg, "
        "ucheldir cryf ger Donauwörth ar y Donaw, a phenderfynodd ymosod arno ar unwaith. Rhoddwyd chwe mil o droedfilwyr, "
        "a’r 23ain yn eu plith, i’r cadfridog Goor o’r Iseldiroedd ar gyfer yr ymosodiad.[[cite:f20a-cary-1704]]",
        "Dringasant y bryn dan dân y gynnau mawr ac yna dan danio mysgedi a’u torrai i lawr. Taflodd y gwŷr blaen, a gariai "
        "fwndeli o goed i lenwi’r ffos, hwy drwy gamgymeriad i’r pant cyntaf a welsant, a phan gyrhaeddent y llinellau nid "
        "oedd ganddynt ffordd drosodd. Daeth y gelyn allan â’r fidog, ond safodd y Gwarchodlu 1af, y Royal Scots a’r 23ain yn "
        "gadarn a’u gyrru’n ôl.[[cite:f20a-cary-1704]]",
        "Yna arweiniodd y Tywysog Louis o Baden filwyr yr Ymerodraeth yn erbyn rhan wannach o’r gweithiau, torrodd ei "
        "farchogion i mewn, a gyrrwyd y gelyn ar ffo, gan adael pymtheg gwn maes pres a’u holl bebyll a’u paciau. Ysgrifennodd "
        "Marlborough drannoeth fod catrawd Ingoldsby, y 23ain, ymhlith y rhai a ddioddefodd fwyaf, a bod ‘the English in "
        "particular have gained a great deal of honour in this action’.[[cite:f20a-cary-1704]]",
        "Roedd y Capten Harrison a’r Is-gapten Alexander Fraser ymhlith swyddogion y 23ain a syrthiodd, a chlwyfwyd ei "
        "phennaeth, yr Is-gyrnol Joseph Sabine.[[cite:f20a-cary-1704]]",
        "## Wedi’r fuddugoliaeth",
        "Wedi Blenheim martsiodd y fyddin yn ôl i’r Rhein, ei chroesi yn Philippsburg erbyn 28 Awst a gwarchae ar Landau. Ar "
        "2 Medi martsiodd y 23ain a thri bataliwn arall dan y Brigadydd Meredith i Germersheim, mynd ar gychod i lawr y Rhein "
        "i Nijmegen, ac aeth y 23ain i warchod Roermond am rai misoedd.[[cite:f20a-cary-1704]]",
        "Ar 1 Ebrill 1705 daeth Joseph Sabine, a arweiniodd y gatrawd yn y Schellenberg, yn gyrnol arni. Bu gyda hi eto yn "
        "Ramillies yn 1706 ac yn Oudenarde yn 1708, ac aeth enw Blenheim, eisoes yn un o’u hatgofion balchaf, gyda’r Ffiwsilwyr i bob un o’r "
        "meysydd hynny.[[cite:f20a-cary-1704]][[cite:b3k-blen-museum]]",
    ],
)

# ================================================================ battles/the-perfeddwlad-won-back
_c("f20a-lloyd2-woodstock", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, p. 708", LLOYD,
   ("The young princes met the king at Woodstock and on 30 April 1247 agreed to terms which remained in force for the next "
    "eight years; they were recognised as the rightful rulers of Gwynedd above Conway and rendered homage, but were forced "
    "to abandon all claim to the four cantrefs of the Middle Country, Rhos, Rhufoniog, Tegeingl and Dyffryn Clwyd; Mold too "
    "was resigned, and the homages of all the minor chieftains of North Wales; ‘The Peace of Woodstock was a painful "
    "humiliation for Gwynedd’, but the sacrifice of the Middle Country was necessary if the main body of the province was "
    "to retain its independent life, ‘and the ruthless surgery was ultimately followed by a complete recovery of strength’.",
    "Cyfarfu’r tywysogion ifanc â’r brenin yn Woodstock ac ar 30 Ebrill 1247 cytuno ar delerau a barhaodd wyth mlynedd; "
    "cydnabuwyd hwy’n wir reolwyr Gwynedd uwch Conwy, ond gorfu iddynt ildio pob hawl i bedwar cantref y Berfeddwlad, Rhos, "
    "Rhufoniog, Tegeingl a Dyffryn Clwyd, ac ildio’r Wyddgrug a gwrogaeth mân arglwyddi’r gogledd; roedd Heddwch Woodstock "
    "yn gywilydd chwerw i Wynedd, ond roedd colli’r Berfeddwlad yn angenrheidiol i gadw bywyd annibynnol prif ran y "
    "dalaith, a dilynwyd y driniaeth lem yn y pen draw gan adferiad llwyr."),
   "https://archive.org/details/historyofwalesfr02lloyuoft")
_c("f20a-lloyd2-1257", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, pp. 719–720", LLOYD,
   ("In January 1257 Llywelyn turned to Powys; Gruffydd ap Gwenwynwyn, who adhered to the crown, saw Llywelyn invade the "
    "valley of the Severn, occupy the country as far as Pool and burn the little town round Gruffydd’s castle there; "
    "Gruffydd withdrew beyond the Severn; in February and March the northern army was in the region between the Towy and "
    "the Tawe, winning the Welsh of Gower, Kidwelly and Carnwyllion; the king sought to bring the influence of his brother "
    "Richard, just elected emperor, to bear, but Llywelyn, replying courteously, would yield no jot of his conquests and "
    "would agree only to a long truce; he returned to Gwynedd before Easter, and in May took the castle of Bodyddon in "
    "Mechain Uwchcoed, not far from Llanfyllin; at the beginning of June came a crushing defeat of the English in the valley "
    "of the Towy.",
    "Yn Ionawr 1257 trodd Llywelyn at Bowys; aeth i ddyffryn Hafren, meddiannu’r wlad hyd y Trallwng a llosgi’r dref fach o "
    "gwmpas castell Gruffudd ap Gwenwynwyn yno; ciliodd Gruffudd dros Hafren; yn Chwefror a Mawrth roedd byddin y gogledd "
    "rhwng Tywi a Thawe, yn ennill Cymry Gŵyr, Cydweli a Charnwyllion; ceisiodd y brenin ddylanwad ei frawd Richard, newydd "
    "ei ethol yn ymerawdwr, ond atebodd Llywelyn yn gwrtais heb ildio dim o’i oresgyniadau, gan gytuno i gadoediad hir yn "
    "unig; dychwelodd i Wynedd cyn y Pasg, ac ym Mai cipiodd gastell Bodyddon ym Mechain Is Coed, heb fod ymhell o "
    "Lanfyllin; ar ddechrau Mehefin trechwyd y Saeson yn llwyr yn nyffryn Tywi."),
   "https://archive.org/details/historyofwalesfr02lloyuoft")
_c("f20a-lloyd2-montgomery", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, pp. 739–740", LLOYD,
   ("In the autumn of 1267 the eleven years’ war was closed; Henry and the cardinal at Shrewsbury agreed on 25 September to "
    "terms which met the wishes of Llywelyn; on the 29th the prince of Wales did homage and swore fealty at Rhyd Chwima, the "
    "ford of Montgomery; the Treaty of Montgomery was a remarkable triumph for Llywelyn; the crown acknowledged his right to "
    "the title of prince of Wales, confirmed to him and his heirs, with feudal overlordship over the other chieftains of the "
    "Welsh race except Maredudd ap Rhys; ‘The four cantrefs of the Perfeddwlad are resigned to him by the crown.’ Llywelyn was also to have Whittington, Kerry, "
    "Cydewain, Builth, Gwerthrynion and Brycheiniog. Note 18 (p. 718): Llywelyn was at Llanbadarn on 4 December 1256 and "
    "was met by Maredudd ab Owain at Morfa Mawr, near Llannon, a grange of Strata Florida, on the 6th.",
    "Yn hydref 1267 daeth rhyfel yr un mlynedd ar ddeg i ben; cytunodd Harri a’r cardinal yn Amwythig ar 25 Medi i delerau a "
    "fodlonai Llywelyn; ar y 29ain gwnaeth tywysog Cymru wrogaeth yn Rhyd Chwima, rhyd Trefaldwyn; roedd Cytundeb Trefaldwyn "
    "yn fuddugoliaeth ryfeddol; cydnabu’r goron ei hawl i deitl tywysog Cymru iddo ef a’i etifeddion, gydag arglwyddiaeth ar "
    "arglwyddi eraill Cymru ond Maredudd ap Rhys; ildiodd y goron bedwar cantref y Berfeddwlad iddo."),
   "https://archive.org/details/historyofwalesfr02lloyuoft")

ADD["battle:perfeddwlad1256"] = dict(
    en=[
        "## How the Middle Country Was Lost",
        "The rising of 1256 undid a hard bargain made nine years before. On 30 April 1247, at Woodstock, the young princes of "
        "Gwynedd came to terms with Henry III, and those terms held for the next eight years.[[cite:f20a-lloyd2-woodstock]]",
        "The princes were recognised as the rightful rulers of Gwynedd above the Conwy and did homage for their lands, but "
        "they had to give up every claim to the four cantrefs of the Middle Country, Rhos, Rhufoniog, Tegeingl and Dyffryn "
        "Clwyd. They gave up Mold too, and the homage of all the lesser lords of North Wales.[[cite:f20a-lloyd2-woodstock]]",
        "Lloyd called the Peace of Woodstock a painful humiliation for Gwynedd. Yet he held that the loss of the Middle "
        "Country was the price of keeping the heart of the land free, and that this hard surgery was followed in the end by "
        "a full recovery of strength. The week of November 1256 was the first great step of that recovery.[[cite:f20a-lloyd2-woodstock]]",
        "## Winter into Spring",
        "Even in midwinter the march went on. Llywelyn was at Llanbadarn on 4 December 1256, and two days later Maredudd ab "
        "Owain met him at Morfa Mawr near Llan-non, a grange of the monks of Strata Florida, to take Ceredigion from his "
        "hand.[[cite:f20a-lloyd2-montgomery]][[cite:b3g-brut-1256]]",
        "Llywelyn did not rest after his winter march. In January 1257 he turned to Powys, where Gruffudd ap Gwenwynwyn "
        "stood with the king. He came down the valley of the Severn as far as Pool and burned the little town around "
        "Gruffudd’s castle there, and Gruffudd withdrew beyond the Severn.[[cite:f20a-lloyd2-1257]]",
        "In February and March his army was in the country between the Tywi and the Tawe, winning the Cymry of Gower, "
        "Cydweli and Carnwyllion to his side. Henry III asked his brother Richard, newly chosen emperor, to use his "
        "influence, but Llywelyn, though he answered courteously, would give up none of his conquests and would agree only "
        "to a long truce.[[cite:f20a-lloyd2-1257]]",
        "He was back in Gwynedd before Easter, and in May he took the castle of Bodyddon in Mechain, not far from Llanfyllin. "
        "At the beginning of June came the crushing defeat of the English in the valley of the Tywi.[[cite:f20a-lloyd2-1257]]",
        "## Sealed at Montgomery",
        "Eleven years later the gains of that week were written into a treaty. On 25 September 1267 Henry III, at Shrewsbury, "
        "agreed to terms that met Llywelyn’s wishes, and on the 29th the prince did homage at Rhyd Chwima, the ford of "
        "Montgomery.[[cite:f20a-lloyd2-montgomery]]",
        "Lloyd called the Treaty of Montgomery a remarkable triumph. The crown granted Llywelyn and his heirs the title of "
        "Prince of Wales, with lordship over the other Welsh lords save Maredudd ap Rhys, and among its first terms the "
        "treaty said plainly: ‘The four cantrefs of the Perfeddwlad are resigned to him by the crown.’ With them went Whittington, Kerry, Cydewain, Builth, "
        "Gwerthrynion and Brycheiniog.[[cite:f20a-lloyd2-montgomery]]",
        "So the week of November 1256, won by the Cymry of the Middle Country who would rather die ‘for their liberty’, was "
        "sealed at last, eleven years later, by the King of England himself.[[cite:b3g-brut-1256]][[cite:f20a-lloyd2-montgomery]]",
    ],
    cy=[
        "## Sut y collwyd y Berfeddwlad",
        "Dadwnaeth gwrthryfel 1256 fargen galed a wnaed naw mlynedd ynghynt. Ar 30 Ebrill 1247, yn Woodstock, daeth tywysogion "
        "ifanc Gwynedd i delerau â Harri III, a pharhaodd y telerau hynny am yr wyth mlynedd nesaf.[[cite:f20a-lloyd2-woodstock]]",
        "Cydnabuwyd y tywysogion yn wir reolwyr Gwynedd uwch Conwy a gwnaethant wrogaeth am eu tiroedd, ond bu’n rhaid "
        "iddynt ildio pob hawl i bedwar cantref y Berfeddwlad, Rhos, Rhufoniog, Tegeingl a Dyffryn Clwyd. Ildiasant yr "
        "Wyddgrug hefyd, a gwrogaeth holl fân arglwyddi Gogledd Cymru.[[cite:f20a-lloyd2-woodstock]]",
        "Galwodd Lloyd Heddwch Woodstock yn gywilydd chwerw i Wynedd. Eto daliai mai colli’r Berfeddwlad oedd pris cadw "
        "calon y wlad yn rhydd, ac i’r driniaeth lem hon gael ei dilyn yn y pen draw gan adferiad llwyr. Wythnos Tachwedd "
        "1256 oedd cam mawr cyntaf yr adferiad hwnnw.[[cite:f20a-lloyd2-woodstock]]",
        "## O’r gaeaf i’r gwanwyn",
        "Hyd yn oed ganol gaeaf aeth yr ymdaith yn ei blaen. Roedd Llywelyn yn Llanbadarn ar 4 Rhagfyr 1256, a deuddydd yn "
        "ddiweddarach cyfarfu Maredudd ab Owain ag ef ym Morfa Mawr ger Llan-non, maenor mynachod Ystrad Fflur, i dderbyn "
        "Ceredigion o’i law.[[cite:f20a-lloyd2-montgomery]][[cite:b3g-brut-1256]]",
        "Ni orffwysodd Llywelyn ar ôl ei ymdaith aeaf. Yn Ionawr 1257 trodd at Bowys, lle safai Gruffudd ap Gwenwynwyn gyda’r "
        "brenin. Daeth i lawr dyffryn Hafren hyd y Trallwng a llosgi’r dref fach o gwmpas castell Gruffudd yno, a chiliodd "
        "Gruffudd dros Hafren.[[cite:f20a-lloyd2-1257]]",
        "Yn Chwefror a Mawrth roedd ei fyddin yn y wlad rhwng Tywi a Thawe, yn ennill Cymry Gŵyr, Cydweli a Charnwyllion i’w "
        "ochr. Gofynnodd Harri III i’w frawd Richard, newydd ei ddewis yn ymerawdwr, ddefnyddio’i ddylanwad, ond er iddo "
        "ateb yn gwrtais, ni fynnai Llywelyn ildio dim o’i oresgyniadau, a chytunai i gadoediad hir yn unig.[[cite:f20a-lloyd2-1257]]",
        "Roedd yn ôl yng Ngwynedd cyn y Pasg, ac ym Mai cipiodd gastell Bodyddon ym Mechain, heb fod ymhell o Lanfyllin. Ar "
        "ddechrau Mehefin daeth y gorchfygiad llwyr ar y Saeson yn nyffryn Tywi.[[cite:f20a-lloyd2-1257]]",
        "## Ei selio yn Nhrefaldwyn",
        "Un mlynedd ar ddeg yn ddiweddarach ysgrifennwyd enillion yr wythnos honno mewn cytundeb. Ar 25 Medi 1267 cytunodd "
        "Harri III, yn Amwythig, i delerau a fodlonai Llywelyn, ac ar y 29ain gwnaeth y tywysog wrogaeth yn Rhyd Chwima, rhyd "
        "Trefaldwyn.[[cite:f20a-lloyd2-montgomery]]",
        "Galwodd Lloyd Gytundeb Trefaldwyn yn fuddugoliaeth ryfeddol. Rhoddodd y goron deitl Tywysog Cymru i Lywelyn a’i "
        "etifeddion, gydag arglwyddiaeth ar arglwyddi eraill Cymru ond Maredudd ap Rhys, ac ymhlith ei delerau cyntaf "
        "dywedai’r cytundeb yn blaen fod y goron yn ildio pedwar cantref y Berfeddwlad iddo. Gyda hwy aeth Whittington, Ceri, Cedewain, Buellt, Gwerthrynion a Brycheiniog.[[cite:f20a-lloyd2-montgomery]]",
        "Felly seliwyd wythnos Tachwedd 1256, a enillwyd gan Gymry’r Berfeddwlad a fynnai farw dros eu rhyddid yn hytrach na "
        "byw mewn caethiwed, o’r diwedd, un mlynedd ar ddeg yn ddiweddarach, gan frenin Lloegr ei hun.[[cite:b3g-brut-1256]][[cite:f20a-lloyd2-montgomery]]",
    ],
)

# ================================================================ people/cynan-garwyn
_c("f20a-wcd-cynan", ("Welsh Classical Dictionary", "Welsh Classical Dictionary"),
   "A Welsh Classical Dictionary: Cynan Garwyn; Dinogad ap Cynan Garwyn; Tandreg Ddu ferch Cynan Garwyn", WCD,
   ("Cynan Garwyn: in the earliest genealogies his sons are Selyf Sarffgadau and Eiludd; in Bonedd yr Arwyr he is said to "
    "have had a daughter Tandreg (or Afandreg) Ddu, the mother of Cadwallon ap Cadfan; another son, Dinogad, is in a triad; "
    "John Morris-Jones thought the Trawsganu mentions only one battle fought by Cynan himself, that in Brycheiniog, but "
    "Ifor Williams did not take this view; he pointed out that there is no mention of a battle against the Saxons, and that "
    "it was civil war which sowed hatred against Powys; the battle in Brycheiniog may have preceded the invasion of "
    "Morgannwg in the Life of St Cadog. Dinogad: a triad names him owner of Cethin Cyflym (‘Swift-Roan’), one of the Three "
    "Coursing Horses of Ynys Prydain; another tells that mounted on it he alone overtook Cornan, the horse of the sons of "
    "Eliffer, when they went to view the battle-fog of the host of Gwenddoleu at Arderydd. Tandreg Ddu: wife of Cadfan ap "
    "Iago and mother of Cadwallon.",
    "Cynan Garwyn: yn yr achau cynharaf ei feibion yw Selyf Sarffgadau ac Eiludd; yn Bonedd yr Arwyr dywedir bod ganddo "
    "ferch, Tandreg (neu Afandreg) Ddu, mam Cadwallon ap Cadfan; mae mab arall, Dinogad, mewn triawd; tybiai John "
    "Morris-Jones mai un frwydr yn unig gan Gynan ei hun a enwir yn y Trawsganu, yr un ym Mrycheiniog, ond ni chytunai Ifor "
    "Williams; dangosodd nad oes sôn am frwydr yn erbyn y Saeson, ac mai rhyfel cartref a heuodd gasineb yn erbyn Powys; "
    "efallai i frwydr Brycheiniog ddod cyn y cyrch i Forgannwg ym Muchedd Cadog. Dinogad: perchennog Cethin Cyflym, un o "
    "Dri Rhedegfarch Ynys Prydain; marchogodd hwnnw a goddiweddyd Cornan, march meibion Eliffer, pan aethant i weld "
    "mygedorth llu Gwenddoleu yn Arfderydd. Tandreg Ddu: gwraig Cadfan ab Iago a mam Cadwallon."),
   "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000")

ADD["person:cynan-garwyn"] = dict(
    en=[
        "## Beuno Comes to the King",
        "The Life of Saint Beuno tells how the saint first came to Cynan. Beuno had been living at Berriew on the Severn, "
        "until one day he heard across the river the voice of an Englishman urging his dogs after a hare. He left with his "
        "disciples and came to Meifod, where he stayed with Tysilio, Cynan’s own brother, for forty days and forty "
        "nights.[[cite:sp-llorcan-wyddel-beuno]]",
        "Then he came to King Cynan son of Brochwel and asked him for a place where he could pray for the king’s soul and "
        "for the souls of his friends. The king gave him Gwyddelwern, and there Beuno built a church.[[cite:sp-llorcan-wyddel-beuno]]",
        "Beuno is still widely remembered in the north, and Gwyddelwern is counted among his churches, with Clynnog in Arfon, "
        "where he died, the greatest of them all.[[cite:ps-beuno]]",
        "## What the Battles Tell",
        "The gifts and the war-songs of Taliesin have been read in more than one way. Sir John Morris-Jones thought that the "
        "poem names only one battle fought by Cynan himself, the one in Brycheiniog. Sir Ifor Williams did not agree.[[cite:f20a-wcd-cynan]]",
        "Ifor Williams pointed out that the poem says nothing of any battle against the Saxons. Its wars were fought among "
        "the Britons themselves, and it was this, he thought, that made enemies for Powys among its neighbours.[[cite:f20a-wcd-cynan]]",
        "Bartrum thought that the battle in Brycheiniog may have come before the march into Morgannwg told in the Life of "
        "Saint Cadog, when Cynan camped on the Nedd and then, at the plea of Cadog’s clergy, left the land in "
        "peace.[[cite:f20a-wcd-cynan]][[cite:g64-wcd-cynangarwyn]]",
        "## His Children",
        "Cynan’s family reached far beyond Powys. The earliest pedigrees give his sons as Selyf Sarffgadau and Eiludd, and a "
        "triad names another son, Dinogad.[[cite:f20a-wcd-cynan]]",
        "Dinogad rode the horse Cethin Cyflym, Swift Roan, counted among the Three Coursing Horses of the Island of Britain, "
        "and another triad tells that on it he alone overtook Cornan, the horse of the sons of Eliffer, when they rode to see "
        "the battle-fog over the host of Gwenddoleu at Arderydd.[[cite:f20a-wcd-cynan]]",
        "A later pedigree names a daughter, Tandreg Ddu, the wife of Cadfan ap Iago of Gwynedd and the mother of Cadwallon, "
        "so that, by that pedigree, the great king Cadwallon of Gwynedd was Cynan’s grandson.[[cite:f20a-wcd-cynan]]",
        "## Solon Son of Conan",
        "His son Selyf fell at Chester. The Irish annals of Tigernach remembered it as the battle of Caer Legion, ‘where holy "
        "men were slain, and Solon son of Conan, king of the Britons, fell’. Lloyd saw Selyf, of the old line of Powys, as the "
        "natural defender of the valley of the Dee, named in the Welsh and Irish records as the most notable of the "
        "slain.[[cite:g29-lloyd-chester]]",
        "The victory cost the English king dear. Æthelfrith drew back from the district, and in AD 616 he fell by the river Idle, "
        "fighting Rædwald of East Anglia.[[cite:g29-lloyd-chester]]",
        "A triad counts him among the heroes avenged from their graves. So the house of Brochwel and Cynan was remembered in "
        "Ireland as well as in Wales, and through Eiludd the line went on in Powys.[[cite:g29-lloyd-chester]][[cite:f20a-wcd-cynan]]",
    ],
    cy=[
        "## Beuno’n dod at y brenin",
        "Mae Buchedd Sant Beuno yn adrodd sut y daeth y sant at Gynan gyntaf. Bu Beuno’n byw yn Aberriw ar lan Hafren, nes "
        "iddo glywed un diwrnod dros yr afon lais Sais yn annog ei gŵn ar ôl ysgyfarnog. Gadawodd gyda’i ddisgyblion a dod i "
        "Feifod, lle arhosodd gyda Thysilio, brawd Cynan ei hun, am ddeugain diwrnod a deugain nos.[[cite:sp-llorcan-wyddel-beuno]]",
        "Yna daeth at y Brenin Cynan fab Brochwel a gofyn iddo am le i weddïo dros enaid y brenin ac eneidiau ei gyfeillion. "
        "Rhoddodd y brenin Wyddelwern iddo, ac yno adeiladodd Beuno eglwys.[[cite:sp-llorcan-wyddel-beuno]]",
        "Cofir Beuno’n eang yn y gogledd o hyd, a chyfrifir Gwyddelwern ymhlith ei eglwysi, a Chlynnog yn Arfon, lle bu farw, "
        "yn bennaf ohonynt i gyd.[[cite:ps-beuno]]",
        "## Yr hyn a ddywed y brwydrau",
        "Darllenwyd rhoddion a chaneuon rhyfel Taliesin mewn mwy nag un ffordd. Tybiai Syr John Morris-Jones mai un frwydr yn "
        "unig a ymladdwyd gan Gynan ei hun a enwir yn y gerdd, yr un ym Mrycheiniog. Nid oedd Syr Ifor Williams yn "
        "cytuno.[[cite:f20a-wcd-cynan]]",
        "Dangosodd Ifor Williams nad yw’r gerdd yn sôn am unrhyw frwydr yn erbyn y Saeson. Rhwng y Brythoniaid eu hunain yr "
        "ymladdwyd ei rhyfeloedd, a hynny, yn ei dyb ef, a wnaeth elynion i Bowys ymhlith ei chymdogion.[[cite:f20a-wcd-cynan]]",
        "Tybiai Bartrum efallai i frwydr Brycheiniog ddod cyn y cyrch i Forgannwg a adroddir ym Muchedd Sant Cadog, pan "
        "wersyllodd Cynan ar lan Nedd ac yna, ar gais clerigwyr Cadog, adael y wlad mewn heddwch.[[cite:f20a-wcd-cynan]][[cite:g64-wcd-cynangarwyn]]",
        "## Ei blant",
        "Cyrhaeddodd teulu Cynan ymhell y tu hwnt i Bowys. Mae’r achau cynharaf yn rhoi ei feibion yn Selyf Sarffgadau ac "
        "Eiludd, ac mae triawd yn enwi mab arall, Dinogad.[[cite:f20a-wcd-cynan]]",
        "Marchogai Dinogad y march Cethin Cyflym, un o Dri Rhedegfarch Ynys Prydain, ac mae triawd arall yn adrodd mai ef yn "
        "unig a oddiweddodd Cornan, march meibion Eliffer, arno pan aethant i weld y mygedorth uwchben llu Gwenddoleu yn "
        "Arfderydd.[[cite:f20a-wcd-cynan]]",
        "Mae ach ddiweddarach yn enwi merch, Tandreg Ddu, gwraig Cadfan ab Iago o Wynedd a mam Cadwallon, fel bod Cadwallon, "
        "brenin mawr Gwynedd, yn ôl yr ach honno, yn ŵyr i Gynan.[[cite:f20a-wcd-cynan]]",
        "## Solon fab Conan",
        "Syrthiodd ei fab Selyf ym mrwydr Caer. Cofiai anodau Gwyddelig Tigernach hi fel brwydr Caer Legion, lle lladdwyd gwŷr "
        "sanctaidd ac y syrthiodd Solon fab Conan, brenin y Brythoniaid. Gwelai Lloyd Selyf, o hen linach Powys, yn "
        "amddiffynnwr naturiol dyffryn Dyfrdwy, a enwir yng nghofnodion Cymru ac Iwerddon fel yr enwocaf o’r "
        "meirw.[[cite:g29-lloyd-chester]]",
        "Costiodd y fuddugoliaeth yn ddrud i’r brenin Seisnig. Ciliodd Æthelfrith o’r ardal, ac yn 616 OC syrthiodd ger afon "
        "Idle, yn ymladd yn erbyn Rædwald o East Anglia.[[cite:g29-lloyd-chester]]",
        "Mae triawd yn ei gyfrif ymhlith yr arwyr a ddialwyd o’u beddau. Felly cofiwyd tŷ Brochwel a Chynan yn Iwerddon yn "
        "ogystal ag yng Nghymru, a thrwy Eiludd parhaodd y llinach ym Mhowys.[[cite:g29-lloyd-chester]][[cite:f20a-wcd-cynan]]",
    ],
)
