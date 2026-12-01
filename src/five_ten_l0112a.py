"""Ten-minute top-up, batch l0112a (1 December 2026): the battle page Dinas Newydd (921). Lines go after the earlier
write-ups (battle_long_3min_c.py and five_b20a.py). Read from J. E. Lloyd's History of Wales, vol. I (1911), Benjamin
Thorpe's edition of the Anglo-Saxon Chronicle (1861), Ingram's translation (Avalon Project), the Red Book text of Brut
y Tywysogion and David Powel's Historie of Cambria (1584) in the site's library, the Clwyd-Powys Archaeological Trust's
Historic Settlement Survey of Rhuddlan (2014), the Gatehouse murage gazetteer and the Rhuddlan history timeline."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive",
          "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LLOYD_URL = "https://archive.org/details/historyofwalesfr01lloyuoft"
_LIB = "https://historyofwales.cymru/en/library/"

_c("tl0112a-lloyd-sons", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 326–330 and notes 25–34", _LLOYD,
   ("Six sons were left by Rhodri, slain by the English in 878, and his realm was divided between them; only Anarawd, Cadell "
    "and Merfyn are named in contemporary records; Anarawd, as the eldest, took Anglesey and the adjacent parts of Gwynedd, "
    "Cadell most probably a domain in the south where his descendants ruled for many generations; an editor of Nennius "
    "writing in 912 calls Anarawd ‘king of Môn, who now rules the kingdom of Gwynedd’; Asser, their contemporary, shows them "
    "a vigorous brood working together; a raid on Eryri by Æthelred of Mercia in 881 was stopped by Anarawd at the mouth of "
    "the Conwy, ‘Gueit conguoy digal rotri adeo’ (the battle of the Conwy: Rhodri avenged by God); Anarawd paid Alfred a "
    "ceremonious visit at his court, the first of the kind on record paid by a Welsh to an English king, was received as "
    "befitted his rank and treated with marked generosity; in 895 he came with English troops to Ceredigion and Ystrad Tywi.",
    "Gadawodd Rhodri, a laddwyd gan y Saeson yn 878, chwe mab, a rhannwyd ei deyrnas rhyngddynt; dim ond Anarawd, Cadell a "
    "Merfyn a enwir mewn cofnodion cyfoes; cymerodd Anarawd, yr hynaf, Fôn a’r rhannau cyfagos o Wynedd, a Chadell, fwy na "
    "thebyg, diriogaeth yn y de lle bu ei ddisgynyddion yn teyrnasu am genedlaethau lawer; geilw golygydd Nennius yn 912 "
    "Anarawd yn ‘frenin Môn, sydd yn awr yn llywodraethu teyrnas Gwynedd’; dengys Asser, eu cyfoeswr, hwy yn frodyr egnïol "
    "yn cydweithio; ataliwyd cyrch ar Eryri gan Æthelred o Fersia yn 881 gan Anarawd yn aber afon Conwy, ‘Gueit conguoy "
    "digal rotri adeo’ (gwaith Conwy: dial Rhodri gan Dduw); talodd Anarawd ymweliad seremonïol â llys Alffred, y cyntaf o’i "
    "fath ar gof a chadw gan frenin Cymreig at frenin Seisnig, a chafodd groeso teilwng o’i radd a haelioni mawr; yn 895 daeth "
    "gyda milwyr Seisnig i Geredigion ac Ystrad Tywi."),
   _LLOYD_URL)

_c("tl0112a-lloyd-cyfeiliog", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 330–332 and notes 38–45", _LLOYD,
   ("In 902 or 903 Ingimund came to Anglesey and was stoutly resisted by its people; Æthelflæd repaired the fallen ramparts "
    "of Chester as the key to north-western Mercia; in 915 a viking host sailed from Brittany into the Severn, spread ruin "
    "over Gwent and Glywysing, reached Erging not many miles from Hereford and captured Bishop Cyfeiliog of Llandaff; Edward "
    "the Elder obtained his release on payment of a ransom of forty pounds, and the Danes withdrew by way of Dyfed to Ireland; "
    "Edward’s policy was that of his father, friendship and protection in return for submission and homage.",
    "Yn 902 neu 903 daeth Ingimund i Fôn a chafodd wrthwynebiad cadarn gan ei phobl; adferodd Æthelflæd furiau syrthiedig "
    "Caer fel allwedd i ogledd-orllewin Mersia; yn 915 hwyliodd llu o Lychlynwyr o Lydaw i aber Hafren, difrodi Gwent a "
    "Glywysing, cyrraedd Erging heb fod nepell o Henffordd a dal yr Esgob Cyfeiliog o Landaf; cafodd Edward yr Hynaf ei "
    "ryddhau drwy dalu pridwerth o ddeugain punt, ac ymadawodd y Daniaid drwy Ddyfed am Iwerddon; polisi ei dad oedd polisi "
    "Edward, cyfeillgarwch a nawdd yn gyfnewid am ymostwng a gwrogaeth."),
   _LLOYD_URL)

_c("tl0112a-lloyd-law", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 335–339 and notes 58–70", _LLOYD,
   ("A manuscript of the English chronicle (D, under 926) names ‘Huwal West Wala cyning’ and ‘Uwen Wenta cyning’, Owain of "
    "Gwent, son of Hywel ap Rhys, among the kings who submitted to Athelstan; Owain’s son Morgan Hen succeeded about 930 and "
    "died at a great age in 974; after 942 Gwynedd and most probably Powys came under Hywel, uniting Wales almost as "
    "completely as any recorded movement in its history; ‘It was at this period of his life, no doubt, that Hywel issued "
    "the coin, the only one known to have been struck for a Welsh prince’; the prefaces to the codes say Hywel summoned six "
    "men from each cantref to his hunting lodge of Y Tŷ Gwyn ar Daf, now Whitland, in Lent, for the whole six weeks; no "
    "other national gathering of the kind is recorded until the fifteenth century; the laws were the ancient customs of the "
    "race, handed on in each tribe as a precious heirloom.",
    "Mae llawysgrif o’r cronicl Saesneg (D, dan 926) yn enwi ‘Huwal West Wala cyning’ ac ‘Uwen Wenta cyning’, Owain o Went, "
    "mab Hywel ap Rhys, ymhlith y brenhinoedd a ymostyngodd i Athelstan; dilynwyd Owain gan ei fab Morgan Hen tua 930, a fu "
    "farw’n hen iawn yn 974; wedi 942 daeth Gwynedd, a Phowys hefyd fwy na thebyg, dan Hywel, gan uno Cymru bron mor llwyr "
    "ag unrhyw fudiad a gofnodwyd yn ei hanes; yn y cyfnod hwn, yn ddiau, y bathodd Hywel y geiniog, yr unig un y gwyddys "
    "iddi gael ei tharo i dywysog Cymreig; dywed rhagymadroddion y llyfrau cyfraith i Hywel alw chwe gŵr o bob cantref i’w "
    "hendy hela, Y Tŷ Gwyn ar Daf, sef Hendy-gwyn, yn y Grawys, am y chwe wythnos gyfan; ni chofnodir cynulliad cenedlaethol "
    "arall o’r fath hyd y bymthegfed ganrif; hen arferion y genedl oedd y cyfreithiau, a drosglwyddwyd ym mhob llwyth fel "
    "trysor gwerthfawr."),
   _LLOYD_URL)

_c("tl0112a-thorpe-cled", ("Thorpe, Anglo-Saxon Chronicle", "Thorpe, Cronicl yr Eingl-Sacsoniaid"),
   "The Anglo-Saxon Chronicle, according to the several original authorities, vol. I: Original Texts, pp. 194–195 (the year 921)",
   ("edited by Benjamin Thorpe (Rolls Series, London, 1861); Internet Archive",
    "golygwyd gan Benjamin Thorpe (Cyfres y Rolls, Llundain, 1861); Internet Archive"),
   ("Two of the manuscripts printed side by side (Cott. Tiber. B. i and B. iv) have for 921 the single line ‘Her Eadweard "
    "cyning getimbrede þa burh æt Cledemuþan’ (In this year King Edward built the borough at Cledemutha), while the Parker "
    "manuscript tells of Towcester and Wigmore under the same year; Thorpe’s index places ‘Cledemutha, Gladmouth’ in South "
    "Wales.",
    "Mae gan ddwy o’r llawysgrifau a argraffwyd ochr yn ochr (Cott. Tiber. B. i a B. iv) dan 921 yr un llinell ‘Her "
    "Eadweard cyning getimbrede þa burh æt Cledemuþan’ (Yn y flwyddyn hon cododd y Brenin Edward y fwrdeistref yn "
    "Cledemutha), tra bo llawysgrif Parker yn sôn am Towcester a Wigmore dan yr un flwyddyn; mae mynegai Thorpe yn gosod "
    "‘Cledemutha, Gladmouth’ yn ne Cymru."),
   "https://archive.org/details/anglosaxonchroni01thor")

_c("tl0112a-asc-thelwall", ("Anglo-Saxon Chronicle", "Cronicl yr Eingl-Sacsoniaid"),
   "The Anglo-Saxon Chronicle, the years 922–923 in this translation (the Parker text, then about four years ahead)",
   ("translated by James Ingram; The Avalon Project, Yale Law School (the tenth century)",
    "cyfieithiad James Ingram; The Avalon Project, Ysgol y Gyfraith Yale (y ddegfed ganrif)"),
   ("After the submission of ‘Howel, and Cledauc, and Jothwel’: ‘This year went King Edward with an army, late in the "
    "harvest, to Thelwall; and ordered the borough to be repaired, and inhabited, and manned. And he ordered another army "
    "also from the population of Mercia, the while he sat there to go to Manchester in Northumbria, to repair and to man it.’ "
    "(Lloyd, vol. I, note 46, shows that this text’s 922 is really 918.)",
    "Wedi ymostyngiad ‘Howel, and Cledauc, and Jothwel’: aeth y Brenin Edward â byddin, yn hwyr yn y cynhaeaf, i Thelwall, a "
    "gorchymyn atgyweirio’r fwrdeistref, ei phoblogi a gosod gwŷr ynddi; a gorchmynnodd fyddin arall o blith pobl Mersia, "
    "tra eisteddai yno, i fynd i Fanceinion yn Northumbria i’w hatgyweirio a gosod gwŷr ynddi. (Dengys Lloyd, cyf. I, "
    "nodyn 46, mai 918 yw 922 y testun hwn mewn gwirionedd.)"),
   "https://avalon.law.yale.edu/medieval/ang10.asp")

_c("tl0112a-cpat-rhuddlan", ("CPAT, Rhuddlan", "CPAT, Rhuddlan"),
   "Historic Settlement Survey – Denbighshire: Rhuddlan (2014)",
   ("Clwyd-Powys Archaeological Trust (now Heneb)", "Ymddiriedolaeth Archaeolegol Clwyd-Powys (Heneb erbyn hyn)"),
   ("Rhuddlan stands on the east bank of the Clwyd at the lowest ford and the highest point reached by the tides; the name "
    "means ‘red bank’; ‘an entirely different appellation, Cledmutha, reflecting the mouth of the Clwyd, was recorded in AD "
    "921’; in 921 the Anglo-Saxon Chronicle records the foundation of a burh there, primarily to obstruct Viking raids; "
    "opinion has varied whether it was at Rhuddlan itself or closer to the coast, ‘but the weight of evidence, particularly "
    "archaeological, now favours the former’; ‘it seems unlikely that it functioned for long’; Llywelyn ap Seisyll’s "
    "stronghold of 1015 and Gruffudd ap Llywelyn’s llys followed.",
    "Saif Rhuddlan ar lan ddwyreiniol afon Clwyd wrth y rhyd isaf a’r man uchaf a gyrhaedda’r llanw; ystyr yr enw yw ‘glan "
    "goch’; cofnodwyd enw hollol wahanol, Cledmutha, sy’n adlewyrchu aber Clwyd, yn 921 OC; yn 921 mae Cronicl yr "
    "Eingl-Sacsoniaid yn cofnodi sefydlu bwrdeistref gaerog yno, yn bennaf i rwystro cyrchoedd y Llychlynwyr; bu barn yn "
    "amrywio ai yn Rhuddlan ei hun neu’n nes at yr arfordir yr oedd, ond mae pwysau’r dystiolaeth, yn enwedig yr "
    "archaeoleg, yn awr o blaid Rhuddlan; mae’n annhebyg iddi weithio’n hir; dilynwyd hi gan amddiffynfa Llywelyn ap "
    "Seisyll yn 1015 a llys Gruffudd ap Llywelyn."),
   "https://heneb.org.uk/archive/cpat/ycom/denbigh/rhuddlan.pdf")

_c("tl0112a-rhuddlan-hist", ("Rhuddlan history", "Hanes Rhuddlan"), "Rhuddlan: a timeline",
   ("rhuddlan-history.com", "rhuddlan-history.com"),
   ("In 921 Edward the Elder established an earth and timber fort or burh at the mouth of the Clwyd, as part of his defence "
    "of the north Wales and Cheshire coasts against Scandinavian raids; it has been suggested that the banks and ditches on "
    "the south-east outskirts of the town formed part of its earthworks, but this remains uncertain, and the burh may have "
    "stood close to the river’s mouth at a place on the coast now lost, still known in 1310 as ‘Bircloyt’.",
    "Yn 921 sefydlodd Edward yr Hynaf gaer o bridd a phren, neu fwrdeistref gaerog, yn aber Clwyd, yn rhan o’i amddiffyn ar "
    "arfordir gogledd Cymru a Swydd Gaer rhag cyrchoedd y Llychlynwyr; awgrymwyd bod y cloddiau a’r ffosydd ar gyrion "
    "de-ddwyreiniol y dref yn rhan o’i gwrthgloddiau, ond mae hynny’n ansicr, ac efallai mai ger aber yr afon yr oedd, mewn "
    "man ar yr arfordir sydd bellach ar goll, a elwid yn 1310 yn ‘Bircloyt’."),
   "https://rhuddlan-history.com/history/timeline.html")

_c("tl0112a-gatehouse", ("Gatehouse, Rhuddlan", "Gatehouse, Rhuddlan"), "Rhuddlan: murage and borough record",
   ("The Gatehouse Gazetteer (Philip Davis)", "The Gatehouse Gazetteer (Philip Davis)"),
   ("‘Borough probably 921’; Rhuddlan was occupied from before the Roman period through the early middle ages and ‘was "
    "probably the site of the borough of “Cledemutha”, fortified in 921’; recovered by the Cymry, a stronghold was built "
    "there in 1016, which became a royal centre.",
    "‘Bwrdeistref yn 921 fwy na thebyg’; bu pobl yn byw yn Rhuddlan o’r cyfnod cyn y Rhufeiniaid hyd yr oesoedd canol "
    "cynnar, ac yno, fwy na thebyg, yr oedd bwrdeistref ‘Cledemutha’ a gaerwyd yn 921; wedi i’r Cymry ei hadennill, codwyd "
    "amddiffynfa yno yn 1016, a ddaeth yn ganolfan frenhinol."),
   "https://www.gatehouse-gazetteer.info/murage/mur/930.html")

_c("tl0112a-powel", ("Powel, Historie of Cambria", "Powel, Historie of Cambria"),
   "The Historie of Cambria, now called Wales (1584): From Idwal Foel to Iago ab Idwal",
   ("David Powel, from Humphrey Llwyd’s translation of the Brut; History of Wales library",
    "David Powel, o gyfieithiad Humphrey Llwyd o’r Brut; llyfrgell History of Wales"),
   ("Æthelflæd ‘sent hir whole armie to Wales, and fought with the Welshmen, and wan Brecknocke, and tooke the Queene and 33. "
    "men. This was it which is called in Welsh Gweyth y Dinas Newydh, that is to say, The battell of the new citie.’ Then "
    "from John Castoreus, monk of Westminster: ‘Huganus Lord of Westwales’, seeing King Edward busy with the Danish war, "
    "gathered an army of Britons and entered the king’s land; Elfled fought him at Brecknock and took his wife and 34 men; "
    "he went to Derby, held its gates against her and slew four of her chief officers, and at the last, ‘choosing rather to "
    "die by the sword, than to yéeld himselfe vnto a woman, was there slaine’.",
    "Anfonodd Æthelflæd ‘hir whole armie to Wales … and wan Brecknocke, and tooke the Queene and 33. men. This was it which "
    "is called in Welsh Gweyth y Dinas Newydh, that is to say, The battell of the new citie.’ Yna o John Castoreus, mynach "
    "yn Westminster: gwelodd ‘Huganus Lord of Westwales’ fod y Brenin Edward yn brysur â’r rhyfel â’r Daniaid, casglodd "
    "fyddin o Frythoniaid a mynd i dir y brenin; ymladdodd Elfled ag ef ym Mrycheiniog a dal ei wraig a 34 o wŷr; aeth ef "
    "i Derby, cadwodd ei phyrth yn ei herbyn a lladd pedwar o’i phrif swyddogion, ac yn y diwedd dewisodd farw dan y "
    "cleddyf yn hytrach nag ildio."),
   _LIB + "historie-cambria-idwal-foel-to-iago")

_c("tl0112a-brut-926", ("Brut y Tywysogion", "Brut y Tywysogion"),
   "Brut y Tywysogion, 900–1038 (the years 917–936 in the chronicle’s reckoning)",
   ("The Red Book of Hergest text with John Williams ab Ithel’s translation (1860); History of Wales library",
    "Testun Llyfr Coch Hergest gyda chyfieithiad John Williams ab Ithel (1860); llyfrgell History of Wales"),
   ("‘Clydog, son of Cadell, son of Rhodri the Great was killed’ (917); ‘the action of Dinas Newydd took place’ (919); "
    "‘king Howel the Good, son of Cadell, went to Rome and Elen died’ (926; ‘pan aeth Howel da vrenhin vab Kadell y Rufein "
    "ac y bu uarw Elen’); Gruffudd son of Owain slain by the men of Ceredigion (933); ‘Hennyrth, son of Clydog, and his "
    "brother Meurug, died’ (936).",
    "‘Ac y lias Clydawc uab Cadell [ap Rodri mawr]’ (917); ‘Ac y bu weith y Dinas Newyd’ (919); ‘pan aeth Howel da vrenhin "
    "vab Kadell y Rufein ac y bu uarw Elen’ (926); lladd Gruffudd ab Owain gan wŷr Ceredigion (933); ‘Ac y bu uarw Hennyrth "
    "uab Clydawc a Meuruc y vrawt’ (936)."),
   _LIB + "brut-tywysogion-900-1038")


ADD["battle:dinasnewydd921"] = dict(
    en=[
        "## The House of Rhodri",
        "To see why the Welsh chroniclers cared about the years around AD 921, it helps to go back a generation, to the "
        "kings whose sons and grandsons ruled in the year of the new fort. Rhodri Mawr fell fighting the English in AD 878, "
        "and he left six sons. His broad realm, built up with so much labour, was shared between them in the Welsh way, and "
        "three of the sons, Anarawd, Cadell and Merfyn, are named in the records of their own day. Anarawd, the eldest, "
        "took Anglesey and the lands of Gwynedd beside it, and Cadell most probably a large domain in the south, where his "
        "line went on ruling for many generations.[[cite:tl0112a-lloyd-sons]]",
        "Anarawd was a king of real stature. A scholar who edited the History of the Britons in AD 912 described him as "
        "‘king of Môn, who now rules the kingdom of Gwynedd’, and Asser of St Davids, who knew the family’s doings at first "
        "hand, shows Rhodri’s sons as a vigorous band of brothers who worked together. In AD 881 Æthelred of Mercia led a "
        "raid into Eryri, and Anarawd stopped it at the mouth of the Conwy. The Welsh Annals gave that victory a line of "
        "pride: ‘the battle of the Conwy: Rhodri avenged by God’.[[cite:tl0112a-lloyd-sons]]",
        "Then Anarawd did something no Welsh king had done before. He rode to the court of Alfred of Wessex and paid him a "
        "formal visit, the first such visit on record by a king of the Cymry to an English king. Alfred received him as "
        "befitted his rank and treated him with marked generosity, and from that day the house of Rhodri dealt with Wessex "
        "as one royal house with another. That was the pattern Anarawd’s son Idwal Foel and his nephew Hywel inherited, and "
        "it shaped everything that happened around Dinas Newydd.[[cite:tl0112a-lloyd-sons]]",
        "## A Bishop Ransomed",
        "Danger in those years came from the sea as much as from the east. About AD 903 the Norse leader Ingimund, driven "
        "out of Dublin, landed on Anglesey and hoped to settle there, but the people of the island met him so stoutly that "
        "he had to look for land elsewhere. In AD 915 a viking fleet sailed from Brittany into the Severn, harried Gwent and "
        "Glywysing, and pushed as far as Erging, not many miles from Hereford. There it seized Cyfeiliog, bishop of Llandaff, "
        "and carried him off to the ships.[[cite:tl0112a-lloyd-cyfeiliog]]",
        "Edward the Elder came to the bishop’s help and paid a ransom of forty pounds to set him free, and only after that "
        "were the raiders driven off, going away by way of Dyfed to their kinsmen in Ireland. Lloyd thought that this "
        "kindness helped to explain why, three years later, the Welsh kings were ready to take Edward as their lord: his "
        "policy, like his father’s, was friendship and protection in return for homage. The kings who made that choice in "
        "AD 918 were the same kings who ruled when the battle of Dinas Newydd was fought.[[cite:tl0112a-lloyd-cyfeiliog]]",
        "## A New Fort at the Mouth of the Clwyd",
        "There is one more entry for the same year that any reader of the Welsh line has to set beside it. Two copies of the "
        "English chronicle, written in Old English, have under AD 921 a single sentence: ‘In this year King Edward built the "
        "borough at Cledemutha.’ The name means ‘the mouth of the Clwyd’, and the chronicle says nothing more about "
        "it.[[cite:tl0112a-thorpe-cled]]",
        "!! place-rhuddlan",
        "Where was it? The Clwyd-Powys Archaeological Trust explains that Rhuddlan, the ‘red bank’, stands where the lowest "
        "ford of the Clwyd met the highest reach of the tides, and that Cledemutha is generally believed to have been an "
        "early settlement there. Opinion has varied, the Trust says, between Rhuddlan itself and a place nearer the coast, "
        "‘but the weight of evidence, particularly archaeological, now favours the former’. It adds that the fort was built "
        "chiefly to block the Viking raiders, and that it seems unlikely to have lasted long.[[cite:tl0112a-cpat-rhuddlan]]",
        "Others are less sure. The Rhuddlan history timeline notes that banks and ditches on the south-east edge of the town "
        "have been taken for the fort’s earthworks, but thinks it may rather have stood near the river mouth, at a place on "
        "the coast now lost and still called ‘Bircloyt’ in 1310. The Gatehouse gazetteer calls Rhuddlan ‘probably the site’, "
        "and the nineteenth-century editor of the chronicle, Benjamin Thorpe, placed Cledemutha in south Wales "
        "altogether.[[cite:tl0112a-rhuddlan-hist,tl0112a-gatehouse,tl0112a-thorpe-cled]]",
        "Two years earlier, late in the harvest of AD 919, Edward had come to Thelwall on the Mersey and ordered a borough "
        "built and manned there, while another Mercian force repaired Manchester. So the new forts were creeping steadily "
        "west along the northern road into Wales. Whatever the fort at the mouth of the Clwyd was meant to guard against, "
        "it stood on land that the Cymry knew as their own, and the gazetteer records that they held a stronghold at "
        "Rhuddlan again by 1016, which became a royal centre of the kings of Gwynedd.[[cite:tl0112a-asc-thelwall,tl0112a-gatehouse]]",
        "So in one year, AD 921, the Welsh Annals record a battle at a ‘new fort’, and the English chronicle records a new "
        "fort built at the mouth of a Welsh river. No source joins the two, and I do not join them either. But it is fair to "
        "set them side by side, because they show what the Cymry of that year were watching: strongholds rising on the "
        "border, and kings ready to meet them.",
        "## What the Old Historians Thought",
        "The first printed history of Wales had its own answer to the question of where the new fort stood. In The Historie "
        "of Cambria, published in 1584, David Powel told how Æthelflæd sent her whole army into Wales, won Brecknock and took "
        "the queen and thirty-three others, and then added: ‘This was it which is called in Welsh Gweyth y Dinas Newydh, that "
        "is to say, The battell of the new citie.’ For Powel, then, the battle of the new fort was the fall of the royal "
        "stronghold in Brycheiniog.[[cite:tl0112a-powel]]",
        "Powel went on to give a fuller account from a book he believed was written by John Castoreus, a monk of "
        "Westminster. In it a lord of the south-west whom the monk calls Huganus, seeing Edward caught up in his war with the "
        "Danes, gathered an army of Britons and carried the war into the king’s land. Æthelflæd met him at Brecknock and "
        "took his wife and many of his men, but Huganus would not give in. He went on to Derby, held its gates against her "
        "and killed four of her chief officers, and when at last the gates were burned, he chose, in the monk’s words, ‘rather "
        "to die by the sword’ than to yield, and fell fighting.[[cite:tl0112a-powel]]",
        "The dates do not quite fit. The English chronicle puts the attack on the royal stronghold by Llangorse Lake in AD "
        "916, five years before the Welsh entry, and Lloyd placed it in that year. But Powel’s idea shows how early the "
        "historians of Wales tried to give the one bare line a place on the map, and his story of a Welsh lord who would not "
        "surrender has kept the name of the new fort alive in print since the age of Elizabeth.[[cite:tl0112a-powel,tl0112a-lloyd-cyfeiliog]]",
        "## The Kingdom After the Battle",
        "The Brut in the Red Book of Hergest adds a few human details to the years after Dinas Newydd. Under the year it "
        "gives for Hywel’s pilgrimage it says: ‘king Howel the Good, son of Cadell, went to Rome and Elen died’. Hywel’s "
        "wife was named Elen, the daughter of the last king of the old line of Dyfed, through whom that kingdom had come to "
        "him, and it may well be her death that the Brut sets beside his journey to Rome. The same chronicle records that Hennyrth son "
        "of Clydog and his brother Meurig died in AD 936, a last glimpse of the family of Hywel’s brother Clydog.[[cite:tl0112a-brut-926]]",
        "In the south-east, Gwent and Morgannwg kept their own kings. One copy of the English chronicle names ‘Uwen Wenta "
        "cyning’, Owain king of Gwent, beside Hywel among the kings who came to terms with Athelstan, and Owain’s son Morgan "
        "Hen ruled after him from about AD 930 and lived to a great age. When the witnesses of Athelstan’s charters were "
        "written down, Hywel and Morgan often stood together, two Welsh kings in the English king’s hall.[[cite:tl0112a-lloyd-law]]",
        "After Idwal Foel fell in AD 942, Gwynedd, and most probably Powys too, came under Hywel’s rule. Lloyd judged that "
        "this united Wales almost as completely as any recorded movement in its history. It was in these years, he thought, "
        "that Hywel had a silver penny struck in his own name, the only coin known to have been made for a Welsh king.[[cite:tl0112a-lloyd-law]]",
        "!! place-hendygwyn",
        "Then came the work that made his name. The prefaces of the law books say that Hywel called six men from every "
        "cantref in Wales to his hunting lodge, Y Tŷ Gwyn ar Daf, the White House on the Taf, where the town of Whitland "
        "stands now. They met in Lent and sat for the whole six weeks of it, gathering the old customs of the country, which "
        "had been handed down in every district like a precious heirloom, into one law for all Wales. No other national "
        "gathering of the kind is recorded in Welsh history until the fifteenth century.[[cite:tl0112a-lloyd-law]]",
        "That is where the road from the new fort leads. The battle of AD 921 was fought in the days of Rhodri Mawr’s "
        "grandsons; within thirty years one of them had brought the whole country under one law. The annal that kept the "
        "name of Dinas Newydd was kept at St Davids and gathered together in the reign of Hywel’s son Owain, by clergy who "
        "had watched the kingdom of Deheubarth grow from its first uncertain years into the rule of Hywel the Good.",
    ],
    cy=[
        "## Tŷ Rhodri",
        "Er mwyn deall pam yr oedd croniclwyr Cymru yn malio am y blynyddoedd o gwmpas 921 OC, mae’n help mynd yn ôl "
        "genhedlaeth, at y brenhinoedd yr oedd eu meibion a’u hwyrion yn teyrnasu ym mlwyddyn y gaer newydd. Syrthiodd "
        "Rhodri Mawr yn ymladd yn erbyn y Saeson yn 878 OC, a gadawodd chwe mab. Rhannwyd ei deyrnas eang, a godwyd gyda "
        "chymaint o lafur, rhyngddynt yn ôl y drefn Gymreig, ac enwir tri o’r meibion, Anarawd, Cadell a Merfyn, yng "
        "nghofnodion eu dydd eu hunain. Cymerodd Anarawd, yr hynaf, Fôn a thiroedd Gwynedd gerllaw, a Chadell, fwy na "
        "thebyg, diriogaeth fawr yn y de, lle bu ei linach yn teyrnasu am genedlaethau lawer.[[cite:tl0112a-lloyd-sons]]",
        "Roedd Anarawd yn frenin o wir faintioli. Disgrifiodd ysgolhaig a olygodd Hanes y Brythoniaid yn 912 OC ef fel "
        "‘brenin Môn, sydd yn awr yn llywodraethu teyrnas Gwynedd’, a dengys Asser o Dyddewi, a wyddai hanes y teulu o lygad "
        "y ffynnon, feibion Rhodri yn fintai egnïol o frodyr a oedd yn cydweithio. Yn 881 OC arweiniodd Æthelred o Fersia "
        "gyrch i Eryri, ac ataliodd Anarawd ef yn aber afon Conwy. Rhoddodd Annales Cambriae linell falch i’r fuddugoliaeth "
        "honno: ‘gwaith Conwy: dial Rhodri gan Dduw’.[[cite:tl0112a-lloyd-sons]]",
        "Yna gwnaeth Anarawd rywbeth na wnaethai’r un brenin Cymreig o’i flaen. Marchogodd i lys Alffred o Wessex a thalu "
        "ymweliad ffurfiol ag ef, yr ymweliad cyntaf o’i fath ar gof a chadw gan frenin y Cymry at frenin Seisnig. Croesawodd "
        "Alffred ef fel y gweddai i’w radd a dangos haelioni mawr tuag ato, ac o’r dydd hwnnw bu tŷ Rhodri yn ymwneud â "
        "Wessex fel un tŷ brenhinol ag un arall. Dyna’r patrwm a etifeddodd Idwal Foel, mab Anarawd, a Hywel ei nai, a "
        "lluniodd y patrwm hwnnw bopeth a ddigwyddodd o gwmpas Dinas Newydd.[[cite:tl0112a-lloyd-sons]]",
        "## Pridwerth Esgob",
        "Yn y blynyddoedd hynny deuai perygl o’r môr gymaint ag o’r dwyrain. Tua 903 OC glaniodd yr arweinydd Llychlynnaidd "
        "Ingimund, a yrrwyd o Ddulyn, ym Môn gan obeithio ymsefydlu yno, ond safodd pobl yr ynys mor gadarn yn ei erbyn fel "
        "y bu raid iddo chwilio am dir yn rhywle arall. Yn 915 OC hwyliodd llynges o Lychlynwyr o Lydaw i aber Hafren, "
        "anrheithio Gwent a Glywysing, a gwthio cyn belled ag Erging, heb fod nepell o Henffordd. Yno daliwyd Cyfeiliog, "
        "esgob Llandaf, a’i gludo i’r llongau.[[cite:tl0112a-lloyd-cyfeiliog]]",
        "Daeth Edward yr Hynaf i gynorthwyo’r esgob a thalu pridwerth o ddeugain punt i’w ryddhau, a dim ond wedyn y "
        "gyrrwyd yr ysbeilwyr ymaith, gan ymadael drwy Ddyfed at eu tylwyth yn Iwerddon. Credai Lloyd fod y caredigrwydd "
        "hwn yn help i egluro pam yr oedd brenhinoedd Cymru, dair blynedd yn ddiweddarach, yn barod i dderbyn Edward yn "
        "arglwydd: ei bolisi, fel polisi ei dad, oedd cyfeillgarwch a nawdd yn gyfnewid am wrogaeth. Y brenhinoedd a wnaeth y "
        "dewis hwnnw yn 918 OC oedd yr un brenhinoedd a deyrnasai pan ymladdwyd gwaith Dinas Newydd.[[cite:tl0112a-lloyd-cyfeiliog]]",
        "## Caer Newydd yn Aber Clwyd",
        "Mae un cofnod arall dan yr un flwyddyn y mae’n rhaid i bob darllenydd y llinell Gymraeg ei osod wrth ei hochr. Mae "
        "gan ddau gopi o’r cronicl Saesneg, a ysgrifennwyd yn yr Hen Saesneg, un frawddeg dan 921 OC: ‘Yn y flwyddyn hon "
        "cododd y Brenin Edward y fwrdeistref yn Cledemutha.’ Ystyr yr enw yw ‘aber Clwyd’, ac nid yw’r cronicl yn dweud "
        "dim mwy amdani.[[cite:tl0112a-thorpe-cled]]",
        "!! place-rhuddlan",
        "Ble’r oedd hi? Esbonia Ymddiriedolaeth Archaeolegol Clwyd-Powys fod Rhuddlan, y ‘lan goch’, yn sefyll lle’r oedd "
        "rhyd isaf afon Clwyd yn cwrdd â phen pellaf y llanw, a bod Cledemutha, yn ôl y gred gyffredin, yn anheddiad cynnar "
        "yno. Bu barn yn amrywio, medd yr Ymddiriedolaeth, rhwng Rhuddlan ei hun a man nes at yr arfordir, ‘ond mae pwysau’r "
        "dystiolaeth, yn enwedig yr archaeoleg, yn awr o blaid y cyntaf’. Ychwanega mai’n bennaf i rwystro’r ysbeilwyr "
        "Llychlynnaidd y codwyd y gaer, a’i bod yn annhebyg iddi bara’n hir.[[cite:tl0112a-cpat-rhuddlan]]",
        "Mae eraill yn llai sicr. Noda llinell amser hanes Rhuddlan fod cloddiau a ffosydd ar gyrion de-ddwyreiniol y dref "
        "wedi’u cymryd yn wrthgloddiau’r gaer, ond tybia mai ger aber yr afon yr oedd hi yn hytrach, mewn man ar yr arfordir "
        "sydd bellach ar goll ac a elwid yn ‘Bircloyt’ o hyd yn 1310. Geilw gasetiadur Gatehouse Rhuddlan yn ‘safle tebygol’, "
        "a gosododd golygydd y cronicl yn y bedwaredd ganrif ar bymtheg, Benjamin Thorpe, Cledemutha yn ne Cymru "
        "yn gyfan gwbl.[[cite:tl0112a-rhuddlan-hist,tl0112a-gatehouse,tl0112a-thorpe-cled]]",
        "Ddwy flynedd ynghynt, yn hwyr yng nghynhaeaf 919 OC, daethai Edward i Thelwall ar afon Merswy a gorchymyn codi "
        "bwrdeistref yno a gosod gwŷr ynddi, tra oedd llu arall o Fersia yn atgyweirio Manceinion. Felly roedd y caerau "
        "newydd yn ymlusgo’n gyson tua’r gorllewin ar hyd y ffordd ogleddol i Gymru. Beth bynnag y bwriadwyd i’r gaer yn "
        "aber Clwyd ei gwarchod rhagddo, safai ar dir a adwaenai’r Cymry fel eu tir eu hunain, ac mae’r gasetiadur yn "
        "cofnodi eu bod yn dal amddiffynfa yn Rhuddlan eto erbyn 1016, a ddaeth yn ganolfan frenhinol i frenhinoedd "
        "Gwynedd.[[cite:tl0112a-asc-thelwall,tl0112a-gatehouse]]",
        "Felly mewn un flwyddyn, 921 OC, mae Annales Cambriae yn cofnodi brwydr mewn ‘dinas newydd’, a’r cronicl Saesneg yn "
        "cofnodi caer newydd a godwyd yn aber afon yng Nghymru. Nid oes yr un ffynhonnell yn cysylltu’r ddau, ac nid wyf "
        "innau’n eu cysylltu chwaith. Ond teg yw eu gosod ochr yn ochr, oherwydd dangosant yr hyn yr oedd Cymry’r flwyddyn "
        "honno yn ei wylio: amddiffynfeydd yn codi ar y ffin, a brenhinoedd yn barod i’w hwynebu.",
        "## Barn yr Hen Haneswyr",
        "Roedd gan yr hanes printiedig cyntaf o Gymru ei ateb ei hun i’r cwestiwn ble safai’r ddinas newydd. Yn The Historie "
        "of Cambria, a gyhoeddwyd yn 1584, adroddodd David Powel sut yr anfonodd Æthelflæd ei byddin gyfan i Gymru, ennill "
        "Brycheiniog a dal y frenhines a thri ar ddeg ar hugain o rai eraill, ac yna ychwanegodd: ‘This was it which is "
        "called in Welsh Gweyth y Dinas Newydh, that is to say, The battell of the new citie.’ I Powel, felly, gwaith y "
        "Ddinas Newydd oedd cwymp yr amddiffynfa frenhinol ym Mrycheiniog.[[cite:tl0112a-powel]]",
        "Aeth Powel ymlaen i roi hanes llawnach o lyfr y credai iddo gael ei ysgrifennu gan John Castoreus, mynach yn "
        "Westminster. Ynddo, mae arglwydd o’r de-orllewin a eilw’r mynach yn Huganus, o weld Edward ynghlwm wrth ei ryfel â’r "
        "Daniaid, yn casglu byddin o Frythoniaid ac yn dwyn y rhyfel i dir y brenin. Cyfarfu Æthelflæd ag ef ym Mrycheiniog "
        "a dal ei wraig a llawer o’i wŷr, ond ni ildiai Huganus. Aeth ymlaen i Derby, cadw ei phyrth yn ei herbyn a lladd "
        "pedwar o’i phrif swyddogion, a phan losgwyd y pyrth o’r diwedd, dewisodd, yng ngeiriau’r mynach, farw dan y cleddyf "
        "yn hytrach nag ildio, a syrthiodd yn ymladd.[[cite:tl0112a-powel]]",
        "Nid yw’r dyddiadau’n cyd-fynd yn llwyr. Mae’r cronicl Saesneg yn gosod yr ymosodiad ar yr amddiffynfa frenhinol wrth Lyn "
        "Syfaddan yn 916 OC, bum mlynedd cyn y cofnod Cymraeg, ac yn y flwyddyn honno y gosododd Lloyd ef. Ond dengys syniad "
        "Powel mor gynnar y ceisiodd haneswyr Cymru roi lle ar y map i’r un llinell foel, ac mae ei hanes am arglwydd o Gymro "
        "na fynnai ildio wedi cadw enw’r ddinas newydd yn fyw mewn print ers oes Elisabeth.[[cite:tl0112a-powel,tl0112a-lloyd-cyfeiliog]]",
        "## Y Deyrnas Wedi’r Frwydr",
        "Mae’r Brut yn Llyfr Coch Hergest yn ychwanegu ambell fanylyn dynol at y blynyddoedd wedi Dinas Newydd. Dan y "
        "flwyddyn a rydd i bererindod Hywel dywed: ‘pan aeth Howel da vrenhin vab Kadell y Rufein ac y bu uarw Elen’. Elen "
        "oedd enw gwraig Hywel, merch brenin olaf hen linach Dyfed, a thrwyddi hi y daethai’r deyrnas honno iddo, ac "
        "efallai’n wir mai ei marwolaeth hi a esyd y Brut wrth ochr ei daith i Rufain. Cofnoda’r un cronicl fod Hennyrth fab Clydog a "
        "Meurig ei frawd wedi marw yn 936 OC, cipolwg olaf ar deulu Clydog, brawd Hywel.[[cite:tl0112a-brut-926]]",
        "Yn y de-ddwyrain cadwodd Gwent a Morgannwg eu brenhinoedd eu hunain. Mae un copi o’r cronicl Saesneg yn enwi ‘Uwen "
        "Wenta cyning’, Owain brenin Gwent, wrth ochr Hywel ymhlith y brenhinoedd a ddaeth i delerau ag Athelstan, a "
        "theyrnasodd Morgan Hen, mab Owain, ar ei ôl o tua 930 OC gan fyw i oedran mawr. Pan ysgrifennwyd tystion "
        "siarteri Athelstan, safai Hywel a Morgan yn aml gyda’i gilydd, dau frenin o Gymry yn neuadd y brenin Seisnig.[[cite:tl0112a-lloyd-law]]",
        "Wedi i Idwal Foel syrthio yn 942 OC, daeth Gwynedd, a Phowys hefyd fwy na thebyg, dan reolaeth Hywel. Barnai Lloyd "
        "fod hyn wedi uno Cymru bron mor llwyr ag unrhyw fudiad a gofnodwyd yn ei hanes. Yn y blynyddoedd hyn, tybiai, y "
        "trawyd ceiniog arian yn enw Hywel ei hun, yr unig ddarn arian y gwyddys iddo gael ei wneud i frenin Cymreig.[[cite:tl0112a-lloyd-law]]",
        "!! place-hendygwyn",
        "Yna daeth y gwaith a wnaeth ei enw. Dywed rhagymadroddion y llyfrau cyfraith i Hywel alw chwe gŵr o bob cantref yng "
        "Nghymru i’w hendy hela, Y Tŷ Gwyn ar Daf, lle saif tref Hendy-gwyn heddiw. Cyfarfuant yn y Grawys ac eistedd drwy "
        "chwe wythnos gyfan y tymor hwnnw, gan gasglu hen arferion y wlad, a drosglwyddwyd ym mhob ardal fel trysor "
        "gwerthfawr, yn un gyfraith i Gymru gyfan. Ni chofnodir cynulliad cenedlaethol arall o’r fath yn hanes Cymru hyd y "
        "bymthegfed ganrif.[[cite:tl0112a-lloyd-law]]",
        "I’r fan honno yr arwain y ffordd o’r ddinas newydd. Ymladdwyd brwydr 921 OC yn nyddiau wyrion Rhodri "
        "Mawr; o fewn deng mlynedd ar hugain roedd un ohonynt wedi dwyn y wlad gyfan dan un gyfraith. Cadwyd yr anal a "
        "gadwodd enw Dinas Newydd yn Nhyddewi a’i chasglu ynghyd yn nheyrnasiad Owain fab Hywel, gan glerigwyr a welsai deyrnas Deheubarth yn "
        "tyfu o’i blynyddoedd cyntaf ansicr yn deyrnasiad Hywel Dda.",
    ],
)
