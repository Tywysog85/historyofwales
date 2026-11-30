"""Ten-minute top-ups, batch tenp3a (30 November 2026): ten Owain Glyndŵr and Llywelyn ap Gruffudd pages
brought up to a 10-minute read.

Dolforwyn, Llanymddyfri, Pilleth, the Annals of Owain Glyndŵr, Builth Wells, Criccieth, Dyserth, Llanrwst,
Montgomery and the castles trail. Each ADD entry carries on after the page's earlier top-ups.
"""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LL2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LL_S = ("Lloyd, History of Wales II", "Lloyd, History of Wales II")
_LL_T = "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II"
_LL_BY = ("John Edward Lloyd (London: Longmans, Green, 1911); Internet Archive",
          "John Edward Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_MO = "https://archive.org/details/welshwarsofedwar00morr"
_MO_S = ("Morris, Welsh Wars of Edward I", "Morris, Welsh Wars of Edward I")
_MO_T = "The Welsh Wars of Edward I"
_MO_BY = ("John E. Morris (Oxford: Clarendon Press, 1901); Internet Archive",
          "John E. Morris (Rhydychen: Clarendon Press, 1901); Internet Archive")
_BR = "https://archive.org/stream/owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt"
_BR_S = ("Bradley, Owen Glyndwr", "Bradley, Owen Glyndwr")
_BR_T = "Owen Glyndwr and the Last Struggle for Welsh Independence"
_BR_BY = ("A. G. Bradley (New York and London: G. P. Putnam’s Sons, 1901); Internet Archive",
          "A. G. Bradley (Efrog Newydd a Llundain: G. P. Putnam’s Sons, 1901); Internet Archive")
_US = "https://archive.org/details/chroniconadaedeu00adamuoft"
_US_S = ("Adam of Usk, Chronicon", "Adam o Frynbuga, Chronicon")
_US_T = "Chronicon Adae de Usk, A.D. 1377–1421"
_US_BY = ("Adam of Usk, edited and translated by Sir Edward Maunde Thompson, 2nd edition "
          "(London: Henry Frowde, 1904); Internet Archive",
          "Adam o Frynbuga, golygwyd a chyfieithwyd gan Syr Edward Maunde Thompson, ail argraffiad "
          "(Llundain: Henry Frowde, 1904); Internet Archive")
_LW = "https://www.british-history.ac.uk/topographical-dict/wales/"
_LW_S = ("Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary")
_LW_BY = ("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849); British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849); British History Online")
_WY = "https://archive.org/details/historyofgwydirf00wynn"
_WY_S = ("Wynn, History of the Gwydir Family", "Wynn, History of the Gwydir Family")
_WY_T = "The History of the Gwydir Family"
_WY_BY = ("Sir John Wynn of Gwydir, edition of 1878 (Oswestry: Woodall and Venables); Internet Archive",
          "Syr John Wynn o Wedir, argraffiad 1878 (Croesoswallt: Woodall and Venables); Internet Archive")
_BT = "https://historyofwales.cymru/en/library/brut-tywysogion-1241-1282"
_BT_S = ("Brut y Tywysogion", "Brut y Tywysogion")
_BT_BY = ("The Chronicle of the Princes, in this site’s Library (translated by John Williams ab Ithel, 1860)",
          "Cronicl y Tywysogion, yn Llyfrgell y wefan hon (cyfieithiad John Williams ab Ithel, 1860)")

# Lloyd, History of Wales
_c("t3pa-lloyd-powys", _LL_S, _LL_T + ", pp. 747–750 and notes 199–200",
   _LL_BY,
   ("Llywelyn held Kerry and Cydewain and in 1273 built Dolforwyn, ‘a challenge flung out to the royal walls of "
    "Montgomery’, though ordered on 23 June 1273 to stop; in April 1274 Gruffudd ap Gwenwynwyn was summoned to "
    "meet him at Dolforwyn and gave up his son Owain as a hostage, with Arwystli and part of Cyfeiliog; later "
    "Gruffudd left Pool by night for Shrewsbury, where the sheriff was told at the end of December to let him "
    "stay; his men held Pool and raised the banner of Powys, and Llywelyn took and destroyed the castle and "
    "occupied all his lands.",
    "Daliai Llywelyn Geri a Chedewain ac yn 1273 cododd Ddolforwyn, ‘her a daflwyd at furiau brenhinol "
    "Trefaldwyn’, er iddo gael gorchymyn ar 23 Mehefin 1273 i beidio; ym mis Ebrill 1274 gwysiwyd Gruffudd ap "
    "Gwenwynwyn i’w gyfarfod yn Nolforwyn a rhoddodd ei fab Owain yn wystl, gydag Arwystli a rhan o Gyfeiliog; "
    "wedyn gadawodd Gruffudd y Trallwng liw nos am Amwythig, lle cafodd y siryf orchymyn ddiwedd Rhagfyr i adael "
    "iddo aros; daliodd ei wŷr y castell a chodi baner Powys, a chipiodd Llywelyn y castell, ei ddinistrio a "
    "meddiannu ei holl diroedd."),
   _LL2)
_c("t3pa-lloyd-1241", _LL_S, _LL_T + ", p. 699 and note 35", _LL_BY,
   ("In 1241 a new castle, to take the place of Rhuddlan, was built on the king’s orders on the rock of Maelan "
    "above the church of Diserth; the Annales call it ‘forti rupe iuxta disserth’, the Brut ‘castell y garrec yn "
    "ymyl y Disserth’; it was the ‘new place’ near Rhuddlan given by Lestrange, called for a while Castellum de "
    "Rupe, and its rock bore the names Dincolin and Carreg Faelan.",
    "Yn 1241 codwyd castell newydd, yn lle Rhuddlan, ar orchymyn y brenin ar graig Maelan uwchben eglwys "
    "Diserth; geilw’r Annales ef ‘forti rupe iuxta disserth’, a’r Brut ‘castell y garrec yn ymyl y Disserth’; "
    "hwn oedd y ‘lle newydd’ ger Rhuddlan a roddwyd gan Lestrange, a elwid am dro yn Castellum de Rupe, a "
    "dygai ei graig yr enwau Dincolin a Charreg Faelan."),
   _LL2)
_c("t3pa-lloyd-1245", _LL_S, _LL_T + ", pp. 702–703", _LL_BY,
   ("In 1245 Dafydd ap Llywelyn was in the field before June, stirring up war throughout Wales; there were "
    "nightly raids on English land and Diserth was almost cut off from its base at Chester; the danger of "
    "Diserth led Henry III to plan an expedition to Degannwy; he reached Chester on 13 August and camped on the "
    "Conwy on the 26th.",
    "Yn 1245 roedd Dafydd ap Llywelyn yn y maes cyn Mehefin, yn codi rhyfel drwy Gymru; bu cyrchoedd nos ar "
    "diroedd y Saeson a bu bron i Ddiserth gael ei thorri oddi wrth ei chanolfan yng Nghaer; arweiniodd perygl "
    "Diserth Harri III i drefnu ymgyrch i Ddegannwy; cyrhaeddodd Gaer ar 13 Awst a gwersyllu ar lan Conwy ar y "
    "26ain."),
   _LL2)
_c("t3pa-lloyd-1257", _LL_S, _LL_T + ", pp. 722–724", _LL_BY,
   ("In 1257, the king’s last invasion of Wales, Henry went no further than Degannwy and withdrew to Chester "
    "with Llywelyn hanging on the skirts of his army; in the truce that followed Llywelyn kept all his "
    "conquests and allowed the king only the right to revictual the hard-beset castles of Diserth and "
    "Degannwy.",
    "Yn 1257, ymgyrch olaf y brenin i Gymru, nid aeth Harri ymhellach na Degannwy a chiliodd i Gaer gyda "
    "Llywelyn yn dilyn sodlau ei fyddin; yn y cadoediad a ddilynodd cadwodd Llywelyn ei holl goncwestau gan "
    "ganiatáu i’r brenin yn unig yr hawl i ddanfon bwyd i gestyll Diserth a Degannwy dan warchae."),
   _LL2)
_c("t3pa-lloyd-1263", _LL_S, _LL_T + ", pp. 731–733 and notes 81–82", _LL_BY,
   ("In April 1263 Edward led a force into North Wales but gave only brief relief to the garrisons of Diserth "
    "and Degannwy; the Chester annals say the siege of Diserth was undertaken ‘de mandato baronum’; after "
    "Diserth fell, the starving garrison of Degannwy opened its gates on 28 September and not a foot of land "
    "remained to Edward in North Wales; the fall of the two castles had its share in changing the balance of "
    "parties in England.",
    "Ym mis Ebrill 1263 arweiniodd Edward lu i Ogledd Cymru ond ni roddodd ond ychydig o ymwared i "
    "warchodluoedd Diserth a Degannwy; dywed annalau Caer i warchae Diserth gael ei gynnal ‘de mandato "
    "baronum’; wedi cwymp Diserth, agorodd gwarchodlu newynog Degannwy ei byrth ar 28 Medi ac nid oedd troedfedd "
    "o dir yn aros i Edward yng Ngogledd Cymru; bu i gwymp y ddau gastell ei ran yn newid cydbwysedd y pleidiau "
    "yn Lloegr."),
   _LL2)
_c("t3pa-lloyd-1228", _LL_S, _LL_T + ", pp. 667–669", _LL_BY,
   ("On 27 April 1228 Hubert de Burgh was granted Montgomery; orders to clear the forest that sheltered Kerry; "
    "in August the castle was closely beset and the king and Hubert came to its relief; Joan arranged a truce at "
    "Shrewsbury; the royal host invaded Kerry and Hubert began a castle; William de Breos was taken while "
    "foraging; in October the king retreated, Kerry was restored to Welsh rule and the castle razed, for which "
    "Llywelyn paid £2,000; Hubert had called it ‘Hubert’s Folly’, and his foes turned the jest against him.",
    "Ar 27 Ebrill 1228 rhoddwyd Trefaldwyn i Hubert de Burgh; gorchmynnwyd clirio’r goedwig a gysgodai Geri; "
    "ym mis Awst roedd y castell dan warchae tyn a daeth y brenin a Hubert i’w achub; trefnodd Siwan gadoediad "
    "yn Amwythig; goresgynnodd llu’r brenin Geri a dechreuodd Hubert godi castell; daliwyd Gwilym de Breos tra "
    "oedd yn chwilio am fwyd; ym mis Hydref enciliodd y brenin, adferwyd Ceri i reolaeth Gymreig a chwalwyd y "
    "castell, a thalodd Llywelyn £2,000 am hynny; galwasai Hubert ef yn ‘Ffolineb Hubert’, a throdd ei elynion "
    "y jôc yn ei erbyn."),
   _LL2)
_c("t3pa-lloyd-1282", _LL_S, _LL_T + ", pp. 762–764", _LL_BY,
   ("In November 1282 Llywelyn came south into the highlands of Builth to create a diversion; the castle, on the "
    "Irfon where it falls into the Wye, had lately been rebuilt and was held by John Giffard with Shropshire "
    "levies; he died on 11 December, ‘not at the head of his army in a well-fought fray, but almost alone’; "
    "Lloyd gives Gruffudd ab yr Ynad Coch’s lament in English and ends that the last Prince had helped to build "
    "solidly the enduring fabric of Welsh nationality.",
    "Ym mis Tachwedd 1282 daeth Llywelyn i’r de i ucheldir Buellt i agor ffrynt newydd; roedd y castell, lle "
    "mae Irfon yn cwrdd â Gwy, newydd ei ailgodi a’i ddal gan John Giffard gyda gwŷr Swydd Amwythig; bu farw ar "
    "11 Rhagfyr, ‘nid ar ben ei fyddin mewn brwydr deg, ond bron ar ei ben ei hun’; rhydd Lloyd farwnad Gruffudd "
    "ab yr Ynad Coch yn Saesneg a gorffen fod y Tywysog olaf wedi helpu i adeiladu’n gadarn wead parhaol "
    "cenedligrwydd Cymru."),
   _LL2)

# Brut y Tywysogion
_c("t3pa-brut-1274", _BT_S, "Brut y Tywysogion, 1241–1282 (the year 1274)", _BT_BY,
   ("About Low Easter Llywelyn visited the castle of Dolforwyn, summoned Gruffudd ap Gwenwynwyn, took from him "
    "Arwystli and thirteen townships of Cyfeiliog beyond the Dyfi in Rhiw Helyg, and carried his eldest son Owain "
    "with him to Gwynedd.",
    "Tua’r Pasg Bychan ymwelodd Llywelyn â chastell Dolforwyn, gwysio Gruffudd ap Gwenwynwyn, cymryd oddi arno "
    "Arwystli a thair tref ar ddeg o Gyfeiliog y tu hwnt i Ddyfi yn Rhiw Helyg, a mynd â’i fab hynaf Owain gydag "
    "ef i Wynedd."),
   _BT)
_c("t3pa-brut-1276", _BT_S, "Brut y Tywysogion, 1241–1282 (the years 1276 and 1277)", _BT_BY,
   ("In 1276 Llywelyn sent frequent messengers to the king seeking peace without success; at Worcester about "
    "Candlemas the king planned three armies, one for Castell Baldwin under the Earl of Lincoln and Roger "
    "Mortimer, with Gruffudd ap Gwenwynwyn hoping to regain his lands; in 1277 they besieged Dolforwyn and won it "
    "after a fortnight through want of water.",
    "Yn 1276 anfonodd Llywelyn negeswyr lawer at y brenin i geisio heddwch heb lwyddo; yng Nghaerwrangon tua "
    "Gŵyl Fair y Canhwyllau trefnodd y brenin dair byddin, un i Gastell Baldwin dan iarll Lincoln a Roger "
    "Mortimer, gyda Gruffudd ap Gwenwynwyn yn gobeithio adennill ei diroedd; yn 1277 rhoesant warchae ar "
    "Ddolforwyn a’i ennill wedi pythefnos o eisiau dŵr."),
   _BT)
_c("t3pa-brut-1245", _BT_S, "Brut y Tywysogion, 1241–1282 (the year 1245)", _BT_BY,
   ("King Henry gathered the power of England and Ireland, came to Degannwy and fortified the castle, and "
    "returned to England leaving a great number of his army dead and unburied.",
    "Casglodd y brenin Harri nerth Lloegr ac Iwerddon, dod i Ddegannwy a chadarnhau’r castell, a dychwelyd i "
    "Loegr gan adael nifer fawr o’i fyddin yn farw a heb eu claddu."),
   _BT)
_c("t3pa-brut-1228", _BT_S, "Brut y Tywysogion (the entries for the Kerry campaign of 1228, set under 1223, and "
   "for 1231)", _BT_BY,
   ("The king camped at Ceri; the Welsh under Llywelyn fought fiercely, young William de Breos was taken and for "
    "his freedom the castle of Buellt and a great sum were given to Llywelyn, and the king returned to England "
    "with shame; in 1231 Llywelyn burned the town and castle of Baldwin, Maes Hyfaidd, Y Gelli and Aberhonddu, "
    "and went on into Gwent.",
    "Gwersyllodd y brenin yng Ngheri; ymladdodd y Cymry dan Lywelyn yn ffyrnig, daliwyd Gwilym de Breos ieuanc ac "
    "am ei ryddid rhoddwyd castell Buellt a swm mawr i Lywelyn, a dychwelodd y brenin i Loegr mewn cywilydd; yn "
    "1231 llosgodd Llywelyn dref a chastell Baldwin, Maesyfed, y Gelli ac Aberhonddu, a mynd ymlaen i Went."),
   "https://historyofwales.cymru/en/library/brut-tywysogion-1201-1240")

_c("t3pa-brut-1263", _BT_S, "Brut y Tywysogion, 1241–1282 (the year 1263)", _BT_BY,
   ("The barons of England and some earls rose with the Welsh against Edward and the strangers, purposing to destroy "
    "the castles that were in Gwynedd in his territory, to wit Dyganwy and Caer Vaelan.",
    "Cododd barwniaid Lloegr a rhai ieirll gyda’r Cymry yn erbyn Edward a’r estroniaid, gan fwriadu dinistrio’r "
    "cestyll a oedd yng Ngwynedd yn ei dir ef, sef Degannwy a Chaer Faelan."),
   _BT)

# Morris, The Welsh Wars of Edward I
_c("t3pa-morris-1277", _MO_S, _MO_T + ", pp. 111–112 and 121–123", _MO_BY,
   ("Llywelyn kept Dolforwyn; by the end of January 1277 the Earl of Lincoln’s paid squadron, exactly 100 lances "
    "without the earl, under bannerets including John de Vescy and Otto de Grandison, reached the border; with "
    "the household cavalry, 148 lances pushed along the Severn, captured Dolforwyn and reoccupied Builth; "
    "Mortimer kept his command at Montgomery with 800 marks for garrisons, and Dolforwyn and Builth were held in "
    "the king’s name.",
    "Cadwodd Llywelyn Ddolforwyn; erbyn diwedd Ionawr 1277 cyrhaeddodd sgwadron cyflogedig iarll Lincoln, union "
    "100 o waywffyn heb yr iarll, dan fanerwyr gan gynnwys John de Vescy ac Otto de Grandison; gyda marchogion y "
    "llys, gwthiodd 148 o waywffyn ar hyd Hafren, cipio Dolforwyn ac ailfeddiannu Buellt; cadwodd Mortimer ei "
    "awdurdod yn Nhrefaldwyn gydag 800 marc i gynnal gwarchodluoedd, a daliwyd Dolforwyn a Buellt yn enw’r "
    "brenin."),
   _MO)
_c("t3pa-morris-1282", _MO_S, _MO_T + ", pp. 171–172", _MO_BY,
   ("In 1282 Roger Mortimer garrisoned his four chief castles at his own expense: Cefnllys and Dolforwyn each with "
    "eight horse and twenty foot, Dinbod with five horse and thirty foot, and Radnor with four horse and twelve "
    "foot.",
    "Yn 1282 gosododd Roger Mortimer wŷr yn ei bedwar prif gastell ar ei gost ei hun: Cefnllys a Dolforwyn bob un "
    "ag wyth marchog ac ugain o wŷr traed, Dinbod â phump marchog a deg ar hugain o wŷr traed, a Maesyfed â "
    "phedwar marchog a deuddeg o wŷr traed."),
   _MO)
_c("t3pa-morris-llandovery", _MO_S, _MO_T + ", pp. 125, 146–147, 169, 174 and 313", _MO_BY,
   ("In 1277 John Giffard was sent from Dinefwr to occupy Llandovery, and the conquests were complete by the "
    "first week of June; the castle was entrusted to Giffard, who claimed the town through his wife against Rhys "
    "Fychan; his castle was new, small and compact, a mound crowned by an oval work, round towers and a curtain; "
    "in 1282 he was sent to reconquer Llandovery.",
    "Yn 1277 anfonwyd John Giffard o Ddinefwr i feddiannu Llanymddyfri, ac roedd y concwestau’n gyflawn erbyn "
    "wythnos gyntaf Mehefin; rhoddwyd y castell yng ngofal Giffard, a hawliai’r dref drwy ei wraig yn erbyn "
    "Rhys Fychan; roedd ei gastell yn newydd, yn fach a chryno, tomen â gwaith hirgrwn arni, tyrau crwn a llen "
    "o fur; yn 1282 anfonwyd ef i adennill Llanymddyfri."),
   _MO)
_c("t3pa-morris-builth", _MO_S, _MO_T + ", pp. 146–148 and 313", _MO_BY,
   ("The crown kept Builth and rebuilt the castle from the foundations from 1277 under Hywel ap Meurig, constable "
    "answerable only to the crown; about £1,600 in four years; John of Radnor, apparently the architect, at a "
    "shilling a day; a great central tower and six small towers, two big towers at the drawbridge, hall, chapel, "
    "kitchens, smithy and stables; freestone from the Black Mountains, lime kilns at Talgarth, 120 axemen cutting "
    "roads towards Cefnllys; never captured; Hywel died in 1281 and his son Philip closed his accounts.",
    "Cadwodd y goron Fuellt ac ailgodi’r castell o’r sylfeini o 1277 dan Hywel ap Meurig, cwnstabl atebol i’r "
    "goron yn unig; tua £1,600 mewn pedair blynedd; John o Faesyfed, y pensaer yn ôl pob golwg, ar swllt y "
    "dydd; tŵr canol mawr a chwe thŵr bach, dau dŵr mawr wrth y bont godi, neuadd, capel, ceginau, gefail a "
    "stablau; maen nadd o’r Mynydd Du, odynau calch yn Nhalgarth, 120 o fwyellwyr yn torri ffyrdd tua "
    "Chefnllys; ni chipiwyd mohono erioed; bu farw Hywel yn 1281 a chaeodd ei fab Philip ei gyfrifon."),
   _MO)
_c("t3pa-morris-irfon", _MO_S, _MO_T + ", pp. 182–184", _MO_BY,
   ("Llywelyn held the hills above the Irfon and a bridge over it; on 11 December, in his absence, the English "
    "crossed by a ford and seized Orewin bridge from the rear; the Welsh stood their ground manfully until "
    "broken; Llywelyn, hurrying back, was struck down by a man who did not know him; Roger l’Estrange’s bulletin "
    "spoke of the fight ‘en le paes de Buelt’ on the Friday after St Nicholas.",
    "Daliai Llywelyn y bryniau uwchben Irfon a phont drosti; ar 11 Rhagfyr, ac yntau i ffwrdd, croesodd y "
    "Saeson ryd a chipio pont Orewin o’r tu ôl; safodd y Cymry’n wrol nes eu torri; trawyd Llywelyn, ar frys yn "
    "ôl, gan ŵr nad adwaenai ef; soniai neges Roger l’Estrange am yr ymladd ‘en le paes de Buelt’ ar y Gwener "
    "wedi gŵyl Sant Nicolas."),
   _MO)
_c("t3pa-morris-1294", _MO_S, _MO_T + ", pp. 252–253", _MO_BY,
   ("In the rising of 1294 the Welsh of the north were under Madoc and their chief exploit was the seizure of "
    "Caernarfon; the castle and town of Builth were blockaded, a garrison of three heavy and three light horse, "
    "twenty crossbows and forty bowmen held out six weeks, and Giffard’s relief force of ten knights, twenty "
    "troopers and forty light horse got through on the fifth attempt about 12 November; the Earl of Lincoln’s tenants of Denbigh rose and drove him out near Denbigh on 11 November.",
    "Yng ngwrthryfel 1294 roedd Cymry’r gogledd dan Fadog a’u camp bennaf oedd cipio Caernarfon; rhoddwyd "
    "gwarchae ar gastell a thref Buellt, daliodd gwarchodlu o dri marchog trwm a thri ysgafn, ugain bwa croes a "
    "deugain o fwasaethwyr am chwe wythnos, a daeth llu Giffard o ddeg marchog, ugain milwr a deugain o farchogion "
    "ysgafn drwodd ar y pumed cynnig tua 12 Tachwedd."),
   _MO)
_c("t3pa-morris-1295", _MO_S, _MO_T + ", pp. 259–260 and 265", _MO_BY,
   ("Between January and April 1295 Criccieth and Harlech were relieved by sea; Robert de Staundon had only the "
    "garrisons, the English settlers and six Irish and nine Welsh horse; a ship and three barges from Ireland "
    "unloaded at Criccieth on 3 and 11 April; thirty carcasses of beef and 109 of mutton were in store; in July "
    "John de Havering found Robert Hacket with thirty-six men at Criccieth.",
    "Rhwng Ionawr ac Ebrill 1295 achubwyd Cricieth a Harlech o’r môr; nid oedd gan Robert de Staundon ond y "
    "gwarchodluoedd, y gwladfawyr Seisnig a chwe marchog Gwyddelig a naw Cymreig; dadlwythodd llong a thair "
    "bad o Iwerddon yng Nghricieth ar 3 ac 11 Ebrill; roedd deg ar hugain o garcasau eidion a 109 o gig dafad yn "
    "stôr; ym mis Gorffennaf cafodd John de Havering Robert Hacket ag un ar bymtheg ar hugain o wŷr yng "
    "Nghricieth."),
   _MO)
_c("t3pa-morris-1283", _MO_S, _MO_T + ", pp. 190–194 and 199–200", _MO_BY,
   ("In January 1283 Edward based himself at Betws-y-Coed and besieged Dolwyddelan, which fell very soon, news "
    "reaching the queen at Rhuddlan on 24 January; Morris calls it the birthplace of Llywelyn the Great; Dafydd "
    "made Castell y Bere his centre of resistance; besieged by l’Estrange and Valence with over 3,000 men, its "
    "Welsh garrison surrendered on 25 April; Caernarfon was wrecked in 1294 and rebuilt; Criccieth, Harlech, Dolwyddelan and Bere were old Welsh fortresses; in November 1284 Edward made Criccieth, Harlech and Bere free boroughs, Criccieth under William de Leyburn and Harlech under Hugh de Wlonkeslowe, each with £100 and thirty men, and Bere under Huntercumbe with 200 marks and forty men.",
    "Ym mis Ionawr 1283 gwersyllodd Edward ym Metws-y-Coed a rhoi gwarchae ar Ddolwyddelan, a syrthiodd yn fuan "
    "iawn, a’r newydd yn cyrraedd y frenhines yn Rhuddlan ar 24 Ionawr; geilw Morris ef yn fan geni Llywelyn "
    "Fawr; gwnaeth Dafydd Gastell y Bere yn ganolfan ei wrthsafiad; dan warchae l’Estrange a Valence gyda dros "
    "3,000 o wŷr, ildiodd ei wŷr Cymreig ar 25 Ebrill; drylliwyd Caernarfon yn 1294 a’i ailgodi; hen gaerau Cymreig oedd Cricieth, Harlech, Dolwyddelan a’r Bere; ym mis Tachwedd 1284 gwnaeth Edward Gricieth, Harlech a’r Bere yn fwrdeistrefi rhydd, Cricieth dan William de Leyburn a Harlech dan Hugh de Wlonkeslowe, pob un â £100 a deg ar hugain o wŷr, a’r Bere dan Huntercumbe â 200 marc a deugain o wŷr."),
   _MO)

# Bradley, Owen Glyndwr
_c("t3pa-bradley-caeo", _BR_S, _BR_T + ", pp. 149–151", _BR_BY,
   ("In October 1401 Henry IV’s army plundered Strata Florida, where eleven Welsh princes lay beneath forty yews; "
    "Owain harried the army and took the whole camp equipage of the Prince of Wales; Llywelyn ap Gruffudd Fychan "
    "of Caeo offered to guide the troops to Owain, misled them, declared that he had two sons with Glyndŵr, and "
    "was put to death; Bradley calls him a hero whose name has been rescued from oblivion.",
    "Ym mis Hydref 1401 ysbeiliodd byddin Harri IV Ystrad Fflur, lle gorweddai un ar ddeg o dywysogion Cymru dan "
    "ddeugain ywen; aflonyddodd Owain ar y fyddin a chipio holl offer gwersyll Tywysog Cymru; cynigiodd Llywelyn "
    "ap Gruffudd Fychan o Gaeo dywys y milwyr at Owain, eu camarwain, datgan fod ganddo ddau fab gyda Glyndŵr, "
    "a’i ddienyddio; geilw Bradley ef yn arwr y cipiwyd ei enw rhag angof."),
   _BR)
_c("t3pa-bradley-1403", _BR_S, _BR_T + ", pp. 185 and 193", _BR_BY,
   ("At the start of 1403 the western castles were hard pressed: Llandovery had been reduced, Llandeilo burnt and "
    "Dinefwr in difficulties; in July John Faireford, receiver of Brecon, wrote that the gentry of Carmarthen had "
    "risen and that Owain was at Llandovery, the men of the castle assured to him and the Welsh soldiers lying "
    "round it at their ease.",
    "Ar ddechrau 1403 roedd cestyll y gorllewin dan bwysau: roedd Llanymddyfri wedi’i darostwng, Llandeilo wedi’i "
    "llosgi a Dinefwr mewn trafferth; ym mis Gorffennaf ysgrifennodd John Faireford, derbynnydd Aberhonddu, fod "
    "boneddigion Caerfyrddin wedi codi a bod Owain yn Llanymddyfri, gwŷr y castell o’i blaid a’r milwyr Cymreig "
    "yn gorwedd o’i amgylch yn gysurus."),
   _BR)
_c("t3pa-bradley-castles", _BR_S, _BR_T + ", pp. 212–213 and 216", _BR_BY,
   ("In September 1403 Henry at Hereford ordered stores sent from Bristol to the hard-pressed castles of South "
    "Wales, Llandovery first in the list; he left Hereford about 15 September, stayed about two days at "
    "Carmarthen and turned back; in 1404 Lord Audley was at Llandovery, and every man not a professed subject of "
    "Owain had fled Wales except those in the castles.",
    "Ym mis Medi 1403 gorchmynnodd Harri yn Henffordd anfon nwyddau o Fryste i gestyll de Cymru oedd dan bwysau, "
    "Llanymddyfri’n gyntaf ar y rhestr; gadawodd Henffordd tua 15 Medi, aros tua deuddydd yng Nghaerfyrddin a "
    "throi’n ôl; yn 1404 roedd yr Arglwydd Audley yn Llanymddyfri, ac roedd pawb nad oedd yn ddeiliad i Owain "
    "wedi ffoi o Gymru ond y rhai yn y cestyll."),
   _BR)
_c("t3pa-bradley-post", _BR_S, _BR_T + ", pp. 170–171", _BR_BY,
   ("Late in May 1402 Glyndŵr went through the present counties of Montgomery and Radnor to the Hereford border, "
    "where the lands of the young Earl of March, kept in Henry’s charge, were managed by his uncle Edmund "
    "Mortimer, who was ordered to raise the border counties; the news reached Henry at Berkhamsted, ‘a post from "
    "Wales laden with heavy news’.",
    "Ddiwedd Mai 1402 aeth Glyndŵr drwy siroedd Trefaldwyn a Maesyfed heddiw i ffin Henffordd, lle rheolid "
    "tiroedd iarll ieuanc y Mers, a gedwid gan Harri, gan ei ewythr Edmund Mortimer, a gafodd orchymyn i godi "
    "siroedd y ffin; daeth y newydd at Harri yn Berkhamsted, ‘a post from Wales laden with heavy news’."),
   _BR)
_c("t3pa-bradley-ransom", _BR_S, _BR_T + ", pp. 172–174", _BR_BY,
   ("Mortimer was sent to Snowdon or perhaps to Owain’s prison at Llansanffraid in Glyndyfrdwy; Henry opposed "
    "his ransom; Hotspur, his brother-in-law, complained that the king had shown concern for Grey, demanded the "
    "right to ransom him and left the king’s presence for ever; Hardyng’s verse ‘Sir Henry sawe no grace for "
    "Mortimer’.",
    "Anfonwyd Mortimer i Eryri neu efallai i garchar Owain yn Llansanffraid yng Nglyndyfrdwy; gwrthwynebodd "
    "Harri ei bridwerth; cwynodd Hotspur, ei frawd-yng-nghyfraith, fod y brenin wedi gofalu am Grey, mynnodd yr "
    "hawl i’w brynu’n rhydd a gadael presenoldeb y brenin am byth; pennill Hardyng ‘Sir Henry sawe no grace for "
    "Mortimer’."),
   _BR)
_c("t3pa-bradley-storm", _BR_S, _BR_T + ", pp. 177–180", _BR_BY,
   ("Three armies were to meet on 27 August 1402 at Chester, Shrewsbury and Hereford under the Prince, the king "
    "and the Earl of Warwick, and crossed the border in the first week of September with fifteen days’ food; "
    "never within memory had there been such a September: the rivers ran bank-high, the men lay drenched and "
    "half starved, the royal tent was blown flat; Hardyng wrote of ‘tempest foule and raine’; Owain retired to "
    "the mountains and the host was back within a fortnight.",
    "Roedd tair byddin i gwrdd ar 27 Awst 1402 yng Nghaer, Amwythig a Henffordd dan y Tywysog, y brenin ac iarll "
    "Warwick, a chroesasant y ffin yn wythnos gyntaf Medi gyda bwyd pythefnos; ni bu erioed y fath Fedi: roedd "
    "yr afonydd dros eu glannau, gorweddai’r milwyr yn wlyb a hanner llwgu, chwythwyd pabell y brenin i’r llawr; "
    "ysgrifennodd Hardyng am ‘tempest foule and raine’; ciliodd Owain i’r mynyddoedd ac roedd y llu’n ôl o fewn "
    "pythefnos."),
   _BR)
_c("t3pa-bradley-letter", _BR_S, _BR_T + ", pp. 183–184", _BR_BY,
   ("About the end of November 1402 Mortimer married Owain’s daughter, and a fortnight later wrote in French to "
    "his Radnor tenants that Owain’s quarrel aimed to restore Richard or make his nephew king, ‘and that the said "
    "Oweyn will assert his right in Wales’; his alliance was of immense value to Owain.",
    "Tua diwedd Tachwedd 1402 priododd Mortimer ferch Owain, a phythefnos yn ddiweddarach ysgrifennodd yn "
    "Ffrangeg at ei denantiaid ym Maesyfed mai nod achos Owain oedd adfer Rhisiart neu wneud ei nai’n frenin, ‘ac "
    "y bydd y dywededig Owain yn hawlio’i hawl yng Nghymru’; roedd ei gynghrair o werth mawr i Owain."),
   _BR)
_c("t3pa-bradley-dorth", _BR_S, _BR_T + ", p. 229", _BR_BY,
   ("After Mynydd Cwm Du, Glyndŵr followed the Earl of Warwick back to the Herefordshire border and beat him in a "
    "pitched battle at Craig y Dorth, on the road between Chepstow and Monmouth near Trelleck common.",
    "Wedi Mynydd Cwm Du, dilynodd Glyndŵr iarll Warwick yn ôl i ffin Swydd Henffordd a’i guro mewn brwydr ar "
    "faes agored yng Nghraig y Dorth, ar y ffordd rhwng Cas-gwent a Threfynwy ger comin Tryleg."),
   _BR)
_c("t3pa-bradley-pwll", _BR_S, _BR_T + ", pp. 248–249", _BR_BY,
   ("At Pwll Melyn Owain’s brother Tudur was slain, so like Owain that the English at first rejoiced, until the "
    "absence of the wart under the left eye showed their mistake; Owain’s son Gruffudd was taken and kept in "
    "the Tower, where payments for him appear on the rolls.",
    "Ym Mhwll Melyn lladdwyd Tudur, brawd Owain, mor debyg iddo nes i’r Saeson orfoleddu ar y dechrau, nes i "
    "absenoldeb y dafaden dan y llygad chwith ddangos eu camgymeriad; daliwyd Gruffudd fab Owain a’i gadw yn y "
    "Tŵr, lle ceir taliadau amdano ar y rholiau."),
   _BR)
_c("t3pa-bradley-maredudd", _BR_S, _BR_T + ", pp. 175–176", _BR_BY,
   ("In 1402 Owain besieged Caernarfon, Harlech and Criccieth; Robert ap Maredudd of Cefn y Fan and Gesail "
    "Gyfarch near Criccieth was one of his trusty men while his brother Ieuan stood for the king; Ieuan died in "
    "Caernarfon and was buried at Penmorfa; Robert received a pardon, succeeded to the estates and rebuilt Gesail "
    "Gyfarch, between Penmorfa and Dolbenmaen, and many Welsh families trace their descent from him.",
    "Yn 1402 rhoddodd Owain warchae ar Gaernarfon, Harlech a Chricieth; roedd Robert ap Maredudd o Gefn y Fan a "
    "Gesail Gyfarch ger Cricieth yn un o’i wŷr ffyddlon tra safai ei frawd Ieuan dros y brenin; bu farw Ieuan yng "
    "Nghaernarfon a’i gladdu ym Mhenmorfa; cafodd Robert bardwn, etifeddu’r stadau ac ailgodi Gesail Gyfarch, "
    "rhwng Penmorfa a Dolbenmaen, ac mae llawer o deuluoedd Cymru’n olrhain eu tras ato."),
   _BR)
_c("t3pa-bradley-harlech", _BR_S, _BR_T + ", pp. 218–221", _BR_BY,
   ("In the winter of 1403–4 Caernarfon had fewer than thirty men, twenty-eight when Owain and the French came "
    "with engines and scaling ladders; the constable John Bolde was away and a woman carried word to Chester; at "
    "Harlech the garrison fell to sixteen against the Welsh under Hywel Fychan and sent word across the bay to "
    "Criccieth; Owain took Harlech on terms and made it his home; four men from each cantref came to his "
    "parliament at Machynlleth.",
    "Yng ngaeaf 1403–4 roedd llai na deg ar hugain o wŷr yng Nghaernarfon, wyth ar hugain pan ddaeth Owain a’r "
    "Ffrancod gydag offer gwarchae ac ysgolion; roedd y cwnstabl John Bolde i ffwrdd ac aeth gwraig â’r newydd i "
    "Gaer; yn Harlech syrthiodd y gwarchodlu i un ar bymtheg yn erbyn y Cymry dan Hywel Fychan ac anfon gair dros "
    "y bae i Gricieth; cymerodd Owain Harlech ar delerau a’i wneud yn gartref; daeth pedwar gŵr o bob cantref i’w "
    "senedd ym Machynlleth."),
   _BR)
_c("t3pa-bradley-1401", _BR_S, _BR_T + ", pp. 146 and 152–153", _BR_BY,
   ("In 1401 Glyndŵr swept down the Severn valley, burning the small town of Montgomery, and halted at Welshpool, "
    "where Edward Charlton held the castle of Pool against him after hard fighting; that winter the towers of "
    "Montgomery and Powys were made ready above the Severn; early in November John Bolde, reinforced and joined by "
    "the burghers, beat off Owain’s attack on Caernarfon.",
    "Yn 1401 ysgubodd Glyndŵr i lawr dyffryn Hafren, gan losgi tref fach Trefaldwyn, ac aros yn y Trallwng, lle "
    "daliodd Edward Charlton gastell y Trallwng yn ei erbyn wedi ymladd caled; y gaeaf hwnnw paratowyd tyrau "
    "Trefaldwyn a Phowys uwchben Hafren."),
   _BR)

# Adam of Usk
_c("t3pa-usk-1401", _US_S, _US_T + ", translation, pp. 237–238 (the year 1401)", _US_BY,
   ("Owain did no small hurt to the English and carried off the arms, horses and tents of the king’s eldest son "
    "to the fastnesses of Snowdon; Llywelyn ap Gruffudd Fychan of Caeo, of gentle birth and bountiful, who used "
    "sixteen tuns of wine a year, was put to death at Llandovery on 9 October in the presence of the king and "
    "his eldest son.",
    "Gwnaeth Owain gryn niwed i’r Saeson a chludo arfau, meirch a phebyll mab hynaf y brenin i gadarnleoedd "
    "Eryri; rhoddwyd Llywelyn ap Gruffudd Fychan o Gaeo, gŵr bonheddig a hael a ddefnyddiai un dunnell ar bymtheg "
    "o win y flwyddyn, i farwolaeth yn Llanymddyfri ar 9 Hydref yng ngŵydd y brenin a’i fab hynaf."),
   _US)
_c("t3pa-usk-1402", _US_S, _US_T + ", translation, p. 247 (the year 1402)", _US_BY,
   ("Grey of Ruthin was taken by Owain with the slaughter of two thousand of his men and freed for a ransom of "
    "sixteen thousand pounds in gold; Mortimer married Owain’s daughter and at last, besieged in Harlech, ended "
    "his days, his wonderful deeds being still told at the feast in song.",
    "Daliwyd Grey o Ruthun gan Owain gan ladd dwy fil o’i wŷr a’i ryddhau am bridwerth o un fil ar bymtheg o bunnoedd "
    "mewn aur; priododd Mortimer ferch Owain ac o’r diwedd, dan warchae yn Harlech, daeth ei ddyddiau i ben, a’i "
    "gampau rhyfeddol yn dal i gael eu canu yn y wledd."),
   _US)
_c("t3pa-usk-1415", _US_S, _US_T + ", translation, p. 313 (the year 1415)", _US_BY,
   ("‘Died Owen Glendower, after that during four years he had lain hidden from the face of the king and the "
    "realm’; he was buried by night by his followers, laid in the grave a second time when it was discovered, "
    "‘and where his body was bestowed may no man know’.",
    "‘Bu farw Owain Glyndŵr, wedi iddo am bedair blynedd ymguddio rhag wyneb y brenin a’r deyrnas’; claddwyd ef "
    "liw nos gan ei ddilynwyr, ei roi yn y bedd yr eildro pan ddarganfuwyd ef, ‘a lle y rhoddwyd ei gorff ni "
    "ŵyr neb’."),
   _US)
_c("t3pa-usk-intro", _US_S, _US_T + ", introduction, pp. xi–xii, xxvii–xxviii and xxxvii", _US_BY,
   ("Adam owed his start to Edmund Mortimer, earl of March and lord of Usk, who sent him to Oxford; as a Welshman "
    "he noticed events in his country and showed sympathy with his countrymen’s sufferings, and copied Owain’s "
    "letters to the king of Scotland and the Irish lords; he landed at Barmouth probably late in 1408, took to the "
    "hills among Owain’s followers, and was pardoned on 20 March 1411.",
    "Dyledus oedd Adam am ei gychwyn i Edmund Mortimer, iarll y Mers ac arglwydd Brynbuga, a’i anfonodd i "
    "Rydychen; fel Cymro sylwai ar ddigwyddiadau ei wlad a dangos cydymdeimlad â dioddefaint ei gydwladwyr, a "
    "chopïodd lythyrau Owain at frenin yr Alban ac arglwyddi Iwerddon; glaniodd yn Abermaw tua diwedd 1408 yn ôl "
    "pob tebyg, mynd i’r bryniau ymhlith dilynwyr Owain, a chael pardwn ar 20 Mawrth 1411."),
   _US)

# Samuel Lewis, 1849
_c("t3pa-lewis-bettws", _LW_S, "Bettws, or Bettws-Caedwen (Montgomeryshire), pp. 81–88", _LW_BY,
   ("A parish of 821 people on the river Bechan, four miles from Newtown, about six thousand acres; the road from "
    "Brynderwen bridge to Garthmael picturesque; church of St Beuno, once of the nunnery of Llanllugan, tower "
    "built in 1531 by John ab Meredith, whose brass is on a porphyry tablet; almshouse founded by Arthur Weaver in "
    "1709; a day school held in the church tower.",
    "Plwyf o 821 o bobl ar afon Bechan, bedair milltir o’r Drenewydd, tua chwe mil o erwau; y ffordd o bont "
    "Brynderwen i Arthmael yn hardd; eglwys Sant Beuno, a fu’n eiddo i leiandy Llanllugan, a’i thŵr a godwyd yn "
    "1531 gan John ab Meredith, y mae ei bres ar lechen o borffyri; elusendy a sefydlwyd gan Arthur Weaver yn "
    "1709; ysgol ddyddiol yn nhŵr yr eglwys."),
   _LW + "pp81-88")
_c("t3pa-lewis-newtown", _LW_S, "Newtown, pp. 255–271", _LW_BY,
   ("Some remains of the castle of Dôlvorwyn near the town, and Dôlvorwyn Hall among its seats; about 7,000 people "
    "in 1849; flannel its staple trade, from fine Welsh wool and the soft Severn water; the Long Bridge of three "
    "arches completed in 1827; Charles I stayed two days and nights with Sir John Pryce at Newtown Hall.",
    "Rhai olion o gastell Dolforwyn ger y dref, a Neuadd Dolforwyn ymhlith ei phlastai; tua 7,000 o bobl yn 1849; "
    "gwlanen oedd ei phrif fasnach, o wlân main Cymru a dŵr meddal Hafren; cwblhawyd y Bont Hir o dri bwa yn "
    "1827; arhosodd Siarl I ddeuddydd a dwy noson gyda Syr John Pryce yn Neuadd y Drenewydd."),
   _LW + "pp255-271")
_c("t3pa-lewis-pilleth", _LW_S, "Pilleth, pp. 318–324", _LW_BY,
   ("A parish of 73 people on the Lugg, 3¾ miles from Knighton; the battle of 22 June 1402 said to have begun on "
    "Brynglas, half a mile north of the church, and raged in the valley; circular earthworks held by tradition to "
    "be Mortimer’s camp; St Mary’s church 55 by 21 feet, Decorated, with a square-panelled nave roof; an "
    "Elizabethan brick house near it; human bones always found in digging graves.",
    "Plwyf o 73 o bobl ar afon Llugwy, 3¾ milltir o Dref-y-clawdd; dywedir i frwydr 22 Mehefin 1402 ddechrau ar "
    "Fryn Glas, hanner milltir i’r gogledd o’r eglwys, a rhuthro i’r dyffryn; gwrthgloddiau crwn a gredir oedd "
    "gwersyll Mortimer; eglwys y Santes Fair 55 wrth 21 troedfedd, yn y dull Addurnedig, gyda tho paneli sgwâr i’r "
    "corff; tŷ brics o oes Elisabeth gerllaw; esgyrn dynol yn dod i’r golwg bob tro y torrid bedd."),
   _LW + "pp318-324")
_c("t3pa-lewis-llanrwst", _LW_S, "Llanrwst, pp. 85–98", _LW_BY,
   ("The old mansion of Gwydir stood among oak woods near the foot of the lofty precipice called Carreg y "
    "Gwalch, ‘the rock of the falcon’.",
    "Safai hen blasty Gwydir ymhlith coed derw wrth droed y clogwyn uchel a elwir Carreg y Gwalch."),
   _LW + "pp85-98")
_c("t3pa-lewis-llanrhychwyn", _LW_S, "Llanrhychwyn, pp. 85–98", _LW_BY,
   ("A mountain parish 1½ miles from Llanrwst, 551 people; pyrites shipped at Trefriw quay; three slate quarries "
    "employing over 100; St Rhychwyn’s church among barren mountains, said to be older than the saw and plane, "
    "with old glass and a date seeming to be MCCCCXXII; Taliesin said to have lived near Llyn Geirionydd.",
    "Plwyf mynyddig 1½ milltir o Lanrwst, 551 o bobl; pyrit yn cael ei longio o gei Trefriw; tair chwarel lechi "
    "yn cyflogi dros 100; eglwys Sant Rhychwyn ymhlith mynyddoedd moel, y dywedid ei bod yn hŷn na’r llif a’r "
    "plaen, gyda hen wydr a dyddiad a ymddangosai’n MCCCCXXII; dywedid i Daliesin fyw ger Llyn Geirionydd."),
   _LW + "pp85-98")
_c("t3pa-lewis-maenan", _LW_S, "Maenan and Maenan-Abbey, pp. 179–186", _LW_BY,
   ("The first authentic notice of Maenan abbey is in 1282, when Edward I, by authority of Pope Nicholas, moved "
    "the Cistercian monks of Conwy there, confirming their privileges and adding to their lands, because he had "
    "chosen their old site for Conwy castle; worth £179 10s. 10d. at the Dissolution; granted to Elizeus Wynne in "
    "1563, who took down much of it; only a small arch standing.",
    "Ceir y sôn sicr cyntaf am abaty Maenan yn 1282, pan symudodd Edward I, drwy awdurdod y Pab Nicolas, fynaich "
    "Sistersaidd Conwy yno, gan gadarnhau eu breintiau ac ychwanegu at eu tiroedd, am iddo ddewis eu hen safle "
    "i gastell Conwy; gwerth £179 10s. 10c. adeg y Diddymu; rhoddwyd ef i Elizeus Wynne yn 1563, a dynnodd lawer "
    "ohono i lawr; dim ond bwa bach yn sefyll."),
   _LW + "pp179-186")
_c("t3pa-lewis-montgomery", _LW_S, "Montgomery, pp. 223–238", _LW_BY,
   ("In 1231 Llywelyn took and burned the castle; when it was recovered he camped by a meadow with a deep morass, "
    "a monk of Cwm Hir told the garrison he had only a small force, and the English horse who rode out were lost "
    "in the morass; Henry III burned the abbey’s grange and the abbot paid 300 marks; Edward I gave Bogo de "
    "Knoville timber from Corndon forest for the walls; Edward III a toll for seven years, including squirrels’ "
    "skins; in 1354 held by Roger Mortimer, earl of March, then by York and the crown, with the Herberts as "
    "stewards.",
    "Yn 1231 cipiodd Llywelyn y castell a’i losgi; wedi i’r Saeson ei adennill gwersyllodd ger dôl â chors ddofn, "
    "dywedodd mynach o Gwm Hir wrth y gwarchodlu mai llu bach oedd ganddo, a chollwyd y marchogion Seisnig a "
    "farchogodd allan yn y gors; llosgodd Harri III faenor yr abaty a thalodd yr abad 300 marc; rhoddodd Edward "
    "I goed o fforest Corndon i Bogo de Knoville i drwsio’r muriau; Edward III doll am saith mlynedd, gan gynnwys "
    "crwyn gwiwerod; yn 1354 yn eiddo Roger Mortimer, iarll y Mers, wedyn i York a’r goron, gyda’r Herbertiaid "
    "yn stiwardiaid."),
   _LW + "pp223-238")

# Sir John Wynn, History of the Gwydir Family
_c("t3pa-wynn-grass", _WY_S, _WY_T + ", p. 75", _WY_BY,
   ("Owain Glyndŵr’s wars, beginning in 1400 and lasting fifteen years, brought such desolation that green grass "
    "grew on the market place of Llanrwst, Bryn y Boten, and the deer fled into the churchyard; Wynn puts it down "
    "to Owain’s policy that the English should find no strength nor resting place; then in the wars of York and "
    "Lancaster Dafydd ap Jenkin, a Lancastrian captain, kept his rock of Carreg y Gwalch fifteen years; the "
    "country seemed one forest.",
    "Daeth rhyfeloedd Owain Glyndŵr, a ddechreuodd yn 1400 ac a barhaodd bymtheng mlynedd, â’r fath anrhaith nes "
    "i wair glas dyfu ar farchnadfa Llanrwst, Bryn y Boten, ac i’r ceirw ffoi i’r fynwent; priodola Wynn hyn i "
    "bolisi Owain na châi’r Saeson na nerth na lle i orffwys; wedyn yn rhyfeloedd Iorc a Lancaster cadwodd "
    "Dafydd ap Siencyn, capten Lancastraidd, ei graig yng Ngharreg y Gwalch am bymtheng mlynedd; ymddangosai’r "
    "wlad fel un fforest."),
   _WY)
_c("t3pa-wynn-hywel", _WY_S, _WY_T + ", p. 79", _WY_BY,
   ("Hywel ap Einion ap Gruffudd, Sir Hywel y Fwyall, behaved so worthily at Poitiers, where the Black Prince took "
    "John king of France, that he received the constableship of Criccieth castle and the rent of the Dee mills "
    "at Chester, and a mess of meat served before his battleaxe for ever; it was later given to the poor, with "
    "eight yeomen at the king’s charge at 8d. a day, until the beginning of Elizabeth’s reign.",
    "Ymddygodd Hywel ap Einion ap Gruffudd, Syr Hywel y Fwyall, mor deilwng yn Poitiers, lle daliodd y Tywysog Du "
    "John brenin Ffrainc, nes cael cwnstabliaeth castell Cricieth a rhent melinau Dyfrdwy yng Nghaer, a saig o fwyd "
    "i’w gweini o flaen ei fwyell am byth; rhoddwyd hi wedyn i’r tlodion, gydag wyth iwmon ar draul y brenin ar "
    "8c. y dydd, hyd ddechrau teyrnasiad Elisabeth."),
   _WY)
_c("t3pa-wynn-ieuan", _WY_S, _WY_T + ", pp. 33 and 37", _WY_BY,
   ("Ieuan ap Maredudd, then constable of Criccieth, held fast to the king in Owain’s war and with Maredudd ap "
    "Hwlcyn Llwyd of Glynllifon had charge of the town of Caernarfon; he died at Caernarfon and was carried by sea "
    "to Penmorfa, the land routes being shut by Owain’s forces; his brother Robert, ‘taking a clean contrary "
    "course, was out with Owen Glyndwr’, as a later pardon shows.",
    "Daliodd Ieuan ap Maredudd, cwnstabl Cricieth bryd hynny, yn dynn wrth y brenin yn rhyfel Owain, a chydag "
    "Maredudd ap Hwlcyn Llwyd o Lynllifon roedd ganddo ofal tref Caernarfon; bu farw yng Nghaernarfon a’i gludo "
    "ar y môr i Benmorfa, a’r ffyrdd ar dir wedi’u cau gan luoedd Owain; aeth ei frawd Robert y ffordd groes, "
    "‘allan gydag Owain Glyndŵr’, fel y dengys pardwn diweddarach."),
   _WY)
_c("t3pa-wynn-coetmor", _WY_S, _WY_T + ", pp. 33 note, 79 note, 80 and 98", _WY_BY,
   ("Hywel Coetmor was captain of a hundred Denbighshire men with the Black Prince at Poitiers (1356), where John "
    "of France was taken; for his heroic behaviour in the French wars he got new arms, azure a chevron between "
    "three spear heads argent embrued gules; he lies under a fair monument in Llanrwst church; his grandson "
    "Jeffrey Coetmor was a judge of Common Pleas; Maredudd ab Ieuan ap Robert bought Gwydir from Dafydd ap Hywel "
    "Coetmor.",
    "Roedd Hywel Coetmor yn gapten ar gant o wŷr Sir Ddinbych gyda’r Tywysog Du yn Poitiers (1356), lle daliwyd "
    "John o Ffrainc; am ei wrhydri yn rhyfeloedd Ffrainc cafodd arfau newydd, glas a cheibren rhwng tri phen "
    "gwaywffon arian wedi’u lliwio’n goch; gorwedd dan gofadail deg yn eglwys Llanrwst; roedd ei ŵyr Jeffrey "
    "Coetmor yn farnwr y Plediau Cyffredin; prynodd Maredudd ab Ieuan ap Robert Wedir gan Ddafydd ap Hywel "
    "Coetmor."),
   _WY)


ADD["place:dolforwyn"] = dict(
    en=[
        "## Low Easter, 1274",
        "The castle on the ridge was more than a fortress built in defiance. Within a year of its building it was a place where the Prince of Wales held court on the edge of Powys. The Brut records that about Low Easter in 1274 Llywelyn ap Gruffudd came to the castle of Dolforwyn and summoned to him Gruffudd ap Gwenwynwyn, the lord of southern Powys.[[cite:t3pa-brut-1274]]",
        "There, the chronicle says, Llywelyn took from Gruffudd the cantref of Arwystli and thirteen townships of Cyfeiliog beyond the Dyfi, in Rhiw Helyg, and he took Owain, Gruffudd’s eldest son, back with him to Gwynedd.[[cite:t3pa-brut-1274]] J. E. Lloyd placed the meeting in April, and wrote that Owain was given up as a hostage for his father’s good faith.[[cite:t3pa-lloyd-powys]]",
        "## Southern Powys in Llywelyn’s Hand",
        "The matter did not end at Dolforwyn. Later in 1274, Lloyd relates, Gruffudd left his castle at Pool by night with his wife, his children and his household goods, and went to Shrewsbury, where at the end of December the sheriff of Shropshire was told to let him and his household stay until further orders.[[cite:t3pa-lloyd-powys]]",
        "His men held Pool against the prince and set the banner of Powys flying from its highest tower. Llywelyn answered at once: he took the castle, destroyed it, and occupied the whole of Gruffudd’s lands.[[cite:t3pa-lloyd-powys]] Those lands took in almost the whole of the later Montgomeryshire, so that the new castle above the Severn now stood in the middle of a country ruled by the Prince of Wales. Mortimer’s castles beyond the hills and the royal walls of Montgomery were all that the king still held on that stretch of the border.",
        "## Three Armies Against Wales",
        "That strength did not go unanswered for long. The Brut tells that in 1276 Llywelyn sent messenger after messenger to the king’s court to make peace, without success, and that about Candlemas the king held a council at Worcester and planned three armies against Wales.[[cite:t3pa-brut-1276]] One was to go by Castell Baldwin, Montgomery, led by the Earl of Lincoln and Roger Mortimer, and Gruffudd ap Gwenwynwyn went with them in the hope of winning back the lands he had lost.[[cite:t3pa-brut-1276]] The earl of Hereford, the Brut adds, took Brycheiniog, and the third army went to Carmarthen and Ceredigion under Payn de Chaworth.[[cite:t3pa-brut-1276]]",
        "J. E. Morris, who studied the pay rolls of these wars, found that a strong paid squadron under Henry de Lacy, Earl of Lincoln, reached the border by the end of January 1277. Without the earl himself it was exactly a hundred lances strong, in troops under bannerets such as John de Vescy and Otto de Grandison.[[cite:t3pa-morris-1277]]",
        "With the king’s household horsemen it made a force of 148 lances. It pushed along the Severn and took Dolforwyn, and then struck into the valley of the upper Wye to take Builth and its ruined castle.[[cite:t3pa-morris-1277]] So the castle that Llywelyn had raised as a challenge was the first great prize of the war on the middle March.",
        "## Held in the King’s Name",
        "After the fall of Dolforwyn, the paid squadron was sent home in May, but Mortimer kept his command at Montgomery, with the work of guarding the lands that had been won back, and 800 marks from the king to keep men in garrison until the autumn, and for a time Dolforwyn and Builth were both held in the king’s own name.[[cite:t3pa-morris-1277]]",
        "When war came again in 1282, Mortimer garrisoned his four chief castles of the middle March at his own cost. Morris found that Dolforwyn, like Cefnllys, was held by eight horsemen and twenty foot soldiers, while Dinbod had five horse and thirty foot and Radnor four horse and twelve foot.[[cite:t3pa-morris-1282]] The castle Llywelyn had built on his own land was now one of the outposts set to watch his last war.",
        "## Betws Cedewain Below the Ridge",
        "The castle stands in the parish of Betws Cedewain, and Samuel Lewis, writing in 1849, described the country around it. The parish lay on the little river Bechan, which falls into the Severn at Aber-Bechan, four miles from Newtown, and it held some six thousand acres and 821 people. The western branch of the Montgomeryshire canal to Newtown passed through the east of the parish, beside the turnpike road from Newtown to Welshpool.[[cite:t3pa-lewis-bettws]]",
        "Lewis thought the road from Brynderwen bridge to Garthmael one of the loveliest in that part of Wales. The high ground to the north was planted with trees from foot to summit, the Severn wound below, and in autumn every tint showed on the wooded heights.[[cite:t3pa-lewis-bettws]]",
        "The church of Betws is dedicated to St Beuno, and it once belonged to the Cistercian nunnery of Llanllugan, founded before 1290. Its handsome tower was built in 1531 by John ab Meredith, whose figure, engraved on a brass with a Latin inscription, is set on a tablet of porphyry on the north side of the chancel.[[cite:t3pa-lewis-bettws]] In 1709 Arthur Weaver founded an almshouse for four poor people of Betws and four of Tregynon, and in Lewis’s day a day school was kept in the church tower itself. Edward Guest left £200, half its interest for the poor and half for the minister.[[cite:t3pa-lewis-bettws]]",
        "## Newtown and the Valley",
        "Up the valley, Newtown grew great in the centuries after the castle fell. Lewis noted the remains of the castle of Dolforwyn near the town, and among the houses of its neighbourhood he named Dolforwyn Hall. On the right of the road to Welshpool, he added, ran the traces of the Roman road from Caersws to the Gaer near Montgomery, so that the valley below the castle had been a highway long before any prince built there.[[cite:t3pa-lewis-newtown]]",
        "In his day Newtown was famous for its flannel, made from the fine Welsh wool and the soft water of the Severn, and it had some seven thousand people. The Long Bridge of three arches had crossed the river there since 1827, and Charles I, on his way to Chester in the Civil War, had stayed two days and nights at Newtown Hall with Sir John Pryce.[[cite:t3pa-lewis-newtown]]",
        "From the ridge of Dolforwyn the whole of this valley still lies open, from the meadows by Aber-miwl to the road towards Newtown. It was this ridge that the Prince of Wales chose in 1273, a hill above the Severn from which to answer the royal walls of Montgomery, on land that he called his own.",
    ],
    cy=[
        "## Y Pasg Bychan, 1274",
        "Roedd y castell ar y grib yn fwy na chaer a godwyd i herio’r brenin. O fewn blwyddyn i’w adeiladu roedd yn lle y cynhaliai Tywysog Cymru ei lys ar ffin Powys. Cofnoda’r Brut i Lywelyn ap Gruffudd ddod i gastell Dolforwyn tua’r Pasg Bychan yn 1274, a gwysio ato Ruffudd ap Gwenwynwyn, arglwydd de Powys.[[cite:t3pa-brut-1274]]",
        "Yno, medd y cronicl, cymerodd Llywelyn oddi ar Ruffudd gantref Arwystli a thair tref ar ddeg o Gyfeiliog y tu hwnt i Ddyfi, yn Rhiw Helyg, ac aeth ag Owain, mab hynaf Gruffudd, yn ôl gydag ef i Wynedd.[[cite:t3pa-brut-1274]] Rhoddodd J. E. Lloyd y cyfarfod ym mis Ebrill, ac ysgrifennodd i Owain gael ei roi’n wystl dros ffyddlondeb ei dad.[[cite:t3pa-lloyd-powys]]",
        "## De Powys yn llaw Llywelyn",
        "Ni ddaeth y mater i ben yn Nolforwyn. Yn ddiweddarach yn 1274, medd Lloyd, gadawodd Gruffudd ei gastell yn y Trallwng liw nos gyda’i wraig, ei blant a’i eiddo, a mynd i Amwythig, lle cafodd siryf Swydd Amwythig orchymyn ddiwedd Rhagfyr i adael iddo ef a’i deulu aros hyd nes y ceid gorchymyn pellach.[[cite:t3pa-lloyd-powys]]",
        "Daliodd ei wŷr y Trallwng yn erbyn y tywysog a chodi baner Powys ar ei thŵr uchaf. Atebodd Llywelyn ar unwaith: cipiodd y castell, ei ddinistrio, a meddiannu holl diroedd Gruffudd.[[cite:t3pa-lloyd-powys]] Roedd y tiroedd hynny’n cynnwys bron y cyfan o Sir Drefaldwyn ddiweddarach, fel bod y castell newydd uwchben Hafren bellach yn sefyll yng nghanol gwlad a reolid gan Dywysog Cymru. Cestyll Mortimer dros y bryniau a muriau brenhinol Trefaldwyn oedd y cyfan a ddaliai’r brenin o hyd ar y rhan honno o’r ffin.",
        "## Tair byddin yn erbyn Cymru",
        "Ni adawyd y nerth hwnnw heb ateb yn hir. Dywed y Brut i Lywelyn yn 1276 anfon negesydd ar ôl negesydd i lys y brenin i wneud heddwch, heb lwyddo, ac i’r brenin tua Gŵyl Fair y Canhwyllau gynnal cyngor yng Nghaerwrangon a threfnu tair byddin yn erbyn Cymru.[[cite:t3pa-brut-1276]] Roedd un i fynd heibio i Gastell Baldwin, Trefaldwyn, dan iarll Lincoln a Roger Mortimer, ac aeth Gruffudd ap Gwenwynwyn gyda hwy yn y gobaith o adennill y tiroedd a gollasai.[[cite:t3pa-brut-1276]] Cymerodd iarll Henffordd Frycheiniog, ychwanega’r Brut, ac aeth y drydedd fyddin i Gaerfyrddin a Cheredigion dan Payn de Chaworth.[[cite:t3pa-brut-1276]]",
        "Gwelodd J. E. Morris, a astudiodd roliau tâl y rhyfeloedd hyn, fod sgwadron cyflogedig cryf dan Henry de Lacy, iarll Lincoln, wedi cyrraedd y ffin erbyn diwedd Ionawr 1277. Heb yr iarll ei hun roedd yn union gant o waywffyn, mewn minteioedd dan fanerwyr megis John de Vescy ac Otto de Grandison.[[cite:t3pa-morris-1277]]",
        "Gyda marchogion llys y brenin roedd yn llu o 148 o waywffyn. Gwthiodd ar hyd Hafren a chipio Dolforwyn, ac yna taro i ddyffryn Gwy uchaf i gymryd Buellt a’i gastell adfeiliedig.[[cite:t3pa-morris-1277]] Felly’r castell a gododd Llywelyn yn her oedd gwobr fawr gyntaf y rhyfel ar y Mers canol.",
        "## Yn enw’r brenin",
        "Wedi cwymp Dolforwyn, anfonwyd y sgwadron cyflogedig adref ym mis Mai, ond cadwodd Mortimer ei awdurdod yn Nhrefaldwyn, gyda’r gwaith o warchod y tiroedd a adenillwyd, ac 800 marc gan y brenin i gadw gwŷr mewn gwarchodlu hyd yr hydref, ac am gyfnod daliwyd Dolforwyn a Buellt ill dau yn enw’r brenin ei hun.[[cite:t3pa-morris-1277]]",
        "Pan ddaeth rhyfel eto yn 1282, gosododd Mortimer wŷr yn ei bedwar prif gastell ar y Mers canol ar ei gost ei hun. Gwelodd Morris fod Dolforwyn, fel Cefnllys, yn cael ei ddal gan wyth marchog ac ugain o wŷr traed, tra oedd gan Ddinbod bump marchog a deg ar hugain o wŷr traed, a chan Faesyfed bedwar marchog a deuddeg o wŷr traed.[[cite:t3pa-morris-1282]] Roedd y castell a gododd Llywelyn ar ei dir ei hun bellach yn un o’r gwylfeydd a osodwyd i wylio ei ryfel olaf.",
        "## Betws Cedewain dan y grib",
        "Saif y castell ym mhlwyf Betws Cedewain, a disgrifiodd Samuel Lewis, yn ysgrifennu yn 1849, y wlad o’i amgylch. Gorweddai’r plwyf ar afon fach Bechan, sy’n disgyn i Hafren yn Aber-Bechan, bedair milltir o’r Drenewydd, ac roedd ynddo tua chwe mil o erwau ac 821 o bobl. Âi cangen orllewinol camlas Trefaldwyn i’r Drenewydd drwy ddwyrain y plwyf, ochr yn ochr â’r ffordd dyrpeg o’r Drenewydd i’r Trallwng.[[cite:t3pa-lewis-bettws]]",
        "Credai Lewis fod y ffordd o bont Brynderwen i Arthmael ymhlith y harddaf yn y rhan honno o Gymru. Roedd y tir uchel i’r gogledd wedi’i blannu â choed o’i droed i’w gopa, Hafren yn ymdroelli islaw, ac yn yr hydref dangosai pob lliw ar y llethrau coediog.[[cite:t3pa-lewis-bettws]]",
        "Cysegrwyd eglwys Betws i Sant Beuno, a bu unwaith yn eiddo i leiandy Sistersaidd Llanllugan, a sefydlwyd cyn 1290. Codwyd ei thŵr hardd yn 1531 gan John ab Meredith, y mae ei ddelw, wedi’i hysgythru ar bres ag arysgrif Ladin, wedi’i gosod ar lechen o borffyri ar ochr ogleddol y gangell.[[cite:t3pa-lewis-bettws]] Yn 1709 sefydlodd Arthur Weaver elusendy i bedwar tlotyn o Fetws a phedwar o Dregynon, ac yn nyddiau Lewis cedwid ysgol ddyddiol yn nhŵr yr eglwys ei hun. Gadawodd Edward Guest £200, hanner y llog i’r tlodion a hanner i’r gweinidog.[[cite:t3pa-lewis-bettws]]",
        "## Y Drenewydd a’r dyffryn",
        "I fyny’r dyffryn tyfodd y Drenewydd yn fawr yn y canrifoedd wedi cwymp y castell. Nododd Lewis olion castell Dolforwyn ger y dref, ac ymhlith tai’r gymdogaeth enwodd Neuadd Dolforwyn. Ar dde’r ffordd i’r Trallwng, ychwanegodd, rhedai olion y ffordd Rufeinig o Gaersŵs i’r Gaer ger Trefaldwyn, fel bod y dyffryn dan y castell yn dramwyfa ymhell cyn i unrhyw dywysog adeiladu yno.[[cite:t3pa-lewis-newtown]]",
        "Yn ei ddydd roedd y Drenewydd yn enwog am ei gwlanen, a wnaed o wlân main Cymru a dŵr meddal Hafren, ac roedd ynddi tua saith mil o bobl. Croesai’r Bont Hir o dri bwa yr afon yno er 1827, ac arhosodd Siarl I, ar ei ffordd i Gaer yn y Rhyfel Cartref, ddeuddydd a dwy noson yn Neuadd y Drenewydd gyda Syr John Pryce.[[cite:t3pa-lewis-newtown]]",
        "O grib Dolforwyn mae’r dyffryn cyfan hwn yn dal yn agored i’r golwg, o’r dolydd ger Aber-miwl i’r ffordd tua’r Drenewydd. Y grib hon a ddewisodd Tywysog Cymru yn 1273, bryn uwchben Hafren i ateb muriau brenhinol Trefaldwyn, ar dir a alwai’n eiddo iddo’i hun.",
    ],
)

ADD["place:llanymddyfri"] = dict(
    en=[
        "## Giffard’s Castle on the Mound",
        "The town’s books and scholars came late in its story. The stone walls on the knoll belong to the years of the princes’ last wars, and J. E. Morris traced how they came to be built. In the war of 1277, once Dinefwr had been taken, John Giffard was sent up the Tywi to occupy Llanymddyfri, and by the first week of June the castles of the upper valley were in English hands. Dinefwr became the new centre of the king’s power on the Tywi, with Caercynan inland to the east and Llanymddyfri higher up the stream.[[cite:t3pa-morris-llandovery]]",
        "The castle was then given into Giffard’s keeping. He already had a claim to the town through his wife, an heiress of the Cliffords, and he pressed it at law against Rhys Fychan.[[cite:t3pa-morris-llandovery]] Morris described the castle he built as small, compact and quite new: a mound crowned by an oval work, with round towers and a curtain wall.[[cite:t3pa-morris-llandovery]]",
        "Yet it did not stay quiet for long. When the last war of the princes broke out in 1282, Giffard had to be sent once more to win back Llanymddyfri, for the Cymry had taken it again.[[cite:t3pa-morris-llandovery]]",
        "## The Hero of Caeo",
        "More than a century later the castle saw the deed for which the town is best remembered. In October 1401 Henry IV led his army into the west, and at Strata Florida, the great Cistercian house where eleven Welsh princes lay buried beneath forty ancient yews, his men turned out the monks and plundered the abbey. Bradley reminds his readers that Strata Florida had shared with Conwy the honour of making and keeping the records of Wales, and that Dafydd ap Gwilym himself may lie in its ground.[[cite:t3pa-bradley-caeo]]",
        "All the while Owain and his men harried the flanks of the royal army, cut off its supplies and carried off the whole camp equipment of the Prince of Wales.[[cite:t3pa-bradley-caeo]] Adam of Usk, writing at the time, tells the same: Owain did no small hurt to the English, and carried off the arms, horses and tents of the king’s eldest son and other lords to the mountain strongholds of Snowdon.[[cite:t3pa-usk-1401]]",
        "It was then that Llywelyn ap Gruffudd Fychan of Caeo stepped forward. A. G. Bradley, Owain’s biographer, tells how he offered to guide the king’s troops to a place where they might take Owain, and led them astray instead. Then he declared openly that he had two sons serving with Owain, and that his heart was with them and with their leader.[[cite:t3pa-bradley-caeo]]",
        "Adam of Usk gives the end: on the feast of St Denis, 9 October, at Llanymddyfri, in the presence of the king and his eldest son, he was put to death.[[cite:t3pa-usk-1401]] Bradley wrote that his love of his country rose above his rank and his comforts, and that he proved himself a hero, whose name, he was glad to think, had been brought back into the light of history.[[cite:t3pa-bradley-caeo]] The king crossed the hills to Shrewsbury and sent his army home before the end of October. He left behind him, Bradley wrote, a Wales more encouraged than cowed, and he soon issued a pardon to the people of Ceredigion, letting them buy back their lands and keep their own language.[[cite:t3pa-bradley-caeo]]",
        "## The Men of the Castle With Owain",
        "The king’s march did nothing to quiet the valley. At the start of 1403, Bradley writes, the castles of the west were hard pressed: Llanymddyfri had been brought low, Llandeilo Fawr nearby had been burnt, and Dinefwr, the old royal seat of the princes of the south, was in difficulties.[[cite:t3pa-bradley-1403]]",
        "In July came Owain himself. John Faireford, the receiver of Brecon, wrote in haste to Herefordshire that all the gentry of Carmarthenshire had risen and that the constable of Dinefwr was begging him in vain for help. Owain, he said, was at Llanymddyfri with his host, the men of the castle were for him, and the Welsh soldiers lay all around the castle at their ease. Owain was marching on Brecon itself, Faireford warned, and he begged that any horsemen who could be sent should go first to the lordships of Brecon and Cantref Selyf.[[cite:t3pa-bradley-1403]] From Llanymddyfri Owain went on down the Tywi, where castle after castle fell to him.",
        "## Supplies From Bristol",
        "By September 1403 the king’s castles in the south were in such need that Henry, at Hereford, gave orders for stores to be sent to them from the port of Bristol. Llanymddyfri stands first in the list that Bradley gives, before Crucywel, Tretower, Abergavenny and more than twenty others.[[cite:t3pa-bradley-castles]]",
        "The king left Hereford about 15 September and was soon at Carmarthen, but he stayed only about two days before he turned back.[[cite:t3pa-bradley-castles]] The next year the castle was held for him by Lord Audley, as Laugharne was by Sir Henry Scrope, Crucywel by John Pauncefote and Tretower by James Berkeley, while all around it, Bradley wrote, every man who was not a sworn follower of Owain had fled the land, save those shut up in the castles.[[cite:t3pa-bradley-castles]]",
        "Six hundred years on, it is not the lords of the castle whom the town remembers. It is Llywelyn of Caeo, whose empty helmet and cloak of steel stand beside the walls, still keeping faith with Owain as he did in 1401, beside the very walls where he gave his life rather than betray his prince.",
    ],
    cy=[
        "## Castell Giffard ar y domen",
        "Yn hwyr yn ei hanes y daeth llyfrau ac ysgolheigion i’r dref. Perthyn y muriau cerrig ar y bryncyn i flynyddoedd rhyfeloedd olaf y tywysogion, ac olrheiniodd J. E. Morris sut y daethant i fod. Yn rhyfel 1277, wedi cipio Dinefwr, anfonwyd John Giffard i fyny’r Tywi i feddiannu Llanymddyfri, ac erbyn wythnos gyntaf Mehefin roedd cestyll y dyffryn uchaf yn nwylo’r Saeson. Daeth Dinefwr yn ganolfan newydd grym y brenin ar y Tywi, gyda Chaercynan i’r dwyrain a Llanymddyfri yn uwch i fyny’r afon.[[cite:t3pa-morris-llandovery]]",
        "Rhoddwyd y castell wedyn yng ngofal Giffard. Roedd ganddo eisoes hawl ar y dref drwy ei wraig, aeres i’r Cliffordiaid, a dadleuodd hi yn y llys yn erbyn Rhys Fychan.[[cite:t3pa-morris-llandovery]] Disgrifiodd Morris y castell a gododd fel un bach, cryno a hollol newydd: tomen â gwaith hirgrwn ar ei phen, gyda thyrau crwn a llen o fur.[[cite:t3pa-morris-llandovery]]",
        "Eto ni bu’n dawel yn hir. Pan dorrodd rhyfel olaf y tywysogion yn 1282, bu’n rhaid anfon Giffard unwaith eto i adennill Llanymddyfri, oherwydd roedd y Cymry wedi’i chipio drachefn.[[cite:t3pa-morris-llandovery]]",
        "## Arwr Caeo",
        "Dros ganrif yn ddiweddarach gwelodd y castell y weithred y cofir y dref orau amdani. Ym mis Hydref 1401 arweiniodd Harri IV ei fyddin i’r gorllewin, ac yn Ystrad Fflur, y tŷ Sistersaidd mawr lle gorweddai un ar ddeg o dywysogion Cymru dan ddeugain o hen ywennod, trodd ei wŷr y mynaich allan ac ysbeilio’r abaty. Atgoffa Bradley ei ddarllenwyr i Ystrad Fflur rannu gyda Chonwy yr anrhydedd o wneud a chadw cofnodion Cymru, ac y gall mai yn ei daear y gorwedd Dafydd ap Gwilym ei hun.[[cite:t3pa-bradley-caeo]]",
        "Drwy’r amser aflonyddai Owain a’i wŷr ar ystlysau byddin y brenin, torri ei chyflenwadau a chipio holl offer gwersyll Tywysog Cymru.[[cite:t3pa-bradley-caeo]] Dywed Adam o Frynbuga, a ysgrifennai ar y pryd, yr un peth: gwnaeth Owain gryn niwed i’r Saeson, a chludo arfau, meirch a phebyll mab hynaf y brenin ac arglwyddi eraill i gadarnleoedd mynyddig Eryri.[[cite:t3pa-usk-1401]]",
        "Bryd hynny y camodd Llywelyn ap Gruffudd Fychan o Gaeo ymlaen. Adrodda A. G. Bradley, cofiannydd Owain, iddo gynnig tywys milwyr y brenin i fan lle gallent ddal Owain, a’u harwain ar gyfeiliorn yn hytrach. Yna datganodd yn agored fod ganddo ddau fab yn gwasanaethu gydag Owain, a bod ei galon gyda hwy a chyda’u harweinydd.[[cite:t3pa-bradley-caeo]]",
        "Rhydd Adam o Frynbuga y diwedd: ar ŵyl Sant Denis, 9 Hydref, yn Llanymddyfri, yng ngŵydd y brenin a’i fab hynaf, fe’i rhoddwyd i farwolaeth.[[cite:t3pa-usk-1401]] Ysgrifennodd Bradley fod ei gariad at ei wlad wedi codi uwchlaw ei safle a’i gysuron, a’i fod wedi profi’n arwr, y daethpwyd â’i enw, meddai’n llawen, yn ôl i oleuni hanes.[[cite:t3pa-bradley-caeo]] Croesodd y brenin y bryniau i Amwythig ac anfon ei fyddin adref cyn diwedd Hydref. Gadawodd ar ei ôl, medd Bradley, Gymru a gafodd ei chalonogi yn hytrach na’i dychryn, a chyn hir rhoddodd bardwn i bobl Ceredigion, gan adael iddynt brynu eu tiroedd yn ôl a chadw eu hiaith eu hunain.[[cite:t3pa-bradley-caeo]]",
        "## Gwŷr y castell gydag Owain",
        "Ni thawelodd ymdaith y brenin ddim ar y dyffryn. Ar ddechrau 1403, medd Bradley, roedd cestyll y gorllewin dan bwysau mawr: roedd Llanymddyfri wedi’i darostwng, Llandeilo Fawr gerllaw wedi’i llosgi, a Dinefwr, hen sedd frenhinol tywysogion y de, mewn trafferth.[[cite:t3pa-bradley-1403]]",
        "Ym mis Gorffennaf daeth Owain ei hun. Ysgrifennodd John Faireford, derbynnydd Aberhonddu, ar frys i Swydd Henffordd fod holl foneddigion Sir Gaerfyrddin wedi codi a bod cwnstabl Dinefwr yn erfyn arno am help yn ofer. Roedd Owain, meddai, yn Llanymddyfri gyda’i lu, roedd gwŷr y castell o’i blaid, a gorweddai’r milwyr Cymreig o amgylch y castell yn gysurus. Roedd Owain ar ei ffordd i Aberhonddu ei hun, rhybuddiodd Faireford, ac erfyniodd am i unrhyw farchogion y gellid eu hanfon fynd yn gyntaf i arglwyddiaethau Aberhonddu a Chantref Selyf.[[cite:t3pa-bradley-1403]] O Lanymddyfri aeth Owain ymlaen i lawr y Tywi, lle syrthiodd castell ar ôl castell iddo.",
        "## Nwyddau o Fryste",
        "Erbyn Medi 1403 roedd cestyll y brenin yn y de mewn cymaint o angen nes i Harri, yn Henffordd, orchymyn anfon nwyddau iddynt o borthladd Bryste. Llanymddyfri sydd gyntaf yn y rhestr a rydd Bradley, o flaen Crucywel, Tretŵr, y Fenni a mwy nag ugain eraill.[[cite:t3pa-bradley-castles]]",
        "Gadawodd y brenin Henffordd tua 15 Medi ac roedd yng Nghaerfyrddin cyn hir, ond arhosodd tua deuddydd yn unig cyn troi’n ôl.[[cite:t3pa-bradley-castles]] Y flwyddyn ganlynol daliwyd y castell drosto gan yr Arglwydd Audley, fel y daliwyd Talacharn gan Syr Henry Scrope, Crucywel gan John Pauncefote a Thretŵr gan James Berkeley, tra oedd pob gŵr o’i amgylch nad oedd yn ddilynwr i Owain, medd Bradley, wedi ffoi o’r wlad, ar wahân i’r rhai a gaewyd yn y cestyll.[[cite:t3pa-bradley-castles]]",
        "Chwe chan mlynedd yn ddiweddarach, nid arglwyddi’r castell a gofia’r dref. Llywelyn o Gaeo a gofir, y mae ei helmed wag a’i fantell o ddur yn sefyll wrth y muriau, yn dal yn ffyddlon i Owain fel yr oedd yn 1401, wrth yr union furiau lle rhoddodd ei fywyd yn hytrach na bradychu ei dywysog.",
    ],
)

ADD["place:pilleth"] = dict(
    en=[
        "## The March of 1402",
        "Those who walk Glyndŵr’s Way today cross the same hill country that Owain’s army crossed in the spring of 1402. Late in May, A. G. Bradley writes, Owain left North Wales with a large force and made his way through the lands that are now Montgomeryshire and Radnorshire, and down onto the border of Herefordshire.[[cite:t3pa-bradley-post]]",
        "Among the lands there were those of the young Earl of March, a boy whom many held to be the rightful heir to the throne, and whom Henry IV kept under his own charge. His estates in Denbigh and the southern March were run by his uncle, Sir Edmund Mortimer, still a young man and not without renown as a soldier, and it fell to Mortimer and the other lords of the March to raise the border counties against Owain.[[cite:t3pa-bradley-post]]",
        "The king was resting at Berkhamsted, his favourite palace, when the news of Pilleth came. Bradley borrowed Shakespeare’s words for it: ‘a post from Wales laden with heavy news’.[[cite:t3pa-bradley-post]]",
        "## A Prisoner Without a Ransom",
        "After the battle Mortimer was carried off into Owain’s country, perhaps to Snowdon or perhaps, Bradley thought, to Owain’s small prison at Llansanffraid in Glyndyfrdwy, beside the Dee.[[cite:t3pa-bradley-ransom]] Everyone expected him to be ransomed, as Reginald Grey of Ruthin was. But the king would not allow it.[[cite:t3pa-bradley-ransom]]",
        "Henry Percy, Hotspur, was married to Mortimer’s sister, and he wrote to the king that it was strange to show such care for Grey and none for a man of even greater standing. According to an old chronicle quoted by Leland, he went to the king himself and demanded the right to ransom his wife’s brother. The king answered that he would not strengthen his enemies by paying money to them, When the king called him a traitor, Hotspur answered, ‘I am no traitor, but faithful, and speak in good faith’, and as the king drew his sword he cried, ‘Not here, but on the field of battle’, and left the royal presence, as it turned out, for ever.[[cite:t3pa-bradley-ransom]]",
        "Hardyng, who served Hotspur, put it in verse: ‘Sir Henry sawe no grace for Mortimer, His wife’s brother’.[[cite:t3pa-bradley-ransom]]",
        "## The September Storms",
        "The king now gathered his strength. Three great armies were to meet on 27 August 1402 at Chester, Shrewsbury and Hereford, under the Prince of Wales, the king himself and the Earl of Warwick, and in the first week of September they crossed the border carrying fifteen days’ food.[[cite:t3pa-bradley-storm]]",
        "Then the weather turned. Never within living memory, Bradley wrote, had there been such a September in the mountains of Wales. The Dee, the Usk and the Wye ran bank-high and hid the fords, the soldiers lay night after night in the open, soaked and half starved, and the king’s own tent was blown flat. Bridges, farmsteads and flocks were swept down to the sea.[[cite:t3pa-bradley-storm]] Hardyng wrote that the king had nothing but ‘tempest foule and raine’ for as long as he was on Welsh ground.[[cite:t3pa-bradley-storm]]",
        "Owain did not even need to fight. He drew back into the mountains, and within a fortnight the great host was on its way home. It seemed, Bradley wrote, as if the elements fought for him, and even in England men spoke of him as a man of strange powers. Bradley thought Owain might well have spoken the proud words Shakespeare gives him: ‘Three times hath Henry Bolingbroke made head against my power’, and three times been sent ‘bootless home, and weather-beaten back’.[[cite:t3pa-bradley-storm]]",
        "## Mortimer’s Letter",
        "The ransom that was never paid changed Mortimer’s mind. About the end of November 1402, the monk of Evesham records, he married Owain’s daughter with great ceremony, and a fortnight later he wrote in French to his tenants in Radnor.[[cite:t3pa-bradley-letter]]",
        "Owain, he told them, had raised a quarrel whose aim was to restore King Richard if he were alive, or else to make Mortimer’s nephew, the right heir, king of England, ‘and that the said Oweyn will assert his right in Wales’. Mortimer, ‘seeing and considering that the said quarrel is good and reasonable’, had joined it, and he asked them from his heart to support him and help him bring the struggle to a good end.[[cite:t3pa-bradley-letter]]",
        "So the prisoner of Pilleth became Owain’s ally and kinsman. Bradley saw how much the alliance was worth: Mortimer was the guardian of the rightful heir to the throne, and his castles in the southern March and the Vale of Clwyd were now bound to the Welsh cause.[[cite:t3pa-bradley-letter]]",
        "## The Parish Below the Hill",
        "Long after the armies had gone, Pilleth was again a quiet parish on the Lugg. Samuel Lewis, in 1849, counted just 73 people there, three and three quarter miles from Knighton. The parish ran for about three miles along the Lugg and a mile and a half across, a land of bold hills, most of it enclosed, with rich soil in the lower ground.[[cite:t3pa-lewis-pilleth]] He wrote that the battle was said to have begun on Bryn Glas, a hill about half a mile north of the church, and to have raged down into the valley below, and that tradition took the round earthworks in the vale by the river to be the camp of Mortimer’s army before the fight. Shakespeare, Lewis noted, had moved the scene from the winding Lugg to the far-off Severn.[[cite:t3pa-lewis-pilleth]]",
        "He described St Mary’s as an old church, mostly of the Decorated style, fifty-five feet long and twenty-one wide, with a fine square-panelled wooden roof over the nave, and near it stood an Elizabethan house of brick. Whenever graves were dug in the churchyard, he added, great numbers of human bones were found, and he had little doubt that many who fell in the battle were laid there.[[cite:t3pa-lewis-pilleth]]",
        "Hill, church and churchyard keep the memory of that day together: the slope where Owain’s men stood, the valley where Mortimer’s army broke, and the ground where the dead were laid. From this one hillside came the prisoner who became Owain’s ally, the quarrel that turned Hotspur against his king, and the great alliance that made Owain’s war a struggle for the whole of Britain. It is a small place for so large a story.",
    ],
    cy=[
        "## Ymdaith 1402",
        "Mae’r rhai sy’n cerdded Llwybr Glyndŵr heddiw yn croesi’r un wlad fryniog ag a groesodd byddin Owain yng ngwanwyn 1402. Ddiwedd Mai, medd A. G. Bradley, gadawodd Owain Ogledd Cymru gyda llu mawr a mynd drwy’r tiroedd sydd heddiw’n Sir Drefaldwyn a Sir Faesyfed, ac i lawr i ffin Swydd Henffordd.[[cite:t3pa-bradley-post]]",
        "Ymhlith y tiroedd yno roedd rhai iarll ieuanc y Mers, bachgen a gyfrifid gan lawer yn wir etifedd yr orsedd, ac a gadwai Harri IV dan ei ofal ei hun. Rheolid ei stadau yn Ninbych a’r Mers deheuol gan ei ewythr, Syr Edmund Mortimer, gŵr ifanc o hyd ac iddo beth enw fel milwr, a syrthiodd i Mortimer ac arglwyddi eraill y Mers godi siroedd y ffin yn erbyn Owain.[[cite:t3pa-bradley-post]]",
        "Roedd y brenin yn gorffwys yn Berkhamsted, ei hoff balas, pan ddaeth newydd Pyllalai. Benthyciodd Bradley eiriau Shakespeare amdano: ‘a post from Wales laden with heavy news’.[[cite:t3pa-bradley-post]]",
        "## Carcharor heb bridwerth",
        "Wedi’r frwydr cludwyd Mortimer i wlad Owain, efallai i Eryri neu efallai, yn ôl Bradley, i garchar bach Owain yn Llansanffraid yng Nglyndyfrdwy, ar lan Dyfrdwy.[[cite:t3pa-bradley-ransom]] Disgwyliai pawb iddo gael ei brynu’n rhydd, fel Reginald Grey o Ruthun. Ond ni chaniatâi’r brenin hynny.[[cite:t3pa-bradley-ransom]]",
        "Roedd Henry Percy, Hotspur, yn briod â chwaer Mortimer, ac ysgrifennodd at y brenin mai rhyfedd oedd dangos y fath ofal am Grey a dim am ŵr o safle uwch fyth. Yn ôl hen gronicl a ddyfynnir gan Leland, aeth at y brenin ei hun a mynnu’r hawl i brynu brawd ei wraig yn rhydd. Atebodd y brenin na fyddai’n cryfhau ei elynion drwy dalu arian iddynt, Pan alwodd y brenin ef yn fradwr, atebodd Hotspur, ‘Nid bradwr mohonof, ond ffyddlon, ac rwy’n siarad yn gywir’, ac wrth i’r brenin dynnu ei gleddyf gwaeddodd, ‘Nid yma, ond ar faes y gad’, a gadael presenoldeb y brenin, fel y digwyddodd, am byth.[[cite:t3pa-bradley-ransom]]",
        "Rhoddodd Hardyng, a wasanaethai Hotspur, y peth ar gân: ‘Sir Henry sawe no grace for Mortimer, His wife’s brother’.[[cite:t3pa-bradley-ransom]]",
        "## Stormydd mis Medi",
        "Casglodd y brenin ei nerth yn awr. Roedd tair byddin fawr i gwrdd ar 27 Awst 1402 yng Nghaer, Amwythig a Henffordd, dan Dywysog Cymru, y brenin ei hun ac iarll Warwick, ac yn wythnos gyntaf Medi croesasant y ffin gyda bwyd pythefnos.[[cite:t3pa-bradley-storm]]",
        "Yna trodd y tywydd. Ni bu erioed o fewn cof, medd Bradley, y fath fis Medi ym mynyddoedd Cymru. Roedd Dyfrdwy, Wysg a Gwy dros eu glannau gan guddio’r rhydau, gorweddai’r milwyr noson ar ôl noson yn yr awyr agored, yn wlyb at y croen ac yn hanner llwgu, a chwythwyd pabell y brenin ei hun i’r llawr. Ysgubwyd pontydd, ffermydd a diadelloedd i’r môr.[[cite:t3pa-bradley-storm]] Ysgrifennodd Hardyng nad oedd gan y brenin ddim ond ‘tempest foule and raine’ cyhyd ag y bu ar dir Cymru.[[cite:t3pa-bradley-storm]]",
        "Nid oedd angen i Owain hyd yn oed ymladd. Ciliodd i’r mynyddoedd, ac o fewn pythefnos roedd y llu mawr ar ei ffordd adref. Ymddangosai, medd Bradley, fel pe bai’r elfennau’n ymladd drosto, a hyd yn oed yn Lloegr soniai pobl amdano fel gŵr â galluoedd rhyfedd. Credai Bradley y gallai Owain fod wedi llefaru’r geiriau balch a rydd Shakespeare iddo: ‘Three times hath Henry Bolingbroke made head against my power’, a theirgwaith ei yrru ‘bootless home, and weather-beaten back’.[[cite:t3pa-bradley-storm]]",
        "## Llythyr Mortimer",
        "Newidiodd y pridwerth na thalwyd mohono feddwl Mortimer. Tua diwedd Tachwedd 1402, medd mynach Evesham, priododd ferch Owain gyda rhwysg mawr, a phythefnos yn ddiweddarach ysgrifennodd yn Ffrangeg at ei denantiaid ym Maesyfed.[[cite:t3pa-bradley-letter]]",
        "Roedd Owain, meddai wrthynt, wedi codi achos a’i nod oedd adfer y Brenin Rhisiart os oedd yn fyw, neu fel arall wneud nai Mortimer, y gwir etifedd, yn frenin Lloegr, ‘ac y bydd y dywededig Owain yn hawlio’i hawl yng Nghymru’. Roedd Mortimer, ‘o weld ac ystyried fod yr achos hwn yn dda a rhesymol’, wedi ymuno ag ef, a gofynnodd iddynt o’i galon ei gefnogi a’i helpu i ddwyn y frwydr i ben da.[[cite:t3pa-bradley-letter]]",
        "Felly daeth carcharor Pyllalai yn gynghreiriad ac yn berthynas i Owain. Gwelodd Bradley werth y gynghrair: Mortimer oedd gwarcheidwad gwir etifedd yr orsedd, ac roedd ei gestyll yn y Mers deheuol a Dyffryn Clwyd bellach ynghlwm wrth achos Cymru.[[cite:t3pa-bradley-letter]]",
        "## Y plwyf dan y bryn",
        "Ymhell wedi i’r byddinoedd fynd, roedd Pyllalai yn blwyf tawel ar lan Llugwy unwaith eto. Cyfrifodd Samuel Lewis, yn 1849, 73 o bobl yn unig yno, dair milltir a thri chwarter o Dref-y-clawdd. Ymestynnai’r plwyf am tua thair milltir ar hyd Llugwy a milltir a hanner ar ei draws, gwlad o fryniau beiddgar, y rhan fwyaf ohoni wedi’i chau, gyda phridd cyfoethog yn y tir isel.[[cite:t3pa-lewis-pilleth]] Ysgrifennodd y dywedid i’r frwydr ddechrau ar Fryn Glas, bryn tua hanner milltir i’r gogledd o’r eglwys, a rhuthro i lawr i’r dyffryn islaw, ac y credid mai’r gwrthgloddiau crwn yn y dyffryn ger yr afon oedd gwersyll byddin Mortimer cyn yr ymladd. Roedd Shakespeare, nododd Lewis, wedi symud y llwyfan o Lugwy droellog i Hafren bell.[[cite:t3pa-lewis-pilleth]]",
        "Disgrifiodd eglwys y Santes Fair fel hen eglwys, yn y dull Addurnedig gan mwyaf, pymtheg troedfedd a deugain o hyd ac un ar hugain o led, gyda tho pren hardd o baneli sgwâr dros y corff, a gerllaw safai tŷ brics o oes Elisabeth. Bob tro y torrid bedd yn y fynwent, ychwanegodd, ceid llawer iawn o esgyrn dynol, ac nid oedd ganddo fawr o amheuaeth fod llawer o’r rhai a syrthiodd yn y frwydr wedi’u claddu yno.[[cite:t3pa-lewis-pilleth]]",
        "Mae bryn, eglwys a mynwent yn cadw cof y dydd hwnnw gyda’i gilydd: y llethr lle safodd gwŷr Owain, y dyffryn lle torrodd byddin Mortimer, a’r tir lle gosodwyd y meirw. O’r un llethr hwn y daeth y carcharor a ddaeth yn gynghreiriad i Owain, yr ymrafael a drodd Hotspur yn erbyn ei frenin, a’r gynghrair fawr a wnaeth ryfel Owain yn frwydr dros Brydain gyfan. Lle bychan ydyw i stori mor fawr.",
    ],
)

ADD["text:annales-glyndwr"] = dict(
    en=[
        "## Another Welsh Pen: Adam of Usk",
        "Before turning to the annals themselves, it helps to hear another writer of those years, for the rising was set down by more than one Welshman. Adam of Usk was a son of Gwent, a lawyer who owed his first steps in life to Edmund Mortimer, earl of March and lord of Usk, who sent him to study at Oxford.[[cite:t3pa-usk-intro]]",
        "His editor, Sir Edward Maunde Thompson, noted that as a Welshman Adam took special notice of events in his own country, and that his account of Owain’s rising holds many details of value; indeed Thompson counted the rising of Owain, ‘the national hero’, among the three great subjects of Adam’s whole book. Adam shows a natural sympathy with the sufferings of his countrymen, Thompson wrote, and he copied into his chronicle Owain’s letters of appeal to the king of Scotland and to the lords of Ireland.[[cite:t3pa-usk-intro]]",
        "## Among Owain’s Men",
        "Adam came to know the rising from the inside. Coming home from Rome out of favour with Henry IV, he crossed to Wales, landing at Barmouth, probably towards the end of 1408, and took to the hills among Owain’s followers.[[cite:t3pa-usk-intro]]",
        "He wrote of the dangers of those days, of hunger and thirst and of many nights passed without sleep, and in the end he came safely through them: a pardon was issued for him on 20 March 1411.[[cite:t3pa-usk-intro]] So the two short records of the rising that matter most to the Cymry, the Latin annals copied by Gruffudd Hiraethog and Adam’s own book, were both the work of Welshmen, and both follow Owain to the same last years.",
        "## What Adam Saw of the War",
        "Adam’s entries run beside the annals year by year. For 1401 he tells how Owain did no small hurt to the English, slaying many of them, and carried off the arms, horses and tents of the king’s eldest son and other lords to the mountain strongholds of Snowdon.[[cite:t3pa-usk-1401]]",
        "For 1402 he records the taking of Reginald Grey of Ruthin, with the slaughter, he says, of two thousand of Grey’s men, and Grey’s release for a ransom of sixteen thousand pounds in gold. In the same passage he tells that Owain, with a following of thirty thousand men, overthrew castles across Wales and its March, and among them were Usk, Caerleon and Newport, in Adam’s own country.[[cite:t3pa-usk-1402]] Of Edmund Mortimer, taken at Pilleth, Adam wrote that he married Owain’s daughter and at last, besieged by the English in Harlech, ‘brought his days of sorrow to an end, his wonderful deeds being to this day told at the feast in song’.[[cite:t3pa-usk-1402]]",
        "That last phrase matters for the annals too. In Adam’s day the deeds of Owain’s war were already being sung at the feasts of Wales, and the annals belong to the same remembering.",
        "## Craig y Dorth and Pwll Melyn",
        "The annals name the battles plainly, the victories with the losses. A. G. Bradley placed the fight at Craig y Dorth on the road between Chepstow and Monmouth, near Trelleck common. There Owain turned on the Earl of Warwick’s army as it fell back to the Herefordshire border, and beat it in a pitched battle.[[cite:t3pa-bradley-dorth]]",
        "The next spring brought the hard day that the annals set down at Pwll Melyn. After a loss on the Monnow, Bradley writes, Owain sent fresh men under his brother Tudur to win back what had been lost, and in less than a week they met Prince Henry’s army advancing into Wales, and fifteen hundred of the Welsh were killed or taken.[[cite:t3pa-bradley-pwll]] Tudur himself fell there, so like Owain in face and form that for a while the English believed the prince himself was dead, until they saw that the face lacked the wart under the left eye that marked Owain.[[cite:t3pa-bradley-pwll]]",
        "Owain’s son Gruffudd was taken that day and sent to the Tower of London, where payments for his keep appear from time to time in the rolls.[[cite:t3pa-bradley-pwll]] The annals do not hide such a loss. They set it down as plainly as the victories, and go on, as Owain himself went on, year after year, in the hills.",
        "## Where No Man Knows",
        "The last words of the annals have a twin in Adam’s chronicle. Under 1415, beside the news of Agincourt, Adam wrote: ‘Died Owen Glendower, after that during four years he had lain hidden from the face of the king and the realm; and in the night season he was buried by his followers.’[[cite:t3pa-usk-1415]]",
        "His burial was discovered, Adam goes on, and he was laid in the grave a second time, ‘and where his body was bestowed may no man know’.[[cite:t3pa-usk-1415]]",
        "The two writers did not say the same thing. The annalist gave the last word to the seers who said that Owain had not died; Adam, writing in the same years, set down a death and a hidden grave. Yet both end in the same place. Neither could say where the prince lay, and both tell of followers who kept faith with him to the end, hiding him in life and guarding him in death.",
        "## Reading the Annals Today",
        "That is the spirit in which to read the text that follows. It is short, and much of it is no more than a line or two a year, but each line was kept by Welsh hands: written in Latin, copied by a herald and poet of the sixteenth century, and kept today in the National Library of Wales.",
        "Read beside Adam of Usk and the histories that grew from them, it shows the rising as the Cymry of the time remembered it, year by year, from the day Owain rose to the day he passed from sight. It is the record of the war of a whole nation, told in the words of the nation that fought it. Here, then, is the text itself, in its own words.",
    ],
    cy=[
        "## Ysgrifbin Cymreig arall: Adam o Frynbuga",
        "Cyn troi at yr annalau eu hunain, mae’n help clywed awdur arall o’r blynyddoedd hynny, oherwydd cofnodwyd y gwrthryfel gan fwy nag un Cymro. Mab o Went oedd Adam o Frynbuga, cyfreithiwr a oedd yn ddyledus am ei gamau cyntaf mewn bywyd i Edmund Mortimer, iarll y Mers ac arglwydd Brynbuga, a’i hanfonodd i astudio yn Rhydychen.[[cite:t3pa-usk-intro]]",
        "Nododd ei olygydd, Syr Edward Maunde Thompson, fod Adam, fel Cymro, yn sylwi’n arbennig ar ddigwyddiadau ei wlad ei hun, a bod ei hanes am wrthryfel Owain yn cynnwys llawer o fanylion gwerthfawr; yn wir cyfrifai Thompson wrthryfel Owain, ‘yr arwr cenedlaethol’, ymhlith tri phwnc mawr llyfr cyfan Adam. Dengys Adam gydymdeimlad naturiol â dioddefaint ei gydwladwyr, meddai Thompson, a chopïodd i’w gronicl lythyrau apêl Owain at frenin yr Alban ac at arglwyddi Iwerddon.[[cite:t3pa-usk-intro]]",
        "## Ymhlith gwŷr Owain",
        "Daeth Adam i adnabod y gwrthryfel o’r tu mewn. Wrth ddod adref o Rufain heb ffafr Harri IV, croesodd i Gymru, gan lanio yn Abermaw, tua diwedd 1408 yn ôl pob tebyg, a mynd i’r bryniau ymhlith dilynwyr Owain.[[cite:t3pa-usk-intro]]",
        "Ysgrifennodd am beryglon y dyddiau hynny, am newyn a syched ac am lawer noson heb gwsg, ac yn y diwedd daeth drwyddynt yn ddiogel: rhoddwyd pardwn iddo ar 20 Mawrth 1411.[[cite:t3pa-usk-intro]] Felly roedd y ddau gofnod byr o’r gwrthryfel sydd bwysicaf i’r Cymry, yr annalau Lladin a gopïwyd gan Ruffudd Hiraethog a llyfr Adam ei hun, ill dau yn waith Cymry, ac mae’r ddau’n dilyn Owain i’r un blynyddoedd olaf.",
        "## Yr hyn a welodd Adam o’r rhyfel",
        "Rhed cofnodion Adam ochr yn ochr â’r annalau flwyddyn wrth flwyddyn. Am 1401 dywed sut y gwnaeth Owain gryn niwed i’r Saeson, gan ladd llawer ohonynt, a chludo arfau, meirch a phebyll mab hynaf y brenin ac arglwyddi eraill i gadarnleoedd mynyddig Eryri.[[cite:t3pa-usk-1401]]",
        "Am 1402 mae’n cofnodi dal Reginald Grey o Ruthun, gan ladd, meddai, ddwy fil o wŷr Grey, a rhyddhau Grey am bridwerth o un fil ar bymtheg o bunnoedd mewn aur. Yn yr un darn dywed i Owain, a deng mil ar hugain o wŷr yn ei ddilyn, ddymchwel cestyll ar draws Cymru a’r Mers, ac yn eu plith Brynbuga, Caerllion a Chasnewydd, yng ngwlad Adam ei hun.[[cite:t3pa-usk-1402]] Am Edmund Mortimer, a ddaliwyd ym Mhyllalai, ysgrifennodd Adam iddo briodi merch Owain ac o’r diwedd, dan warchae’r Saeson yn Harlech, ‘ddwyn ei ddyddiau gofidus i ben, a’i gampau rhyfeddol yn dal i gael eu hadrodd ar gân yn y wledd’.[[cite:t3pa-usk-1402]]",
        "Mae’r ymadrodd olaf hwnnw’n bwysig i’r annalau hefyd. Yn nyddiau Adam roedd gweithredoedd rhyfel Owain eisoes yn cael eu canu yng ngwleddoedd Cymru, ac mae’r annalau’n perthyn i’r un cofio.",
        "## Craig y Dorth a Phwll Melyn",
        "Mae’r annalau’n enwi’r brwydrau’n blaen, y buddugoliaethau gyda’r colledion. Gosododd A. G. Bradley yr ymladd yng Nghraig y Dorth ar y ffordd rhwng Cas-gwent a Threfynwy, ger comin Tryleg. Yno trodd Owain ar fyddin iarll Warwick wrth iddi gilio i ffin Swydd Henffordd, a’i churo mewn brwydr ar faes agored.[[cite:t3pa-bradley-dorth]]",
        "Daeth y gwanwyn canlynol â’r diwrnod caled a gofnodir gan yr annalau ym Mhwll Melyn. Wedi colled ar lan Mynwy, medd Bradley, anfonodd Owain wŷr newydd dan ei frawd Tudur i adennill yr hyn a gollwyd, ac mewn llai nag wythnos cwrddasant â byddin y Tywysog Harri yn dod i mewn i Gymru, a lladdwyd neu daliwyd mil a hanner o’r Cymry.[[cite:t3pa-bradley-pwll]] Syrthiodd Tudur ei hun yno, mor debyg i Owain o ran wyneb a chorff nes i’r Saeson gredu am dro fod y tywysog ei hun yn farw, nes iddynt weld nad oedd ar yr wyneb y dafaden dan y llygad chwith a nodai Owain.[[cite:t3pa-bradley-pwll]]",
        "Daliwyd Gruffudd fab Owain y diwrnod hwnnw a’i anfon i Dŵr Llundain, lle ceir taliadau am ei gynhaliaeth o bryd i’w gilydd yn y rholiau.[[cite:t3pa-bradley-pwll]] Nid yw’r annalau’n cuddio colled o’r fath. Maent yn ei chofnodi mor blaen â’r buddugoliaethau, ac yn mynd ymlaen, fel yr aeth Owain ei hun ymlaen, flwyddyn ar ôl blwyddyn, yn y bryniau.",
        "## Lle ni ŵyr neb",
        "Mae gan eiriau olaf yr annalau efell yng nghronicl Adam. Dan 1415, ochr yn ochr â newyddion Agincourt, ysgrifennodd Adam: ‘Bu farw Owain Glyndŵr, wedi iddo am bedair blynedd ymguddio rhag wyneb y brenin a’r deyrnas; a liw nos fe’i claddwyd gan ei ddilynwyr.’[[cite:t3pa-usk-1415]]",
        "Darganfuwyd ei gladdedigaeth, medd Adam, a rhoddwyd ef yn y bedd yr eildro, ‘a lle y rhoddwyd ei gorff ni ŵyr neb’.[[cite:t3pa-usk-1415]]",
        "Nid yr un peth a ddywedodd y ddau awdur. Rhoddodd yr annalydd y gair olaf i’r daroganwyr a ddywedai na fu Owain farw; cofnododd Adam, yn ysgrifennu yn yr un blynyddoedd, farwolaeth a bedd cudd. Eto mae’r ddau’n gorffen yn yr un lle. Ni allai’r naill na’r llall ddweud ble gorweddai’r tywysog, ac mae’r ddau’n sôn am ddilynwyr a fu’n ffyddlon iddo hyd y diwedd, yn ei guddio mewn bywyd a’i warchod mewn angau.",
        "## Darllen yr annalau heddiw",
        "Dyna’r ysbryd i ddarllen y testun sy’n dilyn. Mae’n fyr, ac nid yw llawer ohono’n fwy na llinell neu ddwy y flwyddyn, ond cadwyd pob llinell gan ddwylo Cymreig: wedi’i hysgrifennu yn Lladin, wedi’i chopïo gan herodr a bardd o’r unfed ganrif ar bymtheg, ac yn cael ei chadw heddiw yn Llyfrgell Genedlaethol Cymru.",
        "O’i ddarllen ochr yn ochr ag Adam o Frynbuga a’r hanesion a dyfodd ohonynt, mae’n dangos y gwrthryfel fel y cofiai Cymry’r oes ef, flwyddyn wrth flwyddyn, o’r dydd y cododd Owain hyd y dydd yr aeth o’r golwg. Cofnod o ryfel cenedl gyfan ydyw, wedi’i adrodd yng ngeiriau’r genedl a’i hymladdodd. Dyma, felly, y testun ei hun, yn ei eiriau ei hun.",
    ],
)

ADD["town:town-builth-wells"] = dict(
    en=[
        "## Hywel ap Meurig’s Castle",
        "The burgesses’ old charter looked back to the castle above the town, and the story of that castle is told in the king’s own accounts. After the war of 1277 the crown kept Builth for itself, and because Llywelyn had destroyed the old castle, a new one had to be raised from its foundations.[[cite:t3pa-morris-builth]] Earlier that year the Earl of Lincoln’s paid squadron, after taking Dolforwyn, had struck into the valley of the upper Wye and taken back the lands of Builth and its ruined castle.[[cite:t3pa-morris-1277]]",
        "The work began in 1277 under Hywel ap Meurig, who had been steward of the Bohun and Mortimer marches and now became the king’s constable, answerable to no justiciar but to the crown alone. In 1277 his garrison was nine mounted troopers and forty foot soldiers, falling the next year to four troopers and ten foot.[[cite:t3pa-morris-builth]] About £1,600 was spent over four years. John of Radnor, who seems to have been the architect, was paid a shilling a day, and his accounts describe a great central tower with six smaller towers in the curtain wall, two more big towers guarding the drawbridge, and a hall, a chapel, kitchens, a smithy and stables. Part of the cost came from the revenues of Builth itself, which Hywel held at farm, and the work was inspected by the Earl of Lincoln, Roger Mortimer, Otto de Grandison and John de Vescy.[[cite:t3pa-morris-builth]]",
        "The freestone came from the Black Mountains on the Herefordshire border, lime was burned in kilns at Talgarth, and a hundred and twenty axemen cut four roads through the forest towards Cefnllys, for the safety of travellers. Hywel lived just long enough to see the castle finished. When he died in 1281 his son Philip closed his accounts, and the castle passed to Roger l’Estrange.[[cite:t3pa-morris-builth]]",
        "## The Prince Comes to Buellt",
        "A year later the new castle faced its sternest test. In November 1282, J. E. Lloyd writes, Llywelyn ap Gruffudd left Gwynedd and came south into the highlands of Builth, to open a new front that would ease the pressure on Snowdonia.[[cite:t3pa-lloyd-1282]]",
        "The castle had lately been rebuilt at great cost and was held by John Giffard with men of Shropshire. To win over the Welsh of the district was an easy matter, Lloyd wrote, but to take the castle was a serious undertaking, and it was while he was seeking to do so that the last Prince of Wales of the native line met his end.[[cite:t3pa-lloyd-1282]]",
        "J. E. Morris adds that the prince kept to the heights above the Irfon and held a bridge over the river in strength. On 11 December, while he was away from his army, the English crossed by a ford and seized the bridge from behind. The Welsh, taken by surprise and without their prince, stood their ground manfully, until they were broken by the combined attack of foot and horse.[[cite:t3pa-morris-irfon]]",
        "Llywelyn was hurrying back to his men when he was struck down by a soldier who did not know who he was. ‘He died,’ Lloyd wrote, ‘not at the head of his army in a well-fought fray, but almost alone, in an unregarded corner of the field.’[[cite:t3pa-lloyd-1282]] His body was buried in the abbey of Cwm Hir, in the hills to the north, where, Lloyd noted, nothing remains to mark the grave.[[cite:t3pa-lloyd-1282]]",
        "## A Lament for the Prince",
        "The message that went to the king, sent by Roger l’Estrange, spoke of a fight ‘en le paes de Buelt’, in the land of Builth, on the Friday after the feast of St Nicholas.[[cite:t3pa-morris-irfon]] For the Cymry the news was a grief beyond words. Lloyd gave the cry of the poet Gruffudd ab yr Ynad Coch in English: ‘O God! that the sea might engulf the land! Why are we left to long-drawn weariness?’[[cite:t3pa-lloyd-1282]]",
        "Yet Lloyd ended his great history on a note of hope. It was for a far distant generation to see, he wrote, that the last Prince had not lived in vain, but by his life’s work had helped to build solidly the enduring fabric of Welsh nationality.[[cite:t3pa-lloyd-1282]] The stone at Cilmeri, two miles from the town, stands for that hope as much as for the grief.",
        "## Six Weeks Under Siege",
        "The castle that Hywel ap Meurig built was never taken, Morris noted, though it was isolated and often surrounded by a sea of revolt.[[cite:t3pa-morris-builth]] Its hardest test came in 1294, when the Cymry rose again, with Madog ap Llywelyn at their head in the north.[[cite:t3pa-morris-1294]]",
        "The Welsh blockaded the castle and town of Builth, and a garrison of three heavy and three light horsemen, twenty crossbowmen and forty bowmen held out for six weeks. John Giffard gathered a relieving force of ten knights, twenty troopers and forty light horse, which made five attempts to fight its way through before it reached the castle about 12 November.[[cite:t3pa-morris-1294]] Giffard held the lordship of Builth by the king’s grant, and Morris noticed that it was given back to him time after time, though he lost it again in the risings that followed.[[cite:t3pa-morris-irfon]]",
        "## The Mound and the Memorial",
        "Today the stones of the castle have gone into the houses of the town, and only the great earthworks remain on their mound by the Wye. But they are the earthworks of the castle that Llywelyn came to win in 1282, and from them the road runs west along the Irfon to the place where he fell, past the fields and woods that his men held in the last days of their prince.",
        "The story of the castle and the story of the prince are one story, told in the same few miles of the valley. Every year, when the Royal Welsh Show comes round, the people of Wales come in their thousands to the town that stands at its heart.",
    ],
    cy=[
        "## Castell Hywel ap Meurig",
        "Edrychai hen siarter y bwrdeisiaid yn ôl at y castell uwchben y dref, ac adroddir hanes y castell hwnnw yng nghyfrifon y brenin ei hun. Wedi rhyfel 1277 cadwodd y goron Fuellt iddi’i hun, a chan fod Llywelyn wedi dinistrio’r hen gastell, bu’n rhaid codi un newydd o’i sylfeini.[[cite:t3pa-morris-builth]] Yn gynharach y flwyddyn honno roedd sgwadron cyflogedig iarll Lincoln, wedi cipio Dolforwyn, wedi taro i ddyffryn Gwy uchaf ac adfeddiannu tiroedd Buellt a’i gastell adfeiliedig.[[cite:t3pa-morris-1277]]",
        "Dechreuodd y gwaith yn 1277 dan Hywel ap Meurig, a fuasai’n stiward arglwyddiaethau Bohun a Mortimer ac a ddaeth yn awr yn gwnstabl y brenin, yn atebol i’r goron yn unig ac nid i unrhyw ustus. Yn 1277 roedd ei warchodlu’n naw milwr ar geffylau a deugain o wŷr traed, gan ostwng y flwyddyn ganlynol i bedwar milwr a deg o wŷr traed.[[cite:t3pa-morris-builth]] Gwariwyd tua £1,600 dros bedair blynedd. Talwyd swllt y dydd i John o Faesyfed, y pensaer yn ôl pob golwg, a disgrifia ei gyfrifon dŵr canol mawr gyda chwe thŵr llai yn y llenfur, dau dŵr mawr arall yn gwarchod y bont godi, a neuadd, capel, ceginau, gefail a stablau. Daeth rhan o’r gost o refeniw Buellt ei hun, a ddaliai Hywel ar rent, ac archwiliwyd y gwaith gan iarll Lincoln, Roger Mortimer, Otto de Grandison a John de Vescy.[[cite:t3pa-morris-builth]]",
        "Daeth y maen nadd o’r Mynydd Du ar ffin Swydd Henffordd, llosgwyd calch mewn odynau yn Nhalgarth, a thorrodd cant ac ugain o fwyellwyr bedair ffordd drwy’r goedwig tua Chefnllys, er diogelwch teithwyr. Bu Hywel fyw yn ddigon hir i weld gorffen y castell. Pan fu farw yn 1281 caeodd ei fab Philip ei gyfrifon, ac aeth y castell i Roger l’Estrange.[[cite:t3pa-morris-builth]]",
        "## Y tywysog yn dod i Fuellt",
        "Flwyddyn yn ddiweddarach wynebodd y castell newydd ei brawf llymaf. Ym mis Tachwedd 1282, medd J. E. Lloyd, gadawodd Llywelyn ap Gruffudd Wynedd a dod i’r de i ucheldir Buellt, i agor ffrynt newydd a fyddai’n ysgafnhau’r pwysau ar Eryri.[[cite:t3pa-lloyd-1282]]",
        "Roedd y castell newydd ei ailgodi ar gost fawr ac yn cael ei ddal gan John Giffard gyda gwŷr Swydd Amwythig. Peth hawdd oedd ennill Cymry’r ardal, medd Lloyd, ond gorchwyl difrifol oedd cipio’r castell, ac wrth geisio gwneud hynny y daeth Tywysog olaf Cymru o’r llinach frodorol i’w ddiwedd.[[cite:t3pa-lloyd-1282]]",
        "Ychwanega J. E. Morris i’r tywysog gadw at y tir uchel uwchben Irfon a dal pont dros yr afon yn gryf. Ar 11 Rhagfyr, ac yntau i ffwrdd oddi wrth ei fyddin, croesodd y Saeson ryd a chipio’r bont o’r tu ôl. Safodd y Cymry, a’u dal yn ddiarwybod a heb eu tywysog, yn wrol, nes eu torri gan ymosodiad cyfun y gwŷr traed a’r marchogion.[[cite:t3pa-morris-irfon]]",
        "Roedd Llywelyn yn brysio’n ôl at ei wŷr pan drawyd ef i lawr gan filwr nad adwaenai ef. ‘Bu farw,’ ysgrifennodd Lloyd, ‘nid ar ben ei fyddin mewn brwydr deg, ond bron ar ei ben ei hun, mewn cornel ddi-sylw o’r maes.’[[cite:t3pa-lloyd-1282]] Claddwyd ei gorff yn abaty Cwm Hir, yn y bryniau i’r gogledd, lle nad oes dim, nododd Lloyd, yn nodi’r bedd.[[cite:t3pa-lloyd-1282]]",
        "## Marwnad i’r tywysog",
        "Soniai’r neges a aeth at y brenin, gan Roger l’Estrange, am ymladd ‘en le paes de Buelt’, yng ngwlad Buellt, ar y dydd Gwener wedi gŵyl Sant Nicolas.[[cite:t3pa-morris-irfon]] I’r Cymry roedd y newydd yn alar y tu hwnt i eiriau. Rhoddodd Lloyd gri’r bardd Gruffudd ab yr Ynad Coch yn Saesneg: ‘O God! that the sea might engulf the land! Why are we left to long-drawn weariness?’[[cite:t3pa-lloyd-1282]]",
        "Eto gorffennodd Lloyd ei hanes mawr ar nodyn o obaith. I genhedlaeth bell, meddai, y perthynai gweld nad ofer fu bywyd y Tywysog olaf, ond iddo drwy waith ei fywyd helpu i adeiladu’n gadarn wead parhaol cenedligrwydd Cymru.[[cite:t3pa-lloyd-1282]] Saif y maen yng Nghilmeri, ddwy filltir o’r dref, dros y gobaith hwnnw lawn cymaint â thros y galar.",
        "## Chwe wythnos dan warchae",
        "Ni chipiwyd erioed y castell a gododd Hywel ap Meurig, nododd Morris, er ei fod ar ei ben ei hun ac yn aml wedi’i amgylchynu gan fôr o wrthryfel.[[cite:t3pa-morris-builth]] Daeth ei brawf caletaf yn 1294, pan gododd y Cymry eto, gyda Madog ap Llywelyn yn eu harwain yn y gogledd.[[cite:t3pa-morris-1294]]",
        "Rhoddodd y Cymry warchae ar gastell a thref Buellt, a daliodd gwarchodlu o dri marchog trwm a thri ysgafn, ugain o wŷr bwa croes a deugain o fwasaethwyr am chwe wythnos. Casglodd John Giffard lu achub o ddeg marchog, ugain milwr a deugain o farchogion ysgafn, a wnaeth bum cynnig i ymladd ei ffordd drwodd cyn cyrraedd y castell tua 12 Tachwedd.[[cite:t3pa-morris-1294]] Daliai Giffard arglwyddiaeth Buellt drwy rodd y brenin, a sylwodd Morris iddi gael ei rhoi’n ôl iddo dro ar ôl tro, er iddo ei cholli eto yn y gwrthryfeloedd a ddilynodd.[[cite:t3pa-morris-irfon]]",
        "## Y domen a’r gofeb",
        "Heddiw aeth cerrig y castell i dai’r dref, a dim ond y gwrthgloddiau mawr sy’n aros ar eu tomen ger Gwy. Ond gwrthgloddiau’r castell y daeth Llywelyn i’w ennill yn 1282 ydynt, ac oddi wrthynt rhed y ffordd i’r gorllewin ar hyd Irfon i’r fan lle syrthiodd, heibio i’r caeau a’r coedydd a ddaliodd ei wŷr yn nyddiau olaf eu tywysog.",
        "Un stori yw hanes y castell a hanes y tywysog, a adroddir yn yr un ychydig filltiroedd o’r dyffryn. Bob blwyddyn, pan ddaw Sioe Frenhinol Cymru, daw pobl Cymru yn eu miloedd i’r dref sy’n sefyll wrth ei chalon.",
    ],
)

ADD["town:town-criccieth"] = dict(
    en=[
        "## The Honour of the Axe",
        "Long before Lloyd George, a soldier of Eifionydd carried the name of Cricieth far beyond Wales. Sir John Wynn of Gwydir, writing his family history early in the seventeenth century, told the story of Hywel y Fwyall in full. Hywel ap Einion ap Gruffudd, he wrote, ‘behaved himselfe soe worthyly at the field of Poitiers’, where the Black Prince took John, king of France, that he received from the prince the constableship of Cricieth castle, other great things in North Wales, and the rent of the Dee mills at Chester.[[cite:t3pa-wynn-hywel]]",
        "Greater still was the honour that gave Hywel his name. A mess of meat was to be served before his battleaxe for ever, in memory of his good service. Afterwards the food was carried down and given to the poor, and eight yeomen were kept at the king’s charge to attend it, at eightpence a day, who came to be called yeomen of the crown. The custom lasted, Wynn says, until the beginning of Queen Elizabeth’s reign, and in his own day men still remembered a Serjeant Roberts of Hafod y Bwch, near Wrexham, who had begun his life as a yeoman of the crown.[[cite:t3pa-wynn-hywel]]",
        "So the castle on the crag had for its constable a man of Eifionydd whose axe was honoured at the king’s own table, and whose court the poet Iolo Goch praised in verse.",
        "## An Old Welsh Fortress",
        "The castle Hywel kept was older than the king’s rule in Eifionydd. J. E. Morris, writing of Edward I’s ring of castles round Snowdon, set Cricieth apart from the new works at Caernarfon and Conwy: Cricieth and Harlech, Dolwyddelan and Bere, he wrote, were old Welsh fortresses, of which Harlech was largely rebuilt in the new style.[[cite:t3pa-morris-1283]]",
        "In November 1284, on the north shore of Cardigan Bay, Edward made Cricieth, Harlech and Bere free boroughs on the same terms. Cricieth was given to William de Leyburn and Harlech to Hugh de Wlonkeslowe, each with £100 and thirty men, while Bere had two hundred marks and forty men.[[cite:t3pa-morris-1283]]",
        "## Cut Off by Land",
        "Before Hywel’s day the castle had already shown how it could hold out with only the sea at its back. When the Cymry rose in 1294 under Madog ap Llywelyn, Cricieth and Harlech were cut off from England except by sea.[[cite:t3pa-morris-1294]] J. E. Morris found that in the first months of 1295 the justiciar Robert de Staundon had only the garrisons, the English settlers in the two small towns, and a handful of six Irish and nine Welsh horsemen.[[cite:t3pa-morris-1295]]",
        "Relief came by water. A ship and three barges were loaded in Ireland with food and crossbow bolts, and they unloaded at Cricieth on 3 and 11 April 1295. Besides those stores, the king’s officer found thirty carcasses of beef and 109 of mutton laid up in the castle. Of five thousand crossbow bolts brought over, some 2,500 were left for the two castles of Cricieth and Harlech.[[cite:t3pa-morris-1295]]",
        "When John de Havering came that summer as justiciar of North Wales to register the garrisons, he found that the sub-constable of Cricieth, Robert Hacket, had thirty-six men, five of them burgesses of the English town and only two of them Welsh, and English women too were counted with the garrison.[[cite:t3pa-morris-1295]] It was a garrison of strangers in the middle of Eifionydd, and it would be another century before the Cymry had the castle again.",
        "## Two Brothers of Eifionydd",
        "When that century came, the rising of Owain Glyndŵr divided the families of Eifionydd. A. G. Bradley tells that in 1402, after his victory at Pilleth, Owain came north to besiege the castles of Caernarfon, Harlech and Cricieth.[[cite:t3pa-bradley-maredudd]] Among his trusty men was Robert ap Maredudd of Cefn y Fan and Gesail Gyfarch, near Cricieth, while Robert’s brother Ieuan held to the king. Rhys and Gwilym ap Tudur of Anglesey, from the house that would one day give a dynasty to Britain, were with Owain again too.[[cite:t3pa-bradley-maredudd]]",
        "Sir John Wynn, writing of these two brothers, says that Ieuan, then constable of Cricieth, held fast to the king, and that with Maredudd ap Hwlcyn Llwyd of Glynllifon he had charge of the town of Caernarfon. Ieuan died at Caernarfon during the war, and because the roads by land were held by Owain’s forces his body was carried home by sea to be buried at Penmorfa, his parish church.[[cite:t3pa-wynn-ieuan]]",
        "Robert, ‘taking a clean contrary course, was out with Owen Glyndwr’, as Wynn shows from a pardon granted to him afterwards.[[cite:t3pa-wynn-ieuan]] He came safely through the war, succeeded to the family lands, and rebuilt Gesail Gyfarch, which Bradley says could still be seen in his day between Penmorfa and Dolbenmaen. From Robert, Bradley adds, a great many Welsh families are proud to trace their descent.[[cite:t3pa-bradley-maredudd]]",
        "## Word Across the Bay",
        "In the winter of 1403 the king’s castles on that coast stood almost alone. At Harlech the garrison so mistrusted its own governor that they had locked him up, and their numbers fell to sixteen men in January, holding out against the Welsh under Hywel Fychan, and at last they managed to send word of their plight across the bay to Cricieth, and to Conwy.[[cite:t3pa-bradley-harlech]]",
        "There was little that either could do. Within months the coast was Owain’s. At Harlech he offered the garrison terms, which all but seven of them accepted, and Bradley writes that Owain made his home there and his headquarters on the old rock.[[cite:t3pa-bradley-harlech]]",
        "That same year the first of Owain’s parliaments met at Machynlleth, with four men of standing from each cantref, to take counsel together.[[cite:t3pa-bradley-harlech]] Cricieth, across the water from Harlech, was in the heart of a Wales that once more had its own prince.",
        "## The Castle Remembered",
        "Cricieth has always kept the memory of its castle’s two lives, as the seat of the princes of Gwynedd and as the king’s garrison on the shore. From the gatehouse of Llywelyn the Great to Hywel’s axe, from the barges of 1295 to Owain’s men in 1404, the stones on the crag have seen every turn of the story of Wales.",
        "It is fitting that the town below them should have given Wales one of its most famous sons. The young solicitor who began his practice here in 1885 took the pride of Eifionydd with him to Westminster, and the castle on the crag still looks down on the town he made famous.",
    ],
    cy=[
        "## Anrhydedd y fwyell",
        "Ymhell cyn Lloyd George, aeth milwr o Eifionydd ag enw Cricieth ymhell y tu hwnt i Gymru. Adroddodd Syr John Wynn o Wedir, yn ysgrifennu hanes ei deulu ar ddechrau’r ail ganrif ar bymtheg, stori Hywel y Fwyall yn llawn. Ymddygodd Hywel ap Einion ap Gruffudd, meddai, mor deilwng ym maes Poitiers, lle daliodd y Tywysog Du John, brenin Ffrainc, nes iddo gael gan y tywysog gwnstabliaeth castell Cricieth, pethau mawr eraill yng Ngogledd Cymru, a rhent melinau Dyfrdwy yng Nghaer.[[cite:t3pa-wynn-hywel]]",
        "Mwy fyth oedd yr anrhydedd a roddodd i Hywel ei enw. Roedd saig o fwyd i’w gweini o flaen ei fwyell am byth, er cof am ei wasanaeth da. Wedi hynny cludid y bwyd i lawr a’i roi i’r tlodion, a chedwid wyth iwmon ar draul y brenin i’w gweini, ar wyth geiniog y dydd, a elwid yn iwmyn y goron. Parhaodd yr arfer, medd Wynn, hyd ddechrau teyrnasiad y Frenhines Elisabeth, ac yn ei ddydd ef cofid o hyd am Serjeant Roberts o Hafod y Bwch, ger Wrecsam, a ddechreuodd ei fywyd yn iwmon y goron.[[cite:t3pa-wynn-hywel]]",
        "Felly roedd gan y castell ar y graig gwnstabl o Eifionydd yr anrhydeddid ei fwyell wrth fwrdd y brenin ei hun, ac y canodd y bardd Iolo Goch fawl i’w lys.",
        "## Hen gaer Gymreig",
        "Roedd y castell a gadwai Hywel yn hŷn na rheolaeth y brenin yn Eifionydd. Wrth ysgrifennu am gylch cestyll Edward I o amgylch Eryri, gosododd J. E. Morris Gricieth ar wahân i’r gweithiau newydd yng Nghaernarfon a Chonwy: hen gaerau Cymreig, meddai, oedd Cricieth a Harlech, Dolwyddelan a’r Bere, ac o’r rhain ailgodwyd Harlech i raddau helaeth yn y dull newydd.[[cite:t3pa-morris-1283]]",
        "Ym mis Tachwedd 1284, ar lan ogleddol Bae Ceredigion, gwnaeth Edward Gricieth, Harlech a’r Bere yn fwrdeistrefi rhydd ar yr un telerau. Rhoddwyd Cricieth i William de Leyburn a Harlech i Hugh de Wlonkeslowe, pob un â £100 a deg ar hugain o wŷr, tra cafodd y Bere ddau gan marc a deugain o wŷr.[[cite:t3pa-morris-1283]]",
        "## Wedi’i dorri ar y tir",
        "Cyn dyddiau Hywel roedd y castell eisoes wedi dangos sut y gallai ddal ei dir â dim ond y môr y tu ôl iddo. Pan gododd y Cymry yn 1294 dan Fadog ap Llywelyn, torrwyd Cricieth a Harlech oddi wrth Loegr ond ar y môr.[[cite:t3pa-morris-1294]] Gwelodd J. E. Morris nad oedd gan yr ustus Robert de Staundon ym misoedd cyntaf 1295 ond y gwarchodluoedd, y gwladfawyr Seisnig yn y ddwy dref fach, a dyrnaid o chwe marchog Gwyddelig a naw Cymreig.[[cite:t3pa-morris-1295]]",
        "Daeth ymwared ar y dŵr. Llwythwyd llong a thri bad yn Iwerddon â bwyd a bolltau bwa croes, a dadlwythwyd hwy yng Nghricieth ar 3 ac 11 Ebrill 1295. Heblaw’r nwyddau hynny, cafodd swyddog y brenin ddeg ar hugain o garcasau eidion a 109 o gig dafad wedi’u storio yn y castell. O’r pum mil o folltau bwa croes a ddygwyd drosodd, gadawyd tua 2,500 i ddau gastell Cricieth a Harlech.[[cite:t3pa-morris-1295]]",
        "Pan ddaeth John de Havering yr haf hwnnw yn ustus Gogledd Cymru i gofrestru’r gwarchodluoedd, cafodd fod gan is-gwnstabl Cricieth, Robert Hacket, un ar bymtheg ar hugain o wŷr, pump ohonynt yn fwrdeisiaid y dref Seisnig a dim ond dau ohonynt yn Gymry, a chyfrifid gwragedd Seisnig hefyd gyda’r gwarchodlu.[[cite:t3pa-morris-1295]] Gwarchodlu o ddieithriaid oedd hwn yng nghanol Eifionydd, a byddai canrif arall cyn i’r Cymry gael y castell eto.",
        "## Dau frawd o Eifionydd",
        "Pan ddaeth y ganrif honno, rhannodd gwrthryfel Owain Glyndŵr deuluoedd Eifionydd. Adrodda A. G. Bradley i Owain, yn 1402, wedi’i fuddugoliaeth ym Mhyllalai, ddod i’r gogledd i roi gwarchae ar gestyll Caernarfon, Harlech a Chricieth.[[cite:t3pa-bradley-maredudd]] Ymhlith ei wŷr ffyddlon roedd Robert ap Maredudd o Gefn y Fan a Gesail Gyfarch, ger Cricieth, tra daliai Ieuan, brawd Robert, at y brenin. Roedd Rhys a Gwilym ap Tudur o Fôn, o’r tŷ a fyddai un dydd yn rhoi llinach i Brydain, gydag Owain eto hefyd.[[cite:t3pa-bradley-maredudd]]",
        "Dywed Syr John Wynn, wrth ysgrifennu am y ddau frawd, i Ieuan, cwnstabl Cricieth bryd hynny, lynu’n dynn wrth y brenin, ac roedd ganddo ef a Maredudd ap Hwlcyn Llwyd o Lynllifon ofal tref Caernarfon. Bu farw Ieuan yng Nghaernarfon yn ystod y rhyfel, a chan fod y ffyrdd ar dir yn nwylo lluoedd Owain cludwyd ei gorff adref ar y môr i’w gladdu ym Mhenmorfa, ei eglwys blwyf.[[cite:t3pa-wynn-ieuan]]",
        "Aeth Robert, ‘taking a clean contrary course’, allan gydag Owain Glyndŵr, fel y dengys Wynn o bardwn a roddwyd iddo wedyn.[[cite:t3pa-wynn-ieuan]] Daeth drwy’r rhyfel yn ddiogel, etifeddu tiroedd y teulu, ac ailgodi Gesail Gyfarch, y dywed Bradley y gellid ei gweld yn ei ddydd ef rhwng Penmorfa a Dolbenmaen. O Robert, ychwanega Bradley, mae llu o deuluoedd Cymru’n falch o olrhain eu tras.[[cite:t3pa-bradley-maredudd]]",
        "## Gair dros y bae",
        "Yng ngaeaf 1403 safai cestyll y brenin ar yr arfordir hwnnw bron ar eu pennau eu hunain. Yn Harlech roedd y gwarchodlu’n drwgdybio’u llywodraethwr eu hunain gymaint nes iddynt ei gloi, a syrthiodd eu nifer i un ar bymtheg o wŷr ym mis Ionawr, yn dal allan yn erbyn y Cymry dan Hywel Fychan, ac o’r diwedd llwyddasant i anfon gair am eu cyflwr dros y bae i Gricieth, ac i Gonwy.[[cite:t3pa-bradley-harlech]]",
        "Ychydig a allai’r naill na’r llall ei wneud. O fewn misoedd roedd yr arfordir yn eiddo i Owain. Yn Harlech cynigiodd delerau i’r gwarchodlu, a derbyniwyd hwy gan bawb ond saith, a dywed Bradley i Owain wneud ei gartref yno a’i bencadlys ar yr hen graig.[[cite:t3pa-bradley-harlech]]",
        "Y flwyddyn honno cyfarfu’r gyntaf o seneddau Owain ym Machynlleth, gyda phedwar gŵr o bwys o bob cantref, i ymgynghori â’i gilydd.[[cite:t3pa-bradley-harlech]] Roedd Cricieth, dros y dŵr o Harlech, yng nghalon Cymru a oedd unwaith eto â’i thywysog ei hun.",
        "## Cofio’r castell",
        "Mae Cricieth wedi cadw cof erioed am ddau fywyd ei chastell, fel sedd tywysogion Gwynedd ac fel gwarchodlu’r brenin ar y lan. O borthdy Llywelyn Fawr i fwyell Hywel, o fadau 1295 i wŷr Owain yn 1404, mae’r cerrig ar y graig wedi gweld pob tro yn hanes Cymru.",
        "Gweddus yw i’r dref oddi tanynt roi i Gymru un o’i meibion enwocaf. Aeth y cyfreithiwr ifanc a ddechreuodd ei waith yma yn 1885 â balchder Eifionydd gydag ef i San Steffan, ac mae’r castell ar y graig yn dal i edrych i lawr ar y dref a wnaeth ef yn enwog.",
    ],
)

ADD["town:town-dyserth"] = dict(
    en=[
        "## The New Place Above Diserth",
        "Before the miners came, the rock above the church had been one of the hinges of the war for Gwynedd, and J. E. Lloyd pieced its story together. In 1241, after Dafydd ap Llywelyn’s first bid for power had failed, the king’s new castle in Tegeingl was built, in Lloyd’s words, ‘to take the place of Rhuddlan’, on the rock of Maelan above the church of Diserth.[[cite:t3pa-lloyd-1241]]",
        "The Welsh annals call the site ‘forti rupe iuxta disserth’, a strong rock beside Diserth, and for a while the king’s clerks named it simply Castellum de Rupe, the castle of the rock. Lloyd thought it was the ‘new place’ near Rhuddlan provided as a gift by Lestrange, and he noted that the rock also bore the names Dincolin and Carreg Faelan.[[cite:t3pa-lloyd-1241]] It was part of a settlement that Henry counted a great triumph: Roger of Montalt held Mold, and Degannwy was put in the charge of the justiciar of Ireland.[[cite:t3pa-lloyd-1241]]",
        "## Cut Off From Chester",
        "The castle had stood only four years when war came to its gates. In 1245 Dafydd ap Llywelyn took the field and stirred up war throughout the length and breadth of Wales. There were nightly raids on English land, and Diserth, Lloyd writes, was almost cut off from its base at Chester.[[cite:t3pa-lloyd-1245]]",
        "The danger to Diserth led Henry III to plan a new campaign. He reached Chester with a strong force on 13 August 1245 and pitched his camp on the banks of the Conwy on the 26th, where he set about fortifying Degannwy to shield the coast from the men of Gwynedd, and there he stayed for two months.[[cite:t3pa-lloyd-1245]] The Brut remembered how that campaign ended: the king went home to England, leaving a great number of his army dead and unburied.[[cite:t3pa-brut-1245]]",
        "## Islands in a Welsh Sea",
        "From then on Diserth and Degannwy were the two strong castles by which the king held the Middle Country, the Perfeddwlad between the Conwy and the Dee. In 1254 Henry III gave it, with all his lands in Wales, to his son Edward, and in the summer of 1256 Edward came from Chester to see his castles of Diserth and Degannwy and to receive the homage of the district.[[cite:b3g-lloyd-1256]]",
        "When he had gone, the Welsh of the Four Cantrefs, left to the hard rule of his officer Geoffrey Langley, rose and called on Llywelyn ap Gruffudd to help them. About 1 November 1256 the prince crossed the Conwy, and within one week he had brought Gwynedd back to its old bounds.[[cite:b3g-lloyd-1256]]",
        "Diserth and Degannwy, Lloyd wrote, were ‘left enisled in the midst of what was now purely Welsh country’, and Llywelyn carried his arms almost to the gates of Chester itself.[[cite:b3g-lloyd-1256]] The winter that followed was wet and stormy, the kind of weather that always served the Welsh well, and Edward had no money to strike back. Matthew Paris, the English chronicler, even held up the Welsh as a noble example to the English. In December Llywelyn went on to take Meirionnydd, Ceredigion, Builth, Ystrad Tywi and Gwerthrynion.[[cite:b3g-lloyd-1256]]",
        "## Years of Siege",
        "For seven years the two castles held out as islands in that sea. In 1257 Henry III made his last invasion of Wales, but after waiting in vain at Degannwy for help from Ireland he went no further, and drew back to Chester, with Llywelyn following hard on the heels of his army.[[cite:t3pa-lloyd-1257]] When a truce was made, Llywelyn kept all his conquests and allowed the king only the right to send food to the hard-pressed castles of Diserth and Degannwy.[[cite:t3pa-lloyd-1257]]",
        "The Brut tells the year 1263 in its own words. The barons of England and some earls, it says, rose with the Welsh against Edward and the strangers, meaning to drive them out and to destroy the castles that were in Gwynedd in Edward’s land, ‘to wit, Dyganwy and Caer Vaelan’. Caer Faelan was the castle on the rock above Dyserth.[[cite:t3pa-brut-1263]]",
        "In April 1263 Edward came back from France and led a force into North Wales, but he could do no more than bring brief relief to their garrisons.[[cite:t3pa-lloyd-1263]] That summer Llywelyn closed in. The Chester annals say that the siege of Diserth was undertaken at the bidding of the barons, for the prince was then in league with the great men who stood against the king in England.[[cite:t3pa-lloyd-1263]] Aided by Gruffudd ap Madog, the prince laid siege to the castle about 1 July, took it by storm on 4 August and utterly destroyed it. In the same season the Welsh were besieging Bridgnorth on one side while the barons attacked it on the other.[[cite:t3pa-lloyd-1263]]",
        "After Diserth fell, Degannwy held on until 28 September, when its garrison, worn down by hunger, opened the gates. In Lloyd’s words, ‘not a foot of land remained to Edward any longer in North Wales’.[[cite:t3pa-lloyd-1263]]",
        "## The Prince’s Four Cantrefs",
        "So the little castle above the church played its part in one of the great years of Llywelyn ap Gruffudd. The fall of Degannwy, following that of Diserth, had its share, Lloyd judged, in changing the balance of parties in England.[[cite:t3pa-lloyd-1263]]",
        "Four years later, in the peace made at the ford of Montgomery in September 1267, the crown acknowledged Llywelyn as Prince of Wales, and the Four Cantrefs, Tegeingl among them, were given up to him.[[cite:g05-lloyd-1267]] The country around Dyserth, which the castle of 1241 had been built to hold for the king, was now part of the prince’s own land.",
        "## The Rock Today",
        "The few stones that remain on the limestone rock are all that is left of the king’s castle. They lasted, from the first building to Llywelyn’s storm, only twenty-two years, and yet in that short time they saw Henry III, his son Edward and the Prince of Wales all fight for the land below. Few castles in Wales had so short a life, and few saw so much in it.",
        "The view from the rock is the one that Llywelyn’s men looked out on in the summer of 1263: the Vale of Clwyd, the coast and the sea, and the country they had won back for Gwynedd. Below it the church, the well and the engine house carry the story on, but it was on this rock that the parish first entered the history of Wales.",
    ],
    cy=[
        "## Y lle newydd uwchben Diserth",
        "Cyn i’r mwynwyr ddod, bu’r graig uwchben yr eglwys yn un o golfachau’r rhyfel dros Wynedd, a chasglodd J. E. Lloyd ei hanes ynghyd. Yn 1241, wedi i ymgais gyntaf Dafydd ap Llywelyn am rym fethu, codwyd castell newydd y brenin yn Nhegeingl, yng ngeiriau Lloyd, ‘yn lle Rhuddlan’, ar graig Maelan uwchben eglwys Diserth.[[cite:t3pa-lloyd-1241]]",
        "Geilw’r annalau Cymreig y safle ‘forti rupe iuxta disserth’, craig gref ger Diserth, ac am dro galwai clercod y brenin ef yn syml yn Castellum de Rupe, castell y graig. Credai Lloyd mai hwn oedd y ‘lle newydd’ ger Rhuddlan a roddwyd yn rhodd gan Lestrange, a nododd fod y graig hefyd yn dwyn yr enwau Dincolin a Charreg Faelan.[[cite:t3pa-lloyd-1241]] Roedd yn rhan o setliad a gyfrifai Harri’n fuddugoliaeth fawr: daliai Roger de Montalt yr Wyddgrug, a rhoddwyd Degannwy yng ngofal ustus Iwerddon.[[cite:t3pa-lloyd-1241]]",
        "## Wedi’i dorri oddi wrth Gaer",
        "Nid oedd y castell wedi sefyll ond pedair blynedd pan ddaeth rhyfel at ei byrth. Yn 1245 aeth Dafydd ap Llywelyn i’r maes a chodi rhyfel ar hyd a lled Cymru. Bu cyrchoedd nos ar diroedd y Saeson, a bu bron i Ddiserth, medd Lloyd, gael ei thorri oddi wrth ei chanolfan yng Nghaer.[[cite:t3pa-lloyd-1245]]",
        "Arweiniodd y perygl i Ddiserth Harri III i drefnu ymgyrch newydd. Cyrhaeddodd Gaer gyda llu cryf ar 13 Awst 1245 a chodi ei wersyll ar lan Conwy ar y 26ain, lle aeth ati i gadarnhau Degannwy i warchod yr arfordir rhag gwŷr Gwynedd, ac yno yr arhosodd am ddeufis.[[cite:t3pa-lloyd-1245]] Cofiai’r Brut sut y daeth yr ymgyrch honno i ben: aeth y brenin adref i Loegr, gan adael nifer fawr o’i fyddin yn farw a heb eu claddu.[[cite:t3pa-brut-1245]]",
        "## Ynysoedd mewn môr Cymreig",
        "O hynny ymlaen Diserth a Degannwy oedd y ddau gastell cryf y daliai’r brenin y Berfeddwlad drwyddynt, y wlad rhwng Conwy a Dyfrdwy. Yn 1254 rhoddodd Harri III hi, gyda’i holl diroedd yng Nghymru, i’w fab Edward, ac yn haf 1256 daeth Edward o Gaer i weld ei gestyll yn Niserth a Degannwy ac i dderbyn gwrogaeth yr ardal.[[cite:b3g-lloyd-1256]]",
        "Wedi iddo fynd, cododd Cymry’r Pedwar Cantref, a adawyd i reolaeth galed ei swyddog Geoffrey Langley, a galw ar Lywelyn ap Gruffudd i’w helpu. Tua 1 Tachwedd 1256 croesodd y tywysog Gonwy, ac o fewn wythnos roedd wedi dwyn Gwynedd yn ôl i’w hen derfynau.[[cite:b3g-lloyd-1256]]",
        "Gadawyd Diserth a Degannwy, medd Lloyd, ‘fel ynysoedd yng nghanol yr hyn a oedd bellach yn wlad gwbl Gymreig’, ac aeth Llywelyn â’i arfau bron at byrth Caer ei hun.[[cite:b3g-lloyd-1256]] Roedd y gaeaf a ddilynodd yn wlyb a stormus, y math o dywydd a fu wastad o les i’r Cymry, ac nid oedd gan Edward arian i daro’n ôl. Daliai Matthew Paris, y croniclydd Seisnig, y Cymry hyd yn oed yn esiampl fonheddig i’r Saeson. Ym mis Rhagfyr aeth Llywelyn ymlaen i gymryd Meirionnydd, Ceredigion, Buellt, Ystrad Tywi a Gwerthrynion.[[cite:b3g-lloyd-1256]]",
        "## Blynyddoedd o warchae",
        "Am saith mlynedd daliodd y ddau gastell allan fel ynysoedd yn y môr hwnnw. Yn 1257 gwnaeth Harri III ei ymgyrch olaf i Gymru, ond wedi aros yn ofer yn Negannwy am gymorth o Iwerddon nid aeth ymhellach, a chiliodd i Gaer, gyda Llywelyn yn dynn ar sodlau ei fyddin.[[cite:t3pa-lloyd-1257]] Pan wnaed cadoediad, cadwodd Llywelyn ei holl goncwestau gan ganiatáu i’r brenin yn unig yr hawl i ddanfon bwyd i gestyll Diserth a Degannwy dan bwysau.[[cite:t3pa-lloyd-1257]]",
        "Adrodda’r Brut flwyddyn 1263 yn ei eiriau ei hun. Cododd barwniaid Lloegr a rhai ieirll, medd, gyda’r Cymry yn erbyn Edward a’r estroniaid, gan fwriadu eu gyrru allan a dinistrio’r cestyll a oedd yng Ngwynedd yn nhir Edward, sef Degannwy a Chaer Faelan. Caer Faelan oedd y castell ar y graig uwchben Dyserth.[[cite:t3pa-brut-1263]]",
        "Ym mis Ebrill 1263 daeth Edward yn ôl o Ffrainc ac arwain llu i Ogledd Cymru, ond ni allai wneud mwy na rhoi ymwared byr i’w gwarchodluoedd.[[cite:t3pa-lloyd-1263]] Yr haf hwnnw caeodd Llywelyn amdanynt. Dywed annalau Caer i warchae Diserth gael ei gynnal ar gais y barwniaid, oherwydd roedd y tywysog bryd hynny mewn cynghrair â’r gwŷr mawr a safai yn erbyn y brenin yn Lloegr.[[cite:t3pa-lloyd-1263]] Gyda chymorth Gruffudd ap Madog, gosododd y tywysog warchae ar y castell tua 1 Gorffennaf, ei gipio drwy ymosodiad ar 4 Awst a’i ddinistrio’n llwyr. Yn yr un tymor roedd y Cymry’n gwarchae ar Bridgnorth ar un ochr tra ymosodai’r barwniaid arni ar yr ochr arall.[[cite:t3pa-lloyd-1263]]",
        "Wedi cwymp Diserth, daliodd Degannwy hyd 28 Medi, pan agorodd ei gwarchodlu, wedi’i lethu gan newyn, y pyrth. Yng ngeiriau Lloyd, ‘nid oedd troedfedd o dir yn aros i Edward mwyach yng Ngogledd Cymru’.[[cite:t3pa-lloyd-1263]]",
        "## Pedwar Cantref y tywysog",
        "Felly chwaraeodd y castell bach uwchben yr eglwys ei ran yn un o flynyddoedd mawr Llywelyn ap Gruffudd. Bu i gwymp Degannwy, yn dilyn cwymp Diserth, ei ran, ym marn Lloyd, yn newid cydbwysedd y pleidiau yn Lloegr.[[cite:t3pa-lloyd-1263]]",
        "Bedair blynedd yn ddiweddarach, yn yr heddwch a wnaed wrth ryd Trefaldwyn ym mis Medi 1267, cydnabu’r goron Lywelyn yn Dywysog Cymru, ac ildiwyd y Pedwar Cantref, Tegeingl yn eu plith, iddo.[[cite:g05-lloyd-1267]] Roedd y wlad o amgylch Dyserth, y codwyd castell 1241 i’w dal dros y brenin, bellach yn rhan o dir y tywysog ei hun.",
        "## Y graig heddiw",
        "Yr ychydig gerrig sy’n aros ar y graig galch yw’r cyfan sydd ar ôl o gastell y brenin. Parasant, o’r adeiladu cyntaf hyd ymosodiad Llywelyn, ddwy flynedd ar hugain yn unig, ac eto yn yr amser byr hwnnw gwelsant Harri III, ei fab Edward a Thywysog Cymru i gyd yn ymladd am y tir islaw. Ychydig o gestyll yng Nghymru a gafodd fywyd mor fyr, ac ychydig a welodd gymaint ynddo.",
        "Y golygfa o’r graig yw’r un a welai gwŷr Llywelyn yn haf 1263: Dyffryn Clwyd, yr arfordir a’r môr, a’r wlad yr oeddynt wedi’i hennill yn ôl i Wynedd. Islaw mae’r eglwys, y ffynnon a’r tŷ injan yn cario’r stori ymlaen, ond ar y graig hon y daeth y plwyf gyntaf i mewn i hanes Cymru.",
    ],
)

_c("t3pa-wynn-1468", _WY_S, _WY_T + ", pp. 54–55", _WY_BY,
   ("In the sixth year of Edward IV Ieuan ap Robert ap Maredudd, with Dafydd ap Jenkin and other Lancastrian "
    "captains, carried the war to the suburbs of Denbigh; Edward IV sent a great army to the mountain country and to "
    "take Harlech, held by Dafydd ap Ieuan ab Einion; a Welsh rhyme dates the burning to 1468; the borough of "
    "Llanrwst and the Vale of Conwy were burned ‘to cold coals’, the stones still showing the colour of the fire; "
    "the story of the harp wrest at Henblas, and Henblas and Brynsyllty spared.",
    "Yn chweched flwyddyn Edward IV aeth Ieuan ap Robert ap Maredudd, gyda Dafydd ap Siencyn a chapteiniaid "
    "Lancastraidd eraill, â’r rhyfel at faestrefi Dinbych; anfonodd Edward IV fyddin fawr i’r wlad fynyddig ac i "
    "gipio Harlech, a ddelid gan Ddafydd ap Ieuan ab Einion; dyddia rhigwm Cymraeg y llosgi i 1468; llosgwyd "
    "bwrdeistref Llanrwst a Dyffryn Conwy yn farwor, a’r cerrig yn dal i ddangos lliw’r tân; hanes allwedd y "
    "delyn yn Henblas, a Henblas a Brynsyllty’n cael eu harbed."),
   _WY)
_c("t3pa-wynn-gardd", _WY_S, _WY_T + ", pp. 56–57", _WY_BY,
   ("Most freeholders of Llanrwst parish were said to descend from Ednyfed Fychan, in the townships of Tybrith and "
    "Garthgarmon; Robin Iachwr, ‘the greatest antiquarie of our countrey’, carried a nosegay from Gwydir to the "
    "chwarefa gampau (country games) at Gardd y Felin and gave it to Llyn ap Dafydd as the best gentleman there.",
    "Dywedid bod y rhan fwyaf o rydd-ddeiliaid plwyf Llanrwst yn disgyn o Ednyfed Fychan, yn nhrefgorddau Tybrith "
    "a Garthgarmon; aeth Robin Iachwr, yr hynafiaethydd mwyaf yn ei wlad, â phosi o Wydir i’r chwaraefa "
    "gampau yng Ngardd y Felin a’i roi i Lyn ap Dafydd fel y bonheddwr gorau yno."),
   _WY)

ADD["town:town-llanrwst"] = dict(
    en=[
        "## Grass on Bryn y Boten",
        "The valley that gave Wales its Bible had known hard years before it. Sir John Wynn of Gwydir, writing the history of his family, looked back to the war of Owain Glyndŵr, which began in 1400 and lasted fifteen years. It brought, he wrote, ‘such a desolation that greene grasse grew on the market place in Llanrwst, called Bryn y botten, and the deere fled into the church-yard, as it is reported’.[[cite:t3pa-wynn-grass]]",
        "Wynn saw a purpose behind it. The waste, he wrote, came from Owain’s policy of bringing all things to waste, ‘that the English should find no strength, nor resting place’. A country laid so low could not be replanted in haste. In those days, he explained, Nant Conwy was not only wooded: all of Caernarfonshire, Merioneth and Denbighshire seemed to be but one forest with few people in it, and Nant Conwy, the seat of the wars, had the fewest of all.[[cite:t3pa-wynn-grass]]",
        "## The Captain on the Rock",
        "Some fifteen years after Owain’s war came the wars of York and Lancaster, and the valley was drawn in again. This country, Wynn wrote, being ‘the chiefest fastness of North Wales’, was kept by Dafydd ap Siencyn, a captain of the Lancastrian side, for fifteen years in the time of Edward IV. The king sent one captain after another against him, while he kept ‘his rocke of Carreg y Walch’.[[cite:t3pa-wynn-grass]]",
        "The rock still stands across the river from the town. Samuel Lewis, in 1849, described the old mansion of Gwydir among its oak woods near the foot of a lofty precipice called Carreg y Gwalch, the rock of the falcon.[[cite:t3pa-lewis-llanrwst]] Among the captains who stood with Dafydd ap Siencyn was Ieuan ap Robert ap Maredudd, of Wynn’s own line, and in the sixth year of Edward IV they carried the war with fire and sword to the suburbs of Denbigh.[[cite:t3pa-wynn-1468]]",
        "## The Year of the Fire",
        "In return, Wynn wrote, Edward IV sent a great army to waste the mountain country of Caernarfon and Merioneth and to take the castle of Harlech, which Dafydd ap Ieuan ab Einion held for Henry, Earl of Richmond, and Jasper, Earl of Pembroke. The order was carried out to the full, and Wynn called on a Welsh rhyme as his witness.[[cite:t3pa-wynn-1468]]",
        "‘Hardlech a Dinbech pob dor / Yn cunnev, Nanconway yn farwor, / Mil a phedwarcant mae Jor / A thrugain ag wyth rhagor.’ His editor gave its sense in English: at Harlech and Denbigh every house was in flames and Nant Conwy was in cinders, in the year fourteen hundred and sixty-eight after the birth of Christ.[[cite:t3pa-wynn-1468]]",
        "The fire, Wynn wrote, consumed the whole borough of Llanrwst and all the Vale of Conwy besides ‘to cold coals’. In his own day the mark of it could still be seen, for the very stones of the ruins of many houses along his lands carried yet the colour of the fire.[[cite:t3pa-wynn-1468]]",
        "## The Wrest of a Harp",
        "Among the ashes Wynn kept a gentler memory. In the time of that expedition Ieuan ap Robert lay one night at Henblas, the house of Rhys ab Einion, whose wife Catherine, daughter of Robin Fychan, was his cousin. He had played on her harp the night before, ‘as the manner was in those days, to bring himselfe asleepe’, and setting out early before day he carried away on his finger the wrest, the iron key with which the strings were tuned.[[cite:t3pa-wynn-1468]]",
        "He sent it back by a messenger, with word that he had not come into Denbigh land to take from his cousin so much as the wrest of her harp. By his means, Wynn wrote, neither her house nor any of her goods were harmed, and both her houses, Henblas and Brynsyllty, were spared when the vale around them burned.[[cite:t3pa-wynn-1468]]",
        "Wynn also remembered the parish gathered in happier times. Robin Iachwr, ‘the greatest antiquarie of our countrey’, was once at Gwydir with Wynn’s grandfather when he set out for a chwarefa gampau, a day of country games, at Gardd y Felin in the parish of Llanrwst, where the whole country was assembled. The grandfather, holding a nosegay by chance, told him to give it to the best gentleman he saw there, on the credit of his skill, and Robin gave it before them all to Llyn ap Dafydd.[[cite:t3pa-wynn-gardd]]",
        "## Hywel Coetmor’s Spearheads",
        "The church that keeps Llywelyn’s coffin holds another warrior of the valley. Hywel Coetmor, Wynn’s editors noted, was captain of a hundred men of Denbighshire with the Black Prince at Poitiers in 1356, where John, King of France, was taken. For his heroic service in the French wars he was given new arms, a chevron between three silver spearheads stained red on a blue field, and he ‘lieth buried under a fair monument in Llanrwst church’.[[cite:t3pa-wynn-coetmor]]",
        "His line went on to serve in the law as well as in arms, for his grandson Jeffrey Coetmor became a judge of the Common Pleas.[[cite:t3pa-wynn-coetmor]]",
        "## Maenan and Llanrhychwyn",
        "Llywelyn’s coffin came to Llanrwst by way of Maenan, down the vale. Lewis records that the first sure notice of the abbey there is from 1282, when Edward I, by the authority of Pope Nicholas, moved the Cistercian monks of Conwy to Maenan, confirmed their privileges and added to their lands, because he had chosen their old home for his castle at Conwy. At the Dissolution the abbey was worth £179 10s. 10d.; in 1563 it was granted to Elizeus Wynne, and by Lewis’s day only a small arch was left standing.[[cite:t3pa-lewis-maenan]]",
        "Up in the hills above the vale, St Rhychwyn’s church at Llanrhychwyn, in a mountain parish a mile and a half from Llanrwst, stood among bare mountains and was said in Lewis’s day to be older than the saw and the plane. It kept old glass with a date that seemed to read MCCCCXXII, and it was said that Taliesin had lived near Llyn Geirionydd.[[cite:t3pa-lewis-llanrhychwyn]]",
        "Grass on the market place, a captain on the falcon’s rock, a borough burned to cold coals and a harp key sent home: these are the years Sir John Wynn remembered between Llywelyn’s coffin and Salesbury’s books. Each time the town rose again at its crossing of the Conwy, proud enough to set itself beside Wales and England in its own old saying.",
    ],
    cy=[
        "## Gwair ar Fryn y Boten",
        "Roedd y dyffryn a roddodd ei Beibl i Gymru wedi gweld blynyddoedd caled cyn hynny. Wrth ysgrifennu hanes ei deulu, edrychodd Syr John Wynn o Wydir yn ôl ar ryfel Owain Glyndŵr, a ddechreuodd yn 1400 ac a barhaodd bymtheng mlynedd. Daeth â’r fath anrhaith, meddai, nes i wair glas dyfu ar farchnadfa Llanrwst, a elwid Bryn y Boten, ac i’r ceirw ffoi i’r fynwent, fel yr adroddir.[[cite:t3pa-wynn-grass]]",
        "Gwelai Wynn fwriad y tu ôl i hyn. Deilliai’r anrhaith, meddai, o bolisi Owain o ddwyn popeth yn ddiffaith, fel na châi’r Saeson ‘no strength, nor resting place’. Ni ellid ailblannu gwlad a ddygwyd mor isel ar frys. Yn y dyddiau hynny, eglurodd, nid coediog yn unig oedd Nant Conwy: ymddangosai holl siroedd Caernarfon, Meirionnydd a Dinbych fel un fforest ag ychydig o bobl ynddi, ac yn Nant Conwy, maes y rhyfeloedd, yr oedd y lleiaf oll.[[cite:t3pa-wynn-grass]]",
        "## Y capten ar y graig",
        "Rhyw bymtheng mlynedd wedi rhyfel Owain daeth rhyfeloedd Iorc a Lancaster, a thynnwyd y dyffryn i mewn eto. Cadwyd y wlad hon, meddai Wynn, a hithau’n ‘the chiefest fastness of North Wales’, gan Ddafydd ap Siencyn, capten o blaid Lancaster, am bymtheng mlynedd yn amser Edward IV. Anfonodd y brenin un capten ar ôl y llall yn ei erbyn, tra cadwai ef ‘his rocke of Carreg y Walch’.[[cite:t3pa-wynn-grass]]",
        "Saif y graig o hyd dros yr afon o’r dref. Disgrifiodd Samuel Lewis, yn 1849, hen blasty Gwydir ymhlith ei goed derw wrth droed clogwyn uchel a elwir Carreg y Gwalch.[[cite:t3pa-lewis-llanrwst]] Ymhlith y capteiniaid a safai gyda Dafydd ap Siencyn roedd Ieuan ap Robert ap Maredudd, o linach Wynn ei hun, ac yn chweched flwyddyn Edward IV aethant â’r rhyfel â thân a chleddyf at faestrefi Dinbych.[[cite:t3pa-wynn-1468]]",
        "## Blwyddyn y tân",
        "Yn dâl am hynny, meddai Wynn, anfonodd Edward IV fyddin fawr i anrheithio gwlad fynyddig Caernarfon a Meirionnydd ac i gipio castell Harlech, a ddaliai Dafydd ap Ieuan ab Einion dros Harri, iarll Richmond, a Siasbar, iarll Penfro. Cyflawnwyd y gorchymyn i’r eithaf, a galwodd Wynn ar rigwm Cymraeg yn dyst.[[cite:t3pa-wynn-1468]]",
        "‘Hardlech a Dinbech pob dor / Yn cunnev, Nanconway yn farwor, / Mil a phedwarcant mae Jor / A thrugain ag wyth rhagor.’ Rhoddodd ei olygydd ei ystyr yn Saesneg: yn Harlech a Dinbych roedd pob tŷ ar dân a Nant Conwy’n farwor, yn y flwyddyn pedwar cant ar ddeg a thrigain ac wyth wedi geni Crist.[[cite:t3pa-wynn-1468]]",
        "Llosgodd y tân, meddai Wynn, holl fwrdeistref Llanrwst a holl Ddyffryn Conwy hefyd yn farwor oer. Yn ei ddydd ei hun gellid gweld ei ôl o hyd, oherwydd roedd union gerrig adfeilion llawer o dai ar hyd ei diroedd yn dal i gario lliw’r tân.[[cite:t3pa-wynn-1468]]",
        "## Allwedd y delyn",
        "Ymhlith y lludw cadwodd Wynn atgof tynerach. Yn ystod y cyrch hwnnw lletyodd Ieuan ap Robert un noson yn Henblas, tŷ Rhys ab Einion, yr oedd ei wraig Catherine, merch Robin Fychan, yn gyfnither iddo. Roedd wedi canu ei thelyn y noson cynt, ‘as the manner was in those days, to bring himselfe asleepe’, ac wrth gychwyn yn fore cyn dydd aeth â’r allwedd ar ei fys, yr haearn y tiwnid y tannau ag ef.[[cite:t3pa-wynn-1468]]",
        "Anfonodd hi’n ôl gyda negesydd, gan ddweud na ddaeth i dir Dinbych i gymryd oddi ar ei gyfnither gymaint ag allwedd ei thelyn. Drwy ei waith ef, meddai Wynn, ni niweidiwyd na’i thŷ na dim o’i heiddo, ac arbedwyd ei dau dŷ, Henblas a Brynsyllty, pan losgodd y dyffryn o’u cwmpas.[[cite:t3pa-wynn-1468]]",
        "Cofiai Wynn hefyd y plwyf ynghyd mewn amserau hapusach. Roedd Robin Iachwr, ‘the greatest antiquarie of our countrey’, unwaith yng Ngwydir gyda thaid Wynn pan gychwynnodd am chwaraefa gampau, diwrnod o chwaraeon gwlad, yng Ngardd y Felin ym mhlwyf Llanrwst, lle’r oedd yr holl wlad wedi ymgynnull. Dywedodd y taid, a thusw o flodau yn ei law ar hap, wrtho am ei roi i’r bonheddwr gorau a welai yno, ar sail ei wybodaeth, a rhoddodd Robin ef o flaen pawb i Lyn ap Dafydd.[[cite:t3pa-wynn-gardd]]",
        "## Pennau gwaywffyn Hywel Coetmor",
        "Mae’r eglwys sy’n cadw arch Llywelyn yn dal rhyfelwr arall o’r dyffryn. Roedd Hywel Coetmor, nododd golygyddion Wynn, yn gapten ar gant o wŷr Sir Ddinbych gyda’r Tywysog Du yn Poitiers yn 1356, lle daliwyd John, brenin Ffrainc. Am ei wrhydri yn rhyfeloedd Ffrainc cafodd arfau newydd, ceibren rhwng tri phen gwaywffon arian wedi’u lliwio’n goch ar faes glas, ac mae’n gorwedd dan gofadail deg yn eglwys Llanrwst.[[cite:t3pa-wynn-coetmor]]",
        "Aeth ei linach ymlaen i wasanaethu yn y gyfraith yn ogystal ag mewn arfau, oherwydd daeth ei ŵyr Jeffrey Coetmor yn farnwr y Plediau Cyffredin.[[cite:t3pa-wynn-coetmor]]",
        "## Maenan a Llanrhychwyn",
        "Daeth arch Llywelyn i Lanrwst drwy Faenan, i lawr y dyffryn. Cofnoda Lewis fod y sôn sicr cyntaf am yr abaty yno yn dod o 1282, pan symudodd Edward I, drwy awdurdod y Pab Nicolas, fynaich Sistersaidd Conwy i Faenan, cadarnhau eu breintiau ac ychwanegu at eu tiroedd, am iddo ddewis eu hen gartref i’w gastell yng Nghonwy. Adeg y Diddymu roedd yr abaty’n werth £179 10s. 10c.; yn 1563 fe’i rhoddwyd i Elizeus Wynne, ac erbyn dyddiau Lewis dim ond bwa bach a safai.[[cite:t3pa-lewis-maenan]]",
        "I fyny yn y bryniau uwchben y dyffryn, safai eglwys Sant Rhychwyn yn Llanrhychwyn, mewn plwyf mynyddig filltir a hanner o Lanrwst, ymhlith mynyddoedd moel, a dywedid yn nyddiau Lewis ei bod yn hŷn na’r llif a’r plaen. Cadwai hen wydr â dyddiad a ymddangosai’n MCCCCXXII, a dywedid i Daliesin fyw ger Llyn Geirionydd.[[cite:t3pa-lewis-llanrhychwyn]]",
        "Gwair ar y farchnadfa, capten ar graig y gwalch, bwrdeistref wedi’i llosgi’n farwor oer ac allwedd telyn wedi’i hanfon adref: dyma’r blynyddoedd a gofiai Syr John Wynn rhwng arch Llywelyn a llyfrau Salesbury. Bob tro cododd y dref eto wrth ei chroesfan dros afon Conwy, yn ddigon balch i osod ei hun ochr yn ochr â Chymru a Lloegr yn ei hen ddywediad ei hun.",
    ],
)

_c("t3pa-bradley-shire", _BR_S, _BR_T + ", p. 317", _BR_BY,
   ("When the shires of Wales were made, Montgomery took its shire name from the high-perched castle above the "
    "Severn.",
    "Pan luniwyd siroedd Cymru, cafodd Trefaldwyn enw ei sir o’r castell uchel uwchben Hafren."),
   _BR)

_c("t3pa-lloyd-1265", _LL_S, _LL_T + ", pp. 736 and 739–740", _LL_BY,
   ("On 19 June 1265 at Pipton, near Glasbury on the Wye, Simon de Montfort promised in the king’s name to "
    "recognise Llywelyn as prince of Wales and to restore all lands taken from the first Llywelyn or his son Dafydd, "
    "Montgomery among them, with Painscastle, Hawarden and Whittington; Llywelyn was to pay 30,000 marks in ten "
    "yearly instalments; the peace of 1267 fell only a little short of the Treaty of Pipton.",
    "Ar 19 Mehefin 1265 ym Mhipton, ger y Clas-ar-Wy, addawodd Simon de Montfort yn enw’r brenin gydnabod "
    "Llywelyn yn dywysog Cymru ac adfer pob tir a gymerwyd oddi ar y Llywelyn cyntaf neu ei fab Dafydd, gan "
    "gynnwys Trefaldwyn, ynghyd â Chastell Paen, Penarlâg a Whittington; roedd Llywelyn i dalu 30,000 marc mewn deg "
    "rhandaliad blynyddol; ni syrthiodd heddwch 1267 ond ychydig yn brin o Gytundeb Pipton."),
   _LL2)

ADD["town:town-montgomery"] = dict(
    en=[
        "## Hubert’s Folly",
        "The first of those stories came only a few years after the stone castle was begun. On 27 April 1228 Henry III granted the castle and lordship of Montgomery to Hubert de Burgh, his justiciar. Orders followed to clear the forest that lay to the south-west of it and sheltered the Welsh commote of Kerry, and to J. E. Lloyd it looked as if the new lord had a scheme of conquest afoot.[[cite:t3pa-lloyd-1228]]",
        "That forest, Lloyd noted, was long remembered: the names Cefn y Coed, Bron y Coed and Goetre keep the memory of a wood that the old record called five leagues long. Welsh levies gathered in haste around the spot, and in August the castle was so closely beset that the king and the justiciar hurried to its relief. Llywelyn the Great had not yet taken the field himself, for he hoped for a peaceful settlement, and his wife Joan met the king at Shrewsbury and arranged a truce.[[cite:t3pa-lloyd-1228]]",
        "## The Campaign in Kerry",
        "The truce did not last. When the royal host marched into Kerry and Hubert began to build another strong castle there, to threaten Llywelyn’s lands in Arwystli, the prince of Gwynedd plunged without hesitation into the fray. Lloyd counted all that was in the Welsh favour: the help of the country people, among them the men of the grange of Cwm Hir at Gwern y Gof, whose house was burned to the ground for their pains; the rough and wooded country; the trouble of feeding a great army; and the quarrels in the king’s host.[[cite:t3pa-lloyd-1228]]",
        "The Brut tells the same campaign from the Welsh side. The king camped at Ceri, and on the other side of the wood the Welsh gathered with Llywelyn, their prince, and fought with the enemy furiously. Young William de Breos was taken there, and for his freedom the castle of Buellt with its district and a great sum were given to Llywelyn, and the king, the Brut says, returned to England ‘with shame’.[[cite:t3pa-brut-1228]]",
        "In October the king drew back. Kerry was restored to Welsh rule and Henry undertook to raze the half-built castle to its foundations, a concession for which Llywelyn was glad to pay £2,000. As its walls were rising, Hubert had playfully named it ‘Hubert’s Folly’, and his rivals, watching it come down, turned the jest against him.[[cite:t3pa-lloyd-1228]]",
        "## The Monk of Cwm Hir",
        "Three years later Llywelyn came back. In 1231, the Brut records, after a quarrel between the prince and the king, Llywelyn burned ‘the town and castle of Baldwin’, that is, Montgomery, with Maes Hyfaidd, the Gelli and Aberhonddu, and razed their castles to the ground before he moved on into Gwent.[[cite:t3pa-brut-1228]]",
        "Samuel Lewis tells what was said to have followed. The castle was soon in English hands again, and Llywelyn camped on a meadow nearby, part of which was a deep morass. A monk of Cwm Hir passed under the walls and told the garrison that the prince had only a small force and was waiting for more men. A party of horse rode out to take him by surprise, and as the Welsh fell back into a wood, the riders plunged into the morass, where, weighed down by their armour, they were lost.[[cite:t3pa-lewis-montgomery]]",
        "When Henry III came with his army to Cwm Hir, Lewis adds, he set fire to the abbey’s grange in anger at the monk’s part, and would have burned the abbey itself had the abbot not saved it by paying 300 marks.[[cite:t3pa-lewis-montgomery]]",
        "## The Bargain of Pipton",
        "In the summer of 1265 the castle was promised to a Welsh prince. Simon de Montfort, who had the king in his keeping, turned to Llywelyn ap Gruffudd for a firm alliance, and the bargain was struck at Pipton, near Glasbury on the Wye. There, on 19 June, the prince of Wales lay encamped with a great company of his vassals, among them the two Gruffudds of Powys, Rhys Fychan of Dinefwr and Owain ap Bleddyn of Edeirnion.[[cite:t3pa-lloyd-1265]]",
        "Simon promised, in the king’s name, to recognise Llywelyn’s title of prince of Wales and to restore all the lands taken at any time from the first Llywelyn or his son Dafydd, Montgomery among them, while Painscastle, Hawarden and Whittington were to be given up as well. For this Llywelyn agreed to pay thirty thousand marks in ten yearly instalments. The peace made at the ford two years later, Lloyd judged, fell only a little short of the Treaty of Pipton.[[cite:t3pa-lloyd-1265]]",
        "## Timber, Tolls and Squirrel Skins",
        "After the wars of the princes the castle became a place of upkeep and accounts. Edward I granted Bogo de Knoville, the constable, timber from his forest of Corndon to pay for mending the walls and ditches round the town and castle. Edward III made a grant for the same work, by which a toll was taken for seven years on goods sold in the market, and among them Lewis found squirrels’ skins.[[cite:t3pa-lewis-montgomery]]",
        "By 1354 the castle, with the hundred of Chirbury, was counted among the lands of Roger Mortimer, Earl of March. From the Mortimers it passed to the house of York, and so to the crown, and it seems to have been kept for the crown by the forebears of Lord Herbert of Chirbury, who served as its stewards.[[cite:t3pa-lewis-montgomery]]",
        "## Owain in the Severn Valley",
        "In the autumn of 1401 the war of Owain Glyndŵr came to the border. After the death of Llywelyn ap Gruffudd Fychan of Caeo, whom Bradley honoured as a gallant old patriot, Henry IV crossed the Montgomery hills with his army and hurried down the Severn valley to Shrewsbury.[[cite:t3pa-bradley-caeo]]",
        "Owain followed the same valley. He swept down the Severn, Bradley writes, and on his way the small town of Montgomery was burned; he came to a halt only at Welshpool, where Edward Charlton held the castle of Pool against him after hard fighting. That winter the castles of the border were made ready, and ‘the massive and high-perched towers of Montgomery and Powys looked down over the still smoking villages by the Severn’s bank’.[[cite:t3pa-bradley-1401]]",
        "## Baldwin’s Town",
        "When the shires of Wales were made, Bradley noted, Montgomery took its shire name from that high-perched castle above the Severn.[[cite:t3pa-bradley-shire]] In Cymraeg the town has always kept the older name of Trefaldwyn, Baldwin’s town. Hubert’s Folly, the monk of Cwm Hir and the smoke of 1401 all belong to its story, as much as the treaty at the ford below, where a king of England recognised Llywelyn ap Gruffudd as Prince of Wales.",
    ],
    cy=[
        "## Ffolineb Hubert",
        "Daeth y cyntaf o’r hanesion hynny ychydig flynyddoedd yn unig wedi dechrau codi’r castell carreg. Ar 27 Ebrill 1228 rhoddodd Harri III gastell ac arglwyddiaeth Trefaldwyn i Hubert de Burgh, ei ustus. Dilynodd gorchmynion i glirio’r goedwig a orweddai i’r de-orllewin ohono ac a gysgodai gwmwd Cymreig Ceri, ac i J. E. Lloyd ymddangosai fod gan yr arglwydd newydd gynllun i oresgyn.[[cite:t3pa-lloyd-1228]]",
        "Cofiwyd y goedwig honno’n hir, nododd Lloyd: mae’r enwau Cefn y Coed, Bron y Coed a Goetre yn cadw cof am goed a ddisgrifiai’r hen gofnod fel pum lewc o hyd. Ymgasglodd lluoedd Cymreig ar frys o amgylch y lle, ac ym mis Awst roedd y castell dan warchae mor dynn nes i’r brenin a’r ustus brysuro i’w achub. Nid oedd Llywelyn Fawr wedi mynd i’r maes ei hun eto, oherwydd gobeithiai am heddwch, a chyfarfu ei wraig Siwan â’r brenin yn Amwythig a threfnu cadoediad.[[cite:t3pa-lloyd-1228]]",
        "## Yr ymgyrch yng Ngheri",
        "Ni pharhaodd y cadoediad. Pan orymdeithiodd llu’r brenin i Geri a dechreuodd Hubert godi castell cryf arall yno, i fygwth tiroedd Llywelyn yn Arwystli, taflodd tywysog Gwynedd ei hun i’r frwydr heb oedi. Rhestrodd Lloyd bopeth a oedd o blaid y Cymry: cymorth gwerin y wlad, yn eu plith gwŷr maenor Cwm Hir yng Ngwern y Gof, y llosgwyd eu tŷ i’r llawr am eu trafferth; y wlad arw a choediog; y drafferth o fwydo byddin fawr; a’r cwerylon yn llu’r brenin.[[cite:t3pa-lloyd-1228]]",
        "Adrodda’r Brut yr un ymgyrch o ochr y Cymry. Gwersyllodd y brenin yng Ngheri, a’r ochr draw i’r coed ymgasglodd y Cymry gyda Llywelyn, eu tywysog, ac ymladd yn ffyrnig â’r gelyn. Daliwyd Gwilym de Breos ieuanc yno, ac am ei ryddid rhoddwyd castell Buellt a’i gantref a swm mawr i Lywelyn, a dychwelodd y brenin, medd y Brut, i Loegr mewn cywilydd.[[cite:t3pa-brut-1228]]",
        "Ym mis Hydref ciliodd y brenin. Adferwyd Ceri i reolaeth Gymreig ac addawodd Harri chwalu’r castell hanner-codiedig i’w sylfeini, consesiwn y bu Llywelyn yn falch o dalu £2,000 amdano. Wrth i’w furiau godi, roedd Hubert wedi’i alw’n chwareus yn ‘Hubert’s Folly’, a throdd ei wrthwynebwyr, wrth ei wylio’n cael ei chwalu, y jôc yn ei erbyn.[[cite:t3pa-lloyd-1228]]",
        "## Mynach Cwm Hir",
        "Dair blynedd yn ddiweddarach daeth Llywelyn yn ôl. Yn 1231, medd y Brut, wedi cweryl rhwng y tywysog a’r brenin, llosgodd Llywelyn dref a chastell Baldwin, sef Trefaldwyn, gyda Maes Hyfaidd, y Gelli ac Aberhonddu, a bwrw eu cestyll i’r llawr cyn symud ymlaen i Went.[[cite:t3pa-brut-1228]]",
        "Adrodda Samuel Lewis yr hyn y dywedid a ddilynodd. Roedd y castell yn fuan yn nwylo’r Saeson eto, a gwersyllodd Llywelyn ar ddôl gerllaw, a rhan ohoni’n gors ddofn. Aeth mynach o Gwm Hir heibio dan y muriau a dweud wrth y gwarchodlu mai llu bach oedd gan y tywysog a’i fod yn aros am ragor o wŷr. Marchogodd mintai o wŷr meirch allan i’w ddal yn ddirybudd, ac wrth i’r Cymry gilio i goedwig, plymiodd y marchogion i’r gors, lle collwyd hwy, dan bwysau eu harfwisg.[[cite:t3pa-lewis-montgomery]]",
        "Pan ddaeth Harri III â’i fyddin i Gwm Hir, ychwanega Lewis, rhoddodd faenor yr abaty ar dân yn ei ddicter at ran y mynach, a byddai wedi llosgi’r abaty ei hun oni bai i’r abad ei arbed drwy dalu 300 marc.[[cite:t3pa-lewis-montgomery]]",
        "## Bargen Pipton",
        "Yn haf 1265 addawyd y castell i dywysog Cymreig. Trodd Simon de Montfort, a oedd â’r brenin yn ei ofal, at Lywelyn ap Gruffudd am gynghrair cadarn, a tharwyd y fargen ym Mhipton, ger y Clas-ar-Wy. Yno, ar 19 Mehefin, gwersyllai tywysog Cymru gyda chwmni mawr o’i ddeiliaid, yn eu plith dau Ruffudd Powys, Rhys Fychan o Ddinefwr ac Owain ap Bleddyn o Edeirnion.[[cite:t3pa-lloyd-1265]]",
        "Addawodd Simon, yn enw’r brenin, gydnabod teitl Llywelyn yn dywysog Cymru ac adfer yr holl diroedd a gymerwyd erioed oddi ar y Llywelyn cyntaf neu ei fab Dafydd, Trefaldwyn yn eu plith, tra oedd Castell Paen, Penarlâg a Whittington i’w rhoi hefyd. Am hyn cytunodd Llywelyn i dalu deng mil ar hugain o farciau mewn deg rhandaliad blynyddol. Ni syrthiodd yr heddwch a wnaed wrth y rhyd ddwy flynedd yn ddiweddarach, barnai Lloyd, ond ychydig yn brin o Gytundeb Pipton.[[cite:t3pa-lloyd-1265]]",
        "## Coed, tollau a chrwyn gwiwerod",
        "Wedi rhyfeloedd y tywysogion daeth y castell yn lle o gynnal a chyfrifon. Rhoddodd Edward I goed o’i fforest yng Nghorndon i Bogo de Knoville, y cwnstabl, i dalu am drwsio’r muriau a’r ffosydd o amgylch y dref a’r castell. Gwnaeth Edward III grant i’r un gwaith, a thrwyddo codwyd toll am saith mlynedd ar nwyddau a werthid yn y farchnad, ac yn eu plith cafodd Lewis grwyn gwiwerod.[[cite:t3pa-lewis-montgomery]]",
        "Erbyn 1354 cyfrifid y castell, gyda chantref Chirbury, ymhlith tiroedd Roger Mortimer, iarll y Mers. Oddi wrth y Mortimeriaid aeth i dŷ Iorc, ac felly i’r goron, ac ymddengys iddo gael ei gadw dros y goron gan hynafiaid yr Arglwydd Herbert o Chirbury, a wasanaethai fel ei stiwardiaid.[[cite:t3pa-lewis-montgomery]]",
        "## Owain yn nyffryn Hafren",
        "Yn hydref 1401 daeth rhyfel Owain Glyndŵr i’r gororau. Wedi marw Llywelyn ap Gruffudd Fychan o Gaeo, a anrhydeddodd Bradley fel hen wladgarwr dewr, croesodd Harri IV fryniau Trefaldwyn gyda’i fyddin a brysio i lawr dyffryn Hafren i Amwythig.[[cite:t3pa-bradley-caeo]]",
        "Dilynodd Owain yr un dyffryn. Ysgubodd i lawr Hafren, medd Bradley, ac ar ei ffordd llosgwyd tref fach Trefaldwyn; ni arhosodd nes cyrraedd y Trallwng, lle daliodd Edward Charlton gastell y Trallwng yn ei erbyn wedi ymladd caled. Y gaeaf hwnnw paratowyd cestyll y gororau, ac edrychai tyrau mawr, uchel Trefaldwyn a Phowys i lawr, yng ngeiriau Bradley, dros y pentrefi a oedd yn dal i fygu ar lan Hafren.[[cite:t3pa-bradley-1401]]",
        "## Tref Baldwin",
        "Pan luniwyd siroedd Cymru, nododd Bradley, cafodd Trefaldwyn enw ei sir o’r castell uchel hwnnw uwchben Hafren.[[cite:t3pa-bradley-shire]] Yn y Gymraeg cadwodd y dref erioed yr enw hŷn Trefaldwyn, tref Baldwin. Mae Ffolineb Hubert, mynach Cwm Hir a mwg 1401 i gyd yn rhan o’i hanes, cymaint â’r cytundeb wrth y rhyd islaw, lle cydnabu brenin Lloegr Lywelyn ap Gruffudd yn Dywysog Cymru.",
    ],
)

ADD["trail:castles"] = dict(
    en=[
        "## Dolforwyn, the Prince’s Challenge",
        "Long before those last sieges, the castles of Wales had been fought over for four hundred years, and some of the hardest fights came in the age of Llywelyn ap Gruffudd. The prince held Kerry and Cydewain, and in 1273 he raised a castle of his own at Dolforwyn above the Severn, in J. E. Lloyd’s words ‘a challenge flung out to the royal walls of Montgomery’. On 23 June 1273 he was ordered to stop building, but the work went on.[[cite:t3pa-lloyd-powys]]",
        "The Brut shows the castle at the centre of his rule in Powys. About Low Easter 1274 Llywelyn came to the castle of Dolforwyn, summoned Gruffudd ap Gwenwynwyn to meet him there, took from him Arwystli and thirteen townships of Cyfeiliog beyond the Dyfi, and carried his eldest son Owain with him to Gwynedd.[[cite:t3pa-brut-1274]]",
        "When war came in 1277, the king planned three armies against Wales, one of them for Castell Baldwin, Montgomery, under the Earl of Lincoln and Roger Mortimer. They laid siege to Dolforwyn, and the Brut says they won it after a fortnight for want of water. J. E. Morris counted the force that pushed along the Severn at 148 lances, and from then on Dolforwyn and Builth were held in the king’s name.[[cite:t3pa-brut-1276,t3pa-morris-1277]]",
        "## Islands in the Middle Country",
        "In the north the prince’s castles faced two of the king’s. In the summer of 1256 Edward, the king’s son, came from Chester to see his castles of Diserth and Degannwy. About 1 November that year Llywelyn crossed the Conwy, and within a week he had brought Gwynedd back to its old bounds, leaving the two castles, in Lloyd’s words, ‘enisled in the midst of what was now purely Welsh country’.[[cite:b3g-lloyd-1256]]",
        "They held out for seven years. In 1263, after a siege begun about 1 July, Llywelyn took Diserth by storm on 4 August and razed it, and on 28 September the garrison of Degannwy, worn down by hunger, opened its gates. ‘Not a foot of land’, Lloyd wrote, now remained to Edward in North Wales.[[cite:t3pa-lloyd-1263]]",
        "## The Mountain Castles",
        "Twenty years later the king came for the castles of the mountains. In January 1283 Edward I made his base at Betws-y-Coed and laid siege to Dolwyddelan, which, Morris judged, fell very soon: the queen at Rhuddlan paid two messengers who brought word of its fall on 24 January. ‘The mountain home was now pierced,’ Morris wrote; ‘a sacred spot, the birthplace of Llewelyn the Great, had been captured.’ Dolwyddelan was then given to Gruffudd ap Tudur as its constable.[[cite:t3pa-morris-1283]]",
        "Dafydd ap Gruffudd made Castell y Bere the centre of his resistance. It was besieged by Roger l’Estrange and William de Valence with more than three thousand men, and on 25 April its Welsh garrison surrendered. Morris noted that Cricieth and Harlech, Dolwyddelan and Bere were old Welsh fortresses, of which Harlech was largely rebuilt on the Edwardian model.[[cite:t3pa-morris-1283]]",
        "In November 1284, on the north shore of Cardigan Bay, Edward made Cricieth, Harlech and Bere free boroughs on the same terms. Cricieth and Harlech were each given £100 and thirty men, and Bere two hundred marks and forty men.[[cite:t3pa-morris-1283]]",
        "## A New Castle at Builth",
        "Where the crown had no Welsh castle to take, it built anew. Builth was kept by the king after 1277, and Morris tells how the castle was rebuilt from its foundations under Hywel ap Meurig, its constable, answerable only to the crown. It cost about £1,600 in four years. John of Radnor, who seems to have been its architect, was paid a shilling a day, and it rose with a great central tower and six small towers, with two big towers at the drawbridge, a hall, a chapel, kitchens, a smithy and stables. It was never captured.[[cite:t3pa-morris-builth]]",
        "When the Cymry rose again in 1294, the castle and town of Builth were blockaded. A small garrison of horse, crossbowmen and bowmen held out for six weeks, and the relief force got through only on its fifth attempt, about 12 November. In the north the Welsh were led by Madog, whom Morris calls a son of the late Prince Llywelyn, and their chief exploit was the seizure of Caernarfon. At the same time the Earl of Lincoln’s tenants of Denbigh rose, met the earl near Denbigh on 11 November and drove him out.[[cite:t3pa-morris-1294]]",
        "## Owain Before Caernarfon and Harlech",
        "Owain Glyndŵr tried Caernarfon more than once. Early in November 1401 he appeared before what Bradley called the ‘stubborn capital’ of Caernarfonshire, but John Bolde, reinforced with men and money and joined by the burghers of the town, beat off the attack.[[cite:t3pa-bradley-1401]]",
        "Little more than two years later Caernarfon was tested again. In the winter of 1403 and 1404, Arthur Bradley wrote, only twenty-eight men were inside its walls when Owain Glyndŵr, with a force of his own people and the French, threw himself against it with engines and scaling ladders. The constable, John Bolde, was away, and since not a man could be spared, a woman was sent to carry the news to Chester by word of mouth.[[cite:t3pa-bradley-harlech]]",
        "Harlech was in an equally hard plight. Its defenders fell to twenty-six, and by January to sixteen, as they held out against the Welsh under Hywel Fychan, and at last they sent word across the bay to Cricieth and to Conwy. Conwy, for its part, was assuring the king that four hundred more men would hold the castles until the spring. Owain came on from Caernarfon, parleyed with the garrison and offered terms, which all but seven accepted. The great castle of Edward I became Owain’s own home, and to his parliament at Machynlleth came four men from every cantref of Wales.[[cite:t3pa-bradley-harlech]]",
        "## Castles and the Cymry",
        "From Dolforwyn to Harlech, the story of these castles is not only one of the great builders. It is the story of the princes who raised their own strongholds in the mountains and on the rivers, and of the Cymry who, again and again, laid siege to the castles built to hold them, and took them. Many stand today as ruins on their rocks, and each one keeps a part of the story of Wales.",
    ],
    cy=[
        "## Dolforwyn, her y tywysog",
        "Ymhell cyn y gwarchaeau olaf hynny, bu ymladd am gestyll Cymru am bedwar can mlynedd, a daeth rhai o’r brwydrau caletaf yn oes Llywelyn ap Gruffudd. Daliai’r tywysog Geri a Chedewain, ac yn 1273 cododd gastell ei hun yn Nolforwyn uwchben Hafren, yng ngeiriau J. E. Lloyd ‘a challenge flung out to the royal walls of Montgomery’. Ar 23 Mehefin 1273 gorchmynnwyd iddo roi’r gorau i’r adeiladu, ond aeth y gwaith yn ei flaen.[[cite:t3pa-lloyd-powys]]",
        "Dengys y Brut y castell yng nghanol ei reolaeth ym Mhowys. Tua’r Pasg Bychan 1274 daeth Llywelyn i gastell Dolforwyn, gwysio Gruffudd ap Gwenwynwyn i’w gyfarfod yno, cymryd oddi arno Arwystli a thair tref ar ddeg o Gyfeiliog y tu hwnt i Ddyfi, a mynd â’i fab hynaf Owain gydag ef i Wynedd.[[cite:t3pa-brut-1274]]",
        "Pan ddaeth rhyfel yn 1277, cynlluniodd y brenin dair byddin yn erbyn Cymru, un ohonynt i Gastell Baldwin, Trefaldwyn, dan iarll Lincoln a Roger Mortimer. Rhoesant warchae ar Ddolforwyn, a dywed y Brut iddynt ei ennill wedi pythefnos o eisiau dŵr. Cyfrifodd J. E. Morris y llu a wthiodd ar hyd Hafren yn 148 o waywffyn, ac o hynny ymlaen deliid Dolforwyn a Buellt yn enw’r brenin.[[cite:t3pa-brut-1276,t3pa-morris-1277]]",
        "## Ynysoedd yn y Berfeddwlad",
        "Yn y gogledd wynebai cestyll y tywysog ddau o eiddo’r brenin. Yn haf 1256 daeth Edward, mab y brenin, o Gaer i weld ei gestyll yn Niserth a Degannwy. Tua 1 Tachwedd y flwyddyn honno croesodd Llywelyn afon Conwy, ac o fewn wythnos roedd wedi dwyn Gwynedd yn ôl i’w hen ffiniau, gan adael y ddau gastell, yng ngeiriau Lloyd, ‘enisled in the midst of what was now purely Welsh country’.[[cite:b3g-lloyd-1256]]",
        "Daliasant am saith mlynedd. Yn 1263, wedi gwarchae a ddechreuodd tua 1 Gorffennaf, cipiodd Llywelyn Ddiserth drwy ymosodiad ar 4 Awst a’i chwalu, ac ar 28 Medi agorodd gwarchodlu Degannwy, wedi’i lethu gan newyn, ei byrth. Nid oedd ‘a foot of land’, ysgrifennodd Lloyd, bellach ar ôl i Edward yng Ngogledd Cymru.[[cite:t3pa-lloyd-1263]]",
        "## Cestyll y mynyddoedd",
        "Ugain mlynedd yn ddiweddarach daeth y brenin am gestyll y mynyddoedd. Ym mis Ionawr 1283 gwnaeth Edward I ei wersyll ym Metws-y-Coed a rhoi gwarchae ar Ddolwyddelan, a syrthiodd yn fuan iawn, barnai Morris: talodd y frenhines yn Rhuddlan ddau negesydd a ddaeth â’r newydd am ei chwymp ar 24 Ionawr. ‘The mountain home was now pierced,’ ysgrifennodd Morris; ‘a sacred spot, the birthplace of Llewelyn the Great, had been captured.’ Rhoddwyd Dolwyddelan wedyn i Ruffudd ap Tudur yn gwnstabl.[[cite:t3pa-morris-1283]]",
        "Gwnaeth Dafydd ap Gruffudd Gastell y Bere yn ganolfan ei wrthsafiad. Rhoddwyd gwarchae arno gan Roger l’Estrange a William de Valence gyda mwy na thair mil o wŷr, ac ar 25 Ebrill ildiodd ei warchodlu Cymreig. Nododd Morris mai hen gaerau Cymreig oedd Cricieth a Harlech, Dolwyddelan a’r Bere, ac o’r rhain ailgodwyd Harlech i raddau helaeth yn null Edward.[[cite:t3pa-morris-1283]]",
        "Ym mis Tachwedd 1284, ar lan ogleddol Bae Ceredigion, gwnaeth Edward Gricieth, Harlech a’r Bere yn fwrdeistrefi rhydd ar yr un telerau. Cafodd Cricieth a Harlech £100 a deg ar hugain o wŷr yr un, a’r Bere ddau gan marc a deugain o wŷr.[[cite:t3pa-morris-1283]]",
        "## Castell newydd yn Llanfair-ym-Muallt",
        "Lle nad oedd gan y goron gastell Cymreig i’w gipio, adeiladodd o’r newydd. Cadwodd y brenin Fuellt wedi 1277, a dywed Morris i’r castell gael ei ailgodi o’i sylfeini dan Hywel ap Meurig, ei gwnstabl, a atebai i’r goron yn unig. Costiodd tua £1,600 mewn pedair blynedd. Telid swllt y dydd i John o Faesyfed, a ymddengys mai ef oedd ei bensaer, a chododd gyda thŵr canolog mawr a chwe thŵr bach, dau dŵr mawr wrth y bont godi, neuadd, capel, ceginau, gefail a stablau. Ni chipiwyd ef erioed.[[cite:t3pa-morris-builth]]",
        "Pan gododd y Cymry eto yn 1294, rhoddwyd castell a thref Buellt dan warchae. Daliodd gwarchodlu bach o wŷr meirch, bwasaethwyr croes a bwasaethwyr am chwe wythnos, ac ni lwyddodd y llu achub i dorri drwodd nes ei bumed cais, tua 12 Tachwedd. Yn y gogledd arweinid y Cymry gan Fadog, a eilw Morris yn fab i’r diweddar Dywysog Llywelyn, a’u camp bennaf oedd cipio Caernarfon. Yr un pryd cododd tenantiaid iarll Lincoln yn Ninbych, cyfarfod â’r iarll ger Dinbych ar 11 Tachwedd a’i yrru allan.[[cite:t3pa-morris-1294]]",
        "## Owain o flaen Caernarfon a Harlech",
        "Profodd Owain Glyndŵr Gaernarfon fwy nag unwaith. Yn gynnar ym mis Tachwedd 1401 daeth o flaen yr hyn a alwodd Bradley yn ‘stubborn capital’ Sir Gaernarfon, ond curodd John Bolde, wedi’i atgyfnerthu â gwŷr ac arian a chyda bwrdeisiaid y dref yn ymuno ag ef, yr ymosodiad yn ôl.[[cite:t3pa-bradley-1401]]",
        "Ychydig dros ddwy flynedd yn ddiweddarach profwyd Caernarfon eto. Yng ngaeaf 1403 a 1404, ysgrifennodd Arthur Bradley, dim ond wyth ar hugain o wŷr oedd o fewn ei muriau pan daflodd Owain Glyndŵr, gyda llu o’i bobl ei hun a’r Ffrancwyr, ei hun yn ei herbyn â pheiriannau ac ysgolion dringo. Roedd y cwnstabl, John Bolde, i ffwrdd, a chan na ellid hepgor yr un dyn, anfonwyd gwraig i gario’r newydd i Gaer ar lafar.[[cite:t3pa-bradley-harlech]]",
        "Roedd Harlech mewn cyfyngder cyn waethed. Syrthiodd ei hamddiffynwyr i chwech ar hugain, ac erbyn Ionawr i un ar bymtheg, wrth iddynt ddal allan yn erbyn y Cymry dan Hywel Fychan, ac o’r diwedd anfonasant air dros y bae i Gricieth ac i Gonwy. Roedd Conwy, o’i rhan hithau, yn sicrhau’r brenin y byddai pedwar cant yn rhagor o wŷr yn ddigon i ddal y cestyll hyd y gwanwyn. Daeth Owain ymlaen o Gaernarfon, trafod â’r gwarchodlu a chynnig telerau, a dderbyniwyd gan bawb ond saith. Daeth castell mawr Edward I yn gartref i Owain ei hun, ac i’w senedd ym Machynlleth daeth pedwar gŵr o bob cantref yng Nghymru.[[cite:t3pa-bradley-harlech]]",
        "## Y cestyll a’r Cymry",
        "O Ddolforwyn i Harlech, nid hanes yr adeiladwyr mawr yn unig yw hanes y cestyll hyn. Hanes y tywysogion ydyw, a gododd eu caerau eu hunain yn y mynyddoedd ac ar yr afonydd, a hanes y Cymry a fu, dro ar ôl tro, yn gwarchae ar y cestyll a godwyd i’w dal, ac yn eu cipio. Saif llawer ohonynt heddiw yn adfeilion ar eu creigiau, ac mae pob un yn cadw rhan o hanes Cymru.",
    ],
)
