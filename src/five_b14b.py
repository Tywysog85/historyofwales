"""Five-minute top-ups, batch b14b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SL = ("Lewis (1849)", "Lewis (1849)")
_DWB = ("DWB", "Y Bywgraffiadur")
_LL = ("Lloyd, History of Wales", "Lloyd, History of Wales")
_LLOYD1 = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I (1911), Internet Archive",
           "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. I (1911), Internet Archive")
_LLOYD2 = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II (1911), Internet Archive",
           "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. II (1911), Internet Archive")
_LL1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_LL2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"


def _dwb(key, t, author, note_en, note_cy, slug):
    _c(key, _DWB, t, ("Dictionary of Welsh Biography, " + author, "Y Bywgraffiadur Cymreig, " + author),
       (note_en, note_cy), "https://biography.wales/article/" + slug)


# ---------- sources ----------
_c("f14b-lewis-caerwys", _SL, "Caerwys", _LEWIS,
   ("In 1568 the commissioners gave notice of another eisteddfod on the next anniversary, remembered for a contest "
    "between the bards of North and South Wales in which beautiful stanzas were made extempore; no later sovereign "
    "convened one; Caerwys, like Aberffraw and Mathrafal, was a meeting place of the bards, with judges named by the "
    "princes and later the kings; the town of two streets crossing at right angles was thought by some to be Varis, "
    "though Bodfari had as good a claim; the name was also read as caer and rhos, with Y Rhos and Rhos Goch nearby; a "
    "charter of Henry IV confirmed those of Edward I, the Black Prince (customs of the burgesses of Conwy and Rhuddlan) "
    "and Richard II; two bailiffs, recorder, crier and constables; one of eight contributory boroughs, 65 electors in "
    "1848; market lost to Holywell, fairs the largest in the county; woollen cloth, lead and iron ore; St Michael’s "
    "church, Methodist chapels, a school-house of 1833 and four Sunday schools with about 400 scholars.",
    "Yn 1568 rhoddodd y comisiynwyr rybudd am eisteddfod arall ar y pen blwydd nesaf, a gofiwyd am ymryson rhwng beirdd "
    "y Gogledd a’r De pan luniwyd penillion hardd yn fyrfyfyr; ni alwodd yr un brenin wedyn un; roedd Caerwys, fel "
    "Aberffraw a Mathrafal, yn fan cyfarfod i’r beirdd, a’r tywysogion ac yna’r brenhinoedd yn enwi’r beirniaid; "
    "tybiai rhai mai Varis oedd y dref o ddwy stryd yn croesi ar ongl sgwâr, er bod gan Fodfari gystal hawl; darllenid "
    "yr enw hefyd yn caer a rhos, gydag Y Rhos a Rhos Goch gerllaw; cadarnhaodd siarter Harri IV rai Edward I, y Tywysog "
    "Du (arferion bwrdeisiaid Conwy a Rhuddlan) a Rhisiart II; dau feili, cofiadur, crïwr a chwnstabliaid; un o wyth "
    "bwrdeistref gyfrannol, 65 o etholwyr yn 1848; collwyd y farchnad i Dreffynnon, a’r ffeiriau oedd y mwyaf yn y sir; "
    "brethyn gwlân, mwyn plwm a haearn; eglwys Sant Mihangel, capeli’r Methodistiaid, ysgoldy 1833 a phedair ysgol Sul "
    "gyda thua 400 o ddisgyblion."),
   _BHO + "pp139-150")

_c("f14b-lewis-oyster", _SL, "Oystermouth", _LEWIS,
   ("Anciently called Caer Tawy by the Welsh; the castle ascribed by some to Henry de Beaumont, who took lands in Gower "
    "from Caradog ab Iestyn, and by others to Richard de Granville, a knight of Robert Fitzhamon; limestone taking a "
    "polish, used for mantelpieces and tablets, worked in quarries and mills; a tramroad to Swansea carried limestone and "
    "brought coal and manure; Mumbles Roads gave shelter to 400 or 500 sail in westerly gales; a lighthouse on the point "
    "kept by a toll; oyster beds from Mumbles Point almost to Worm’s Head, about 400 men dredging, oysters sent through "
    "Swansea to London, Liverpool and Bristol; a vein of iron ore found in 1845 and worked; 1,482 inhabitants; All Saints church with a monument to Thomas Bowdler; chapels of the "
    "Independents and Methodists; much visited in summer, lodgings at Norton; in 1843 the Duke of Beaufort had the "
    "overgrown castle cleared and restored, at the suggestion of Mr Francis of Swansea, opening the hall, kitchen and "
    "guard-room; the chapel, the most elegant and latest part, had its windows restored and a piscina and frescoes found.",
    "Galwai’r Cymry gynt y lle yn Gaer Tawy; priodolid y castell gan rai i Henry de Beaumont, a gipiodd diroedd yng "
    "Ngŵyr oddi ar Garadog ab Iestyn, a chan eraill i Richard de Granville, un o farchogion Robert Fitzhamon; calchfaen "
    "a gymerai sglein, ar gyfer silffoedd ben tân a thabledi, a weithid mewn chwareli a melinau; cludai ffordd dram i "
    "Abertawe galchfaen a dod â glo a gwrtaith yn ôl; rhoddai Mumbles Roads gysgod i 400 neu 500 o longau mewn "
    "stormydd o’r gorllewin; goleudy ar y trwyn a gynhelid gan doll; gwelyau wystrys o Drwyn y Mwmbwls bron at Ben "
    "Pyrod, tua 400 o ddynion yn llusgrwydo, a’r wystrys yn mynd drwy Abertawe i Lundain, Lerpwl a Bryste; gwythïen o fwyn haearn a gafwyd yn 1845 ac a weithid; 1,482 o drigolion; eglwys yr "
    "Holl Saint a chofeb i Thomas Bowdler; capeli’r Annibynwyr a’r Methodistiaid; llawer o ymwelwyr yn yr haf, a "
    "llety yn Norton; yn 1843 cliriodd ac adferodd Dug Beaufort y castell gordyfiedig, ar awgrym Mr Francis o Abertawe, "
    "gan agor y neuadd, y gegin a’r ystafell warchod; adferwyd ffenestri’r capel, y rhan geinaf a diweddaraf, a chafwyd "
    "piscina a phaentiadau mur."),
   _BHO + "pp271-274")

_c("f14b-lewis-penm", _SL, "Penmynedd (Pen-Mynydd)", _LEWIS,
   ("Two miles east of Llangefni and six west of Beaumaris, with 611 inhabitants, bounded by Llansadwrn, Pentraeth, Llanfinan, Llanfihangel Ysgeifiog, Llanddaniel, Llanfair Pwllgwyngyll and Llandysilio; named from its church on a lofty eminence; the lordship belonged to the ancestors of Owain Tudor, said to have been "
    "born here; Plas Penmynydd kept vestiges of its owners: the great mantelpiece of the hall, coats of arms and dates of "
    "building and repairs; the last male descendant was Richard, sheriff in 1657; the heiress Margaret married Coningsby "
    "Williams of Glan-y-gors, and the manor was later sold to Lord Bulkeley; 3,000 acres on the old Holyhead road, rivers "
    "Braint and Ceint; an Easter Monday hiring fair long discontinued; the church of Credifael, who flourished about the "
    "close of the fifth century and first presided over the college of Tŷ Gwyn, built late 14th or early 15th century, "
    "nave, north sepulchral chapel and chancel; a 14th-century alabaster tomb of the Tudor family, from Llan-faes, with a "
    "warrior in armour and a lady, angels at their heads and lions at their feet; the Queen gave £50 for the Tudor chapel; "
    "a 16th-century wooden minstrels’ gallery; ten almshouses under the will of Lewis Rogers, 1617, further endowed in "
    "1623 by Lewis Owen of Twickenham with tithes in Eglwys-rhos, for poor old men of four parishes.",
    "Dwy filltir i’r dwyrain o Langefni a chwech i’r gorllewin o Fiwmares, gyda 611 o drigolion, a Llansadwrn, Pentraeth, Llanfinan, Llanfihangel Ysgeifiog, Llanddaniel, Llanfair Pwllgwyngyll a Llandysilio o’i gwmpas; wedi’i enwi o’i eglwys ar fryn uchel; perthynai’r arglwyddiaeth i hynafiaid Owain Tudur, y dywedir iddo gael ei "
    "eni yma; cadwai Plas Penmynydd olion ei berchnogion: silff ben tân fawr y neuadd, arfbeisiau a dyddiadau codi ac "
    "atgyweirio; yr olaf o’r llinach wrywaidd oedd Richard, siryf yn 1657; priododd yr aeres Margaret â Coningsby "
    "Williams o Lan-y-gors, a gwerthwyd y faenor wedyn i’r Arglwydd Bulkeley; 3,000 erw ar hen ffordd Caergybi, afonydd "
    "Braint a Cheint; ffair gyflogi ar Lun y Pasg wedi hen ddod i ben; eglwys Credifael, a flodeuai tua diwedd y bumed "
    "ganrif ac a fu’n bennaeth cyntaf coleg Tŷ Gwyn, a godwyd ddiwedd y 14eg neu ddechrau’r 15fed ganrif, corff, capel "
    "claddu i’r gogledd a changell; beddrod alabastr o’r 14eg ganrif i deulu’r Tuduriaid, o Lan-faes, gyda milwr mewn "
    "arfwisg a gwraig, angylion wrth eu pennau a llewod wrth eu traed; rhoddodd y Frenhines £50 at gapel y Tuduriaid; "
    "oriel gerddorion bren o’r 16eg ganrif; deg elusendy dan ewyllys Lewis Rogers, 1617, a gyfoethogwyd yn 1623 gan "
    "Lewis Owen o Twickenham â degwm yn Eglwys-rhos, i hen ddynion tlawd pedwar plwyf."),
   _BHO + "pp308-318")

_c("f14b-lewis-llangin", _SL, "Llanginning (Llan-Gynin)", _LEWIS,
   ("A parish 2½ miles west-north-west of St Clears with 405 people, named from its church of St Cynin or from the "
    "river Cynin, which bounds it on the east; almost all enclosed and well farmed; a fair on 18 January; patron J. Lewes "
    "Philipps; tithes to All Souls College, Oxford; a chapel of the Independents, a Church school and a Sunday school.",
    "Plwyf 2½ milltir i’r gorllewin-ogledd-orllewin o Sanclêr gyda 405 o bobl, wedi’i enwi o’i eglwys i Sant Cynin neu "
    "o afon Cynin, sy’n ffin iddo ar y dwyrain; bron y cyfan wedi’i gau a’i ffermio’n dda; ffair ar 18 Ionawr; noddwr "
    "J. Lewes Philipps; degwm i Goleg yr Holl Eneidiau, Rhydychen; capel yr Annibynwyr, ysgol Eglwys ac ysgol Sul."),
   _BHO + "pp36-47")

_c("f14b-lewis-welsh", _SL, "Welshpool", _LEWIS,
   ("After Gwenwynwyn recovered the castle it was called ‘Gwenwynwyn’s Castle at the Pool’ and became the chief "
    "residence of that prince and his successors; in 1233 Llywelyn ab Iorwerth attacked and dismantled the castle, "
    "called from the colour of its stone Y Castell Coch, the red castle, a name it kept among the Welsh; Owain, grandson "
    "of Gwenwynwyn, left his lands to his only daughter Hawys Gadarn, ‘the hardy’; her four uncles disputed a woman’s "
    "right to succeed; she appealed to Edward II, who gave her in marriage to John de Charlton, made Baron Powys, and "
    "the castle was probably then first called Powys Castle; in the civil war Percy, Lord Powis, held it for the king; "
    "Sir Thomas Myddelton besieged and took it and Lord Powis was made prisoner; an order to demolish it was annulled for "
    "the ‘Red Castle in Wales’ by a council decree of 28 April 1660, save the outworks and breaches in the walls, and it "
    "was restored to its owners; the town consisted of Pool town and Welsh town, now so united as to form one, with one long and wide street intersected at right angles by another.",
    "Wedi i Wenwynwyn adennill y castell fe’i galwyd yn ‘Gastell Gwenwynwyn yn y Trallwng’ a daeth yn brif gartref y "
    "tywysog hwnnw a’i olynwyr; yn 1233 ymosododd Llywelyn ab Iorwerth ar y castell a’i ddatgymalu, sef Y Castell Coch "
    "o liw ei gerrig, enw a gadwodd ymhlith y Cymry; gadawodd Owain, ŵyr Gwenwynwyn, ei diroedd i’w unig ferch Hawys "
    "Gadarn; heriodd ei phedwar ewythr hawl merch i etifeddu; apeliodd hi at Edward II, a’i rhoddodd yn wraig i John de "
    "Charlton, a wnaed yn Farwn Powys, ac mae’n debyg mai bryd hynny y galwyd y castell yn Gastell Powys gyntaf; yn y "
    "rhyfel cartref daliodd Percy, Arglwydd Powis, ef dros y brenin; gwarchaeodd Syr Thomas Myddelton arno a’i gipio, "
    "a chymerwyd yr Arglwydd Powis yn garcharor; dilewyd gorchymyn i’w ddymchwel yn achos y ‘Castell Coch yng Nghymru’ "
    "gan ddyfarniad y cyngor ar 28 Ebrill 1660, ar wahân i’r gweithfeydd allanol a bylchau yn y muriau, a rhoddwyd ef "
    "yn ôl i’w berchnogion; roedd y dref yn ddwy, y Dref a’r Dref Gymreig, bellach yn un, gydag un stryd hir a llydan a stryd arall yn ei chroesi ar ongl sgwâr."),
   _BHO + "pp419-438")

_c("f14b-lloyd1-powys", _LL, "A History of Wales, vol. I, chapter VIII (pp. 247–248 and notes)", _LLOYD1,
   ("Meifod was the premier church of Powys and, until Ystrad Marchell and Valle Crucis were founded, the burial place "
    "of its kings (Madog ap Maredudd was buried there); Cynddelw sang its praises: ‘Stately is the holy place by candle "
    "shine, Gracious its men with their long drinking-horns of flashing blue’; it was ‘a privileged monastery’, a "
    "‘sepulchre of kings’ above the flooded meadows of Efyrnwy; Ystrad Marchell lay around Guilsfield (Cegidfa); by Pool "
    "there was on the hillside a Welsh church foundation known as Trallwng Llywelyn, Llywelyn’s Bog; Trallwng is now "
    "pronounced Trallwm, as ‘carlwm’ for older ‘carlwng’.",
    "Meifod oedd prif eglwys Powys ac, hyd sefydlu Ystrad Marchell a Glyn y Groes, man claddu ei brenhinoedd (claddwyd "
    "Madog ap Maredudd yno); canodd Cynddelw ei chlod; roedd yn fynachlog freintiedig ac yn fedd brenhinoedd uwch "
    "dolydd llifogydd Efyrnwy; roedd Ystrad Marchell o gwmpas Cegidfa; ger y Trallwng roedd ar lethr y bryn sefydliad "
    "eglwysig Cymreig a elwid Trallwng Llywelyn; ynganir Trallwng bellach yn Trallwm, fel ‘carlwm’ am yr hen ‘carlwng’."),
   _LL1)

_c("f14b-lloyd2-cynddelw", _LL, "A History of Wales, vol. II, chapter XIV (pp. 509–510, 531–533), XV (p. 589) and XVIII (p. 691)", _LLOYD2,
   ("Lloyd’s English renderings of Cynddelw: on Madog’s death, ‘If hearts can break for weight of sorrow, Mine will be "
    "rent in twain’, ‘While Madog lived, there was no man Durst ravage his fair borders’, and ‘If my noble master were "
    "alive, Gwynedd would not now be encamped in the heart of Edeyrnion’; ‘Poet’s friend, poet’s bond, who spoke right "
    "well, He was a stedfast anchor in the waste of the wide sea’; to Owain Fychan, ‘Leading his host mid the uproar of "
    "battle, A roar as of torrents falling into the full sea’; Lloyd praises ‘the rapid, on-flowing current of his "
    "verse’; the bard had to be a free man, never a bondsman; the craft ran in families; the pencerdd taught the "
    "beginners of his district, who practised on harps strung with horsehair, and admitted them for a fee of "
    "twenty-four pence; Pentref y beirdd in Broniarth near Meifod; after Aberconwy (1194) Cynddelw sang ‘Many were the "
    "foes of my lord, but there fell of them in the fight seven times the number of the stars’; at the taking of Mold "
    "on 6 January 1199 ‘Alun ran red’ with the blood of the foes of the ‘terror and torment of England’; of Llywelyn, "
    "‘The proud lord whom God made without a fault’.",
    "Cyfieithiadau Saesneg Lloyd o Gynddelw: ar farw Madog, y byddai ei galon yn torri’n ddwy dan bwysau galar, na "
    "feiddiai neb anrheithio ei ffiniau tra bu Madog fyw, ac na fyddai Gwynedd yn gwersylla yng nghanol Edeirnion pe "
    "bai ei arglwydd yn fyw; cyfaill a rhwymyn i’r beirdd, angor diysgog yn niffeithwch y môr llydan; i Owain Fychan, "
    "yn arwain ei lu yng nghanol twrw’r frwydr fel rhuo llifeiriant yn syrthio i’r môr llawn; mae Lloyd yn canmol llif "
    "cyflym ei gerdd; rhaid i’r bardd fod yn ŵr rhydd, nid yn daeog; rhedai’r grefft mewn teuluoedd; dysgai’r pencerdd "
    "ddechreuwyr ei ardal, a ymarferai ar delynau â thannau rhawn, a’u derbyn am ffi o bedair ceiniog ar hugain; Pentref "
    "y beirdd ym Mroniarth ger Meifod; wedi Aberconwy (1194) canodd Cynddelw fod saith gwaith rhif y sêr o elynion ei "
    "arglwydd wedi syrthio; wrth gipio’r Wyddgrug ar 6 Ionawr 1199 rhedodd Alun yn goch; am Lywelyn, yr arglwydd balch "
    "a wnaeth Duw heb fai."),
   _LL2)

_c("f14b-lloyd2-pool", _LL, "A History of Wales, vol. II, chapter XV (p. 583 and notes)", _LLOYD2,
   ("Owain Cyfeiliog gave up rule about 1195 and retired to Ystrad Marchell, the Cistercian abbey of his own foundation, "
    "where he died and was buried in 1197; Gwenwynwyn attacked the border so fiercely that in September 1196 Archbishop "
    "Hubert, the justiciar, besieged his castle of Trallwng, known to the English as Pool; after vain efforts to scale "
    "the walls it was taken by mining, and the garrison allowed to leave with the honours of war; before the year’s end "
    "Gwenwynwyn recovered it and let the foe retire unscathed in battle array; the assumption since Camden that the early "
    "castle of Trallwng stood on the site of Powis Castle appears without foundation, for Y Castell Coch is not in the old "
    "townships of Pool (Pool town and Welsh town) but in Trallwm Gollen.",
    "Rhoddodd Owain Cyfeiliog y gorau i lywodraethu tua 1195 ac encilio i Ystrad Marchell, yr abaty Sistersaidd a "
    "sefydlodd ei hun, lle bu farw ac y claddwyd ef yn 1197; ymosododd Gwenwynwyn ar y ffin mor ffyrnig fel y bu i’r "
    "Archesgob Hubert, yr ustus, warchae ar ei gastell yn y Trallwng ym Medi 1196; wedi methu â dringo’r muriau "
    "cipiwyd ef drwy gloddio dano, a chaniatawyd i’r garsiwn ymadael ag anrhydeddau rhyfel; cyn diwedd y flwyddyn "
    "adenillodd Gwenwynwyn ef a gadael i’r gelyn gilio’n ddianaf mewn trefn; ymddengys nad oes sail i’r dybiaeth er "
    "amser Camden mai ar safle Castell Powys y safai castell cynnar y Trallwng, gan nad yw’r Castell Coch yn hen "
    "drefgorddau’r Trallwng (y Dref a’r Dref Gymreig) ond yn Nhrallwm Gollen."),
   _LL2)

_c("f14b-lloyd2-1095", _LL, "A History of Wales, vol. II, chapter XII (pp. 405–407 and notes)", _LLOYD2,
   ("The capture of Montgomery convinced Rufus to act; his army entered North Wales in October 1095 in several columns "
    "converging on Snowdon, with woodcutters clearing the thickets, and gathered about 1 November at Mur y Castell in "
    "Ardudwy; the Welsh had carried their cattle and goods to Môn and Eryri and harassed the invaders by ambushes; Rufus "
    "returned to Chester without checking the storm; through 1096 the tide of revolt ran high; Uchtryd ab Edwin and Hywel "
    "ap Gronw, with the teulu of Cadwgan ap Bleddyn, besieged Pembroke and ravaged the country; Gerald held it, the "
    "besiegers withdrew with much booty, and the failure was a turning point of the southern revolt; the armies that invaded Gwent and Brecknock in 1096 came from Glamorgan, an inference that fits the facts; the forms of the name Celli Carnant (Cellidarnant, Kellitaruant, Kelli carnant) vary so widely that the spot is hard to fix; Hywel ap Gronw was "
    "grandson of Cadwgan ab Elystan; the family’s sphere was Buellt and Rhwng Gwy a Hafren, from which sprang the princes "
    "of Maelienydd and Elfael.",
    "Cipio Trefaldwyn a argyhoeddodd Rufus i weithredu; aeth ei fyddin i ogledd Cymru ym mis Hydref 1095 mewn sawl "
    "colofn yn cydgyfarfod ar Eryri, a thorwyr coed yn clirio’r drysni, gan ymgynnull tua 1 Tachwedd ym Mur y Castell "
    "yn Ardudwy; roedd y Cymry wedi cludo’u gwartheg a’u heiddo i Fôn ac Eryri ac yn blino’r goresgynwyr â "
    "chynllwynion; dychwelodd Rufus i Gaer heb atal y storm; drwy 1096 roedd llanw’r gwrthryfel yn uchel; gwarchaeodd "
    "Uchdryd ab Edwin a Hywel ap Goronwy, gyda theulu Cadwgan ap Bleddyn, ar Benfro ac anrheithio’r wlad; daliodd "
    "Gerallt ef, ciliodd y gwarchaewyr â llawer o ysbail, a bu’r methiant yn drobwynt yng ngwrthryfel y de; daeth y byddinoedd a oresgynnodd Went a Brycheiniog yn 1096 o Forgannwg, casgliad sy’n gweddu i’r ffeithiau; mae ffurfiau enw Celli Carnant (Cellidarnant, Kellitaruant, Kelli carnant) mor amrywiol nes ei bod yn anodd pennu’r fan; roedd Hywel "
    "ap Goronwy yn ŵyr i Gadwgan ab Elystan; maes y teulu oedd Buellt a Rhwng Gwy a Hafren, a ohono y daeth tywysogion "
    "Maelienydd ac Elfael."),
   _LL2)

_c("f14b-lloyd2-brecon", _LL, "A History of Wales, vol. II, chapter XII (pp. 435–438)", _LLOYD2,
   ("Bernard of Neufmarché ruled Brycheiniog until about 1125; his chief castle stood where the Honddu falls into the "
    "Usk, Aberhonddu to the Welsh, Brecon to the English; before 1106 he founded a borough there and endowed a cell of "
    "Battle Abbey; the monk Roger received the church of St John the Evangelist by the castle and with Walter rebuilt "
    "it, Walter becoming prior; Talgarth, the ancient capital, he kept in his own hands; Picard held Ystrad Yw Uchaf "
    "from Tretower in the vale of the Rhiangoll, Roger of Baskerville land between Brecon and Talgarth, and later the "
    "Cliffords Cantref Selyf from Bronllys above the Llynfi.",
    "Rheolodd Bernard de Neufmarché Frycheiniog hyd tua 1125; safai ei brif gastell lle mae’r Honddu’n llifo i’r Wysg, "
    "Aberhonddu i’r Cymry, Brecon i’r Saeson; cyn 1106 sefydlodd fwrdeistref yno a gwaddoli cell i Abaty Battle; cafodd "
    "y mynach Roger eglwys Ioan Efengylydd ger y castell a’i hailadeiladu gyda Walter, a ddaeth yn brior; cadwodd "
    "Dalgarth, yr hen brifddinas, yn ei ddwylo ei hun; daliai Picard Ystrad Yw Uchaf o Dretŵr yng nghwm Rhiangoll, "
    "Roger o Baskerville dir rhwng Aberhonddu a Thalgarth, ac yn ddiweddarach y Cliffordiaid Gantref Selyf o Fronllys "
    "uwchben y Llynfi."),
   _LL2)

_c("f14b-lloyd2-hywel", _LL, "A History of Wales, vol. II, chapter XI (pp. 360–362)", _LLOYD2,
   ("Maredudd ab Edwin was slain in 1035, leaving Hywel ab Edwin, representative of the ancestral line; in the year of "
    "Rhyd y Groes Gruffudd ap Llywelyn invaded Ceredigion and ravaged the lands of Llanbadarn Fawr; Hywel recovered and "
    "met Gruffudd at Pencader in 1041, where Gruffudd won; in 1042 Hywel, still lord of Dyfed and Ystrad Tywi, overthrew "
    "Danish marauders at Pwll Dyfach, some five miles north-west of Carmarthen; after an unrecorded reverse he returned "
    "from exile in 1044 into the mouth of the Tywi with a Danish fleet and was killed; the line of Hywel the Good then had "
    "no candidate; the next year Gruffudd ap Rhydderch ab Iestyn rose, of a house of Erging and Gwent Uchaf (the Book of Llandaf shows ‘Grifud rex morcanhuc filius riderch’ attesting a grant to Bishop Joseph of land on the bank of the Monnow opposite Rockfield), able to "
    "appeal to the memory of a father who had ruled gloriously; in 1046 Gruffudd ap Llywelyn had the help of Earl Swegen; "
    "in 1047 the uchelwyr of Ystrad Tywi, ‘now as ever untamable in their independence’, slew 140 of his teulu, and for "
    "eight years Gruffudd ap Rhydderch was king of Deheubarth; in 1049, facing a Danish invasion, he moved all plunder from "
    "the coast to the woods of the interior.",
    "Lladdwyd Maredudd ab Edwin yn 1035, gan adael Hywel ab Edwin yn gynrychiolydd yr hen linach; ym mlwyddyn Rhyd y "
    "Groes goresgynnodd Gruffudd ap Llywelyn Geredigion ac anrheithio tiroedd Llanbadarn Fawr; adferodd Hywel ac ymladd "
    "â Gruffudd ym Mhencader yn 1041, lle’r enillodd Gruffudd; yn 1042 trechodd Hywel, yn arglwydd Dyfed ac Ystrad Tywi o "
    "hyd, ysbeilwyr o Ddaniaid ym Mhwll Dyfach, tua phum milltir i’r gogledd-orllewin o Gaerfyrddin; wedi colled na "
    "chofnodwyd dychwelodd o alltudiaeth yn 1044 i aber Tywi gyda llynges o Ddaniaid a’i ladd; nid oedd gan linach Hywel "
    "Dda wedyn neb i’w gynnig; y flwyddyn ganlynol cododd Gruffudd ap Rhydderch ab Iestyn, o dŷ yn Erging a Gwent Uchaf (dengys Llyfr Llandaf ‘Grifud rex morcanhuc filius riderch’ yn dyst i rodd i’r Esgob Joseff o dir ar lan Mynwy gyferbyn â Llanoronwy), "
    "a allai alw ar gof tad a fu’n teyrnasu’n ogoneddus; yn 1046 cafodd Gruffudd ap Llywelyn gymorth yr Iarll Swegen; yn "
    "1047 lladdodd uchelwyr Ystrad Tywi 140 o’i deulu, ac am wyth mlynedd Gruffudd ap Rhydderch oedd brenin Deheubarth; "
    "yn 1049, yn wyneb goresgyniad gan Ddaniaid, symudodd bob ysbail o’r arfordir i goedwigoedd y tu mewn."),
   _LL2)

_dwb("f14b-dwb-rwp", "PARRY, ROBERT WILLIAMS (1884–1956), poet", "Thomas Parry",
     "Schooled at Tal-y-sarn, Caernarfon county school 1896–98 and Pen-y-groes; pupil-teacher 1899–1902; Aberystwyth 1902–04 and Bangor; awdl ‘Dechrau Haf’ for Ffestiniog (1906), ‘John Bunyan’ at Swansea (1907), the Bangor students’ chair for "
     "‘Cantre’r Gwaelod’ (1908), ‘Gwlad y Bryniau’ in London (1909), then ‘Yr Haf’ (1910): five long poems in so many "
     "years, never again so much in the strict metres; a cynghanedd sonnet for G. W. Francis (1911); Cefnddwysarn "
     "1912–13, Barry, English master at Cardiff High School for Boys 1916; army November 1916 to December 1918; "
     "headteacher of Oakley Park School 1921; war sonnets ‘Pantycelyn’, ‘Cysur Henaint’, ‘Y Cantîn Gwlyb’, ‘Y Ddrafft’; "
     "‘Adref’ (1917) vowed to leave medievalism; ‘Drudwy Branwen’ shows skilful verse, imagination and imagery; ‘Gwenci’ "
     "uses the language of prose and speech; satirical sonnets with three-syllable feet; influence of the Romantics, "
     "especially Keats, and the Georgians; constructive adjudications; articles praising Ceiriog and Eifion Wyn; prose "
     "edited by Bedwyr Lewis Jones; poems published by T. Emrys Parry (1973); complete works ed. Alan Llwyd (1998); of a "
     "retiring disposition, delighting in a few real friends; a unique contribution to Welsh literature.",
     "Addysg yn Nhal-y-sarn, ysgol sir Caernarfon 1896–98 a Phen-y-groes; disgybl-athro 1899–1902; Aberystwyth 1902–04 a Bangor; awdl ‘Dechrau Haf’ i Ffestiniog (1906), ‘John Bunyan’ yn Abertawe (1907), cadair myfyrwyr Bangor am ‘Cantre’r "
     "Gwaelod’ (1908), ‘Gwlad y Bryniau’ yn Llundain (1909), yna ‘Yr Haf’ (1910): pum cerdd hir mewn cynifer o flynyddoedd, "
     "ac ni chanodd gymaint ar y mesurau caeth fyth wedyn; soned gynganeddol i G. W. Francis (1911); Cefnddwysarn 1912–13, "
     "y Barri, athro Saesneg Ysgol Uwchradd y Bechgyn Caerdydd 1916; yn y fyddin Tachwedd 1916 hyd Ragfyr 1918; prifathro "
     "Ysgol Oakley Park 1921; sonedau rhyfel ‘Pantycelyn’, ‘Cysur Henaint’, ‘Y Cantîn Gwlyb’, ‘Y Ddrafft’; addunedodd yn "
     "‘Adref’ (1917) i gefnu ar ganoloesoldeb; mae ‘Drudwy Branwen’ yn dangos crefft, dychymyg a delweddau; mae ‘Gwenci’ "
     "yn defnyddio iaith rhyddiaith a llafar; sonedau dychan â chorfannau tair sillaf; dylanwad y Rhamantwyr, yn enwedig "
     "Keats, a’r Sioriaid; beirniadaethau adeiladol; erthyglau’n canmol Ceiriog ac Eifion Wyn; rhyddiaith dan olygyddiaeth "
     "Bedwyr Lewis Jones; cerddi a gyhoeddwyd gan T. Emrys Parry (1973); y gwaith cyflawn gol. Alan Llwyd (1998); gŵr "
     "swil a hoffai gwmni ychydig o wir gyfeillion; cyfraniad unigryw i lenyddiaeth Gymraeg.",
     "s2-PARR-WIL-1884")

_c("f14b-dcb-button", ("DCB", "DCB"), "BUTTON, Sir THOMAS",
   ("Aled Eames, Dictionary of Canadian Biography, vol. 1, University of Toronto / Université Laval",
    "Aled Eames, Dictionary of Canadian Biography, cyf. 1, Prifysgol Toronto / Université Laval"),
   ("Letters in old age suggest naval service in 1588–89; in 1601 commended for gallantry as captain of the Queen’s "
    "pinnace Moon at Kinsale and given a pension of 6s. 8d. a day for life; in 1602 commanded the Wylloby in the West "
    "Indies, owned by his fellow Welshmen Sir Robert Mansel, treasurer of the navy from 1604, and Sir John Trevor, "
    "surveyor of the navy, through whose influence and his friendship with Phineas Pett he gained greater commands; "
    "instructions by Edward Wright, tutor to Prince Henry: observe the compass and the eclipse of 20 May, not waste time "
    "in bays, study the tides, ‘your end is West’, at about 58 degrees; the Resolution chosen by Pett and Button; the "
    "Northwest Company chartered 26 July 1612, with Button, Robert Bylot and William Gibbons among its members; journal "
    "lost, fragments in Luke Fox (1635); named Resolution Island, made landfall at ‘Hopes Checkt’, wintered at the Nelson "
    "and lost many men; reached Sir Thomas Roe’s Welcome late in July; praised for operations in the west of Scotland "
    "in 1615, knighted 1616; rear admiral against Algiers 1620–21, one of the few to emerge with credit; served for many years as ‘Admiral upon the Irish Coast’; consulted in "
    "1631 for the voyages of Fox and James, still sure of a passage, ‘as I doe there is on[e] either between Calis and "
    "Dover or between Holy Head and Ireland’; a courageous seaman and an able navigator; the fragments of his journal in Fox were taken largely from the accounts of Abacuk Pricket and William Hawkeridge.",
    "Mae llythyrau yn ei henaint yn awgrymu gwasanaeth yn y llynges yn 1588–89; yn 1601 canmolwyd ei ddewrder yn gapten "
    "pinas y Frenhines, y Moon, yn Kinsale a chafodd bensiwn o 6s. 8c. y dydd am oes; yn 1602 bu’n gapten y Wylloby yn "
    "India’r Gorllewin, eiddo i’w gyd-Gymry Syr Robert Mansel, trysorydd y llynges o 1604, a Syr John Trevor, syrfëwr y "
    "llynges, a thrwy eu dylanwad hwy a’i gyfeillgarwch â Phineas Pett cafodd swyddi uwch; cyfarwyddiadau gan Edward "
    "Wright, athro’r Tywysog Harri: sylwi ar y cwmpawd ac ar ddiffyg 20 Mai, peidio ag oedi mewn baeau, astudio’r "
    "llanw, tua 58 gradd; dewiswyd y Resolution gan Pett a Button; cafodd y Northwest Company siarter ar 26 Gorffennaf "
    "1612, gyda Button, Robert Bylot a William Gibbons yn aelodau; collwyd ei ddyddlyfr, ond mae darnau yn Luke Fox "
    "(1635); enwodd Ynys Resolution, glaniodd yn ‘Hopes Checkt’, gaeafodd wrth y Nelson a cholli llawer o ddynion; "
    "cyrhaeddodd Sir Thomas Roe’s Welcome ddiwedd Gorffennaf; canmolwyd ef am ymgyrch yng ngorllewin yr Alban yn 1615, "
    "a’i urddo’n farchog yn 1616; is-lyngesydd yn erbyn Algiers 1620–21, un o’r ychydig a ddaeth ohoni â chlod; fe’i "
    "holwyd yn 1631 am fordeithiau Fox a James, yn sicr o hyd fod llwybr; morwr dewr a llywiwr galluog; tynnwyd darnau ei ddyddlyfr yn Fox yn bennaf o hanesion Abacuk Pricket a William Hawkeridge."),
   "https://www.biographi.ca/en/bio/button_thomas_1E.html")

_dwb("f14b-dwb-vaughan", "VAUGHAN, ROBERT (1592?–1667), antiquary, collector of the famous Hengwrt library", "Evan David Jones",
     "Born at Gwengraig, on the eastern slope of Cader Idris near Dolgellau, about 1592, son of Howell Vaughan, who traced "
     "his line from Cadwgan, lord of Nannau, son of Bleddyn ap Cynfyn, and of Margaret, daughter of Edward Owen of Hengwrt; "
     "Oriel College 1612, left without a degree; tutored in genealogy by Rhys and Siôn Cain, probably at Oswestry; married "
     "Catherine Nanney and settled at Hengwrt; JP for Merioneth; corresponded with John Davies of Mallwyd, John Jones of "
     "Gellilyfdy (whose manuscripts became his in 1658), the Wynns of Gwydir, John Selden and Archbishop Ussher; the "
     "finest collection of Welsh manuscripts ever assembled by an individual, at Hengwrt until 1859, then by the will of "
     "Sir Robert Williames Vaughan to W. W. E. Wynne of Peniarth; Sir John Williams’s purchase of the reversion in 1905 "
     "was a deciding factor in placing the National Library at Aberystwyth; his printed books dispersed by Thomas "
     "Kerslake of Bristol; his catalogue survives (NLW MS 9095B); he transcribed many texts, made a concordance and "
     "genealogies (Peniarth MS 287) and translated Brut y Tywysogion; British Antiquities Revived (Oxford, 1662) answered "
     "the claim that Cadell was Rhodri Mawr’s eldest son and included a tract on the Five Royal Tribes; died on Ascension "
     "Day, 16 May 1667, having asked to be buried at Dolgellau; he left four sons and four daughters.",
     "Ganed yng Ngwengraig, ar lethr dwyreiniol Cadair Idris ger Dolgellau, tua 1592, yn fab i Hywel Fychan, a olrheiniai "
     "ei linach o Gadwgan, arglwydd Nannau, mab Bleddyn ap Cynfyn, ac i Margaret, merch Edward Owen o’r Hengwrt; Coleg "
     "Oriel 1612, gadawodd heb radd; cafodd hyfforddiant mewn achau gan Rys a Siôn Cain, yng Nghroesoswallt yn ôl pob tebyg; "
     "priododd Catherine Nanney ac ymgartrefu yn yr Hengwrt; ynad heddwch ym Meirionnydd; gohebai â John Davies o Fallwyd, "
     "John Jones o Gellilyfdy (y daeth ei lawysgrifau’n eiddo iddo yn 1658), Wyniaid Gwydir, John Selden a’r Archesgob "
     "Ussher; y casgliad gorau o lawysgrifau Cymraeg a gasglwyd erioed gan un person, yn yr Hengwrt hyd 1859, yna drwy "
     "ewyllys Syr Robert Williames Vaughan i W. W. E. Wynne o Beniarth; roedd pryniant Syr John Williams yn 1905 yn un o’r "
     "rhesymau dros osod y Llyfrgell Genedlaethol yn Aberystwyth; gwasgarwyd ei lyfrau printiedig gan Thomas Kerslake o "
     "Fryste; mae ei gatalog ar gael (LlGC 9095B); copïodd lawer o destunau, lluniodd gongordans ac achau (Peniarth 287) a "
     "throi Brut y Tywysogion i’r Saesneg; atebodd British Antiquities Revived (Rhydychen, 1662) yr honiad mai Cadell oedd "
     "mab hynaf Rhodri Mawr, a chynnwys traethawd ar y Pum Llwyth Brenhinol; bu farw ar Ddydd Iau Dyrchafael, 16 Mai 1667, "
     "wedi gofyn am ei gladdu yn Nolgellau; gadawodd bedwar mab a phedair merch.",
     "s-VAUG-ROB-1592")

_dwb("f14b-dwb-gwenogvryn", "EVANS, JOHN GWENOGVRYN (1852–1930), palaeographer", "Evan David Jones",
     "Born at Llanybydder in 1852, raised in Llanwenog, whose name he took; Unitarian minister, then from 1880 at Oxford; "
     "John Rhys’s lectures on the Mabinogion inspired him to transcribe the Red Book of Hergest and to begin a series of "
     "diplomatic editions of medieval Welsh texts, the first in 1887, followed by the texts of the Bruts (1890) and the Book of Llan Dâv (1893); inspector of Welsh manuscripts for the Historical "
     "Manuscripts Commission from 1894, his Reports (1898–1910) indispensable; this work let him take a leading part in "
     "the negotiations for Sir John Williams’s purchase (1905) of the Peniarth manuscripts and so determine the location "
     "of the National Library; he printed old Welsh texts on a small hand-press at Tremvan, Llanbedrog; editions include "
     "the Red Book Mabinogion (1887), the Black Book of Carmarthen (1906), The White Book Mabinogion (Pwllheli, 1907 "
     "[1909]), the Book of Aneirin (1908), the Chirk Codex facsimile and the Book of Taliesin (1910); after his death his "
     "stock and manuscripts went to the National Library.",
     "Ganed yn Llanybydder yn 1852, a’i fagu yn Llanwenog, y cymerodd ei henw; gweinidog Undodaidd, yna o 1880 yn "
     "Rhydychen; ysbrydolodd darlithiau John Rhŷs ar y Mabinogion ef i drawsgrifio Llyfr Coch Hergest a dechrau cyfres "
     "o argraffiadau diplomatig o destunau Cymraeg canoloesol, y cyntaf yn 1887, ac wedyn testunau’r Brutiau (1890) a Llyfr Llandaf (1893); arolygydd llawysgrifau Cymraeg i’r "
     "Comisiwn Llawysgrifau Hanesyddol o 1894, a’i Adroddiadau (1898–1910) yn anhepgor; galluogodd y gwaith hwn ef i "
     "gymryd rhan flaenllaw yn y trafodaethau i Syr John Williams brynu llawysgrifau Peniarth (1905) a thrwy hynny "
     "benderfynu lleoliad y Llyfrgell Genedlaethol; argraffai hen destunau Cymraeg ar wasg law fach yn Tremvan, "
     "Llanbedrog; ymhlith ei argraffiadau mae Mabinogion y Llyfr Coch (1887), Llyfr Du Caerfyrddin (1906), The White "
     "Book Mabinogion (Pwllheli, 1907 [1909]), Llyfr Aneirin (1908), ffacsimile Llyfr y Waun a Llyfr Taliesin (1910); "
     "wedi ei farw aeth ei stoc a’i lawysgrifau i’r Llyfrgell Genedlaethol.",
     "s-EVAN-GWE-1852")

_dwb("f14b-dwb-gelli", "JONES, JOHN (c. 1578–1658?), calligrapher and transcriber of manuscripts, of Gellilyfdy", "William Llewelyn Davies",
     "Of Gellilyfdy, Ysgeifiog, Flintshire; wrote his pedigree in his manuscripts, ending ‘Yr hwnn Siôn ap Wiliam a elwir "
     "yn ol y Seisnigawl arfer John Jones’; his grandfather, father and two uncles owned manuscripts, and Wiliam Llŷn and "
     "Wiliam Cynwal wrote elegies on his grandfather; his first transcript (Peniarth MS 361) made in 1598 at Shrewsbury; "
     "in 1612 at Cardiff transcribing the Book of Llandaf; over a hundred volumes in his hand survive, mainly in the "
     "Hengwrt-Peniarth collection, through his association with Robert Vaughan; a calligrapher, not a mere transcriber, "
     "adding initials and head- and tail-pieces, all in black on white, modelled largely on 16th-century Italian "
     "penmanship books surviving in the same collection; his ‘Collection of Alphabets’ is Peniarth MS 307; some of his ink "
     "had too much sulphur and has consumed the paper.",
     "O Gellilyfdy, Ysgeifiog, Sir y Fflint; ysgrifennai ei ach yn ei lawysgrifau, gan orffen ‘Yr hwnn Siôn ap Wiliam a "
     "elwir yn ol y Seisnigawl arfer John Jones’; roedd ei daid, ei dad a dau ewythr yn berchen ar lawysgrifau, a "
     "chanodd Wiliam Llŷn a Wiliam Cynwal farwnadau i’w daid; gwnaed ei gopi cyntaf (Peniarth 361) yn 1598 yn Amwythig; "
     "yn 1612 roedd yng Nghaerdydd yn copïo Llyfr Llandaf; mae dros gant o gyfrolau yn ei law wedi goroesi, yn bennaf yng "
     "nghasgliad Hengwrt-Peniarth, drwy ei gysylltiad â Robert Vaughan; caligraffydd ydoedd, nid copïydd yn unig, gan "
     "ychwanegu priflythrennau ac addurniadau pen a chynffon, i gyd mewn du ar wyn, ar batrwm llyfrau ysgrifen Eidalaidd "
     "o’r 16eg ganrif sydd yn yr un casgliad; Peniarth 307 yw ei ‘Gasgliad o Wyddorion’; roedd gormod o sylffwr yn rhywfaint "
     "o’i inc ac mae wedi bwyta’r papur.",
     "s-JONE-JOH-1578")

_dwb("f14b-dwb-rhysfardd", "RHYS FARDD (Y Bardd Bach, or Bardd Cwsg) (fl. c. 1460–1480), a vaticinatory poet", "David James Bowen",
     "Of Ystum Llwynarth in Gower; many vaticinations attributed to him deal with the Tudor ascendancy, others seem "
     "earlier; his work longs for the traditional deliverer, Owain; a poem tells of the battle of Cyminod, when a great "
     "slaughter of the English was expected; one may reflect Joachim’s ‘Everlasting Gospel’; about ninety vaticinations "
     "are credited to him.",
     "O Ystum Llwynarth yng Ngŵyr; mae llawer o’r daroganau a briodolir iddo yn ymwneud â thwf y Tuduriaid, ac eraill yn "
     "ymddangos yn gynharach; mae ei waith yn hiraethu am y gwaredwr traddodiadol, Owain; mae cerdd yn sôn am frwydr "
     "Cyminod, pan ddisgwylid lladdfa fawr ar y Saeson; gall un adlewyrchu ‘Efengyl Dragwyddol’ Joachim; priodolir tua "
     "naw deg o ddaroganau iddo.",
     "s-RHYS-FAR-1460")

_dwb("f14b-dwb-hodd", "HODDINOTT, ALUN (1929–2008), composer and teacher", "Rhidian Griffiths",
     "Walford Davies Prize 1953; medal of the Arnold Bax Society 1957; lecturer at Cardiff 1959, D.Mus. the next year, "
     "Reader 1963, Professor 1967; retired from the chair in 1987 and from the Festival in 1989 to concentrate on "
     "composition; after the neo-classical Clarinet Concerto he developed a more intricate and personal style, with "
     "chromatic shades and complex rhythms, acknowledging the serialists but keeping tonality; proud to be called a Welsh "
     "composer and drew on Welsh authors, but no influence of folk music on his idiom, the strongest influence probably "
     "the Italian tradition; operas include The Beach of Falesá, The Trumpet Major and What the old man does is always "
     "right.",
     "Gwobr Walford Davies 1953; medal Cymdeithas Arnold Bax 1957; darlithydd yng Nghaerdydd 1959, D.Mus. y flwyddyn "
     "ganlynol, Darllenydd 1963, Athro 1967; ymddeolodd o’r gadair yn 1987 ac o’r Ŵyl yn 1989 i ganolbwyntio ar "
     "gyfansoddi; wedi’r Concerto i’r Clarinét neo-glasurol datblygodd arddull fwy cywrain a phersonol, gydag arlliwiau "
     "cromatig a rhythmau cymhleth, gan gydnabod y cyfresolwyr ond cadw cyweiredd; balch o’i alw’n gyfansoddwr Cymreig a "
     "thynnai ar awduron Cymreig, ond heb ddylanwad canu gwerin ar ei idiom, a’r dylanwad cryfaf mae’n debyg oedd y "
     "traddodiad Eidalaidd; ymhlith ei operâu mae The Beach of Falesá, The Trumpet Major a What the old man does is "
     "always right.",
     "s10-HODD-ALU-1929")

_c("f14b-mw-hodd", ("MusicWeb International", "MusicWeb International"), "Alun Hoddinott (1929–2008): obituary",
   ("Bob Briggs and Robert Hugill, MusicWeb International, March 2008",
    "Bob Briggs a Robert Hugill, MusicWeb International, Mawrth 2008"),
   ("For his 75th birthday the BBC National Orchestra of Wales gave a year-long season of his works; the Cardiff "
    "Festival transformed musical life, bringing Britten and Messiaen to south Wales and commissioning some 200 works; "
    "a violinist, not a pianist, he felt no allegiance to the sonata-based Austro-German school and was drawn to "
    "baroque forms and continuous development; fond of nocturnal slow movements; symphonies 1 (1955), 2 (1962), 3 "
    "(1968), 4 (1969), 5 (1973), 6 (1984, romantic), 9, A Vision of Eternity for soprano and orchestra (1989), 10 (1999); "
    "five operas over a decade, two for television, The Magician and The Rajah’s Diamond, three with Myfanwy Piper, of "
    "which What the Old Man Does is Always Right, with children’s parts and choruses, is the best; Variants premiered "
    "by the Royal Philharmonic Society in 1967; The Sun, the Great Luminary of the Universe, from Joyce’s Portrait of "
    "the Artist, premiered at the Swansea Festival in 1970 by the LSO under Vernon Handley; Noctis Equi for cello and "
    "orchestra by the LSO in 1989, conducted by Rostropovich; music for the investiture of 1969; in the 1990s premieres "
    "at the Wales Garden Festival, Gower, Fishguard and North Wales festivals; song cycles for Welsh artists; his wife "
    "Rhiannon, a Welsh speaker, became his translator and collaborator.",
    "Ar ei ben blwydd yn 75 rhoddodd Cerddorfa Genedlaethol Gymreig y BBC dymor blwyddyn o’i waith; trawsnewidiodd "
    "Gŵyl Caerdydd fywyd cerddorol, gan ddod â Britten a Messiaen i’r de a chomisiynu tua 200 o weithiau; feiolinydd "
    "ydoedd, nid pianydd, ac nid oedd yn teimlo’n rhwym i ysgol Awstro-Almaenig y sonata, ond fe’i denwyd at ffurfiau "
    "baróc a datblygiad di-dor; hoff o symudiadau araf nosol; symffonïau 1 (1955), 2 (1962), 3 (1968), 4 (1969), 5 "
    "(1973), 6 (1984, rhamantaidd), 9, A Vision of Eternity i soprano a cherddorfa (1989), 10 (1999); pum opera mewn "
    "degawd, dwy i’r teledu, The Magician a The Rajah’s Diamond, tair gyda Myfanwy Piper, a’r orau ohonynt What the Old "
    "Man Does is Always Right, gyda rhannau a chorysau i blant; perfformiad cyntaf Variants gan y Gymdeithas "
    "Ffilharmonig Frenhinol yn 1967; The Sun, the Great Luminary of the Universe, o Portrait of the Artist Joyce, yng "
    "Ngŵyl Abertawe yn 1970 gan yr LSO dan Vernon Handley; Noctis Equi i soddgrwth a cherddorfa gan yr LSO yn 1989, dan "
    "arweiniad Rostropovich; cerddoriaeth ar gyfer yr arwisgo yn 1969; yn y 1990au perfformiadau cyntaf yng Ngŵyl Gerddi "
    "Cymru a gwyliau Gŵyr, Abergwaun a’r Gogledd; cylchoedd caneuon i artistiaid Cymreig; daeth ei wraig Rhiannon, "
    "siaradwraig Gymraeg, yn gyfieithydd ac yn gydweithiwr iddo."),
   "https://www.musicweb-international.com/classrev/2008/Mar08/Hoddinott_obit.htm")

_c("f14b-wcd-arthur", ("Bartrum", "Bartrum"), "A Welsh Classical Dictionary, entries Gwenhwyfach and Medrod ap Llew",
   ("Peter C. Bartrum, A Welsh Classical Dictionary (National Library of Wales, 1993), Internet Archive",
    "Peter C. Bartrum, A Welsh Classical Dictionary (Llyfrgell Genedlaethol Cymru, 1993), Internet Archive"),
   ("In the Three Harmful Blows (TYP 53), the Peniarth 50 version says Arthur gave Medrod a blow, and that Gwenhwyfar "
    "struck Gwenhwyfach, where the usual version has Gwenhwyfach strike Gwenhwyfar, the cause of the battle of Camlan; "
    "in the Three Unrestrained Ravagings (TYP 54) Medrod came to Arthur’s court at Celliwig in Cornwall and Arthur then "
    "came to Medrod’s court, the Pen. 50 version adding more; the earliest mention of Medrod is the Annales Cambriae, s.a. 537, ‘Gueith Camlann in qua Arthur & Medraut corruerunt’, and apart from this and some references by twelfth-century poets nothing concerning him is definitely pre-Geoffrey; T. Gwynn Jones pointed out that the early bardic references show him looked upon as a paragon of valour and courtesy; these triads reflect pre-Geoffrey traditions of a feud "
    "between Arthur and Medrod, perhaps preliminaries to Camlan.",
    "Yn Nhri Anfad Ergyd (TYP 53), dywed fersiwn Peniarth 50 i Arthur roi ergyd i Fedrawd, ac i Wenhwyfar daro "
    "Gwenhwyfach, lle mae’r fersiwn arferol yn rhoi Gwenhwyfach yn taro Gwenhwyfar, achos brwydr Camlan; yn y Tri "
    "Diofer Gyflafan (TYP 54) daeth Medrawd i lys Arthur yng Nghelliwig yng Nghernyw ac aeth Arthur wedyn i lys "
    "Medrawd, gyda fersiwn Pen. 50 yn ychwanegu rhagor; y sôn cynharaf am Fedrawd yw’r Annales Cambriae, dan 537, ‘Gueith Camlann in qua Arthur & Medraut corruerunt’, ac ar wahân i hyn a rhai cyfeiriadau gan feirdd y ddeuddegfed ganrif nid oes dim amdano sy’n bendant cyn Sieffre; dangosodd T. Gwynn Jones fod y cyfeiriadau barddol cynnar yn ei weld fel patrwm o wroldeb a chwrteisi; mae’r trioedd hyn yn adlewyrchu traddodiadau cyn Sieffre am "
    "gynnen rhwng Arthur a Medrawd, rhagarweiniad i Gamlan efallai."),
   "https://archive.org/download/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000/"
   "A%20Welsh%20Classical%20Dictionary%3B%20People%20in%20History%20and%20Legend%20up%20to%20about%20A.D.%201000_djvu.txt")

_c("f14b-cadw-llangynin", ("Cadw", "Cadw"), "Church of Saint Cynin, Llangynin (listed building record)",
   ("Cadw listed building description, reproduced by British Listed Buildings",
    "Disgrifiad adeilad rhestredig Cadw, a atgynhyrchwyd gan British Listed Buildings"),
   ("Graded II* as a substantially medieval church with fine west tower and arcade; nave possibly earliest; large "
    "15th-century west tower of squared stones with corbelled embattled parapet and stair tower; stone-vaulted north "
    "transept; 15th-century south aisle with a three-bay arcade on octagonal piers; sword cuts on a north-west "
    "cornerstone; restorations of 1842–3 by John Phillips and 1874–5 by John Prichard of Llandaff, with new roofs and "
    "windows, Glogue slate paving and pine pews, for £600; six-sided panelled pulpit brought from St Clears church, "
    "carved with emblems and symbols; monuments to Lt Col John Lewes Philipps of Llwyncrwn (d. 1858), Rev. John Lewes "
    "Philipps (d. 1795), Rice Thomas of Castel Gorvod (d. 1704), Ann Elizabeth Carver (d. 1898), missionary assistant in "
    "Egypt, and John Phillips of Llwyncrwn (d. 1723); an inscribed slate to David Thomas (d. 1784) in the chancel wall and a railed chest tomb to Elizabeth Powell of Penycoed.",
    "Gradd II* fel eglwys ganoloesol i raddau helaeth gyda thŵr gorllewinol ac arcêd gwych; efallai mai’r corff yw’r "
    "rhan hynaf; tŵr gorllewinol mawr o’r 15fed ganrif o gerrig sgwâr gyda pharapet bylchog ar gorbelau a thŵr grisiau; "
    "transept gogleddol â chromen garreg; ystlys ddeheuol o’r 15fed ganrif gydag arcêd tri bwa ar bileri wythochrog; "
    "olion cleddyf ar garreg gornel ogledd-orllewinol; adferiadau 1842–3 gan John Phillips a 1874–5 gan John Prichard o "
    "Landaf, gyda thoeau a ffenestri newydd, llechi’r Glôg ar y llawr a seddau pinwydd, am £600; pulpud chwe ochr a "
    "ddaeth o eglwys Sanclêr, wedi’i gerfio ag arwyddluniau a symbolau; cofebion i’r Is-gyrnol John Lewes Philipps o "
    "Lwyncrwn (m. 1858), y Parch. John Lewes Philipps (m. 1795), Rice Thomas o Gastell Gorfod (m. 1704), Ann Elizabeth "
    "Carver (m. 1898), cynorthwyydd cenhadol yn yr Aifft, a John Phillips o Lwyncrwn (m. 1723); llechen ag arysgrif i David Thomas (m. 1784) ym mur y gangell a chist-fedd â rheiliau i Elizabeth Powell o Benycoed."),
   "https://britishlistedbuildings.co.uk/300009401-church-of-saint-cynin-llangynin")

_c("f14b-coflein-llangynin", ("Coflein", "Coflein"), "St Cynin’s Church, Llangynin (NPRN 309914)",
   ("Coflein, Royal Commission on the Ancient and Historical Monuments of Wales",
    "Coflein, Comisiwn Brenhinol Henebion Cymru"),
   ("A medieval chapelry of St Clears in the deanery of Carmarthen, a possession of the Cluniacs of St Clears Priory, "
    "and a parish by 1833; it stands in an isolated position about 1 mile south of the village; a statuette lying loose in "
    "the stoup of the south aisle is thought to have come from the restoration of St Peter’s Church, Carmarthen, and is "
    "reportedly a 15th-century weeper from the tomb of Rhys ap Thomas.",
    "Capelaniaeth ganoloesol i Sanclêr yn neoniaeth Caerfyrddin, eiddo i Gliwniaid Priordy Sanclêr, a phlwyf erbyn "
    "1833; saif mewn man unig tua 1 filltir i’r de o’r pentref; credir bod delw fach sy’n gorwedd yn rhydd yn llestr dŵr "
    "sanctaidd yr ystlys ddeheuol wedi dod o adfer Eglwys San Pedr, Caerfyrddin, a dywedir mai galarwr o’r 15fed ganrif "
    "o feddrod Rhys ap Thomas ydyw."),
   "https://coflein.gov.uk/en/site/309914/details/st-cynins-church-llangynin")

_c("f14b-bbc-meic", ("BBC Wales Music", "BBC Cymru"), "Meic Stevens (BBC Wales Music, updated 19 November 2008)",
   ("BBC Wales Music", "BBC Cymru, Cerddoriaeth"),
   ("He began performing in English but was spotted as a Welsh performer on an early TV pop programme; he composes most "
    "of the lyrics and music on his albums; a gifted guitarist, as brilliant alone as with his band; a member of Y Bara "
    "Menyn with Geraint Jarman and Heather Jones, and sang with a backing band, The Cadillacs; he went to London to "
    "produce another EP for Huw Jones, with Paid Digalonni, a song written for Dafydd Iwan; his first Sain single had Y "
    "Brawd Houdini, the second Diolch yn Fawr; most of his albums on Sain and its sister label Crai; back from Brittany, "
    "he lived with his children in Cardiff; in his words, ‘I could have been up there with Van the Man and Neil Young. "
    "It’s not for me.’",
    "Dechreuodd berfformio yn Saesneg ond fe’i gwelwyd fel perfformiwr Cymraeg ar raglen bop deledu gynnar; ef sy’n "
    "cyfansoddi’r rhan fwyaf o’r geiriau a’r gerddoriaeth ar ei albymau; gitarydd dawnus, cystal ar ei ben ei hun ag "
    "gyda’i fand; aelod o’r Bara Menyn gyda Geraint Jarman a Heather Jones, a chanai gyda band cefndir, y Cadillacs; aeth "
    "i Lundain i gynhyrchu EP arall i Huw Jones, gyda Paid Digalonni, cân a luniwyd i Dafydd Iwan; roedd Y Brawd Houdini "
    "ar ei sengl gyntaf i Sain, a Diolch yn Fawr ar yr ail; y rhan fwyaf o’i albymau ar Sain a’i chwaer-label Crai; wedi "
    "dod yn ôl o Lydaw bu’n byw gyda’i blant yng Nghaerdydd; yn ei eiriau ei hun, gallai fod wedi bod yno gyda Van "
    "Morrison a Neil Young, ond nid oedd hynny iddo ef."),
   "https://www.bbc.co.uk/wales/music/sites/meic-stevens/pages/biography.shtml")

_c("f14b-womex-meic", ("WOMEX", "WOMEX"), "Meic Stevens (artist page, Sain (Recordiau) Cyf)",
   ("WOMEX, artist page supplied by Sain", "WOMEX, tudalen artist a ddarparwyd gan Sain"),
   ("From Solva, a major part in the development of popular Welsh music since the 1960s; exceptional guitar technique; "
    "before Sain was founded in 1969 he had worked with Warner Brothers, and he was the key figure in producing the EP "
    "with Dŵr by Huw Jones, the first Sain record; he went to London to produce another Huw Jones EP with Paid "
    "Digalonni; his first single for Sain was SAIN 4, with Y Brawd Houdini, and SAIN 13 followed a few months later; "
    "a member of Y Bara Menyn with Geraint Jarman and Heather Jones, and worked with the Cadillacs as a backing group.",
    "O Solfach, rhan fawr yn natblygiad canu poblogaidd Cymraeg ers y 1960au; techneg gitâr eithriadol; cyn sefydlu Sain "
    "yn 1969 bu’n gweithio gyda Warner Brothers, ac ef oedd y ffigwr allweddol wrth gynhyrchu’r EP gyda Dŵr gan Huw "
    "Jones, record gyntaf Sain; aeth i Lundain i gynhyrchu EP arall gan Huw Jones gyda Paid Digalonni; ei sengl gyntaf "
    "i Sain oedd SAIN 4, gyda Y Brawd Houdini, a daeth SAIN 13 ychydig fisoedd wedyn; aelod o’r Bara Menyn gyda Geraint "
    "Jarman a Heather Jones, a bu’n gweithio gyda’r Cadillacs fel grŵp cefndir."),
   "https://www.womex.com/virtual/sain_recordiau_cyf/meic_stevens")


# ---------- Caerwys ----------
ADD["town:town-caerwys"] = dict(
    en=[
        "## The Last Royal Eisteddfod",
        "The gathering of 1568 was not meant to be the last. In that same year the commissioners gave notice that another eisteddfod would be held at Caerwys on the next anniversary of the day.[[cite:f14b-lewis-caerwys]]",
        "Of that meeting, Samuel Lewis wrote, no full account has come down. It was remembered for a contest of poetry between the bards of North Wales and the bards of South Wales, in which some of the most beautiful stanzas ever made in Cymraeg were composed on the spot.[[cite:f14b-lewis-caerwys]]",
        "After that the Crown called no more. None of the kings and queens who came after Elizabeth gave a commission for an eisteddfod.[[cite:f14b-lewis-caerwys]]",
        "The old meetings had kept strict rules. Caerwys was the gathering place of the bards of its part of Wales, as Aberffraw was for Môn and Mathrafal for Powys, each chosen because princes had lived there. Only bards of proven worth might recite their poems, and only harpers of known skill might play. The judges were named first by the princes of Wales, and after the conquest by the kings of England.[[cite:f14b-lewis-caerwys]]",
        "## A Town Laid Out Like a Roman Town",
        "The poets and harpers came to a small town with a plan all its own. Caerwys stands where two vales meet, and its two streets cross at right angles, pointing to the four quarters of the compass, in the manner of a Roman town.[[cite:f14b-lewis-caerwys]]",
        "Because of this plan, and because old foundations and other remains had been found there, some writers took Caerwys to be Varis, a Roman station named in the Antonine Itinerary. Lewis thought Bodfari had just as good a claim, from its name and from the many Roman finds in the plantations of Pontrifith in that parish.[[cite:f14b-lewis-caerwys]]",
        "There was another reading of the town’s name too. Some took it from caer, a fortress, and rhos, a moor, for the flat ground to the north-west of the town is still called Y Rhos, and part of it Rhos Goch, the red moor.[[cite:f14b-lewis-caerwys]]",
        "## Charters of the Borough",
        "The town’s old standing as a court was matched by its charters. The one that survived in Lewis’s day was a charter of Henry IV, which confirmed the earlier charters of Edward I, of Edward the Black Prince and of Richard II. The Black Prince had granted the burgesses the same customs as the free burgesses of Conwy and Rhuddlan.[[cite:f14b-lewis-caerwys]]",
        "The borough was governed by two bailiffs, with a recorder, a crier and two constables. By 1849 their duties were light: the bailiffs examined weights and measures and brought nuisances before the court leet. Caerwys was one of the eight boroughs of Flintshire that joined to send one member to Parliament, and in 1848 it had sixty-five voters.[[cite:f14b-lewis-caerwys]]",
        "## Fairs, Church and School",
        "When the assizes had gone to Flint, Caerwys lived by its land and its fairs. Its own Tuesday market had faded once a market was set up at Holywell, but its fairs, held nine times a year for cattle, sheep, horses and pigs, were the largest in the county.[[cite:f14b-lewis-caerwys]]",
        "The parish was flat from the town northward and higher to the east and west, with good land for barley and oats. A little woollen cloth was made, and lead ore and iron ore had been found, though no works were open to win them.[[cite:f14b-lewis-caerwys]]",
        "The church of St Michael, with its nave, north aisle and square embattled tower, served the parish, beside chapels of the Wesleyan and Calvinistic Methodists. A new school-house was built north of the churchyard in 1833, and four Sunday schools taught some 400 children and grown people. In the streets where the poets and harpers of Wales had once been tested and given their degrees, learning was still being handed on.[[cite:f14b-lewis-caerwys]]",
    ],
    cy=[
        "## Yr eisteddfod frenhinol olaf",
        "Nid oedd cynulliad 1568 i fod yr olaf. Yr un flwyddyn rhoddodd y comisiynwyr rybudd y cynhelid eisteddfod arall yng Nghaerwys ar ben blwydd y diwrnod hwnnw.[[cite:f14b-lewis-caerwys]]",
        "Ni ddaeth hanes llawn y cyfarfod hwnnw i lawr, meddai Samuel Lewis. Fe’i cofid am ymryson barddoni rhwng beirdd y Gogledd a beirdd y De, pan luniwyd yn y fan a’r lle rai o’r penillion harddaf a wnaed erioed yn Gymraeg.[[cite:f14b-lewis-caerwys]]",
        "Wedi hynny ni alwodd y Goron yr un arall. Ni roddodd yr un o’r brenhinoedd a’r breninesau a ddaeth ar ôl Elisabeth gomisiwn i gynnal eisteddfod.[[cite:f14b-lewis-caerwys]]",
        "Roedd rheolau caeth i’r hen gyfarfodydd. Caerwys oedd man cyfarfod beirdd ei rhan hi o Gymru, fel yr oedd Aberffraw i Fôn a Mathrafal i Bowys, a phob un wedi’i ddewis am fod tywysogion wedi byw yno. Dim ond beirdd o deilyngdod profedig a gâi adrodd eu cerddi, a dim ond telynorion o fedr cydnabyddedig a gâi ganu. Tywysogion Cymru a enwai’r beirniaid i ddechrau, a brenhinoedd Lloegr ar ôl y goncwest.[[cite:f14b-lewis-caerwys]]",
        "## Tref wedi’i gosod fel tref Rufeinig",
        "Daeth y beirdd a’r telynorion i dref fach â chynllun unigryw. Saif Caerwys lle mae dau ddyffryn yn cwrdd, ac mae ei dwy stryd yn croesi ar ongl sgwâr, gan bwyntio at bedwar ban y cwmpawd, yn null tref Rufeinig.[[cite:f14b-lewis-caerwys]]",
        "Oherwydd y cynllun hwn, ac am fod hen sylfeini ac olion eraill wedi’u canfod yno, tybiai rhai awduron mai Caerwys oedd Varis, gorsaf Rufeinig a enwir yn Nheithlyfr Antoninus. Barnai Lewis fod gan Fodfari gystal hawl, o’i henw ac o’r llu o bethau Rhufeinig a gafwyd ym mhlanhigfeydd Pontrifith yn y plwyf hwnnw.[[cite:f14b-lewis-caerwys]]",
        "Roedd darlleniad arall o enw’r dref hefyd. Mynnai rhai ei fod o caer a rhos, gan mai Y Rhos y gelwir y tir gwastad i’r gogledd-orllewin o’r dref o hyd, a rhan ohono’n Rhos Goch.[[cite:f14b-lewis-caerwys]]",
        "## Siarteri’r fwrdeistref",
        "Roedd siarteri’r dref yn gweddu i’w hen statws fel llys. Yr un a oroesai yn nyddiau Lewis oedd siarter Harri IV, a gadarnhâi siarteri cynharach Edward I, Edward y Tywysog Du a Rhisiart II. Roedd y Tywysog Du wedi rhoi i’r bwrdeisiaid yr un arferion â bwrdeisiaid rhydd Conwy a Rhuddlan.[[cite:f14b-lewis-caerwys]]",
        "Llywodraethid y fwrdeistref gan ddau feili, gyda chofiadur, crïwr a dau gwnstabl. Erbyn 1849 ysgafn oedd eu gwaith: archwiliai’r beilïaid bwysau a mesurau a dwyn niwsansau gerbron y llys lît. Roedd Caerwys yn un o wyth bwrdeistref Sir y Fflint a ymunai i anfon un aelod i’r Senedd, ac yn 1848 roedd ganddi chwe deg pump o bleidleiswyr.[[cite:f14b-lewis-caerwys]]",
        "## Ffeiriau, eglwys ac ysgol",
        "Wedi i’r brawdlysoedd fynd i’r Fflint, ar ei thir a’i ffeiriau y bu Caerwys fyw. Roedd ei marchnad ddydd Mawrth wedi pylu wedi i farchnad gael ei sefydlu yn Nhreffynnon, ond ei ffeiriau, a gynhelid naw gwaith y flwyddyn ar gyfer gwartheg, defaid, ceffylau a moch, oedd y mwyaf yn y sir.[[cite:f14b-lewis-caerwys]]",
        "Roedd y plwyf yn wastad o’r dref tua’r gogledd ac yn uwch i’r dwyrain a’r gorllewin, gyda thir da i haidd a cheirch. Gwneid ychydig o frethyn gwlân, a chafwyd mwyn plwm a mwyn haearn, er nad oedd gweithfeydd ar agor i’w codi.[[cite:f14b-lewis-caerwys]]",
        "Gwasanaethai eglwys Sant Mihangel, gyda’i chorff, ei hystlys ogleddol a’i thŵr sgwâr bylchog, y plwyf, ochr yn ochr â chapeli’r Methodistiaid Wesleaidd a Chalfinaidd. Codwyd ysgoldy newydd i’r gogledd o’r fynwent yn 1833, a dysgai pedair ysgol Sul tua 400 o blant ac oedolion. Yn y strydoedd lle bu beirdd a thelynorion Cymru gynt yn cael eu profi a’u graddio, roedd dysg yn dal i gael ei throsglwyddo.[[cite:f14b-lewis-caerwys]]",
    ],
)

# ---------- White Book of Rhydderch ----------
ADD["book:white"] = dict(
    en=[
        "## John Jones, Calligrapher of Gellilyfdy",
        "Of all the hands the White Book passed through on its way from house to house, one belonged to a master of the pen. John Jones of Gellilyfdy, in the parish of Ysgeifiog in Flintshire, was a notable calligrapher and copier of manuscripts, and his family had loved old books before him: his grandfather, his father and two of his uncles all owned manuscripts, and the poets Wiliam Llŷn and Wiliam Cynwal sang elegies on his grandfather’s death.[[cite:f14b-dwb-gelli]]",
        "He made his first copy, now Peniarth MS 361, in 1598, while he was at Shrewsbury, and in 1612 he was at Cardiff copying the Book of Llandaf. More than a hundred volumes in his hand survive, most of them in the Hengwrt and Peniarth collection.[[cite:f14b-dwb-gelli]]",
        "He was an artist as well as a copier. He decorated his pages with initial capitals and head- and tail-pieces, all in black on white, and he seems to have taken many of his models from Italian books on penmanship of the sixteenth century, which survive in the same collection. His ‘Collection of Alphabets’ is Peniarth MS 307. Some of his ink held too much sulphur, and in places it has eaten through the paper.[[cite:f14b-dwb-gelli]]",
        "He liked to write his whole pedigree in his books, often ending it with the words ‘Yr hwnn Siôn ap Wiliam a elwir yn ol y Seisnigawl arfer John Jones’: this Siôn ap Wiliam, by English custom, is called John Jones.[[cite:f14b-dwb-gelli]]",
        "## Into Robert Vaughan’s Library",
        "It was through John Jones that the White Book reached Hengwrt. His friendship with Robert Vaughan, himself a notable copier, explains why so many of his transcripts are kept in the Hengwrt and Peniarth group, and his manuscripts became Vaughan’s property in 1658.[[cite:f14b-dwb-gelli,f14b-dwb-vaughan]]",
        "Vaughan’s chief interests were genealogy, early Welsh history and antiquities, and the gathering of books and manuscripts. At Hengwrt, near Dolgellau, the book joined the finest collection of Welsh manuscripts ever gathered by one person, and the catalogue Vaughan made of his library still survives in the National Library as NLW MS 9095B.[[cite:f14b-dwb-vaughan]]",
        "## The White Book in Print",
        "For centuries the White Book could be read only by those who came to it. That changed through the work of John Gwenogvryn Evans, raised in Llanwenog, the scholar who set out to print the old Welsh texts exactly as they stand on the page.[[cite:f14b-dwb-gwenogvryn]]",
        "Sir John Rhŷs’s lectures on the Mabinogion at Oxford first moved him to study and copy the Red Book of Hergest, and from that grew his series of ‘diplomatic’ editions of medieval Welsh texts. The first of them, the text of the Mabinogion from the Red Book, came out in 1887.[[cite:f14b-dwb-gwenogvryn]]",
        "In 1894 he was made inspector of Welsh manuscripts for the Historical Manuscripts Commission, and his Reports, printed between 1898 and 1910, are still indispensable. That work took him to Peniarth, and he played a leading part in the talks that led to Sir John Williams’s purchase of its manuscripts, agreed in May 1904.[[cite:f14b-dwb-gwenogvryn,ms-nlw-peniarth-1904]]",
        "His own edition, The White Book Mabinogion, was dated Pwllheli 1907, though it came out in 1909. He went on printing old Welsh texts on a small hand-press at his home, Tremvan, in Llanbedrog. With the Red Book text of 1887 beside it, both of the great twin books could now be read word for word, far from the library that kept them, and the stories that Rhydderch ab Ieuan Llwyd had loved reached a new age of readers.[[cite:f14b-dwb-gwenogvryn]]",
    ],
    cy=[
        "## John Jones, caligraffydd Gellilyfdy",
        "O’r holl ddwylo y bu’r Llyfr Gwyn ynddynt ar ei daith o dŷ i dŷ, roedd un yn eiddo i feistr ar y pin ysgrifennu. Roedd John Jones o Gellilyfdy, ym mhlwyf Ysgeifiog yn Sir y Fflint, yn galigraffydd ac yn gopïydd llawysgrifau nodedig, a’i deulu wedi caru hen lyfrau o’i flaen: roedd ei daid, ei dad a dau o’i ewythrod yn berchen ar lawysgrifau, a chanodd y beirdd Wiliam Llŷn a Wiliam Cynwal farwnadau i’w daid.[[cite:f14b-dwb-gelli]]",
        "Gwnaeth ei gopi cyntaf, Peniarth 361 heddiw, yn 1598, pan oedd yn Amwythig, ac yn 1612 roedd yng Nghaerdydd yn copïo Llyfr Llandaf. Mae dros gant o gyfrolau yn ei law wedi goroesi, y rhan fwyaf yng nghasgliad Hengwrt a Pheniarth.[[cite:f14b-dwb-gelli]]",
        "Artist ydoedd yn ogystal â chopïydd. Addurnai ei dudalennau â phriflythrennau ac addurniadau pen a chynffon, i gyd mewn du ar wyn, ac mae’n ymddangos iddo gymryd llawer o’i batrymau o lyfrau ysgrifen Eidalaidd o’r unfed ganrif ar bymtheg, sydd wedi goroesi yn yr un casgliad. Peniarth 307 yw ei Gasgliad o Wyddorion. Roedd gormod o sylffwr yn rhywfaint o’i inc, ac mewn mannau mae wedi bwyta drwy’r papur.[[cite:f14b-dwb-gelli]]",
        "Hoffai ysgrifennu ei ach gyfan yn ei lyfrau, a’i gorffen yn aml â’r geiriau ‘Yr hwnn Siôn ap Wiliam a elwir yn ol y Seisnigawl arfer John Jones’.[[cite:f14b-dwb-gelli]]",
        "## I lyfrgell Robert Vaughan",
        "Drwy John Jones y cyrhaeddodd y Llyfr Gwyn yr Hengwrt. Ei gyfeillgarwch â Robert Vaughan, a oedd yn gopïydd nodedig ei hun, sy’n esbonio pam y cedwir cynifer o’i gopïau yng nghasgliad Hengwrt a Pheniarth, a daeth ei lawysgrifau’n eiddo i Vaughan yn 1658.[[cite:f14b-dwb-gelli,f14b-dwb-vaughan]]",
        "Prif ddiddordebau Vaughan oedd achau, hanes cynnar Cymru a’i hynafiaethau, a chasglu llyfrau a llawysgrifau. Yn yr Hengwrt, ger Dolgellau, ymunodd y llyfr â’r casgliad gorau o lawysgrifau Cymraeg a gasglwyd erioed gan un person, ac mae’r catalog a wnaeth Vaughan o’i lyfrgell yn dal ar gael yn y Llyfrgell Genedlaethol, sef LlGC 9095B.[[cite:f14b-dwb-vaughan]]",
        "## Y Llyfr Gwyn mewn print",
        "Am ganrifoedd dim ond y rhai a ddeuai ato a allai ddarllen y Llyfr Gwyn. Newidiodd hynny drwy waith John Gwenogvryn Evans, a fagwyd yn Llanwenog, yr ysgolhaig a aeth ati i argraffu’r hen destunau Cymraeg yn union fel y maent ar y dudalen.[[cite:f14b-dwb-gwenogvryn]]",
        "Darlithiau Syr John Rhŷs ar y Mabinogion yn Rhydychen a’i symbylodd gyntaf i astudio a chopïo Llyfr Coch Hergest, ac o hynny y tyfodd ei gyfres o argraffiadau ‘diplomatig’ o destunau Cymraeg canoloesol. Daeth y cyntaf, testun y Mabinogion o’r Llyfr Coch, allan yn 1887.[[cite:f14b-dwb-gwenogvryn]]",
        "Yn 1894 fe’i penodwyd yn arolygydd llawysgrifau Cymraeg i’r Comisiwn Llawysgrifau Hanesyddol, ac mae ei Adroddiadau, a argraffwyd rhwng 1898 a 1910, yn anhepgor o hyd. Aeth y gwaith hwnnw ag ef i Beniarth, a bu ganddo ran flaenllaw yn y trafodaethau a arweiniodd at Syr John Williams yn cytuno ym mis Mai 1904 i brynu ei lawysgrifau.[[cite:f14b-dwb-gwenogvryn,ms-nlw-peniarth-1904]]",
        "Dyddiwyd ei argraffiad ei hun, The White Book Mabinogion, yn Pwllheli 1907, er mai yn 1909 y daeth allan. Daliodd ati i argraffu hen destunau Cymraeg ar wasg law fach yn ei gartref, Tremvan, yn Llanbedrog. Gyda thestun y Llyfr Coch o 1887 wrth ei ochr, gellid bellach ddarllen y ddau efell mawr air am air, ymhell o’r llyfrgell a’u cadwai, a chyrhaeddodd y storïau a garai Rhydderch ab Ieuan Llwyd oes newydd o ddarllenwyr.[[cite:f14b-dwb-gwenogvryn]]",
    ],
)

# ---------- Cynddelw ----------
ADD["person:cynddelw"] = dict(
    en=[
        "## A Steadfast Anchor",
        "The elegy for Madog ap Maredudd shows Cynddelw’s art at its fullest. J. E. Lloyd, who put some of its lines into English, chose this picture of the poet’s first patron: ‘Poet’s friend, poet’s bond, who spoke right well, He was a stedfast anchor in the waste of the wide sea.’[[cite:f14b-lloyd2-cynddelw]]",
        "The same poem tells what Powys had lost. ‘While Madog lived, there was no man Durst ravage his fair borders’, the poet sang, and when Owain Gwynedd pressed into the land after Madog’s death he added, in Lloyd’s English: ‘If my noble master were alive, Gwynedd would not now be encamped in the heart of Edeyrnion.’[[cite:f14b-lloyd2-cynddelw]]",
        "Lloyd found much that is impressive in ‘the rapid, on-flowing current of his verse’, and many a vivid picture, as in his lines to Owain Fychan of Powys: ‘Leading his host mid the uproar of battle, A roar as of torrents falling into the full sea.’[[cite:f14b-lloyd2-cynddelw]]",
        "## The Privileged Monastery of Meifod",
        "Cynddelw’s songs to God belong to the same land. Meifod, near Mathrafal, was the first church of Powys and, until the Cistercian abbeys of Ystrad Marchell and Valle Crucis were founded, the chosen burial place of its kings; Madog ap Maredudd himself was buried there.[[cite:f14b-lloyd1-powys]]",
        "The Song to Tysilio was made in the last years of Madog’s reign, about 1156 to 1160, probably at his wish. In 1156 Madog had rebuilt Meifod church in the newest style, with a new dedication to the Virgin Mary, and built a castle at Mathrafal close by.[[cite:g1a-saints-tysilio]]",
        "Cynddelw sang its praises. In Lloyd’s English: ‘Stately is the holy place by candle shine, Gracious its men with their long drinking-horns of flashing blue.’ In Lloyd’s account it was a privileged monastery and a sepulchre of kings, lifting its proud head above the flooded meadows of the Efyrnwy.[[cite:f14b-lloyd1-powys]]",
        "## The Pencerdd and His Craft",
        "The contest that first won Cynddelw his name was for the office of pencerdd, the chief poet, and Lloyd explains what that office meant. The bardic order belonged to free men: a bard might be a free landowner, or a man with lands to come, or even a stranger, but never a bondsman of the soil.[[cite:f14b-lloyd2-cynddelw]]",
        "The craft seemed to run in certain families, which is why Seisyll’s taunt had force. Beyond birth, careful teaching was needed. The pencerdd taught all the beginners of his district, who practised on harps strung with horsehair until they had learnt their business, and he then admitted them, on payment of a fee of twenty-four pence.[[cite:f14b-lloyd2-cynddelw]]",
        "Place-names still remember the poets’ holdings, among them Pentref y Beirdd, the bards’ hamlet, in the township of Broniarth near Meifod, in the very heart of Cynddelw’s Powys.[[cite:f14b-lloyd2-cynddelw]]",
        "Not every patron was a king. Rhirid Flaidd, a lord of Penllyn and Pennant Melangell at Madog’s court, gave Cynddelw a fine sword, and the poet thanked him in englynion that play on his name: not the wolf of the wood, but the wolf of the field. When Rhirid died, Cynddelw mourned him in two more poems, the longer of them a great elegy.[[cite:rf7-dwb,rf7-myv-cledd,rf7-myv-marwnad]]",
        "-> person-rhirid-flaidd.html | Rhirid Flaidd, Cynddelw’s patron in Penllyn and Pennant",
        "## Singing the Rise of Llywelyn",
        "Cynddelw lived long enough to greet a new age. When the young Llywelyn ap Iorwerth won his victory at Aberconwy in 1194, the old poet praised his valour: ‘Many were the foes of my lord, but there fell of them in the fight seven times the number of the stars.’[[cite:f14b-lloyd2-cynddelw]]",
        "When Llywelyn took Mold on 6 January 1199, Cynddelw sang that ‘Alun ran red’ with the blood of the foes of the ‘terror and torment of England’. Of the prince himself he said that he was ‘The proud lord whom God made without a fault.’[[cite:f14b-lloyd2-cynddelw]]",
        "From the court of Madog in the 1150s to the rise of Llywelyn the Great, Cynddelw’s verse ran through half a century of the history of Wales, and in it Powys, Gwynedd and Deheubarth all found their voice.[[cite:pm-cynddelw-dwb]]",
    ],
    cy=[
        "## Angor diysgog",
        "Mae’r farwnad i Fadog ap Maredudd yn dangos celfyddyd Cynddelw ar ei llawnaf. Dewisodd J. E. Lloyd, a drodd rai o’i llinellau i’r Saesneg, y darlun hwn o noddwr cyntaf y bardd: cyfaill y beirdd a rhwymyn y beirdd, un a lefarai’n dda, ac angor diysgog yn niffeithwch y môr llydan.[[cite:f14b-lloyd2-cynddelw]]",
        "Mae’r un gerdd yn dweud beth a gollodd Powys. Tra bu Madog fyw, canodd y bardd, ni feiddiai neb anrheithio ei ffiniau teg, a phan wthiodd Owain Gwynedd i’r wlad wedi marw Madog ychwanegodd, yn ôl cyfieithiad Lloyd, na fyddai Gwynedd yn gwersylla yng nghanol Edeirnion pe bai ei arglwydd bonheddig yn fyw.[[cite:f14b-lloyd2-cynddelw]]",
        "Cafodd Lloyd lawer i’w edmygu yn llif cyflym, di-dor ei gerdd, a llawer darlun byw, fel yn ei linellau i Owain Fychan o Bowys, sy’n darlunio’r arweinydd yng nghanol twrw’r frwydr fel rhuo llifeiriant yn syrthio i’r môr llawn.[[cite:f14b-lloyd2-cynddelw]]",
        "## Mynachlog freintiedig Meifod",
        "Mae caneuon Cynddelw i Dduw yn perthyn i’r un wlad. Meifod, ger Mathrafal, oedd prif eglwys Powys ac, hyd nes sefydlu abatai Sistersaidd Ystrad Marchell a Glyn y Groes, hoff fan claddu ei brenhinoedd; claddwyd Madog ap Maredudd ei hun yno.[[cite:f14b-lloyd1-powys]]",
        "Lluniwyd Canu Tysilio ym mlynyddoedd olaf teyrnasiad Madog, tua 1156 i 1160, ar ei gais yn ôl pob tebyg. Yn 1156 roedd Madog wedi ailadeiladu eglwys Meifod yn y dull diweddaraf, gyda chysegriad newydd i’r Forwyn Fair, a chodi castell ym Mathrafal gerllaw.[[cite:g1a-saints-tysilio]]",
        "Canodd Cynddelw ei chlod, gan ganmol urddas y lle sanctaidd yng ngolau’r canhwyllau a’i wŷr hynaws â’u cyrn yfed hir. Yn ôl Lloyd roedd yn fynachlog freintiedig ac yn fedd brenhinoedd, yn codi ei phen balch uwch dolydd llifogydd Efyrnwy.[[cite:f14b-lloyd1-powys]]",
        "## Y pencerdd a’i grefft",
        "Am swydd pencerdd, y prif fardd, y bu’r ymryson a enillodd ei enw i Gynddelw gyntaf, ac mae Lloyd yn esbonio beth oedd ystyr y swydd honno. Perthynai’r urdd farddol i wŷr rhydd: gallai bardd fod yn dirfeddiannwr rhydd, neu’n ŵr â thiroedd i ddod iddo, neu hyd yn oed yn alltud, ond byth yn daeog ynghlwm wrth y tir.[[cite:f14b-lloyd2-cynddelw]]",
        "Ymddengys fod y grefft yn rhedeg mewn rhai teuluoedd, a dyna pam yr oedd grym yng ngwawd Seisyll. Y tu hwnt i dras, roedd angen hyfforddiant gofalus. Dysgai’r pencerdd holl ddechreuwyr ei ardal, a ymarferai ar delynau â thannau rhawn nes dysgu eu crefft, ac yna fe’u derbyniai, am ffi o bedair ceiniog ar hugain.[[cite:f14b-lloyd2-cynddelw]]",
        "Mae enwau lleoedd yn dal i gofio daliadau’r beirdd, yn eu plith Pentref y Beirdd yn nhrefgordd Broniarth ger Meifod, yng nghanol Powys Cynddelw.[[cite:f14b-lloyd2-cynddelw]]",
        "Nid brenin oedd pob noddwr. Rhoddodd Rhirid Flaidd, arglwydd ym Mhenllyn a Phennant Melangell yn llys Madog, gleddyf hardd i Gynddelw, a diolchodd y bardd iddo mewn englynion sy’n chwarae ar ei enw: nid blaidd coed, ond blaidd maes. Pan fu farw Rhirid, galarodd Cynddelw amdano mewn dwy gerdd arall, yr hwyaf ohonynt yn farwnad fawr.[[cite:rf7-dwb,rf7-myv-cledd,rf7-myv-marwnad]]",
        "-> person-rhirid-flaidd.html | Rhirid Flaidd, noddwr Cynddelw ym Mhenllyn a Phennant",
        "## Canu twf Llywelyn",
        "Bu Cynddelw fyw yn ddigon hir i gyfarch oes newydd. Pan enillodd Llywelyn ap Iorwerth ifanc ei fuddugoliaeth yn Aberconwy yn 1194, canmolodd yr hen fardd ei wroldeb: llawer oedd gelynion ei arglwydd, meddai, ond syrthiodd ohonynt yn y frwydr saith gwaith rhif y sêr.[[cite:f14b-lloyd2-cynddelw]]",
        "Pan gipiodd Llywelyn yr Wyddgrug ar 6 Ionawr 1199, canodd Cynddelw fod Alun wedi rhedeg yn goch gan waed gelynion braw a phoen Lloegr. Am y tywysog ei hun dywedodd mai ef oedd yr arglwydd balch a wnaeth Duw heb fai.[[cite:f14b-lloyd2-cynddelw]]",
        "O lys Madog yn y 1150au hyd dwf Llywelyn Fawr, rhedodd cerdd Cynddelw drwy hanner canrif o hanes Cymru, a chafodd Powys, Gwynedd a Deheubarth oll eu llais ynddi.[[cite:pm-cynddelw-dwb]]",
    ],
)

# ---------- Y Cwta Cyfarwydd ----------
ADD["book:cwta-cyfarwydd"] = dict(
    en=[
        "## Arthur in Its Triads",
        "The triads of the Cwta Cyfarwydd carry more than the line of Urien and the virgins of Cologne. They keep traditions of Arthur and Medrawd as well, and Peter Bartrum noted where this copy goes its own way.[[cite:f14b-wcd-arthur]]",
        "In the triad of the Three Harmful Blows of the Island of Britain, the version in this book says that Arthur gave Medrawd one of those blows, and that another was the blow Gwenhwyfar struck on her sister Gwenhwyfach. Other copies have it the other way about, with Gwenhwyfach striking Gwenhwyfar, a blow remembered as the cause of the battle of Camlan.[[cite:f14b-wcd-arthur]]",
        "In the triad of the Three Unrestrained Ravagings, Medrawd came to Arthur’s court at Celliwig in Cornwall, and Arthur in turn came to Medrawd’s court, and here too the Cwta Cyfarwydd gives the triad in a fuller form than the other copies.[[cite:f14b-wcd-arthur]]",
        "Bartrum believed that these triads keep traditions older than Geoffrey of Monmouth’s History: a quarrel between Arthur and Medrawd that Geoffrey does not tell, and perhaps the first steps on the road to Camlan.[[cite:f14b-wcd-arthur]]",
        "The oldest record of that battle is in the Annales Cambriae, under the year AD 537: ‘Gueith Camlann in qua Arthur & Medraut corruerunt’, the battle of Camlan, in which Arthur and Medrawd fell. Apart from this and some lines of the poets of the twelfth century, Bartrum wrote, nothing certain about Medrawd is older than Geoffrey, and the early poets, as T. Gwynn Jones showed, looked on him as a pattern of valour and courtesy.[[cite:f14b-wcd-arthur]]",
        "## Rhys Fardd, the Little Bard",
        "The prophecies of Rhys Fardd, which fill part of the book, are the work of a poet of the south. He was known as Y Bardd Bach, the Little Bard, or Bardd Cwsg, the Sleeping Bard, and he came from Ystum Llwynarth in Gower, where Oystermouth Castle stands above Swansea Bay.[[cite:f14b-dwb-rhysfardd]]",
        "About ninety prophecies are credited to him. Many of them seem to deal with the rise of the Tudors, while others seem to belong to an earlier time, and all through his work runs a longing for the deliverer of tradition, Owain.[[cite:f14b-dwb-rhysfardd]]",
        "One of his poems tells of the battle of Cyminod, where a great defeat of the English was foreseen, and one of his prophecies may show the influence of the ‘Everlasting Gospel’ of Joachim. In the Cwta Cyfarwydd his verse stands beside the verses in the names of Myrddin and Taliesin.[[cite:f14b-dwb-rhysfardd,nlw-pen50]]",
        "## From Hengwrt to Aberystwyth",
        "As Hengwrt MS 34, the little book stayed in Robert Vaughan’s library at Hengwrt, near Dolgellau, for two centuries. The library remained at Hengwrt until 1859, when it passed by the will of Sir Robert Williames Vaughan to W. W. E. Wynne of Peniarth.[[cite:nlw-pen50,f14b-dwb-vaughan]]",
        "There it came under the eye of John Gwenogvryn Evans, inspector of Welsh manuscripts for the Historical Manuscripts Commission from 1894, whose Reports on the Welsh manuscripts, printed between 1898 and 1910, are still indispensable. His work as inspector let him take a leading part in the talks that led to the purchase of the Peniarth manuscripts.[[cite:f14b-dwb-gwenogvryn]]",
        "Sir John Williams agreed in May 1904 to buy the reversion of the Hengwrt and Peniarth library, and that purchase was one of the deciding reasons why the National Library of Wales was set at Aberystwyth. So the book that kept the prophecies of Wales came to rest in the nation’s own library, where every page of it can now be read.[[cite:f14b-dwb-vaughan,ms-nlw-peniarth-1904]]",
    ],
    cy=[
        "## Arthur yn ei drioedd",
        "Mae trioedd y Cwta Cyfarwydd yn cario mwy na llinach Urien a gwyryfon Cwlen. Cadwant draddodiadau am Arthur a Medrawd hefyd, a nododd Peter Bartrum ble mae’r copi hwn yn mynd ei ffordd ei hun.[[cite:f14b-wcd-arthur]]",
        "Yn nhriawd Tri Anfad Ergyd Ynys Prydain, dywed y fersiwn yn y llyfr hwn mai Arthur a roddodd un o’r ergydion hynny i Fedrawd, ac mai un arall oedd yr ergyd a drawodd Gwenhwyfar ar ei chwaer Gwenhwyfach. Mae copïau eraill yn ei roi o chwith, gyda Gwenhwyfach yn taro Gwenhwyfar, ergyd a gofir fel achos brwydr Camlan.[[cite:f14b-wcd-arthur]]",
        "Yn nhriawd y Tri Diofer Gyflafan, daeth Medrawd i lys Arthur yng Nghelliwig yng Nghernyw, ac aeth Arthur yn ei dro i lys Medrawd, ac yma hefyd mae’r Cwta Cyfarwydd yn rhoi’r triawd ar ffurf lawnach na’r copïau eraill.[[cite:f14b-wcd-arthur]]",
        "Credai Bartrum fod y trioedd hyn yn cadw traddodiadau hŷn na Hanes Sieffre o Fynwy: cynnen rhwng Arthur a Medrawd nad yw Sieffre’n ei hadrodd, a’r camau cyntaf ar y ffordd i Gamlan efallai.[[cite:f14b-wcd-arthur]]",
        "Mae’r cofnod hynaf o’r frwydr honno yn yr Annales Cambriae, dan y flwyddyn 537 OC: ‘Gueith Camlann in qua Arthur & Medraut corruerunt’, sef gwaith Camlan, lle syrthiodd Arthur a Medrawd. Ar wahân i hyn a rhai llinellau gan feirdd y ddeuddegfed ganrif, ysgrifennodd Bartrum, nid oes dim sicr am Fedrawd sy’n hŷn na Sieffre, a gwelai’r beirdd cynnar ef, fel y dangosodd T. Gwynn Jones, yn batrwm o wroldeb a chwrteisi.[[cite:f14b-wcd-arthur]]",
        "## Rhys Fardd, y Bardd Bach",
        "Gwaith bardd o’r de yw daroganau Rhys Fardd, sy’n llenwi rhan o’r llyfr. Fe’i gelwid yn Y Bardd Bach, neu’n Fardd Cwsg, a hanai o Ystum Llwynarth yng Ngŵyr, lle saif castell Ystum Llwynarth uwchben Bae Abertawe.[[cite:f14b-dwb-rhysfardd]]",
        "Priodolir tua naw deg o ddaroganau iddo. Mae’n ymddangos bod llawer ohonynt yn ymwneud â thwf y Tuduriaid, ac eraill fel petaent yn perthyn i gyfnod cynharach, ac mae hiraeth am waredwr y traddodiad, Owain, yn rhedeg drwy ei holl waith.[[cite:f14b-dwb-rhysfardd]]",
        "Mae un o’i gerddi’n sôn am frwydr Cyminod, lle rhagwelid gorchfygu’r Saeson yn fawr, a gall un o’i ddaroganau ddangos dylanwad ‘Efengyl Dragwyddol’ Joachim. Yn y Cwta Cyfarwydd saif ei gerddi ochr yn ochr â’r penillion yn enwau Myrddin a Thaliesin.[[cite:f14b-dwb-rhysfardd,nlw-pen50]]",
        "## O’r Hengwrt i Aberystwyth",
        "Fel Hengwrt 34, arhosodd y llyfr bach yn llyfrgell Robert Vaughan yn yr Hengwrt, ger Dolgellau, am ddwy ganrif. Arhosodd y llyfrgell yn yr Hengwrt hyd 1859, pan aeth drwy ewyllys Syr Robert Williames Vaughan i W. W. E. Wynne o Beniarth.[[cite:nlw-pen50,f14b-dwb-vaughan]]",
        "Yno daeth dan lygad John Gwenogvryn Evans, arolygydd llawysgrifau Cymraeg i’r Comisiwn Llawysgrifau Hanesyddol o 1894, y mae ei Adroddiadau ar y llawysgrifau Cymraeg, a argraffwyd rhwng 1898 a 1910, yn anhepgor o hyd. Galluogodd ei waith fel arolygydd ef i gymryd rhan flaenllaw yn y trafodaethau a arweiniodd at brynu llawysgrifau Peniarth.[[cite:f14b-dwb-gwenogvryn]]",
        "Cytunodd Syr John Williams ym mis Mai 1904 i brynu hawl ar lyfrgell Hengwrt a Pheniarth, ac roedd y pryniant hwnnw’n un o’r prif resymau dros osod Llyfrgell Genedlaethol Cymru yn Aberystwyth. Felly daeth y llyfr a gadwodd ddaroganau Cymru i orffwys yn llyfrgell y genedl ei hun, lle gellir darllen pob tudalen ohono heddiw.[[cite:f14b-dwb-vaughan,ms-nlw-peniarth-1904]]",
    ],
)

# ---------- Alun Hoddinott ----------
ADD["person:alun-hoddinott"] = dict(
    en=[
        "## Prizes and a Chair",
        "Cheltenham was the start of a steady rise. In 1953 he had won the Walford Davies Prize for composition, and in 1957 he was given the medal of the Arnold Bax Society.[[cite:f14b-dwb-hodd]]",
        "He became a lecturer at his old college in Cardiff in 1959, took the degree of D.Mus. of the University of Wales the next year, and was made a Reader in 1963, four years before he was given the chair.[[cite:f14b-dwb-hodd]]",
        "He retired from the chair in 1987, and from the festival in 1989, so that he could give himself to composing. By then the festival had transformed the musical life of the country, bringing Britten and Messiaen to south Wales and commissioning some 200 works.[[cite:f14b-dwb-hodd,f14b-mw-hodd]]",
        "## A Language of His Own",
        "His music grew with him. The early works were neo-classical, but in his maturity he found a more intricate and personal style, rich in chromatic shades and complex rhythms; he knew the work of the serialists but never gave up tonality.[[cite:f14b-dwb-hodd]]",
        "He was a violinist, not a pianist, and he felt that his music owed no allegiance to the Austro-German school built on sonata form. The forms and textures of the baroque drew him instead, and his music often grows by continuous development. He was especially fond of slow movements with the feeling of night.[[cite:f14b-mw-hodd]]",
        "His symphonies trace the journey. The first came in 1955, the second in 1962, and the third, fourth and fifth in 1968, 1969 and 1973, with a growing love of rare colours, above all from percussion. The sixth, of 1984, is openly romantic, and the series ran on to the ninth, A Vision of Eternity, for soprano and orchestra, in 1989, and the tenth in 1999.[[cite:f14b-mw-hodd]]",
        "Though he drew on Welsh writers, Rhidian Griffiths wrote, there is no trace of folk music in his idiom, and the strongest musical influence on him was probably the Italian tradition.[[cite:f14b-dwb-hodd]]",
        "## Operas and Great Premieres",
        "Until the 1970s he was known for orchestral and chamber music, but over the next decade he wrote five operas, two of them for television, The Magician and The Rajah’s Diamond. Myfanwy Piper wrote the words for three of them, and their opera What the Old Man Does is Always Right, with parts for children and children’s choirs, is counted the best.[[cite:f14b-mw-hodd]]",
        "The great orchestras played his works. The Royal Philharmonic Society gave the first performance of his Variants in 1967, and The Sun, the Great Luminary of the Universe, drawn from a passage in James Joyce’s A Portrait of the Artist as a Young Man, was first heard at the Swansea Festival in 1970, played by the London Symphony Orchestra under Vernon Handley. In 1989 the same orchestra gave Noctis Equi, for cello and orchestra, conducted by Mstislav Rostropovich.[[cite:f14b-mw-hodd]]",
        "## Music for Wales",
        "He wrote for the great days of Wales too, among them music for the investiture of the Prince of Wales in 1969. In the 1990s new works of his were heard at festivals across the country, at the Wales Garden Festival and at Gower, Fishguard and the North Wales Music Festival, and many of his song cycles were written for Welsh singers.[[cite:f14b-mw-hodd]]",
        "His wife Rhiannon, a Cymraeg speaker, became his translator and collaborator. For his seventy-fifth birthday the BBC National Orchestra of Wales gave a whole season of his works, a fitting tribute from the orchestra whose hall would soon carry his name.[[cite:f14b-mw-hodd]]",
    ],
    cy=[
        "## Gwobrau a chadair",
        "Cheltenham oedd dechrau dringo cyson. Yn 1953 roedd wedi ennill Gwobr Walford Davies am gyfansoddi, ac yn 1957 cafodd fedal Cymdeithas Arnold Bax.[[cite:f14b-dwb-hodd]]",
        "Daeth yn ddarlithydd yn ei hen goleg yng Nghaerdydd yn 1959, enillodd radd D.Mus. Prifysgol Cymru y flwyddyn ganlynol, a’i wneud yn Ddarllenydd yn 1963, bedair blynedd cyn iddo gael y gadair.[[cite:f14b-dwb-hodd]]",
        "Ymddeolodd o’r gadair yn 1987, ac o’r ŵyl yn 1989, er mwyn rhoi ei holl amser i gyfansoddi. Erbyn hynny roedd yr ŵyl wedi trawsnewid bywyd cerddorol y wlad, gan ddod â Britten a Messiaen i dde Cymru a chomisiynu tua 200 o weithiau.[[cite:f14b-dwb-hodd,f14b-mw-hodd]]",
        "## Iaith ei hun",
        "Tyfodd ei gerddoriaeth gydag ef. Neo-glasurol oedd y gweithiau cynnar, ond yn ei aeddfedrwydd cafodd arddull fwy cywrain a phersonol, yn gyfoethog o arlliwiau cromatig a rhythmau cymhleth; roedd yn adnabod gwaith y cyfresolwyr ond ni roddodd y gorau i gyweiredd erioed.[[cite:f14b-dwb-hodd]]",
        "Feiolinydd ydoedd, nid pianydd, a theimlai nad oedd ei gerddoriaeth yn rhwym i’r ysgol Awstro-Almaenig a seiliwyd ar ffurf sonata. Ffurfiau a gweadau’r cyfnod baróc a’i denai yn hytrach, ac yn aml mae ei gerddoriaeth yn tyfu drwy ddatblygiad di-dor. Roedd yn arbennig o hoff o symudiadau araf â naws y nos.[[cite:f14b-mw-hodd]]",
        "Mae ei symffonïau’n olrhain y daith. Daeth y gyntaf yn 1955, yr ail yn 1962, a’r drydedd, y bedwaredd a’r bumed yn 1968, 1969 a 1973, gyda chariad cynyddol at liwiau prin, yn enwedig o’r offerynnau taro. Mae’r chweched, o 1984, yn amlwg ramantaidd, a rhedodd y gyfres ymlaen at y nawfed, A Vision of Eternity, i soprano a cherddorfa, yn 1989, a’r ddegfed yn 1999.[[cite:f14b-mw-hodd]]",
        "Er iddo dynnu ar awduron Cymreig, ysgrifennodd Rhidian Griffiths, nid oes ôl canu gwerin ar ei idiom, a’r dylanwad cerddorol cryfaf arno, mae’n debyg, oedd y traddodiad Eidalaidd.[[cite:f14b-dwb-hodd]]",
        "## Operâu a pherfformiadau cyntaf mawr",
        "Hyd y 1970au fe’i hadwaenid am gerddoriaeth gerddorfaol a siambr, ond dros y degawd nesaf ysgrifennodd bum opera, dwy ohonynt i’r teledu, The Magician a The Rajah’s Diamond. Myfanwy Piper a ysgrifennodd y geiriau i dair ohonynt, a’u hopera What the Old Man Does is Always Right, gyda rhannau i blant a chorau plant, a gyfrifir yr orau.[[cite:f14b-mw-hodd]]",
        "Chwaraeai’r cerddorfeydd mawr ei waith. Rhoddodd y Gymdeithas Ffilharmonig Frenhinol berfformiad cyntaf ei Variants yn 1967, a chlywyd The Sun, the Great Luminary of the Universe, a dynnwyd o ddarn yn A Portrait of the Artist as a Young Man gan James Joyce, gyntaf yng Ngŵyl Abertawe yn 1970, gan Gerddorfa Symffoni Llundain dan Vernon Handley. Yn 1989 rhoddodd yr un gerddorfa Noctis Equi, i soddgrwth a cherddorfa, dan arweiniad Mstislav Rostropovich.[[cite:f14b-mw-hodd]]",
        "## Cerddoriaeth i Gymru",
        "Ysgrifennodd ar gyfer dyddiau mawr Cymru hefyd, yn eu plith gerddoriaeth ar gyfer arwisgo Tywysog Cymru yn 1969. Yn y 1990au clywyd gweithiau newydd ganddo mewn gwyliau ledled y wlad, yng Ngŵyl Gerddi Cymru ac yng Ngŵyr, Abergwaun a Gŵyl Gerdd Gogledd Cymru, ac ysgrifennwyd llawer o’i gylchoedd caneuon i gantorion Cymreig.[[cite:f14b-mw-hodd]]",
        "Daeth ei wraig Rhiannon, siaradwraig Gymraeg, yn gyfieithydd ac yn gydweithiwr iddo. Ar ei ben blwydd yn saith deg pump rhoddodd Cerddorfa Genedlaethol Gymreig y BBC dymor cyfan o’i waith, teyrnged addas gan y gerddorfa y byddai ei neuadd cyn hir yn dwyn ei enw.[[cite:f14b-mw-hodd]]",
    ],
)

# ---------- The Peniarth manuscripts ----------
ADD["book:peniarth"] = dict(
    en=[
        "## The Man Behind the Collection",
        "Behind every Peniarth number stands one man’s life of work. Robert Vaughan was born at Gwengraig, on the eastern slope of Cadair Idris near Dolgellau, about 1592. His father traced his line from Cadwgan, lord of Nannau, son of Bleddyn ap Cynfyn, prince of Powys, and his mother was a daughter of the house of Hengwrt.[[cite:f14b-dwb-vaughan]]",
        "He went up to Oriel College, Oxford, in 1612 and left without a degree. His friendship with Rhys and Siôn Cain, whom he called his teachers in genealogy, suggests that he spent some time at Oswestry, and after his marriage to Catherine Nanney he settled at Hengwrt. He served as a justice of the peace for Meirionnydd and took his part in the life of the county.[[cite:f14b-dwb-vaughan]]",
        "His heart was in genealogy, early Welsh history and old books. He wrote to John Davies of Mallwyd, to John Jones of Gellilyfdy, whose manuscripts became his in 1658, to the Wynns of Gwydir, and beyond Wales to John Selden and to James Ussher, archbishop of Armagh.[[cite:f14b-dwb-vaughan]]",
        "## A Scholar’s Own Work",
        "Vaughan was a writer as well as a collector. He copied a great many literary and historical texts, made a concordance of scripture and books of pedigrees, among them the great collection now Peniarth MS 287, and put Brut y Tywysogion into English.[[cite:f14b-dwb-vaughan]]",
        "In 1662 he published at Oxford a small book, British Antiquities Revived. In it he answered the claim that Cadell was the eldest son of Rhodri Mawr, and so that the princes of Deheubarth stood above those of Gwynedd, and he added a short work on the Five Royal Tribes of Wales.[[cite:f14b-dwb-vaughan]]",
        "He died on Ascension Day, 16 May 1667, having asked to be buried at Dolgellau, and he left four sons and four daughters. His printed books were scattered by a Bristol bookseller early in the nineteenth century, but the manuscripts stayed together, the finest collection of Welsh manuscripts ever gathered by one person.[[cite:f14b-dwb-vaughan]]",
        "## The Inspector of Welsh Manuscripts",
        "The man who made the collection known to the world was John Gwenogvryn Evans. Born at Llanybydder in 1852 and raised in Llanwenog, from which he took his second name, he served first as a minister and then, from 1880, lived and worked as a scholar at Oxford.[[cite:f14b-dwb-gwenogvryn]]",
        "It was Sir John Rhŷs’s lectures on the Mabinogion there that moved him to study and copy the Red Book of Hergest, and from that grew his series of ‘diplomatic’ editions, which print the old texts exactly as they stand. The first, the text of the Mabinogion from the Red Book, came out in 1887, and he printed the texts of the Bruts in 1890 and of the Book of Llandaf in 1893.[[cite:f14b-dwb-gwenogvryn]]",
        "In 1894 he was made inspector of Welsh manuscripts for the Historical Manuscripts Commission, and his Reports, printed between 1898 and 1910, are still indispensable. His work as inspector let him take a leading part in the talks that led to Sir John Williams’s purchase of the Peniarth manuscripts, and so to the choice of where the National Library would stand.[[cite:f14b-dwb-gwenogvryn]]",
        "He also printed the treasures of Peniarth for every reader: the Black Book of Carmarthen, The White Book Mabinogion, the texts of the Book of Aneirin and the Book of Taliesin, and a facsimile of the Chirk Codex, many of them from his own small hand-press at Llanbedrog. After his death his stock of books and his manuscripts came to the National Library, to rest beside the collection that Robert Vaughan had begun and that he had served so well.[[cite:f14b-dwb-gwenogvryn]]",
    ],
    cy=[
        "## Y gŵr y tu ôl i’r casgliad",
        "Y tu ôl i bob rhif Peniarth saif oes o waith un dyn. Ganed Robert Vaughan yng Ngwengraig, ar lethr dwyreiniol Cadair Idris ger Dolgellau, tua 1592. Olrheiniai ei dad ei linach o Gadwgan, arglwydd Nannau, mab Bleddyn ap Cynfyn, tywysog Powys, ac roedd ei fam yn ferch i dŷ’r Hengwrt.[[cite:f14b-dwb-vaughan]]",
        "Aeth i Goleg Oriel, Rhydychen, yn 1612 a gadael heb radd. Mae ei gyfeillgarwch â Rhys a Siôn Cain, a alwai’n athrawon iddo mewn achau, yn awgrymu iddo dreulio peth amser yng Nghroesoswallt, ac wedi iddo briodi Catherine Nanney ymgartrefodd yn yr Hengwrt. Bu’n ynad heddwch ym Meirionnydd a chymryd ei ran ym mywyd y sir.[[cite:f14b-dwb-vaughan]]",
        "Mewn achau, hanes cynnar Cymru a hen lyfrau yr oedd ei galon. Gohebai â John Davies o Fallwyd, â John Jones o Gellilyfdy, y daeth ei lawysgrifau’n eiddo iddo yn 1658, ag Wyniaid Gwydir, a thu hwnt i Gymru â John Selden ac â James Ussher, archesgob Armagh.[[cite:f14b-dwb-vaughan]]",
        "## Gwaith yr ysgolhaig ei hun",
        "Roedd Vaughan yn awdur yn ogystal â chasglwr. Copïodd lawer iawn o destunau llenyddol a hanesyddol, lluniodd gongordans o’r ysgrythur a llyfrau achau, yn eu plith y casgliad mawr sydd bellach yn Peniarth 287, a throdd Brut y Tywysogion i’r Saesneg.[[cite:f14b-dwb-vaughan]]",
        "Yn 1662 cyhoeddodd yn Rhydychen lyfr bach, British Antiquities Revived. Ynddo atebodd yr honiad mai Cadell oedd mab hynaf Rhodri Mawr, ac felly fod tywysogion Deheubarth uwchlaw rhai Gwynedd, ac ychwanegodd draethawd byr ar Bum Llwyth Brenhinol Cymru.[[cite:f14b-dwb-vaughan]]",
        "Bu farw ar Ddydd Iau Dyrchafael, 16 Mai 1667, wedi gofyn am gael ei gladdu yn Nolgellau, a gadawodd bedwar mab a phedair merch. Gwasgarwyd ei lyfrau printiedig gan lyfrwerthwr o Fryste yn gynnar yn y bedwaredd ganrif ar bymtheg, ond arhosodd y llawysgrifau gyda’i gilydd, y casgliad gorau o lawysgrifau Cymraeg a gasglwyd erioed gan un person.[[cite:f14b-dwb-vaughan]]",
        "## Arolygydd y llawysgrifau Cymraeg",
        "John Gwenogvryn Evans oedd y gŵr a wnaeth y casgliad yn hysbys i’r byd. Fe’i ganed yn Llanybydder yn 1852 a’i fagu yn Llanwenog, y cymerodd ei ail enw ohono; bu’n weinidog i ddechrau ac yna, o 1880, bu’n byw ac yn gweithio fel ysgolhaig yn Rhydychen.[[cite:f14b-dwb-gwenogvryn]]",
        "Darlithiau Syr John Rhŷs ar y Mabinogion yno a’i symbylodd i astudio a chopïo Llyfr Coch Hergest, ac o hynny y tyfodd ei gyfres o argraffiadau ‘diplomatig’, sy’n argraffu’r hen destunau yn union fel y maent. Daeth y cyntaf, testun y Mabinogion o’r Llyfr Coch, allan yn 1887, ac argraffodd destunau’r Brutiau yn 1890 a Llyfr Llandaf yn 1893.[[cite:f14b-dwb-gwenogvryn]]",
        "Yn 1894 fe’i penodwyd yn arolygydd llawysgrifau Cymraeg i’r Comisiwn Llawysgrifau Hanesyddol, ac mae ei Adroddiadau, a argraffwyd rhwng 1898 a 1910, yn anhepgor o hyd. Galluogodd ei waith fel arolygydd ef i gymryd rhan flaenllaw yn y trafodaethau a arweiniodd at Syr John Williams yn prynu llawysgrifau Peniarth, ac felly at y dewis ble y byddai’r Llyfrgell Genedlaethol yn sefyll.[[cite:f14b-dwb-gwenogvryn]]",
        "Argraffodd hefyd drysorau Peniarth i bob darllenydd: Llyfr Du Caerfyrddin, The White Book Mabinogion, testunau Llyfr Aneirin a Llyfr Taliesin, a ffacsimile o Lyfr y Waun, llawer ohonynt ar ei wasg law fach ei hun yn Llanbedrog. Wedi ei farw daeth ei stoc o lyfrau a’i lawysgrifau i’r Llyfrgell Genedlaethol, i orffwys wrth ochr y casgliad a ddechreuodd Robert Vaughan ac a wasanaethodd ef mor dda.[[cite:f14b-dwb-gwenogvryn]]",
    ],
)

# ---------- Mumbles ----------
ADD["town:town-mumbles"] = dict(
    en=[
        "## Caer Tawy and Its Builders",
        "Long before the train and the pier, the place had a Welsh name for its castle. Samuel Lewis wrote that the Cymry of old called Oystermouth Caer Tawy, and he gave two views of who began the castle: some named Henry de Beaumont, who took wide lands in Gower from Caradog ab Iestyn, and others Richard de Granville, one of the knights of Robert Fitzhamon.[[cite:f14b-lewis-oyster]]",
        "By the 1840s the ruins were so overgrown with ivy and choked with rubbish that their outline could hardly be traced. In 1843 the Duke of Beaufort, to whom the castle belonged, had it cleared and repaired at the suggestion of Mr Francis of Swansea, and the great hall, the huge kitchen and the guard-room could be entered again.[[cite:f14b-lewis-oyster]]",
        "The chapel, the most elegant part of the castle and later than the rest, had its windows restored, and a piscina and some wall paintings were brought to light inside.[[cite:f14b-lewis-oyster]]",
        "## Oysters and Limestone",
        "The village lived by the sea and the rock. The oyster beds ran from near Mumbles Point almost to Worm’s Head at the far end of Gower, and in the height of the season some 400 men worked at dredging, with their boats moored in Mumbles Roads. Great quantities of oysters went by way of dealers in Swansea to London, Liverpool, Bristol and other markets.[[cite:f14b-lewis-oyster]]",
        "Behind the village rose the limestone, of such fine quality that it took a polish and was used instead of marble for mantelpieces and memorial tablets. Many people worked in the quarries and in the mills built to saw and polish the stone, and the tramroad along the shore to Swansea carried the limestone away and brought back coal and manure. In 1845 a valuable vein of iron ore was found in the parish, and it was being worked when Lewis wrote, when Oystermouth had 1,482 people.[[cite:f14b-lewis-oyster]]",
        "Off the point, Mumbles Roads gave good shelter and anchorage, and in westerly gales as many as 400 or 500 ships would put in there. The lighthouse on the point, kept up by a small toll on the ships that passed, was a great help to vessels on this coast.[[cite:f14b-lewis-oyster]]",
        "## A Prophet of Ystum Llwynarth",
        "Ystum Llwynarth gave Wales a poet as well as a castle. Rhys Fardd, known as Y Bardd Bach, the Little Bard, and Bardd Cwsg, the Sleeping Bard, was of Ystum Llwynarth in Gower, and about ninety prophetic poems are credited to him.[[cite:f14b-dwb-rhysfardd]]",
        "Many of them seem to deal with the rise of the Tudors, and through them runs a longing for the deliverer of Welsh tradition, Owain. His verse was copied beside the prophecies of Myrddin and Taliesin in the little book called Y Cwta Cyfarwydd, now in the National Library.[[cite:f14b-dwb-rhysfardd,nlw-pen50]]",
        "## All Saints and the Village by the Bay",
        "The parish church of All Saints served the people of the bay, with chapels of the Independents and of the Calvinistic and Wesleyan Methodists beside it. In it is a memorial to Thomas Bowdler of Rhyddings, editor of the Family Shakespeare.[[cite:f14b-lewis-oyster]]",
        "Already in 1849 the village was much visited in summer, with lodgings in the healthy hamlet of Norton and in houses with gardens along the Swansea road, and wide views over the bays of Swansea and Carmarthen. The holiday Mumbles that the train and the pier would serve was already taking shape below the castle of Ystum Llwynarth.[[cite:f14b-lewis-oyster]]",
    ],
    cy=[
        "## Caer Tawy a’i hadeiladwyr",
        "Ymhell cyn y trên a’r pier, roedd gan y lle enw Cymraeg ar ei gastell. Ysgrifennodd Samuel Lewis mai Caer Tawy oedd enw’r hen Gymry ar Ystum Llwynarth, a rhoddodd ddwy farn am bwy a ddechreuodd y castell: enwai rhai Henry de Beaumont, a gipiodd diroedd eang yng Ngŵyr oddi ar Garadog ab Iestyn, ac eraill Richard de Granville, un o farchogion Robert Fitzhamon.[[cite:f14b-lewis-oyster]]",
        "Erbyn y 1840au roedd yr adfeilion wedi’u gordyfu gan eiddew a’u tagu gan rwbel nes mai prin y gellid gweld eu ffurf. Yn 1843 cliriodd Dug Beaufort, perchennog y castell, ef a’i atgyweirio ar awgrym Mr Francis o Abertawe, a gellid mynd i mewn i’r neuadd fawr, y gegin enfawr a’r ystafell warchod unwaith eto.[[cite:f14b-lewis-oyster]]",
        "Adferwyd ffenestri’r capel, rhan geinaf y castell a diweddarach na’r gweddill, a daeth piscina a rhai paentiadau mur i’r golwg y tu mewn.[[cite:f14b-lewis-oyster]]",
        "## Wystrys a chalchfaen",
        "Ar y môr a’r graig yr oedd y pentref yn byw. Rhedai’r gwelyau wystrys o ymyl Trwyn y Mwmbwls bron at Ben Pyrod ym mhen draw Gŵyr, ac ar anterth y tymor gweithiai tua 400 o ddynion yn llusgrwydo, a’u cychod wedi’u hangori ym Mumbles Roads. Âi llawer iawn o wystrys drwy ddelwyr yn Abertawe i Lundain, Lerpwl, Bryste a marchnadoedd eraill.[[cite:f14b-lewis-oyster]]",
        "Y tu ôl i’r pentref codai’r calchfaen, mor dda nes y cymerai sglein ac y’i defnyddid yn lle marmor i wneud silffoedd ben tân a thabledi coffa. Gweithiai llawer yn y chwareli ac yn y melinau a godwyd i lifio a llathru’r garreg, a chludai’r ffordd dram ar hyd y glannau i Abertawe y calchfaen ymaith a dod â glo a gwrtaith yn ôl. Yn 1845 cafwyd gwythïen werthfawr o fwyn haearn yn y plwyf, ac fe’i gweithid pan ysgrifennai Lewis, pan oedd gan Ystum Llwynarth 1,482 o bobl.[[cite:f14b-lewis-oyster]]",
        "Oddi ar y trwyn, rhoddai Mumbles Roads gysgod ac angorfa dda, ac mewn stormydd o’r gorllewin deuai cynifer â 400 neu 500 o longau i mewn yno. Roedd y goleudy ar y trwyn, a gynhelid gan doll fach ar y llongau a âi heibio, yn help mawr i longau ar yr arfordir hwn.[[cite:f14b-lewis-oyster]]",
        "## Proffwyd o Ystum Llwynarth",
        "Rhoddodd Ystum Llwynarth fardd i Gymru yn ogystal â chastell. Roedd Rhys Fardd, a elwid Y Bardd Bach a Bardd Cwsg, o Ystum Llwynarth yng Ngŵyr, a phriodolir tua naw deg o gerddi darogan iddo.[[cite:f14b-dwb-rhysfardd]]",
        "Mae’n ymddangos bod llawer ohonynt yn ymwneud â thwf y Tuduriaid, ac mae hiraeth am waredwr y traddodiad Cymreig, Owain, yn rhedeg drwyddynt. Copïwyd ei gerddi wrth ochr daroganau Myrddin a Thaliesin yn y llyfr bach a elwir Y Cwta Cyfarwydd, sydd bellach yn y Llyfrgell Genedlaethol.[[cite:f14b-dwb-rhysfardd,nlw-pen50]]",
        "## Yr Holl Saint a’r pentref ar lan y bae",
        "Gwasanaethai eglwys blwyf yr Holl Saint bobl y bae, gyda chapeli’r Annibynwyr a’r Methodistiaid Calfinaidd a Wesleaidd wrth ei hochr. Ynddi mae cofeb i Thomas Bowdler o Rhyddings, golygydd y Family Shakespeare.[[cite:f14b-lewis-oyster]]",
        "Eisoes yn 1849 deuai llawer o ymwelwyr i’r pentref yn yr haf, gyda llety ym mhentrefan iach Norton ac mewn tai â gerddi ar hyd ffordd Abertawe, a golygfeydd eang dros faeau Abertawe a Chaerfyrddin. Roedd y Mwmbwls gwyliau y byddai’r trên a’r pier yn ei wasanaethu eisoes yn cymryd ei ffurf islaw castell Ystum Llwynarth.[[cite:f14b-lewis-oyster]]",
    ],
)

# ---------- Sir Thomas Button ----------
ADD["person:thomas-button"] = dict(
    en=[
        "## Kinsale and the West Indies",
        "Before he ever saw Hudson Bay, Button had proved himself at sea. His own letters in old age suggest that he first served in the navy in the critical years of 1588 and 1589.[[cite:f14b-dcb-button]]",
        "In 1601, when a Spanish army had landed in Ireland, he was praised for his gallantry as captain of the Queen’s pinnace Moon at Kinsale, and he was granted a pension of six shillings and eightpence a day for life. In 1602 he commanded the Wylloby in the West Indies, a ship owned by his fellow Cymry Sir Robert Mansel and Sir John Trevor.[[cite:f14b-dcb-button]]",
        "Mansel became treasurer of the navy in 1604 and Trevor was its surveyor, and with their backing, and through his close friendship with the shipwright Phineas Pett, Button was given greater commands.[[cite:f14b-dcb-button]]",
        "## Orders for the Voyage",
        "His orders for 1612 were drawn up by Edward Wright, mathematician and tutor to Prince Henry, the king’s eldest son. Button was to watch the compass closely and even to observe an eclipse due on 20 May. He was not to waste time in bays and inlets, but to study the tides, for, as the orders said, ‘your end is West’.[[cite:f14b-dcb-button]]",
        "If, at about 58 degrees north, the flood tide came in from the south-west, he could be sure the passage lay that way. The Resolution, the ship he commanded himself, had been specially chosen by Pett and Button.[[cite:f14b-dcb-button]]",
        "While he was at sea, on 26 July 1612, the Company of the Merchants Discoverers of the North-West Passage was given its charter. Button was among its members, with men who sailed with him, among them Robert Bylot, who had sailed with Hudson, and William Gibbons, a relative of Button.[[cite:f14b-dcb-button]]",
        "## Through the Strait",
        "Button’s own journal is lost, but parts of it were printed by Luke Fox in 1635, drawn largely from the accounts of his companions Abacuk Pricket and William Hawkeridge. He passed through Hudson Strait, naming the island at its mouth Resolution after his ship, and sailed south-west across the bay to make land at a point he called ‘Hopes Checkt’.[[cite:f14b-dcb-button]]",
        "The winter at the Nelson was very hard, and Button lost many men. In the spring he sailed north from New Wales, feeling his way forward in fog and storm, and late in July he probably reached his farthest north, in the channel later called Sir Thomas Roe’s Welcome, before he turned south.[[cite:f14b-dcb-button]]",
        "## Knight and Admiral",
        "His skill in the operations against rebels in the west of Scotland in 1615 won him high praise, and in 1616 he was knighted. He served as rear admiral in the expedition against the pirates of Algiers in 1620 and 1621, one of the few to come out of it with credit. Through all those years he served as ‘Admiral upon the Irish Coast’, as the post was called.[[cite:f14b-dcb-button]]",
        "He never lost his faith in the passage. In 1631, when the voyages of Luke Fox and Thomas James were being planned, he was delighted to be asked for advice, and he wrote that he believed in a passage as surely as he believed there was one ‘between Calis and Dover or between Holy Head and Ireland’.[[cite:f14b-dcb-button]]",
        "The historian Aled Eames called him a courageous seaman and an able navigator. From the Vale of Glamorgan to the shores of New Wales, the seaman of Worleton carried the name of his own country to the far side of the Atlantic.[[cite:f14b-dcb-button]]",
    ],
    cy=[
        "## Kinsale ac India’r Gorllewin",
        "Cyn iddo erioed weld Bae Hudson, roedd Button wedi profi ei hun ar y môr. Mae ei lythyrau ei hun yn ei henaint yn awgrymu iddo wasanaethu gyntaf yn y llynges ym mlynyddoedd tyngedfennol 1588 a 1589.[[cite:f14b-dcb-button]]",
        "Yn 1601, pan oedd byddin o Sbaen wedi glanio yn Iwerddon, canmolwyd ei ddewrder fel capten pinas y Frenhines, y Moon, yn Kinsale, a chafodd bensiwn o chwe swllt ac wyth geiniog y dydd am oes. Yn 1602 bu’n gapten y Wylloby yn India’r Gorllewin, llong a oedd yn eiddo i’w gyd-Gymry Syr Robert Mansel a Syr John Trevor.[[cite:f14b-dcb-button]]",
        "Daeth Mansel yn drysorydd y llynges yn 1604 ac roedd Trevor yn syrfëwr iddi, a chyda’u cefnogaeth hwy, a thrwy ei gyfeillgarwch agos ag adeiladwr llongau o’r enw Phineas Pett, cafodd Button swyddi uwch.[[cite:f14b-dcb-button]]",
        "## Gorchmynion y fordaith",
        "Lluniwyd ei orchmynion ar gyfer 1612 gan Edward Wright, mathemategydd ac athro’r Tywysog Harri, mab hynaf y brenin. Roedd Button i wylio’r cwmpawd yn fanwl a hyd yn oed i sylwi ar ddiffyg ar yr haul a ddisgwylid ar 20 Mai. Nid oedd i wastraffu amser mewn baeau a chilfachau, ond i astudio’r llanw, gan mai tua’r gorllewin, meddai’r gorchmynion, yr oedd pen ei daith.[[cite:f14b-dcb-button]]",
        "Pe deuai’r llanw i mewn o’r de-orllewin, tua 58 gradd i’r gogledd, gallai fod yn sicr fod y llwybr yn mynd y ffordd honno. Pett a Button a ddewisodd y Resolution yn arbennig, y llong yr oedd ef ei hun yn gapten arni.[[cite:f14b-dcb-button]]",
        "Tra oedd ar y môr, ar 26 Gorffennaf 1612, cafodd Cwmni Masnachwyr Darganfyddwyr Llwybr y Gogledd-orllewin ei siarter. Roedd Button yn un o’i aelodau, gyda dynion a hwyliodd gydag ef, yn eu plith Robert Bylot, a fu’n hwylio gyda Hudson, a William Gibbons, perthynas i Button.[[cite:f14b-dcb-button]]",
        "## Drwy’r culfor",
        "Collwyd dyddlyfr Button ei hun, ond argraffwyd darnau ohono gan Luke Fox yn 1635, wedi’u tynnu’n bennaf o hanesion ei gymdeithion Abacuk Pricket a William Hawkeridge. Aeth drwy Gulfor Hudson, gan enwi’r ynys yn ei geg yn Resolution ar ôl ei long, a hwylio i’r de-orllewin ar draws y bae i lanio mewn man a alwodd yn ‘Hopes Checkt’.[[cite:f14b-dcb-button]]",
        "Bu’r gaeaf wrth y Nelson yn galed iawn, a chollodd Button lawer o ddynion. Yn y gwanwyn hwyliodd tua’r gogledd o Gymru Newydd, gan ymbalfalu ymlaen drwy niwl a storm, ac ar ddiwedd Gorffennaf, mae’n debyg, cyrhaeddodd ei fan mwyaf gogleddol, yn y sianel a elwid wedyn yn Sir Thomas Roe’s Welcome, cyn troi tua’r de.[[cite:f14b-dcb-button]]",
        "## Marchog a llyngesydd",
        "Enillodd ei fedr yn yr ymgyrch yn erbyn gwrthryfelwyr yng ngorllewin yr Alban yn 1615 glod mawr iddo, ac yn 1616 fe’i hurddwyd yn farchog. Bu’n is-lyngesydd yn yr ymgyrch yn erbyn môr-ladron Algiers yn 1620 a 1621, un o’r ychydig a ddaeth ohoni â chlod. Drwy’r holl flynyddoedd hynny gwasanaethodd fel llyngesydd ar arfordir Iwerddon, fel y gelwid y swydd.[[cite:f14b-dcb-button]]",
        "Ni chollodd erioed ei ffydd yn y llwybr. Yn 1631, pan oedd mordeithiau Luke Fox a Thomas James yn cael eu cynllunio, roedd wrth ei fodd yn cael ei holi am gyngor, ac ysgrifennodd ei fod yn credu yn y llwybr mor sicr ag y credai fod un rhwng Calais a Dover neu rhwng Caergybi ac Iwerddon.[[cite:f14b-dcb-button]]",
        "Galwodd yr hanesydd Aled Eames ef yn forwr dewr ac yn llywiwr galluog. O Fro Morgannwg i lannau Cymru Newydd, cariodd morwr Worleton enw ei wlad ei hun i ochr draw’r Iwerydd.[[cite:f14b-dcb-button]]",
    ],
)

# ---------- R. Williams Parry ----------
ADD["person:r-williams-parry"] = dict(
    en=[
        "## Five Awdlau in Five Years",
        "The chair of 1910 crowned years of striving. As early as 1906 he wrote an awdl on ‘Dechrau Haf’, the beginning of summer, for an eisteddfod at Ffestiniog, and in 1907 he competed at Swansea with an awdl on John Bunyan.[[cite:f14b-dwb-rwp]]",
        "In 1908 he won the chair at the Bangor students’ eisteddfod with ‘Cantre’r Gwaelod’, and in 1909 he tried again at the National in London, on ‘Gwlad y Bryniau’, before ‘Yr Haf’ brought him the chair at Colwyn Bay. Five long poems in as many years, Thomas Parry wrote, was a remarkable output, and he would never again write so much in the strict metres.[[cite:f14b-dwb-rwp]]",
        "Already in 1911 there were signs of a new path: a sonnet in full cynghanedd to greet his friend G. W. Francis on his marriage.[[cite:f14b-dwb-rwp]]",
        "## A Teacher in Many Schools",
        "He had been taught at the elementary school in Tal-y-sarn, at the county school in Caernarfon from 1896 to 1898 and for a year at the new county school at Pen-y-groes, before three years as a pupil-teacher and his studies at Aberystwyth and Bangor.[[cite:f14b-dwb-rwp]]",
        "His working life took him far from Dyffryn Nantlle. After a year as schoolmaster at Cefnddwysarn in 1912–13 he went to the county school at Barry, and in 1916 he became English master at the Cardiff High School for Boys.[[cite:f14b-dwb-rwp]]",
        "He was in the army from November 1916 until December 1918. After the war he went back to Cardiff, and in 1921 he became headteacher of Oakley Park School in Montgomeryshire, before Bangor called him early in 1922.[[cite:f14b-dwb-rwp]]",
        "Besides ‘Mae hiraeth yn y môr’ and ‘Gadael Tir’, the war years gave the sonnets ‘Pantycelyn’ and ‘Cysur Henaint’, and those that speak of the war itself, ‘Y Cantîn Gwlyb’ and ‘Y Ddrafft’. In the sonnet ‘Adref’, written in 1917, he vowed to leave behind the charm of the Middle Ages and turn to the matters of his own day.[[cite:f14b-dwb-rwp]]",
        "## Keats and the Georgians",
        "He knew English poetry well. He came under the influence of the Romantic poets, above all Keats, and had much in common with the Georgian poets, whose imagery sometimes shows in his work.[[cite:f14b-dwb-rwp]]",
        "Yet his sharp eye, his independent outlook and his close care for the way a thing is said made his poetry his own. ‘Drudwy Branwen’ gathers all his gifts: skilful verse, a powerful imagination and imagery full of meaning. Later poems such as ‘Gwenci’ use the syntax and words of prose and of everyday speech, and his satirical sonnets joined three-syllable feet to the traditional iambic beat in a new metrical form.[[cite:f14b-dwb-rwp]]",
        "## The Adjudicator and the Prose Writer",
        "His adjudications at the National Eisteddfod were never a mere list of faults; they were a patient effort to help each poet to feel and say things more truly. He wrote articles on the poet’s craft, and praised the two masters of the lyric, Ceiriog and Eifion Wyn.[[cite:f14b-dwb-rwp]]",
        "A selection of his prose was edited by Bedwyr Lewis Jones, poems left out of his two books were published by T. Emrys Parry in 1973, and Alan Llwyd edited the complete collection in 1998.[[cite:f14b-dwb-rwp]]",
        "He was a quiet man who never willingly joined a crowd, but he delighted in the company of a few true friends. The boy who learnt his craft from the quarryman and the shopkeeper of Tal-y-sarn left a body of work that his cousin Thomas Parry called a unique contribution to Welsh literature.[[cite:f14b-dwb-rwp]]",
    ],
    cy=[
        "## Pum awdl mewn pum mlynedd",
        "Coronodd cadair 1910 flynyddoedd o ymdrechu. Mor gynnar â 1906 lluniodd awdl ar ‘Dechrau Haf’ ar gyfer eisteddfod yn Ffestiniog, ac yn 1907 cystadlodd yn Abertawe ag awdl ar John Bunyan.[[cite:f14b-dwb-rwp]]",
        "Yn 1908 enillodd gadair eisteddfod myfyrwyr Bangor â ‘Cantre’r Gwaelod’, ac yn 1909 rhoddodd gynnig arall arni yn y Genedlaethol yn Llundain, ar ‘Gwlad y Bryniau’, cyn i ‘Yr Haf’ ddod â’r gadair iddo ym Mae Colwyn. Roedd pum cerdd hir mewn cynifer o flynyddoedd, ysgrifennodd Thomas Parry, yn gynnyrch rhyfeddol, ac ni fyddai fyth eto’n canu cymaint ar y mesurau caeth.[[cite:f14b-dwb-rwp]]",
        "Eisoes yn 1911 roedd arwyddion o lwybr newydd: soned mewn cynghanedd gyflawn i gyfarch ei gyfaill G. W. Francis ar ei briodas.[[cite:f14b-dwb-rwp]]",
        "## Athro mewn llawer ysgol",
        "Cafodd ei addysg yn ysgol elfennol Tal-y-sarn, yn ysgol sir Caernarfon o 1896 hyd 1898 ac am flwyddyn yn ysgol sir newydd Pen-y-groes, cyn tair blynedd yn ddisgybl-athro a’i astudiaethau yn Aberystwyth a Bangor.[[cite:f14b-dwb-rwp]]",
        "Aeth ei waith ag ef ymhell o Ddyffryn Nantlle. Ar ôl blwyddyn yn ysgolfeistr yng Nghefnddwysarn yn 1912–13 aeth i ysgol sir y Barri, ac yn 1916 daeth yn athro Saesneg yn Ysgol Uwchradd y Bechgyn, Caerdydd.[[cite:f14b-dwb-rwp]]",
        "Bu yn y fyddin o Dachwedd 1916 hyd Ragfyr 1918. Wedi’r rhyfel aeth yn ôl i Gaerdydd, ac yn 1921 daeth yn brifathro Ysgol Oakley Park yn Sir Drefaldwyn, cyn i Fangor ei alw yn gynnar yn 1922.[[cite:f14b-dwb-rwp]]",
        "Heblaw ‘Mae hiraeth yn y môr’ a ‘Gadael Tir’, rhoddodd blynyddoedd y rhyfel y sonedau ‘Pantycelyn’ a ‘Cysur Henaint’, a’r rhai sy’n sôn am y rhyfel ei hun, ‘Y Cantîn Gwlyb’ a ‘Y Ddrafft’. Yn y soned ‘Adref’, a ysgrifennwyd yn 1917, addunedodd i gefnu ar swyn yr Oesoedd Canol a throi at bethau ei ddydd ei hun.[[cite:f14b-dwb-rwp]]",
        "## Keats a’r Sioriaid",
        "Roedd yn adnabod barddoniaeth Saesneg yn dda. Daeth dan ddylanwad y beirdd Rhamantaidd, yn enwedig Keats, ac roedd ganddo lawer yn gyffredin â’r beirdd Sioraidd, y mae eu delweddau i’w gweld weithiau yn ei waith.[[cite:f14b-dwb-rwp]]",
        "Eto ei lygad craff, ei annibyniaeth barn a’i ofal manwl am y modd y dywedir peth a wnaeth ei farddoniaeth yn eiddo iddo ef ei hun. Mae ‘Drudwy Branwen’ yn crynhoi ei holl ddoniau: crefft fydryddol, dychymyg grymus a delweddau llawn ystyr. Mae cerddi diweddarach fel ‘Gwenci’ yn defnyddio cystrawen a geirfa rhyddiaith a’r iaith lafar, ac mewn ffurf fydryddol newydd unodd ei sonedau dychan gorfannau tair sillaf â’r curiad iambig traddodiadol.[[cite:f14b-dwb-rwp]]",
        "## Y beirniad a’r llenor rhyddiaith",
        "Nid rhestr o feiau yn unig oedd ei feirniadaethau yn yr Eisteddfod Genedlaethol; roeddent yn ymdrech amyneddgar i helpu pob bardd i deimlo a dweud yn fwy gwir. Ysgrifennodd erthyglau ar grefft y bardd, a chanmol dau feistr y delyneg, Ceiriog ac Eifion Wyn.[[cite:f14b-dwb-rwp]]",
        "Golygwyd detholiad o’i ryddiaith gan Bedwyr Lewis Jones, cyhoeddwyd cerddi a adawyd allan o’i ddau lyfr gan T. Emrys Parry yn 1973, a golygodd Alan Llwyd y casgliad cyflawn yn 1998.[[cite:f14b-dwb-rwp]]",
        "Gŵr tawel ydoedd na fynnai fyth ymuno â thyrfa, ond hoffai gwmni ychydig o wir gyfeillion. Gadawodd y bachgen a ddysgodd ei grefft gan chwarelwr a siopwr Tal-y-sarn gorff o waith a alwodd ei gefnder Thomas Parry yn gyfraniad unigryw i lenyddiaeth Gymraeg.[[cite:f14b-dwb-rwp]]",
    ],
)

# ---------- Aber Llech, 1096 ----------
ADD["battle:aberllech"] = dict(
    en=[
        "## The Year Before",
        "The rising in Brycheiniog came at the height of a war that had spread across Wales. In 1095 the Cymry took the border castle of Montgomery, and that deed of daring convinced William Rufus that he must throw the power of the crown into the struggle.[[cite:f14b-lloyd2-1095]]",
        "His army entered North Wales in October in great strength, in several columns moving along different roads towards Snowdon, with woodcutters going ahead to clear the thickets that gave cover to the Cymry. About 1 November the whole force gathered at Mur y Castell in northern Ardudwy.[[cite:f14b-lloyd2-1095]]",
        "But the Cymry had left their homesteads before it, carrying their cattle and goods to safety in Môn and Eryri, and now they wore the invaders down with ambush after ambush. Rufus went back to Chester without having checked the storm at all, and through 1096 the tide of revolt ran high.[[cite:f14b-lloyd2-1095]]",
        "Lloyd thought that both of the French armies of 1096, the one cut down in Gwent at Gelli Carnant and the one routed at Aber Llech, had marched out of Glamorgan, an inference, he wrote, that fits well with the facts. The name of the first battlefield has come down in so many forms, Cellidarnant, Kellitaruant and Kelli carnant among them, that the spot is hard to fix.[[cite:f14b-lloyd2-1095]]",
        "## The Siege of Pembroke",
        "While the men of Brycheiniog fought at Aber Llech, their cousin was striking in the far west. Hywel ap Goronwy, grandson of Cadwgan ap Elystan, and Uchtryd ab Edwin, with the warband of Cadwgan ap Bleddyn, marched on Pembroke, laid close siege to the castle and ravaged the country far and wide.[[cite:f14b-lloyd2-1095]]",
        "For a time it seemed that even Pembroke might fall. Its castellan Gerald held out by cunning, and at last the Welsh leaders withdrew with great spoil. Lloyd called the failure to take Pembroke a turning point in the history of the southern revolt.[[cite:f14b-lloyd2-1095]]",
        "## The Lordship of Brecknock",
        "The victory at Aber Llech could not break the castles, and the lordship that Bernard de Neufmarché had built lived on. He ruled Brycheiniog until about 1125, from his chief castle where the Honddu falls into the Usk, the place the Cymry called Aberhonddu, from its place at the river’s mouth, and the English called Brecon, from the lordship of which it was the centre.[[cite:f14b-lloyd2-brecon]]",
        "Before 1106 he had founded a borough at Brecon and given Battle Abbey the means to set up a cell there. A monk of Battle named Roger was given the church of St John the Evangelist near the castle, and with his fellow monk Walter he rebuilt it, until a priory stood there with Walter as its first prior.[[cite:f14b-lloyd2-brecon]]",
        "Bernard kept Talgarth, the old capital of Brycheiniog, in his own hands, and shared out much of the rest among his knights: Picard held Ystrad Yw Uchaf from Tretower in the vale of the Rhiangoll, Roger of Baskerville held land between Brecon and Talgarth, and later the Clifford family held Cantref Selyf from Bronllys above the Llynfi.[[cite:f14b-lloyd2-brecon]]",
        "## The Hill Country Holds",
        "Yet the hills above stayed with the family of the victors. Their country, Lloyd wrote, was Buellt and the land between the Wye and the Severn, and from it, through Madog ab Idnerth, sprang the later princes of Maelienydd and Elfael. The sons of Idnerth had shown at Aber Llech that the Cymry of these lands would not be held without a fight.[[cite:f14b-lloyd2-1095]]",
    ],
    cy=[
        "## Y flwyddyn cynt",
        "Daeth y gwrthryfel ym Mrycheiniog ar anterth rhyfel a oedd wedi lledu ar draws Cymru. Yn 1095 cipiodd y Cymry gastell Trefaldwyn ar y ffin, a’r weithred feiddgar honno a argyhoeddodd Wiliam Rufus fod rhaid iddo daflu holl rym y goron i’r frwydr.[[cite:f14b-lloyd2-1095]]",
        "Aeth ei fyddin i ogledd Cymru ym mis Hydref yn gryf iawn, mewn sawl colofn ar hyd gwahanol ffyrdd tuag at Eryri, gyda thorwyr coed yn mynd o’u blaen i glirio’r drysni a roddai gysgod i’r Cymry. Tua 1 Tachwedd ymgasglodd yr holl lu ym Mur y Castell yng ngogledd Ardudwy.[[cite:f14b-lloyd2-1095]]",
        "Ond roedd y Cymry wedi gadael eu cartrefi o’i flaen, gan gludo’u gwartheg a’u heiddo i ddiogelwch ym Môn ac Eryri, a bellach roeddent yn blino’r goresgynwyr â chynllwyn ar ôl cynllwyn. Aeth Rufus yn ôl i Gaer heb atal dim ar y storm, a thrwy 1096 roedd llanw’r gwrthryfel yn uchel.[[cite:f14b-lloyd2-1095]]",
        "Credai Lloyd fod dwy fyddin Ffrengig 1096, yr un a dorrwyd i lawr yng Ngwent yng Ngelli Carnant a’r un a chwalwyd yn Aber Llech, wedi gorymdeithio o Forgannwg, casgliad sy’n gweddu’n dda i’r ffeithiau, meddai. Daeth enw maes y frwydr gyntaf i lawr mewn cynifer o ffurfiau, Cellidarnant, Kellitaruant a Kelli carnant yn eu plith, nes ei bod yn anodd pennu’r fan.[[cite:f14b-lloyd2-1095]]",
        "## Gwarchae Penfro",
        "Tra oedd gwŷr Brycheiniog yn ymladd yn Aber Llech, roedd eu cefnder yn taro yn y gorllewin pell. Gorymdeithiodd Hywel ap Goronwy, ŵyr Cadwgan ab Elystan, ac Uchdryd ab Edwin, gyda theulu Cadwgan ap Bleddyn, ar Benfro, gwarchae’n dynn ar y castell ac anrheithio’r wlad ymhell ac agos.[[cite:f14b-lloyd2-1095]]",
        "Am gyfnod roedd yn ymddangos y gallai hyd yn oed Penfro syrthio. Daliodd ei gwnstabl Gerallt ei dir drwy gyfrwystra, ac yn y diwedd ciliodd yr arweinwyr Cymreig ag ysbail fawr. Galwodd Lloyd y methiant i gipio Penfro yn drobwynt yn hanes gwrthryfel y de.[[cite:f14b-lloyd2-1095]]",
        "## Arglwyddiaeth Brycheiniog",
        "Ni allai’r fuddugoliaeth yn Aber Llech dorri’r cestyll, a pharhaodd yr arglwyddiaeth a gododd Bernard de Neufmarché. Rheolodd Frycheiniog hyd tua 1125, o’i brif gastell lle mae’r Honddu’n llifo i’r Wysg, y lle a alwai’r Cymry yn Aberhonddu, o’i safle yn aber yr afon, a’r Saeson yn Brecon, o’r arglwyddiaeth yr oedd yn ganolbwynt iddi.[[cite:f14b-lloyd2-brecon]]",
        "Cyn 1106 roedd wedi sefydlu bwrdeistref yn Aberhonddu a rhoi i Abaty Battle y modd i sefydlu cell yno. Rhoddwyd eglwys Ioan Efengylydd ger y castell i fynach o Battle o’r enw Roger, a chyda’i gyd-fynach Walter fe’i hailadeiladodd, nes bod priordy’n sefyll yno a Walter yn brior cyntaf arno.[[cite:f14b-lloyd2-brecon]]",
        "Cadwodd Bernard Dalgarth, hen brifddinas Brycheiniog, yn ei ddwylo ei hun, a rhannu llawer o’r gweddill rhwng ei farchogion: daliai Picard Ystrad Yw Uchaf o Dretŵr yng nghwm Rhiangoll, daliai Roger o Baskerville dir rhwng Aberhonddu a Thalgarth, ac yn ddiweddarach daliai teulu Clifford Gantref Selyf o Fronllys uwchben y Llynfi.[[cite:f14b-lloyd2-brecon]]",
        "## Y bryniau’n dal",
        "Eto arhosodd y bryniau uwchben gyda theulu’r buddugwyr. Eu gwlad, ysgrifennodd Lloyd, oedd Buellt a’r tir rhwng Gwy a Hafren, ac ohoni, drwy Fadog ab Idnerth, y daeth tywysogion diweddarach Maelienydd ac Elfael. Roedd meibion Idnerth wedi dangos yn Aber Llech na ellid dal Cymry’r tiroedd hyn heb frwydr.[[cite:f14b-lloyd2-1095]]",
    ],
)

# ---------- Cynin ----------
ADD["person:cynin"] = dict(
    en=[
        "## The Church in the Fields",
        "Cynin’s own church stands apart from the village that bears his name, in a lonely spot on a minor road about a mile to the south of Llangynin, and Cadw lists it at Grade II* as a church that is still largely medieval.[[cite:f14b-coflein-llangynin,f14b-cadw-llangynin]]",
        "Its nave may be the oldest part. A great west tower of large squared stones was raised in the fifteenth century, with an embattled parapet on corbels and a stair turret, and a south aisle was added beside the nave, perhaps in the same century, opening to it through an arcade of three bays on eight-sided piers.[[cite:f14b-cadw-llangynin]]",
        "The north transept has a vault of stone, and on one of the corner stones outside are old sword cuts. The church was restored in 1842–3 and again in 1874–5 by John Prichard of Llandaf, who gave it new roofs and windows, a floor of Glogue slate and pine pews, all for £600.[[cite:f14b-cadw-llangynin]]",
        "## A Chapel of St Clears",
        "In the Middle Ages Llangynin was a chapelry of St Clears, in the deanery of Carmarthen, and it belonged to the Cluniac monks of St Clears Priory. It had become a parish of its own by 1833.[[cite:f14b-coflein-llangynin]]",
        "The link with St Clears can still be seen inside. The six-sided wooden pulpit, carved with emblems and symbols, was brought here from St Clears church.[[cite:f14b-cadw-llangynin]]",
        "A small carved figure lying loose in the stoup of the south aisle is thought to have come from the restoration of St Peter’s Church in Carmarthen, and it is said to be a fifteenth-century weeper from the tomb of Sir Rhys ap Thomas. So the church of the saint whom the poets called on to give Henry VII long life keeps a fragment of the tomb of the man who joined Henry near Welshpool in 1485 and was knighted on the field of Bosworth.[[cite:f14b-coflein-llangynin,tu-rhys-dwb]]",
        "## Monuments of Llwyncrwn",
        "The walls keep the memory of the families of the parish. There are marble memorials to the Philipps family of Llwyncrwn, among them Lieutenant Colonel John Lewes Philipps, who died in 1858, and the Reverend John Lewes Philipps, who died in 1795, and a plaque to John Phillips of Llwyncrwn, who died in 1723.[[cite:f14b-cadw-llangynin]]",
        "Another remembers Rice Thomas of Castell Gorfod, who died in 1704, and another Ann Elizabeth Carver, who died in 1898 and had served as a missionary assistant in Egypt. Outside, a long inscribed slate to David Thomas, who died in 1784, is set into the chancel wall, and an iron railing guards the chest tomb of Elizabeth Powell of Penycoed.[[cite:f14b-cadw-llangynin]]",
        "In Samuel Lewis’s day the patron of the living was J. Lewes Philipps, and the tithes were paid to All Souls College, Oxford.[[cite:f14b-lewis-llangin]]",
        "## The Parish on the River Cynin",
        "Lewis, writing in 1849, said that the parish took its name either from its church of St Cynin or from the river Cynin, which bounds it on the east, so that saint and river share one name. It lay two and a half miles west-north-west of St Clears, and had 405 people.[[cite:f14b-lewis-llangin]]",
        "Almost all of it was enclosed and well farmed. A fair was held on 18 January, and beside the church there was a chapel of the Independents, with a Church school and a Sunday school. Long after the days of Brychan’s grandson, his name still marked the church, the river and the life of the parish.[[cite:f14b-lewis-llangin]]",
    ],
    cy=[
        "## Yr eglwys yn y caeau",
        "Saif eglwys Cynin ei hun ar wahân i’r pentref sy’n dwyn ei enw, mewn man unig ar ffordd fach tua milltir i’r de o Langynin, ac mae Cadw yn ei rhestru’n Radd II* fel eglwys sy’n ganoloesol i raddau helaeth o hyd.[[cite:f14b-coflein-llangynin,f14b-cadw-llangynin]]",
        "Efallai mai’r corff yw’r rhan hynaf. Codwyd tŵr gorllewinol mawr o gerrig sgwâr yn y bymthegfed ganrif, gyda pharapet bylchog ar gorbelau a thŵr grisiau, ac ychwanegwyd ystlys ddeheuol wrth ochr y corff, yn yr un ganrif efallai, yn agor iddo drwy arcêd o dri bwa ar bileri wythochrog.[[cite:f14b-cadw-llangynin]]",
        "Mae cromen o gerrig ar y transept gogleddol, ac ar un o’r cerrig cornel y tu allan mae hen olion cleddyf. Adferwyd yr eglwys yn 1842–3 ac eto yn 1874–5 gan John Prichard o Landaf, a roddodd iddi doeau a ffenestri newydd, llawr o lechi’r Glôg a seddau pinwydd, y cyfan am £600.[[cite:f14b-cadw-llangynin]]",
        "## Capel i Sanclêr",
        "Yn yr Oesoedd Canol capelaniaeth i Sanclêr oedd Llangynin, yn neoniaeth Caerfyrddin, ac roedd yn eiddo i fynachod Cliwniaidd Priordy Sanclêr. Roedd yn blwyf ar ei ben ei hun erbyn 1833.[[cite:f14b-coflein-llangynin]]",
        "Gellir gweld y cysylltiad â Sanclêr y tu mewn o hyd. Daethpwyd â’r pulpud pren chwe ochr, wedi’i gerfio ag arwyddluniau a symbolau, yma o eglwys Sanclêr.[[cite:f14b-cadw-llangynin]]",
        "Credir bod delw fach gerfiedig sy’n gorwedd yn rhydd yn llestr dŵr sanctaidd yr ystlys ddeheuol wedi dod o adfer Eglwys San Pedr yng Nghaerfyrddin, a dywedir mai galarwr o’r bymthegfed ganrif o feddrod Syr Rhys ap Thomas ydyw. Felly mae eglwys y sant y galwai’r beirdd arno i roi oes hir i Harri VII yn cadw darn o feddrod y gŵr a ymunodd â Harri ger y Trallwng yn 1485 ac a urddwyd yn farchog ar faes Bosworth.[[cite:f14b-coflein-llangynin,tu-rhys-dwb]]",
        "## Cofebion Llwyncrwn",
        "Mae’r muriau’n cadw cof teuluoedd y plwyf. Mae cofebion marmor i deulu Philipps o Lwyncrwn, yn eu plith yr Is-gyrnol John Lewes Philipps, a fu farw yn 1858, a’r Parchedig John Lewes Philipps, a fu farw yn 1795, a llechen i John Phillips o Lwyncrwn, a fu farw yn 1723.[[cite:f14b-cadw-llangynin]]",
        "Mae un arall yn cofio Rice Thomas o Gastell Gorfod, a fu farw yn 1704, ac un arall Ann Elizabeth Carver, a fu farw yn 1898 ac a fu’n gynorthwyydd cenhadol yn yr Aifft. Y tu allan, mae llechen hir ag arysgrif i David Thomas, a fu farw yn 1784, wedi’i gosod ym mur y gangell, ac mae rheiliau haearn yn amgylchynu cist-fedd Elizabeth Powell o Benycoed.[[cite:f14b-cadw-llangynin]]",
        "Yn nyddiau Samuel Lewis J. Lewes Philipps oedd noddwr y fywoliaeth, a thelid y degwm i Goleg yr Holl Eneidiau, Rhydychen.[[cite:f14b-lewis-llangin]]",
        "## Y plwyf ar lan afon Cynin",
        "Dywedodd Lewis, gan ysgrifennu yn 1849, fod y plwyf wedi cael ei enw naill ai o’i eglwys i Sant Cynin neu o afon Cynin, sy’n ffin iddo ar y dwyrain, fel bod y sant a’r afon yn rhannu’r un enw. Roedd ddwy filltir a hanner i’r gorllewin-ogledd-orllewin o Sanclêr, a chanddo 405 o bobl.[[cite:f14b-lewis-llangin]]",
        "Roedd bron y cyfan wedi’i gau a’i ffermio’n dda. Cynhelid ffair ar 18 Ionawr, ac wrth ymyl yr eglwys roedd capel yr Annibynwyr, gydag ysgol Eglwys ac ysgol Sul. Ymhell wedi dyddiau ŵyr Brychan, roedd ei enw’n dal i nodi’r eglwys, yr afon a bywyd y plwyf.[[cite:f14b-lewis-llangin]]",
    ],
)

# ---------- Penmynydd ----------
ADD["town:town-penmynydd"] = dict(
    en=[
        "## Plas Penmynydd",
        "The house that Richard Owen Tudor built kept the memory of its family. Samuel Lewis saw in Plas Penmynydd many traces of its former owners and of its old grandeur: the great mantelpiece of the hall, coats of arms, and dates marking the building of its parts and later repairs.[[cite:f14b-lewis-penm]]",
        "Lewis wrote that the lordship had belonged to the forefathers of Owain Tudur, and that Owain himself was born here.[[cite:f14b-lewis-penm]]",
        "The Penmynydd estate remained in the senior branch for seven generations after Goronwy ap Tudur died in 1382. His grandson, another Owain, appears to have been the first of that branch to adopt Tudor as a surname. The Penmynydd family stayed among the squires of Môn until the early eighteenth century.[[cite:g20-dwb-tudorpen]]",
        "The last man of the line, Lewis wrote, was Richard, sheriff of the county in 1657. His heiress Margaret brought the lordship by marriage to Coningsby Williams of Glan-y-gors, and it was later sold to Lord Bulkeley; the Dictionary of Welsh Biography says that it had passed to the Bulkeleys of Baron Hill before 1722.[[cite:f14b-lewis-penm,g20-dwb-tudorpen]]",
        "## The Church of Credifael",
        "On its high rise stands the church that gave the place its name. It is dedicated to Credifael, a saint who, Lewis wrote, lived about the end of the fifth century and was the first to lead the college of Tŷ Gwyn.[[cite:f14b-lewis-penm]]",
        "The church was built at the end of the fourteenth century or the beginning of the fifteenth, with a nave, a burial chapel on the north side and a chancel, and at the west end of the nave is a wooden minstrels’ gallery of the sixteenth century.[[cite:f14b-lewis-penm]]",
        "The alabaster tomb in the Tudor chapel, brought from Llan-faes when the house there was dissolved, is a work of the fourteenth century. On it lie a warrior in full armour with a pointed helmet and a lady in flowing robes and a square hood; angels hold their heads and their feet rest on lions. When the church was restored in Lewis’s day, Queen Victoria gave £50 for the Tudor chapel.[[cite:f14b-lewis-penm]]",
        "## The Almshouses",
        "The village almshouses had been founded under the will of Lewis Rogers in 1617, and in 1623 Lewis Owen of Twickenham gave them more, with tithes in Eglwys-rhos.[[cite:f14b-lewis-penm]]",
        "In Lewis’s day there were ten rooms on one floor under one roof, each with a small and well kept garden, for ten poor old men chosen from Penmynydd and the parishes of Llanfihangel Ysgeifiog, Pentraeth and Llanfinan. When a place fell empty the churchwardens put forward a name, and the bishop of Bangor made the appointment.[[cite:f14b-lewis-penm]]",
        "## The Land of the Braint and the Ceint",
        "The parish lay on the old Holyhead road, three thousand acres of high and rolling land, nearly all of it enclosed and farmed, with wide views of the mountains. Two small rivers watered it: the Braint, which runs to the Menai Strait, and the Ceint, which divides it from Llanfinan. It lay two miles east of Llangefni and six west of Beaumaris, with Llansadwrn, Pentraeth, Llanddaniel, Llanfair Pwllgwyngyll and Llandysilio among its neighbours, and in 1841 it had 611 people.[[cite:f14b-lewis-penm]]",
        "A fair for hiring servants used to be held on Easter Monday, though it had long ceased by 1849. Quiet as it was, this upland parish of Môn had given England its royal house, and its church still keeps the tomb brought from Llan-faes to lie among the family from which the Tudors came.[[cite:f14b-lewis-penm]]",
    ],
    cy=[
        "## Plas Penmynydd",
        "Cadwodd y tŷ a gododd Richard Owen Tudor gof ei deulu. Gwelodd Samuel Lewis ym Mhlas Penmynydd lawer o olion ei hen berchnogion a’i hen fawredd: silff ben tân fawr y neuadd, arfbeisiau, a dyddiadau’n nodi codi ei rannau ac atgyweiriadau diweddarach.[[cite:f14b-lewis-penm]]",
        "Ysgrifennodd Lewis fod yr arglwyddiaeth wedi perthyn i hynafiaid Owain Tudur, ac mai yma y ganed Owain ei hun.[[cite:f14b-lewis-penm]]",
        "Arhosodd ystad Penmynydd yn y gangen hynaf am saith cenhedlaeth wedi i Oronwy ap Tudur farw yn 1382. Mae’n ymddangos mai ei ŵyr, Owain arall, oedd y cyntaf o’r gangen honno i fabwysiadu Tudor yn gyfenw. Arhosodd teulu Penmynydd ymhlith sgwieriaid Môn hyd ddechrau’r ddeunawfed ganrif.[[cite:g20-dwb-tudorpen]]",
        "Yr olaf o’r llinach, meddai Lewis, oedd Richard, siryf y sir yn 1657. Daeth ei aeres Margaret â’r arglwyddiaeth drwy briodas i Coningsby Williams o Lan-y-gors, a gwerthwyd hi wedyn i’r Arglwydd Bulkeley; dywed y Bywgraffiadur iddi fynd i deulu Bulkeley, Baron Hill, cyn 1722.[[cite:f14b-lewis-penm,g20-dwb-tudorpen]]",
        "## Eglwys Credifael",
        "Ar ei bryn uchel saif yr eglwys a roddodd ei henw i’r lle. Fe’i cysegrwyd i Gredifael, sant a oedd, meddai Lewis, yn byw tua diwedd y bumed ganrif ac a fu’n bennaeth cyntaf coleg Tŷ Gwyn.[[cite:f14b-lewis-penm]]",
        "Codwyd yr eglwys ddiwedd y bedwaredd ganrif ar ddeg neu ddechrau’r bymthegfed, gyda chorff, capel claddu ar yr ochr ogleddol a changell, ac ym mhen gorllewinol y corff mae oriel gerddorion bren o’r unfed ganrif ar bymtheg.[[cite:f14b-lewis-penm]]",
        "Gwaith o’r bedwaredd ganrif ar ddeg yw’r beddrod alabastr yng nghapel y Tuduriaid, a ddaeth o Lan-faes pan ddiddymwyd y tŷ yno. Arno gorwedd milwr mewn arfwisg lawn â helm bigfain a gwraig mewn gwisg laes a chwfl sgwâr; mae angylion yn dal eu pennau a’u traed yn gorffwys ar lewod. Pan adferwyd yr eglwys yn nyddiau Lewis, rhoddodd y Frenhines Victoria £50 at gapel y Tuduriaid.[[cite:f14b-lewis-penm]]",
        "## Yr elusendai",
        "Sefydlwyd elusendai’r pentref dan ewyllys Lewis Rogers yn 1617, ac yn 1623 rhoddodd Lewis Owen o Twickenham ragor iddynt, gyda degwm yn Eglwys-rhos.[[cite:f14b-lewis-penm]]",
        "Yn nyddiau Lewis roedd deg ystafell ar un llawr dan yr un to, pob un â gardd fach wedi’i chadw’n dda, i ddeg hen ŵr tlawd a ddewisid o Benmynydd a phlwyfi Llanfihangel Ysgeifiog, Pentraeth a Llanfinan. Pan ddeuai lle’n wag cynigiai’r wardeiniaid eglwys enw, a’r esgob Bangor a wnâi’r penodiad.[[cite:f14b-lewis-penm]]",
        "## Gwlad y Braint a’r Ceint",
        "Roedd y plwyf ar hen ffordd Caergybi, tair mil o erwau o dir uchel a thonnog, bron y cyfan wedi’i gau a’i ffermio, gyda golygfeydd eang o’r mynyddoedd. Dwy afon fach a’i dyfrhâi: y Braint, sy’n llifo i’r Fenai, a’r Ceint, sy’n ei rannu oddi wrth Lanfinan. Roedd ddwy filltir i’r dwyrain o Langefni a chwech i’r gorllewin o Fiwmares, gyda Llansadwrn, Pentraeth, Llanddaniel, Llanfair Pwllgwyngyll a Llandysilio ymhlith ei gymdogion, ac yn 1841 roedd ganddo 611 o bobl.[[cite:f14b-lewis-penm]]",
        "Arferid cynnal ffair gyflogi ar Lun y Pasg, er ei bod wedi hen ddod i ben erbyn 1849. Er mor dawel ydoedd, roedd y plwyf uchel hwn ym Môn wedi rhoi i Loegr ei theulu brenhinol, ac mae ei eglwys yn dal i gadw’r beddrod a ddaeth o Lan-faes i orwedd ymhlith y teulu y daeth y Tuduriaid ohono.[[cite:f14b-lewis-penm]]",
    ],
)

# ---------- Hiraethwy, about 1034 ----------
ADD["battle:hiraethwy1034"] = dict(
    en=[
        "## Hywel ab Edwin Holds the South",
        "After Hiraethwy it was Hywel ab Edwin who carried the claim of the house of Hywel the Good. His brother Maredudd had been killed in 1035, and Hywel, as the heir of the old line of the south, was by no means easy to move.[[cite:f14b-lloyd2-hywel]]",
        "In 1039, the year of Rhyd-y-groes, Gruffudd ap Llywelyn struck at his lands, invading Ceredigion and ravaging the lands of the church of Llanbadarn Fawr. But Hywel soon won his place back, and in 1041 he met Gruffudd in battle at Pencader, near the spot where Dyfed, Ceredigion and Ystrad Tywi meet. There it was the king of Gwynedd who won the day.[[cite:f14b-lloyd2-hywel]]",
        "Even so, Hywel was still lord of Dyfed and Ystrad Tywi in 1042, for in that year he met a host of Danish raiders at Pwll Dyfach, some five miles north-west of Carmarthen, and won a great victory over them.[[cite:f14b-lloyd2-hywel]]",
        "## The Fight at Aber Tywi",
        "A setback that the chronicles do not record followed, and in 1044 Hywel came back to Deheubarth from exile, sailing into the mouth of the Tywi with the help of a Danish fleet. It was his last venture. Gruffudd met the invaders, and Hywel was killed in the fighting.[[cite:f14b-lloyd2-hywel]]",
        "With him, Lloyd wrote, the line of Hywel the Good had for the time no one left to put in his place, and it might have seemed that Gruffudd ap Llywelyn had a clear road before him.[[cite:f14b-lloyd2-hywel]]",
        "## The Son of Rhydderch",
        "But the other house of Hiraethwy now rose again. In the year after Aber Tywi a new rival came forward: Gruffudd, son of Rhydderch ab Iestyn, who, like Gruffudd ap Llywelyn, could call on the memory of a father who had ruled gloriously.[[cite:f14b-lloyd2-hywel]]",
        "His family’s lands lay in Erging and Upper Gwent, yet he stirred the feeling of all Deheubarth on his side, and the movement grew so strong that in 1046 Gruffudd ap Llywelyn sought English help. Earl Swegen, son of Godwine, went with him through South Wales to put it down.[[cite:f14b-lloyd2-hywel]]",
        "The Book of Llandaf remembers this Gruffudd too. Beside his father’s grant near St Maughan’s, it shows ‘Grifud rex morcanhuc filius riderch’, King Gruffudd of Morgannwg, son of Rhydderch, witnessing another gift to Bishop Joseph, of land on the bank of the Monnow across from Rockfield.[[cite:f14b-lloyd2-hywel]]",
        "The peace that followed did not last. The next year the uchelwyr of Ystrad Tywi, ‘now as ever untamable in their independence’, as Lloyd put it, fell suddenly on the household guard of the king from the north and killed 140 of them. His rule in the south was broken for the time, and for the next eight years it was Gruffudd ap Rhydderch who reigned as king of Deheubarth.[[cite:f14b-lloyd2-hywel]]",
        "## A King of the South",
        "When Danish raiders threatened his coast in 1049, Gruffudd ap Rhydderch had everything that could be plundered carried from the shore to the woods inland, where no raider could reach it. Lloyd judged that, had he not been overshadowed by a prince of the calibre of Gruffudd ap Llywelyn, he might have played no mean part in the history of his country.[[cite:f14b-lloyd2-hywel]]",
        "So the rivalry fought out at Hiraethwy between the sons of Edwin and the sons of Rhydderch went on into a new generation, and each of the two royal houses of the south had its day as rulers of Deheubarth.[[cite:f14b-lloyd2-hywel]]",
    ],
    cy=[
        "## Hywel ab Edwin yn dal y de",
        "Wedi Hiraethwy, Hywel ab Edwin a gariodd hawl tŷ Hywel Dda. Roedd ei frawd Maredudd wedi’i ladd yn 1035, ac nid hawdd o gwbl oedd symud Hywel, etifedd hen linach y de.[[cite:f14b-lloyd2-hywel]]",
        "Yn 1039, blwyddyn Rhyd-y-groes, trawodd Gruffudd ap Llywelyn ar ei diroedd, gan oresgyn Ceredigion ac anrheithio tiroedd eglwys Llanbadarn Fawr. Ond buan yr adenillodd Hywel ei le, ac yn 1041 cyfarfu â Gruffudd mewn brwydr ym Mhencader, ger y fan lle mae Dyfed, Ceredigion ac Ystrad Tywi’n cwrdd. Yno brenin Gwynedd a orfu.[[cite:f14b-lloyd2-hywel]]",
        "Er hynny, roedd Hywel yn arglwydd Dyfed ac Ystrad Tywi o hyd yn 1042, oherwydd y flwyddyn honno cyfarfu â llu o ysbeilwyr o Ddaniaid ym Mhwll Dyfach, tua phum milltir i’r gogledd-orllewin o Gaerfyrddin, ac ennill buddugoliaeth fawr arnynt.[[cite:f14b-lloyd2-hywel]]",
        "## Yr ymladd yn Aber Tywi",
        "Dilynodd colled nad yw’r croniclau’n ei chofnodi, ac yn 1044 daeth Hywel yn ôl i Ddeheubarth o alltudiaeth, gan hwylio i aber Tywi gyda chymorth llynges o Ddaniaid. Dyna ei fenter olaf. Cyfarfu Gruffudd â’r goresgynwyr, a lladdwyd Hywel yn yr ymladd.[[cite:f14b-lloyd2-hywel]]",
        "Gydag ef, ysgrifennodd Lloyd, nid oedd gan linach Hywel Dda neb ar ôl ar y pryd i’w roi yn ei le, a gallai fod wedi ymddangos bod ffordd glir o flaen Gruffudd ap Llywelyn.[[cite:f14b-lloyd2-hywel]]",
        "## Mab Rhydderch",
        "Ond cododd tŷ arall Hiraethwy eto yn awr. Y flwyddyn wedi Aber Tywi daeth cystadleuydd newydd ymlaen: Gruffudd, mab Rhydderch ab Iestyn, a allai, fel Gruffudd ap Llywelyn, alw ar gof tad a fu’n teyrnasu’n ogoneddus.[[cite:f14b-lloyd2-hywel]]",
        "Yn Erging a Gwent Uchaf yr oedd tiroedd ei deulu, ac eto cododd deimlad Deheubarth gyfan o’i blaid, a thyfodd y mudiad mor gryf nes i Ruffudd ap Llywelyn geisio cymorth y Saeson yn 1046. Aeth yr Iarll Swegen, mab Godwine, gydag ef drwy dde Cymru i’w ddarostwng.[[cite:f14b-lloyd2-hywel]]",
        "Mae Llyfr Llandaf yn cofio’r Gruffudd hwn hefyd. Wrth ochr rhodd ei dad ger Llanfocha, mae’n dangos ‘Grifud rex morcanhuc filius riderch’, y Brenin Gruffudd o Forgannwg, mab Rhydderch, yn dyst i rodd arall i’r Esgob Joseff, o dir ar lan afon Mynwy gyferbyn â Llanoronwy.[[cite:f14b-lloyd2-hywel]]",
        "Ni pharhaodd yr heddwch a ddilynodd. Y flwyddyn ganlynol syrthiodd uchelwyr Ystrad Tywi, mor anhydrin ag erioed yn eu hannibyniaeth, fel y dywedodd Lloyd, yn sydyn ar osgordd brenin y gogledd a lladd 140 ohonynt. Torrwyd ei awdurdod yn y de am y tro, ac am yr wyth mlynedd nesaf Gruffudd ap Rhydderch a deyrnasai fel brenin Deheubarth.[[cite:f14b-lloyd2-hywel]]",
        "## Brenin y de",
        "Pan fygythiodd ysbeilwyr o Ddaniaid ei arfordir yn 1049, cludodd Gruffudd ap Rhydderch bopeth y gellid ei ysbeilio o’r glannau i’r coedwigoedd yn y tir, lle na allai’r un ysbeiliwr ei gyrraedd. Barnai Lloyd, oni bai i dywysog o faintioli Gruffudd ap Llywelyn ei gysgodi, y gallai fod wedi chwarae rhan nid bychan yn hanes ei wlad.[[cite:f14b-lloyd2-hywel]]",
        "Felly parhaodd y gystadleuaeth a ymladdwyd yn Hiraethwy rhwng meibion Edwin a meibion Rhydderch i genhedlaeth newydd, a chafodd pob un o ddau dŷ brenhinol y de ei ddydd yn llywodraethu Deheubarth.[[cite:f14b-lloyd2-hywel]]",
    ],
)

# ---------- Welshpool ----------
ADD["town:town-welshpool"] = dict(
    en=[
        "## Gwenwynwyn’s Castle at the Pool",
        "By the end of the twelfth century the castle of Trallwng was the chief stronghold of southern Powys. About 1195 Owain Cyfeiliog laid down the cares of rule and withdrew to the peace of Ystrad Marchell, the Cistercian abbey he had founded, where he died and was buried in 1197.[[cite:f14b-lloyd2-pool]]",
        "His son Gwenwynwyn at once struck at the English border, so fiercely that in September 1196 the justiciar, Archbishop Hubert, came against him. A large army besieged Gwenwynwyn’s castle of Trallwng, which the English called Pool, and after vain attempts to scale the walls it broke in by mining under them. The justiciar let the garrison go with the honours of war.[[cite:f14b-lloyd2-pool]]",
        "Before the year was out Gwenwynwyn had won his castle back, and now it was his turn to be generous and let the enemy leave unharmed in battle order. Samuel Lewis records that it was then called ‘Gwenwynwyn’s Castle at the Pool’, and that it became the chief home of that prince and his successors.[[cite:f14b-lloyd2-pool,f14b-lewis-welsh]]",
        "## Y Castell Coch",
        "The Cymry had their own name for the castle: Y Castell Coch, the red castle, from the colour of its stone, a name it still kept among them in Lewis’s day. He records that in 1233 Llywelyn ab Iorwerth attacked and dismantled the castle at Pool.[[cite:f14b-lewis-welsh]]",
        "Where that first castle stood is not certain. J. E. Lloyd thought that the common view, held since Camden, that the early castle of Trallwng was on the site of Powis Castle had no good foundation, for the Castell Coch lies not in the old townships of Pool, the Pool town and the Welsh town, but in that of Trallwm Gollen.[[cite:f14b-lloyd2-pool]]",
        "Those two old townships had grown into one by Lewis’s day. The Pool town and the Welsh town were by then so joined that they formed a single town, with one long, wide street crossed at right angles by another.[[cite:f14b-lewis-welsh]]",
        "Lloyd also explained the old name. Trallwng Llywelyn, Llywelyn’s Bog, was a Welsh church foundation on the hillside near the town, and the word Trallwng is now said Trallwm, just as ‘carlwm’ is said for the older ‘carlwng’.[[cite:f14b-lloyd1-powys]]",
        "## Hawys Gadarn",
        "The lordship passed down the line of Gwenwynwyn to his grandson Owain, who left his lands to his only daughter and heiress, Hawys, called Gadarn, ‘the hardy’. Her four uncles disputed her right, saying that a woman could not inherit, and Hawys took her case to the king.[[cite:f14b-lewis-welsh]]",
        "Edward II gave her in marriage to John de Charlton, who was made Baron Powys, and the castle stayed with his descendants for several generations. It was probably then, Lewis thought, that it first took the name of Powys, now Powis, Castle.[[cite:f14b-lewis-welsh]]",
        "## The Red Castle in the Civil War",
        "When the civil war came, Percy, Lord Powis, declared for the king, fortified the castle and commanded its garrison himself. Parliament’s forces under Sir Thomas Myddelton besieged it, battered its outer walls with their guns and at last took it, and Lord Powis was made prisoner.[[cite:f14b-lewis-welsh]]",
        "An order was later made for the castles of Powis and Montgomery to be pulled down. But a decree of the council dated 28 April 1660 spared the ‘Red Castle in Wales’, once its owners had given security; only the outworks were to go and breaches be made in the walls. Then it went back to its rightful owners, and so the red castle of the princes of Powys still stands above the town that grew up beneath it.[[cite:f14b-lewis-welsh]]",
    ],
    cy=[
        "## Castell Gwenwynwyn yn y Trallwng",
        "Erbyn diwedd y ddeuddegfed ganrif castell y Trallwng oedd prif amddiffynfa de Powys. Tua 1195 rhoddodd Owain Cyfeiliog ofalon llywodraeth heibio ac encilio i dawelwch Ystrad Marchell, yr abaty Sistersaidd a sefydlodd, lle bu farw ac y claddwyd ef yn 1197.[[cite:f14b-lloyd2-pool]]",
        "Trawodd ei fab Gwenwynwyn ar unwaith ar y ffin Seisnig, mor ffyrnig nes i’r ustus, yr Archesgob Hubert, ddod yn ei erbyn ym Medi 1196. Gwarchaeodd byddin fawr ar gastell Gwenwynwyn yn y Trallwng, a alwai’r Saeson yn Pool, ac wedi methu â dringo’r muriau torrodd i mewn drwy gloddio odanynt. Gadawodd yr ustus i’r garsiwn fynd ag anrhydeddau rhyfel.[[cite:f14b-lloyd2-pool]]",
        "Cyn diwedd y flwyddyn roedd Gwenwynwyn wedi adennill ei gastell, ac yn awr ei dro ef oedd bod yn hael a gadael i’r gelyn ymadael yn ddianaf mewn trefn brwydr. Cofnoda Samuel Lewis mai Castell Gwenwynwyn yn y Trallwng y’i gelwid bryd hynny, ac iddo ddod yn brif gartref y tywysog hwnnw a’i olynwyr.[[cite:f14b-lloyd2-pool,f14b-lewis-welsh]]",
        "## Y Castell Coch",
        "Roedd gan y Cymry eu henw eu hunain ar y castell: Y Castell Coch, o liw ei gerrig, enw a gadwai yn eu plith o hyd yn nyddiau Lewis. Cofnoda i Lywelyn ab Iorwerth ymosod ar y castell yn y Trallwng a’i ddatgymalu yn 1233.[[cite:f14b-lewis-welsh]]",
        "Nid yw’n sicr ble safai’r castell cyntaf hwnnw. Barnai J. E. Lloyd nad oedd sail dda i’r farn gyffredin, er amser Camden, mai ar safle Castell Powys y safai castell cynnar y Trallwng, gan nad yw’r Castell Coch yn hen drefgorddau’r Trallwng, y Dref a’r Dref Gymreig, ond yn nhrefgordd Trallwm Gollen.[[cite:f14b-lloyd2-pool]]",
        "Erbyn dyddiau Lewis roedd y ddwy hen drefgordd wedi tyfu’n un. Roedd y Dref a’r Dref Gymreig bellach mor unedig nes eu bod yn ffurfio un dref, gydag un stryd hir, lydan a stryd arall yn ei chroesi ar ongl sgwâr.[[cite:f14b-lewis-welsh]]",
        "Esboniodd Lloyd yr hen enw hefyd. Sefydliad eglwysig Cymreig ar lethr y bryn ger y dref oedd Trallwng Llywelyn, ac ynganir y gair Trallwng bellach yn Trallwm, yn union fel y dywedir ‘carlwm’ am yr hen ‘carlwng’.[[cite:f14b-lloyd1-powys]]",
        "## Hawys Gadarn",
        "Aeth yr arglwyddiaeth i lawr llinach Gwenwynwyn at ei ŵyr Owain, a adawodd ei diroedd i’w unig ferch a’i aeres, Hawys, a elwid Gadarn. Heriodd ei phedwar ewythr ei hawl, gan ddweud na allai merch etifeddu, ac aeth Hawys â’i hachos at y brenin.[[cite:f14b-lewis-welsh]]",
        "Rhoddodd Edward II hi’n wraig i John de Charlton, a wnaed yn Farwn Powys, ac arhosodd y castell gyda’i ddisgynyddion am sawl cenhedlaeth. Mae’n debyg, barnai Lewis, mai bryd hynny y cafodd yr enw Castell Powys gyntaf.[[cite:f14b-lewis-welsh]]",
        "## Y Castell Coch yn y rhyfel cartref",
        "Pan ddaeth y rhyfel cartref, ochrodd Percy, Arglwydd Powis, â’r brenin, cadarnhau’r castell a rheoli ei garsiwn ei hun. Gwarchaeodd lluoedd y Senedd dan Syr Thomas Myddelton arno, curo’i furiau allanol â’u gynnau a’i gipio o’r diwedd, a chymerwyd yr Arglwydd Powis yn garcharor.[[cite:f14b-lewis-welsh]]",
        "Yn ddiweddarach gorchmynnwyd tynnu cestyll Powys a Threfaldwyn i lawr. Ond arbedodd dyfarniad y cyngor ar 28 Ebrill 1660 y ‘Red Castle in Wales’, wedi i’w berchnogion roi gwarant; dim ond y gweithfeydd allanol oedd i fynd a bylchau i’w gwneud yn y muriau. Yna aeth yn ôl i’w berchnogion cyfiawn, ac felly mae castell coch tywysogion Powys yn sefyll o hyd uwchben y dref a dyfodd odano.[[cite:f14b-lewis-welsh]]",
    ],
)

# ---------- Meic Stevens ----------
ADD["person:meic-stevens"] = dict(
    en=[
        "## Y Bara Menyn",
        "Meic did not only sing alone. He was a member of the group Y Bara Menyn, Bread and Butter, with Geraint Jarman and Heather Jones, and he also sang with a backing band called the Cadillacs.[[cite:f14b-bbc-meic,f14b-womex-meic]]",
        "Though he began by performing in English, he was noticed as a performer in Cymraeg while still young, when he appeared on an early television pop programme. He composed most of the words and music on his albums, and the BBC called him a gifted guitarist, as brilliant on his own as with his band. Sain itself spoke of his exceptional guitar technique and his special gift as a soloist or as a member of a band.[[cite:f14b-bbc-meic,f14b-womex-meic]]",
        "## Producing for Sain",
        "Before Sain was set up he had already worked with Warner Brothers.[[cite:f14b-womex-meic]]",
        "He then went to London to produce another EP for Huw Jones, which included Paid Digalonni, Don’t Despair, a song written for Dafydd Iwan.[[cite:f14b-bbc-meic,f14b-womex-meic]]",
        "Soon he was recording for Sain himself, although he had already made records in English for other labels. His first single on Sain was SAIN 4, with Y Brawd Houdini, and SAIN 13 followed a few months later, with the old favourite Diolch yn Fawr.[[cite:f14b-womex-meic,f14b-bbc-meic]]",
        "Between 1968 and 1971 he made EPs for the labels Dryw, Newyddion Da and Sain, and over the years most of his albums came out on Sain and its sister label Crai.[[cite:g58-bbccymru-meic,f14b-bbc-meic]]",
        "One of them, Nos Du, Nos Da, made for Sain in 1982, carries the song Dic Penderyn, from the rock opera whose music he had written for the National Eisteddfod in Cardiff in 1978.[[cite:g13-bbc-meic]]",
        "## A Pioneer of the Studio",
        "His work in those years helped to lay the ground for those who came after. The Western Telegraph called him the major figure of Welsh popular music since the 1970s, who played a key part in the growth of modern Welsh music, helped to pioneer studio recording in Wales, helped Sain with its early recordings and inspired countless other singers and composers.[[cite:g58-wt-meic]]",
        "From the beginning of the 1960s, the BBC wrote, he was an integral part of the music scene of Wales. After his first single for Decca in 1965 he spent a spell in Manchester, and in 1967 he came home to Wales; among the EPs that followed were Mwg, in 1969, and Byw yn y Wlad.[[cite:f14b-bbc-meic,g58-bbccymru-meic,g58-rc-meic]]",
        "The friendship of Y Bara Menyn lasted. In 2007 he and Geraint Jarman made the album Icarws together, the two old bandmates side by side once more.[[cite:g58-bbccymru-meic]]",
        "## Choosing Wales",
        "He could have chased fame in English, as his early work for Decca and for Warner Brothers showed. Looking back, he once said: ‘I could have been up there with Van the Man and Neil Young. It’s not for me.’[[cite:f14b-bbc-meic,g58-bbccymru-meic,f14b-womex-meic]]",
        "In his own words, he always thought it important to record in Cymraeg. He went to Brittany to see what was going on there, and then he came back, and in 2008 he was living in Cardiff with his children.[[cite:g58-3am-meic,f14b-bbc-meic]]",
        "From the harbour at Solva to the clubs of Cardiff, the stages of Brittany and the National Eisteddfod, the boy who talked his grandparents into buying him a guitar gave Wales a new music of its own, sung in its own language.[[cite:g58-wt-meic]]",
    ],
    cy=[
        "## Y Bara Menyn",
        "Nid ar ei ben ei hun yn unig y canai Meic. Roedd yn aelod o’r grŵp Y Bara Menyn gyda Geraint Jarman a Heather Jones, a chanai hefyd gyda band cefndir o’r enw’r Cadillacs.[[cite:f14b-bbc-meic,f14b-womex-meic]]",
        "Er iddo ddechrau perfformio yn Saesneg, fe’i gwelwyd fel perfformiwr Cymraeg tra oedd yn ifanc, pan ymddangosodd ar raglen bop deledu gynnar. Ef a gyfansoddodd y rhan fwyaf o’r geiriau a’r gerddoriaeth ar ei albymau, a galwodd y BBC ef yn gitarydd dawnus, cystal ar ei ben ei hun ag yr oedd gyda’i fand. Soniodd Sain ei hun am ei dechneg gitâr eithriadol a’i ddawn arbennig fel unawdydd neu fel aelod o fand.[[cite:f14b-bbc-meic,f14b-womex-meic]]",
        "## Cynhyrchu i Sain",
        "Cyn sefydlu Sain roedd eisoes wedi gweithio gyda Warner Brothers.[[cite:f14b-womex-meic]]",
        "Aeth wedyn i Lundain i gynhyrchu EP arall i Huw Jones, a oedd yn cynnwys Paid Digalonni, cân a luniwyd i Dafydd Iwan.[[cite:f14b-bbc-meic,f14b-womex-meic]]",
        "Cyn hir roedd yn recordio i Sain ei hun, er ei fod eisoes wedi gwneud recordiau Saesneg i labeli eraill. Ei sengl gyntaf ar Sain oedd SAIN 4, gyda Y Brawd Houdini, a dilynodd SAIN 13 ychydig fisoedd yn ddiweddarach, gyda’r hen ffefryn Diolch yn Fawr.[[cite:f14b-womex-meic,f14b-bbc-meic]]",
        "Rhwng 1968 a 1971 gwnaeth EPs i’r labeli Dryw, Newyddion Da a Sain, a thros y blynyddoedd daeth y rhan fwyaf o’i albymau allan ar Sain a’i chwaer-label Crai.[[cite:g58-bbccymru-meic,f14b-bbc-meic]]",
        "Mae un ohonynt, Nos Du, Nos Da, a wnaed i Sain yn 1982, yn cynnwys y gân Dic Penderyn, o’r opera roc y bu iddo ysgrifennu ei cherddoriaeth ar gyfer yr Eisteddfod Genedlaethol yng Nghaerdydd yn 1978.[[cite:g13-bbc-meic]]",
        "## Arloeswr y stiwdio",
        "Helpodd ei waith yn y blynyddoedd hynny i osod y sylfaen i’r rhai a ddaeth ar ei ôl. Galwodd y Western Telegraph ef yn brif ffigwr canu poblogaidd Cymru ers y 1970au, a chwaraeodd ran allweddol yn nhwf cerddoriaeth gyfoes Gymraeg, a helpodd i arloesi recordio mewn stiwdio yng Nghymru, a helpodd Sain gyda’i recordiau cynnar ac a ysbrydolodd gantorion a chyfansoddwyr dirifedi.[[cite:g58-wt-meic]]",
        "O ddechrau’r 1960au, ysgrifennodd y BBC, bu’n rhan annatod o sîn gerddoriaeth Cymru. Wedi ei sengl gyntaf i Decca yn 1965 treuliodd gyfnod ym Manceinion, ac yn 1967 daeth adref i Gymru; ymhlith yr EPs a ddilynodd roedd Mwg, yn 1969, a Byw yn y Wlad.[[cite:f14b-bbc-meic,g58-bbccymru-meic,g58-rc-meic]]",
        "Parhaodd cyfeillgarwch y Bara Menyn. Yn 2007 gwnaeth ef a Geraint Jarman yr albwm Icarws gyda’i gilydd, y ddau hen gyd-aelod band ochr yn ochr unwaith eto.[[cite:g58-bbccymru-meic]]",
        "## Dewis Cymru",
        "Gallai fod wedi mynd ar ôl enwogrwydd yn Saesneg, fel y dangosodd ei waith cynnar i Decca ac i Warner Brothers. Wrth edrych yn ôl, dywedodd unwaith y gallai fod wedi bod yno gyda Van Morrison a Neil Young, ond nad oedd hynny iddo ef.[[cite:f14b-bbc-meic,g58-bbccymru-meic,f14b-womex-meic]]",
        "Yn ei eiriau ei hun, credai erioed ei bod yn bwysig recordio yn Gymraeg. Aeth i Lydaw i weld beth oedd yn digwydd yno, ac yna daeth yn ôl, ac yn 2008 roedd yn byw yng Nghaerdydd gyda’i blant.[[cite:g58-3am-meic,f14b-bbc-meic]]",
        "O harbwr Solfach i glybiau Caerdydd, llwyfannau Llydaw a’r Eisteddfod Genedlaethol, rhoddodd y bachgen a berswadiodd ei daid a’i nain i brynu gitâr iddo gerddoriaeth newydd i Gymru, wedi’i chanu yn ei hiaith ei hun.[[cite:g58-wt-meic]]",
    ],
)
