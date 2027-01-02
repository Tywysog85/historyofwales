"""The Commote Courts of Gwynedd: one shared ten-minute page for nine smaller royal courts (llysoedd and maerdrefi) of the
princes of Gwynedd, each too little recorded for a page of its own (Ifan, 6 and 7 December 2026: "All the homes and palaces
of the Kings and princes need pages", "Add the royal palaces"). Same format as src/place_long_palace_llys_nefyn.py; the place
id is "gwynedd-commote-courts", so the page is place-gwynedd-commote-courts.html.

New sources, prefix gcc-, each opened and read on 7 December 2026: J. E. Lloyd, A History of Wales (1911), vols. I and II,
the Internet Archive text (vol. I pp. 114, 119, 231–238, 245–246; vol. II pp. 464–467, 746, 749); Samuel Lewis, A
Topographical Dictionary of Wales (1834), the Internet Archive text (Northop, Dolbenmaen, Llanbadrig, Llanddeiniolen,
Llanfor, Caernarvonshire); the Royal Commission's Inventory of the Ancient Monuments of Merioneth (1921), the Internet
Archive text (No. 367 Pabell Llywarch Hen, No. 568 Castell Prysor); the Gatehouse gazetteer records for Llys Edwin (326),
Dolbenmaen (102) and Castell Prysor (509); the Dictionary of Welsh Biography on Edwin of Tegeingl and on Sir Gruffudd Llwyd.
Older keys reused: nfy-lloyd-llys (how a llys worked), f11a-lewis-trefriw, g23-lewis-trawsfynydd, t3a-lewis-pwllheli,
t3d-lewis-penrhoslligwy, td2611e-cadw-dinlligwy.
All nine courts asked for are here. Left out for want of a source that could be opened here: the Coflein, Cadw scheduling
and Gwynedd and Clwyd-Powys Archaeological Trust records (refused the fetch or failed), the CPAT reports on the 2014–17
digs at Llys Edwin, and any firm charter of the princes dated at Trefriw, Penrhos Lligwy or Pwllheli. Lewis's tale that
Sir Gruffudd Llwyd was put to death after an attack on Mold is left out: the Dictionary of Welsh Biography shows him
alive and in office long after, dying in 1335.
House rules (EDITORIAL.md): proud of the princes of Gwynedd; the Cymry, Cymraeg; English place names on English pages;
miles, not km; evidence labels only "early chronicle", "archaeology", "recorded".
"""
from person_long_common import src

LONG, CITES = {}, {}

_LLOYD_T = "A History of Wales from the Earliest Times to the Edwardian Conquest"
_LLOYD_BY = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_V1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_V2 = "https://archive.org/details/historyofwalesfr02lloyuoft"


def _l(key, vol, pages, note_en, note_cy):
    CITES[key] = src("Lloyd, History of Wales", "Lloyd, History of Wales", f"{_LLOYD_T}, vol. {vol}, {pages}", _LLOYD_BY[0], _LLOYD_BY[1],
                     note_en, note_cy, url=_V1 if vol == "I" else _V2)


_LEWIS_BY = ("Samuel Lewis, A Topographical Dictionary of Wales (London: S. Lewis and Co., 1834); Internet Archive",
             "Samuel Lewis, A Topographical Dictionary of Wales (Llundain: S. Lewis and Co., 1834); Internet Archive")
_LW1 = "https://archive.org/details/topographicaldic11lewi"
_LW2 = "https://archive.org/details/topographicaldic12lewi"


def _lw(key, title, vol_url, note_en, note_cy):
    CITES[key] = src("Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", title, _LEWIS_BY[0], _LEWIS_BY[1],
                     note_en, note_cy, url=vol_url)


_INV_BY = ("Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire, Inventory VI: County of "
           "Merioneth (London: HMSO, 1921); Internet Archive",
           "Comisiwn Brenhinol Henebion Cymru, Rhestr VI: Sir Feirionnydd (Llundain: HMSO, 1921); Internet Archive")
_INV = "https://archive.org/details/inventoryofanci06roya"
_GH_BY = ("Philip Davis, The Gatehouse gazetteer of medieval fortifications (gatehouse-gazetteer.info)",
          "Philip Davis, gazetïer Gatehouse o amddiffynfeydd canoloesol (gatehouse-gazetteer.info)")

# ---------- Lloyd ----------
_l("gcc-lloyd-anglesey", "I", "pp. 231–232",
   "There were other royal courts in Anglesey than Aberffraw: in Talybolion, Cemais commanded the little harbour of Porth "
   "Wygyr, widely known in the Middle Ages as the northernmost point of Wales (the ‘portus Yoiger’ of Gerald); Twrcelyn had "
   "its royal manor at Penrhos Lligwy; Llanfaes was the court of Tindaethwy, and Rhosyr the centre of the commote of Menai; "
   "this was in keeping with the rule that each commote should have its own llys or royal vill, where the lord of the "
   "country received the renders of the men of that commote, whether freemen or serfs.",
   "Roedd llysoedd brenhinol eraill ym Môn heblaw Aberffraw: yn Nhalybolion, Cemais a reolai harbwr bach Porth Wygyr, a "
   "adwaenid yn yr Oesoedd Canol fel pwynt mwyaf gogleddol Cymru (‘portus Yoiger’ Gerallt); ym Mhenrhos Lligwy yr oedd "
   "maenor frenhinol Twrcelyn; Llan-faes oedd llys Tindaethwy, a Rhosyr ganolfan cwmwd Menai; roedd hyn yn unol â’r rheol "
   "fod gan bob cwmwd ei lys neu ei dref frenhinol ei hun, lle derbyniai arglwydd y wlad renti gwŷr y cwmwd hwnnw, yn "
   "rhyddion ac yn gaethion.")
_l("gcc-lloyd-cemais-chapel", "II", "p. 746",
   "Llywelyn ap Gruffudd was on the best of terms with the religious orders; in 1274 seven Cistercian abbots defended him "
   "before the pope as a vigorous champion of their order; he gave Aberconwy the royal chapels of Llanbadrig and Llanbeblig, "
   "attached to his courts of Cemais and Caernarfon, and was often helped by Cistercian abbots in the business of state.",
   "Roedd Llywelyn ap Gruffudd ar delerau da iawn â’r urddau crefyddol; yn 1274 amddiffynnodd saith abad Sistersaidd ef "
   "gerbron y pab fel hyrwyddwr egnïol i’w hurdd; rhoddodd i Aberconwy gapeli brenhinol Llanbadrig a Llanbeblig, ynghlwm "
   "wrth ei lysoedd yng Nghemais a Chaernarfon, a chafodd help abadau Sistersaidd yn aml ym materion y wladwriaeth.")
_l("gcc-lloyd-arllechwedd", "I", "p. 236",
   "Nant Conwy lay west of the Conwy from Dolgarrog to its source; the royal court of Arllechwedd was at Aber Gwyngregyn, a "
   "favourite home of the later rulers of Gwynedd; Trefriw, perched on the hillside just above the highest reach of the tidal "
   "Conwy, was the manor of Nant Conwy when the district came into English hands, but Dolwyddelan must at one time have been "
   "the chief stronghold of the lord of the commote.",
   "Gorweddai Nant Conwy i’r gorllewin o afon Conwy o Ddolgarrog hyd ei tharddiad; yn Aber Gwyngregyn yr oedd llys brenhinol "
   "Arllechwedd, hoff gartref rheolwyr diweddarach Gwynedd; Trefriw, ar y llethr uwchlaw pen uchaf rhan lanwol afon Conwy, "
   "oedd maenor Nant Conwy pan ddaeth y fro i ddwylo’r Saeson, ond mae’n rhaid mai Dolwyddelan fu ar un adeg brif amddiffynfa "
   "arglwydd y cwmwd.")
_l("gcc-lloyd-llyn", "I", "p. 237",
   "The commote of Llŷn that skirted Cardigan Bay from St Tudwal’s Islands to the river Erch first bore the name of Cunedda’s "
   "son Afloeg, but Afloegion became Gaflogion and Cafflogion; Pwllheli, under the name Porthely in the Record of Caernarvon, "
   "was the ancient centre of this commote; the court of Cymydmaen was at Neigwl, where a farm near Llandegwning still bore the "
   "name Maerdref.",
   "Enw cyntaf y cwmwd yn Llŷn a ddilynai lan Bae Ceredigion o Ynysoedd Tudwal hyd afon Erch oedd enw Afloeg fab Cunedda, "
   "ond trodd Afloegion yn Gaflogion ac yn Gafflogion; Pwllheli, dan yr enw Porthely yn Record of Caernarvon, oedd hen "
   "ganolfan y cwmwd; yn Neigwl yr oedd llys Cymydmaen, lle mae fferm ger Llandegwning yn dal i ddwyn yr enw Maerdref.")
_l("gcc-lloyd-eifionydd", "I", "p. 238",
   "Dunoding, the portion of Cunedda’s son Dunod, was cut in two by the Traeth Mawr into Eifionydd and Ardudwy; Eifionydd, "
   "named after Dunod’s son Eifion, lay between the Erch and the Traeth; in historical times the home of its lords was on the "
   "rock now crowned by Criccieth Castle, ‘though there is reason to think that the mound at Dolbenmaen marks the site of an "
   "earlier royal residence’; Ardudwy was large but thinly peopled, chiefly moor and mountain, with Harlech and Mur y "
   "Castell among its famous places.",
   "Rhannwyd Dunoding, rhan Dunod fab Cunedda, yn ddau gan y Traeth Mawr, yn Eifionydd ac Ardudwy; gorweddai Eifionydd, a "
   "enwyd ar ôl Eifion fab Dunod, rhwng yr Erch a’r Traeth; yn y cyfnod hanesyddol roedd cartref ei harglwyddi ar y graig lle "
   "saif castell Cricieth heddiw, ‘er bod rheswm dros gredu bod y domen yn Nolbenmaen yn nodi safle preswylfa frenhinol "
   "gynharach’; roedd Ardudwy yn fawr ond yn denau ei phobl, yn rhostir a mynydd gan mwyaf, a Harlech a Mur y Castell ymhlith "
   "ei mannau enwog.")
_l("gcc-lloyd-arfon", "I", "pp. 233–235",
   "The cantref of Arfon, ‘the land over against Môn’, ran from Yr Eifl to the Cegin and far into Eryri; the men of Arfon "
   "claimed the right to lead the van in the hostings of Gwynedd and to sleep in the neuadd with the royal heir when they came "
   "to the king’s court; the cantref was divided along the river Gwyrfai into Uwch Gwyrfai and Is Gwyrfai; the old fort at "
   "Caernarfon was its ancient centre, though later eclipsed by Dolbadarn, and the Record of Caernarvon shows the tenants of Is "
   "Gwyrfai joining in the upkeep of the manor of Dolbadarn.",
   "Ymestynnai cantref Arfon, ‘y wlad gyferbyn â Môn’, o’r Eifl i’r Gegin ac ymhell i mewn i Eryri; hawliai gwŷr Arfon yr "
   "hawl i flaenori ym myddinoedd Gwynedd ac i gysgu yn y neuadd gyda’r edling pan ddeuent i lys y brenin; rhannwyd y cantref "
   "ar hyd afon Gwyrfai yn Uwch Gwyrfai ac Is Gwyrfai; yr hen gaer yng Nghaernarfon oedd ei hen ganolfan, er i Ddolbadarn ei "
   "chysgodi wedyn, ac mae Record of Caernarvon yn dangos tenantiaid Is Gwyrfai yn cyfrannu at gynnal maenor Dolbadarn.")
_l("gcc-lloyd-dinorwig", "I", "p. 119",
   "Sir John Rhŷs thought the Ordovices shared in Cunedda’s coming; Lloyd notes that Rhyd Orddwy near Rhyl, Cantref Orddwyf, an "
   "old name of Meirionydd, and Dinorwig, found as Dinorddwig, seem to mark their progress.",
   "Credai Syr John Rhŷs fod yr Ordoficiaid yn rhan o ddyfodiad Cunedda; noda Lloyd fod Rhyd Orddwy ger y Rhyl, Cantref "
   "Orddwyf, hen enw ar Feirionnydd, a Dinorwig, a geir fel Dinorddwig, fel petaent yn nodi eu llwybr.")
_l("gcc-lloyd-penllyn", "I", "pp. 245–246",
   "Penllyn, which in the end fell to Gwynedd in the days of Llywelyn ab Iorwerth, was a land rich in old memories; Llywarch "
   "Hen, warrior and poet, is said to have lived there in the sixth century and to have held his court on the mound near "
   "Llanfor church that bears his name; ‘Pabell Llywarch Hen’, a stone enclosure, and ‘Castell Llywarch’, a mound, have long "
   "been known at Llanfor; Caer Gai may have been the royal home at the head of the lake that gave Penllyn its name, though "
   "in later times Bala was the seat of the chief stronghold of the region.",
   "Roedd Penllyn, a ddaeth i Wynedd yn y diwedd yn nyddiau Llywelyn ab Iorwerth, yn wlad gyfoethog mewn hen atgofion; "
   "dywedir i Lywarch Hen, rhyfelwr a bardd, fyw yno yn y chweched ganrif a chynnal ei lys ar y domen ger eglwys Llanfor sy’n "
   "dwyn ei enw; mae ‘Pabell Llywarch Hen’, cylch o gerrig, a ‘Chastell Llywarch’, tomen, yn hysbys yn Llanfor ers amser; "
   "efallai mai Caer Gai oedd y cartref brenhinol ym mhen y llyn a roes ei enw i Benllyn, er mai’r Bala oedd sedd prif "
   "amddiffynfa’r fro yn ddiweddarach.")
_l("gcc-lloyd-llanfor-1274", "II", "p. 749",
   "In April 1274 Llywelyn ap Gruffudd, having called a question before his council at Rhuddlan, appointed a further hearing "
   "of it ‘to take place at Llanfor in Penllyn’.",
   "Ym mis Ebrill 1274, wedi galw mater gerbron ei gyngor yn Rhuddlan, trefnodd Llywelyn ap Gruffudd wrandawiad pellach arno "
   "‘i’w gynnal yn Llanfor ym Mhenllyn’.")
_l("gcc-lloyd-penrhos-stone", "I", "p. 114",
   "Among the early Christian inscribed stones of Anglesey in Latin capitals is the stone at Penrhos Lligwy bearing the name "
   "‘Maccudecceti’.",
   "Ymhlith hen gerrig Cristnogol arysgrifedig Môn mewn priflythrennau Lladin mae’r garreg ym Mhenrhos Lligwy sy’n dwyn yr "
   "enw ‘Maccudecceti’.")
_l("gcc-lloyd-angharad", "II", "pp. 464–465",
   "By his wife Angharad, the flaxen-haired (‘walltwen’) daughter of Owain ab Edwin, whom he married about 1095, Gruffudd ap "
   "Cynan had three sons, Cadwallon, Owain and Cadwaladr, and five daughters, among them Gwenllian, wife of Gruffudd ap Rhys.",
   "O’i wraig Angharad, merch walltwen Owain ab Edwin, a briododd tua 1095, cafodd Gruffudd ap Cynan dri mab, Cadwallon, "
   "Owain a Chadwaladr, a phump o ferched, yn eu plith Gwenllian, gwraig Gruffudd ap Rhys.")
_l("gcc-lloyd-tegeingl", "II", "pp. 465–467",
   "In 1118 the sons of Owain ab Edwin were lords of the cantref of Dyffryn Clwyd; by 1124 Dyffryn Clwyd had been joined to "
   "Gwynedd, and the house of Edwin of Tegeingl ended as a ruling dynasty, having stood in the border lands between Gwynedd "
   "and Powys.",
   "Yn 1118 meibion Owain ab Edwin oedd arglwyddi cantref Dyffryn Clwyd; erbyn 1124 roedd Dyffryn Clwyd wedi’i uno â "
   "Gwynedd, a daeth tŷ Edwin o Degeingl i ben fel llinach o reolwyr, wedi sefyll yn y gororau rhwng Gwynedd a Phowys.")

# ---------- Lewis, 1834 ----------
_lw("gcc-lewis-northop", "Northop (North-Hope), vol. II", _LW2,
    "Northop was called by the Welsh Llan-Eurgain, from its first church of St Eurgain, niece of St Asaph; it lies on the Dee "
    "estuary, where the roads from Chester to Holyhead and from Mold to Holywell cross near the church; the church of St Peter, "
    "built in 1571, with a tower ninety-eight feet high, has a chapel of St Mary with old monuments, the most ancient bearing "
    "the effigy of ‘Edwyn ab Gronow, Prince of Tegengl, who died in 1073’.",
    "Llan-Eurgain oedd enw’r Cymry ar Northop, ar ôl ei heglwys gyntaf i Eurgain, nith Sant Asaff; saif ar aber y Ddyfrdwy, lle "
    "mae’r ffyrdd o Gaer i Gaergybi ac o’r Wyddgrug i Dreffynnon yn croesi ger yr eglwys; mae gan eglwys San Pedr, a godwyd yn "
    "1571, â thŵr naw deg wyth troedfedd o uchder, gapel Mair â hen gofebion, a’r hynaf yn dwyn delw ‘Edwyn ab Gronow, Tywysog "
    "Tegeingl, a fu farw yn 1073’.")
_lw("gcc-lewis-dolbenmaen", "Dolbenmaen (Dol-Ben-Maen), vol. I", _LW1,
    "Dolbenmaen, in the hundred of Eifionydd, five miles from Tremadog on the road from Caernarfon; the church of St Beuno; "
    "not far from the church is a circular artificial mound of earth on which stood a castle, apparently built to guard the "
    "pass of the valley, though no remains of the building are left; at Ystumcegid nearby are three great cromlechs.",
    "Dolbenmaen, yng nghwmwd Eifionydd, bum milltir o Dremadog ar y ffordd o Gaernarfon; eglwys Sant Beuno; heb fod ymhell o’r "
    "eglwys mae tomen gron o bridd wedi’i chodi gan ddyn, lle safai castell, a godwyd i warchod bwlch y dyffryn yn ôl pob "
    "golwg, er nad oes dim o’r adeilad ar ôl; yn Ystumcegid gerllaw mae tair cromlech fawr.")
_lw("gcc-lewis-llanbadrig", "Llanbadrig (Llan-Badrig), vol. II", _LW2,
    "Llanbadrig, in the hundred of Talybolion, Anglesey, takes its name from its church of St Patrick, who, the story goes, was "
    "held in Anglesey on his way to Ireland and founded here in 440 the first Christian church in the island; the church stands "
    "so near the shore that north-westerly gales break over it; the Middle Mouse, a mile off, is called Ynys Badrig, from "
    "which St Patrick is said to have sailed for Dublin; the parish is in two parts, Llanbadrig-Clegyrog and Llanbadrig-Cemaes.",
    "Mae Llanbadrig, yng nghwmwd Talybolion, Môn, yn cael ei enw o’i eglwys i Badrig, a gadwyd ym Môn, yn ôl yr hanes, ar ei "
    "ffordd i Iwerddon, ac a sefydlodd yma yn 440 yr eglwys Gristnogol gyntaf yn yr ynys; saif yr eglwys mor agos at y lan nes "
    "bod y stormydd o’r gogledd-orllewin yn torri drosti; gelwir Ynys Badrig, filltir o’r lan, felly am mai oddi yno, meddir, "
    "yr hwyliodd Padrig i Ddulyn; mae’r plwyf yn ddwy ran, Llanbadrig-Clegyrog a Llanbadrig-Cemaes.")
_lw("gcc-lewis-dinorwig", "Llanddeiniolen (Llan-Ddeiniolen), vol. II, and Caernarvonshire, vol. I", _LW2,
    "Near Llyn Padarn are the remains of Llys Dinorwig, ‘an ancient palace, and formerly the residence of Prince Llewelyn ab "
    "Grufydd’, which with the manor of that name Edward I gave to Gruffudd Llwyd of Tregarnedd in Anglesey; the manor later "
    "passed to Sir William Williams of Vaynol and so to the Assheton Smith family; the hillfort of Dinas Dinorwig, now Pen "
    "Dinas, stands in the same parish of St Deiniolen; the county article says Llys Dinorwig is said to have been a palace of "
    "Llywelyn ap Gruffudd, who also had a residence at Aber.",
    "Ger Llyn Padarn mae olion Llys Dinorwig, ‘hen balas, a chartref y Tywysog Llywelyn ap Gruffudd gynt’, a roddodd Edward I, "
    "gyda’r faenor o’r un enw, i Ruffudd Llwyd o Dregarnedd ym Môn; aeth y faenor wedyn i Syr William Williams o’r Faenol ac "
    "felly i deulu Assheton Smith; saif bryngaer Dinas Dinorwig, Pen Dinas heddiw, yn yr un plwyf, plwyf Deiniolen; dywed "
    "erthygl y sir y dywedir mai palas Llywelyn ap Gruffudd oedd Llys Dinorwig, a oedd hefyd â chartref yn Aber.")
_lw("gcc-lewis-llanfor", "Llanvawr (Llan-Vawr), vol. II", _LW2,
    "Llanfor, near Bala, looks west to Arenig and Aran; on the left is Rhiwaedog, ‘the bloody brow’, where tradition places a "
    "battle in which Llywarch Hen lost the last of his sons; near the village is Pabell Llywarch Hen, ‘the tent of Llywarch the "
    "aged’, a circle of large stones, where he is said to have rested after the battle and finished his elegy for his sons; "
    "Llywarch Hen is said to have been buried here; a stone in the church bears the words ‘Cavos Eniarcii’.",
    "Mae Llanfor, ger y Bala, yn edrych tua’r gorllewin at Arenig ac Aran; ar y chwith mae Rhiwaedog, lle mae traddodiad yn "
    "gosod brwydr pan gollodd Llywarch Hen yr olaf o’i feibion; ger y pentref mae Pabell Llywarch Hen, cylch o gerrig mawr, "
    "lle y dywedir iddo orffwys wedi’r frwydr a gorffen ei farwnad i’w feibion; dywedir i Lywarch Hen gael ei gladdu yma; mae "
    "carreg yn yr eglwys yn dwyn y geiriau ‘Cavos Eniarcii’.")

# ---------- Royal Commission, Merioneth, 1921 ----------
CITES["gcc-dwb-lmorris"] = src(
    "DWB: Lewis Morris", "Y Bywgraffiadur: Lewis Morris", "MORRIS, LEWIS (1701–1765), poet, scholar, surveyor",
    "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
    "Born in 1701 (christened 2 March 1700/1) in the parish of Llanfihangel Tre’r Beirdd, Anglesey; in his twenties he was still living with his parents at Pentrerianell, working as a land surveyor; from 1737 he surveyed the harbours of Wales for the navy office.",
    "Ganed yn 1701 (bedyddiwyd 2 Mawrth 1700/1) ym mhlwyf Llanfihangel Tre’r Beirdd, Môn; yn ei ugeiniau roedd yn dal i fyw gyda’i rieni ym Mhentre-eiriannell, yn dirfesurydd; o 1737 bu’n arolygu porthladdoedd Cymru i swyddfa’r llynges.",
    url="https://biography.wales/article/s-MORR-LEW-1701")

CITES["gcc-inv-prysor"] = src(
    "RCAHMW, Merioneth Inventory", "Comisiwn Brenhinol, Rhestr Meirionnydd", "No. 568, Castell Prysor", _INV_BY[0], _INV_BY[1],
    "The mound-castle of Cwm Prysor stands about 100 yards from the little river Prysor, built of the valley’s stones mixed "
    "with earth and carefully faced with stones the size of a man’s head; about 25 feet high and 40 feet across the top; on "
    "the north a small raised court, 50 by 60 feet, and beyond it an enclosure about 70 by 30 feet, both of one build with the "
    "mound; visited 2 September 1913; probably the ‘Sinadon’ (Snowdon) castle of the English records; Prysor lay in the Forest "
    "of Snowdon and the chief forester doubtless lived at the castle; probably built by a Welsh ruler, possibly Gruffudd ap "
    "Cynan, in answer to the Norman mound at Tomen y Mur.",
    "Saif castell tomen Cwm Prysor tua 100 llath o afon fach Prysor, wedi’i godi o gerrig y cwm yn gymysg â phridd a’i wynebu’n "
    "ofalus â cherrig maint pen dyn; tua 25 troedfedd o uchder a 40 troedfedd ar draws y pen; i’r gogledd mae cwrt bach "
    "uchel, 50 wrth 60 troedfedd, a thu hwnt iddo gae tua 70 wrth 30 troedfedd, y ddau o’r un gwaith â’r domen; ymwelwyd 2 "
    "Medi 1913; ‘Sinadon’ (Snowdon) cofnodion Lloegr yn ôl pob tebyg; roedd Prysor yn Fforest Eryri ac roedd y prif "
    "fforestwr yn byw yn y castell yn ddiau; codwyd ef yn ôl pob tebyg gan reolwr Cymreig, Gruffudd ap Cynan efallai, yn ateb "
    "i domen y Normaniaid yn Nhomen y Mur.",
    url=_INV)
CITES["gcc-inv-llanfor"] = src(
    "RCAHMW, Merioneth Inventory", "Comisiwn Brenhinol, Rhestr Meirionnydd", "No. 367, Pabell Llywarch Hen, Llanfor",
    _INV_BY[0], _INV_BY[1],
    "Pabell Llywarch Hen is now a group of five tall stone pillars in the yard of the farm of Pen-isa’r-llan, beside the "
    "churchyard, moved there before about 1700, when Edward Lhuyd saw them ‘now in the stackyard’; about 140 yards north of "
    "the church, on the rising ground behind Pen-ucha’r-llan, is a circular earthwork almost wholly surrounded by a bank 9 to "
    "12 feet high, with a ditch outside; visited 15 May 1913.",
    "Mae Pabell Llywarch Hen heddiw yn grŵp o bum colofn garreg dal yng nghadlas fferm Pen-isa’r-llan, wrth y fynwent, a "
    "symudwyd yno cyn tua 1700, pan welodd Edward Lhuyd hwy ‘yn awr yn gadles’; tua 140 llath i’r gogledd o’r eglwys, ar y "
    "tir uchel y tu ôl i Ben-ucha’r-llan, mae gwrthglawdd crwn bron wedi’i amgylchynu gan glawdd 9 i 12 troedfedd o uchder, "
    "a ffos y tu allan; ymwelwyd 15 Mai 1913.",
    url=_INV)

# ---------- Gatehouse ----------
CITES["gcc-gh-llysedwin"] = src(
    "Gatehouse gazetteer", "Gazetïer Gatehouse", "Llys Edwin, Northop", _GH_BY[0], _GH_BY[1],
    "Grid reference SJ23646933; a probable fortified manor house, scheduled (FL023), with masonry footings inside a rectangular "
    "moated enclosure about 58 by 54 metres, a second moat to the south-west, a possible fishpond about 86 by 18 metres and "
    "earthworks that may mark a garden; excavation in 1931 (T. A. Glenn) showed a moated house of several phases, with finds of "
    "the late 13th and early 14th centuries; possibly the fortified house of Edwin of Tegeingl named in Domesday Book.",
    "Cyfeirnod grid SJ23646933; maenordy caerog tebygol, heneb gofrestredig (FL023), â sylfeini carreg o fewn lloc petryal â "
    "ffos tua 58 wrth 54 metr, ail ffos i’r de-orllewin, pwll pysgod posibl tua 86 wrth 18 metr a gwrthgloddiau a all nodi "
    "gardd; dangosodd cloddio yn 1931 (T. A. Glenn) dŷ â ffos o sawl cyfnod, gyda darganfyddiadau o ddiwedd y 13eg a dechrau’r "
    "14eg ganrif; tŷ caerog Edwin o Degeingl a enwir yn Llyfr Domesday, efallai.",
    url="https://gatehouse-gazetteer.info/Welshsites/326.html")
CITES["gcc-gh-dolbenmaen"] = src(
    "Gatehouse gazetteer", "Gazetïer Gatehouse", "Dolbenmaen Castle (Tomen)", _GH_BY[0], _GH_BY[1],
    "Grid reference SH50654307; a steep, roughly round mound about 36 metres across and about 6 to 6.6 metres high, on a low "
    "ridge by the river Dwyfor at a fordable crossing on an important route; loose stones suggest masonry on the top; thought "
    "to be tied to a llys; it became the maerdref of the commote of Eifionydd and a royal home of the princes until about 1230, "
    "when Llywelyn the Great moved the court to Criccieth; St Mary’s church may have begun as the chapel of the llys; Plas "
    "Dolbenmaen may stand on a medieval house site.",
    "Cyfeirnod grid SH50654307; tomen serth, gron fwy neu lai, tua 36 metr ar draws a thua 6 i 6.6 metr o uchder, ar gefnen "
    "isel wrth afon Dwyfor ger rhyd ar lwybr pwysig; mae cerrig rhydd yn awgrymu gwaith maen ar ei phen; credir ei bod ynghlwm "
    "wrth lys; daeth yn faerdref cwmwd Eifionydd ac yn gartref brenhinol i’r tywysogion hyd tua 1230, pan symudodd Llywelyn "
    "Fawr y llys i Gricieth; efallai mai capel y llys oedd eglwys Fair ar y dechrau; efallai fod Plas Dolbenmaen ar safle tŷ "
    "canoloesol.",
    url="https://gatehouse-gazetteer.info/Welshsites/102.html")
CITES["gcc-gh-prysor"] = src(
    "Gatehouse gazetteer", "Gazetïer Gatehouse", "Castell Prysor", _GH_BY[0], _GH_BY[1],
    "Grid reference SH75783687; a mound made from a rock outcrop on a spur above the Prysor valley, about 40 to 50 metres "
    "across, with ruins of buildings, terraces and enclosures to the west and east; thought to have been a princely court or "
    "llys, perhaps of Prince Llywelyn’s line; Edward I stayed here while touring his new lands after 1282 and wrote a letter "
    "from it on 1 July 1284; scheduled monument ME045.",
    "Cyfeirnod grid SH75783687; tomen wedi’i gwneud o frigiad craig ar drwyn uwchben cwm Prysor, tua 40 i 50 metr ar draws, "
    "ag olion adeiladau, terasau a llociau i’r gorllewin a’r dwyrain; credir mai llys tywysogaidd ydoedd, o linach y Tywysog "
    "Llywelyn efallai; arhosodd Edward I yma wrth deithio ei diroedd newydd wedi 1282 ac ysgrifennodd lythyr oddi yma ar 1 "
    "Gorffennaf 1284; heneb gofrestredig ME045.",
    url="https://gatehouse-gazetteer.info/Welshsites/509.html")

# ---------- Dictionary of Welsh Biography ----------
CITES["gcc-dwb-edwin"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Edwin (d. 1073), lord or prince of Tegeingl",
    "Sir William Llewelyn Davies, Dictionary of Welsh Biography (1959)", "Syr William Llewelyn Davies, Y Bywgraffiadur Cymreig (1959)",
    "Edwin, lord or prince of Tegeingl (the commotes of Rhuddlan, Coleshill and Prestatyn), died 1073; founder of one of the "
    "Fifteen Noble Tribes of North Wales; some pedigrees make him a great-great-grandson of Hywel Dda; he married Iwerydd, "
    "sister of Bleddyn ap Cynfyn; his sons were Owain, Uchdryd and Hywel; many North Wales families, the Mostyns among them, "
    "claimed descent from him.",
    "Edwin, arglwydd neu dywysog Tegeingl (cymydau Rhuddlan, Cwnsyllt a Phrestatyn), bu farw 1073; sylfaenydd un o Bymtheg "
    "Llwyth Gwynedd; mae rhai achau yn ei wneud yn or-or-ŵyr i Hywel Dda; priododd Iwerydd, chwaer Bleddyn ap Cynfyn; ei "
    "feibion oedd Owain, Uchdryd a Hywel; hawliodd llawer o deuluoedd y Gogledd, y Mostyniaid yn eu plith, eu bod yn disgyn "
    "ohono.",
    url="https://biography.wales/article/s-EDWI-N00-1073")
CITES["gcc-dwb-gruffudd-llwyd"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Sir Gruffudd Llwyd (d. 1335)",
    "Sir John Goronwy Edwards, Dictionary of Welsh Biography (1959)", "Syr John Goronwy Edwards, Y Bywgraffiadur Cymreig (1959)",
    "Great-grandson of Ednyfed Fychan, seneschal of Llywelyn ab Iorwerth; described in Welsh pedigrees as lord of Tregarnedd "
    "in Anglesey and of Dinorwig in Caernarfonshire; already a knight when in 1301 he did homage to Edward of Caernarfon as the "
    "new prince of Wales; served as sheriff, forester and commissioner of array, and in Flanders and Scotland; died shortly "
    "before 12 July 1335.",
    "Gor-ŵyr Ednyfed Fychan, distain Llywelyn ab Iorwerth; fe’i disgrifir yn yr achau fel arglwydd Tregarnedd ym Môn a "
    "Dinorwig yn Sir Gaernarfon; roedd eisoes yn farchog pan dalodd wrogaeth yn 1301 i Edward o Gaernarfon fel tywysog newydd "
    "Cymru; gwasanaethodd fel siryf, fforestwr a chomisiynydd arfau, ac yn Fflandrys a’r Alban; bu farw ychydig cyn 12 "
    "Gorffennaf 1335.",
    url="https://biography.wales/article/s-GRUF-LLW-1335")


LONG["gwynedd-commote-courts"] = dict(
    en=[
        "Everyone knows the great names among the royal homes of Gwynedd: Aberffraw, Abergwyngregyn, Llys Rhosyr, Nefyn. "
        "But they were only the best remembered links in a long chain. The princes of Gwynedd ruled a land of cantrefs and "
        "commotes, and the rule was that every commote had its own llys, a royal court where the lord of the country came to "
        "receive what the people of that commote owed him, free men and bondmen alike.[[cite:gcc-lloyd-anglesey]] Many of "
        "these courts left little behind: a mound in a field, a farm name, a line in an old survey, a story told in the parish. "
        "This page gathers nine of them, from the far north of Anglesey to the edge of the Dee, so that each can take its "
        "place in the story of the princes.",
        "|| The rule | Every commote had its own llys or royal vill[[cite:gcc-lloyd-anglesey]]",
        "|| The courts | Llys Edwin, Cemaes, Penrhos Lligwy, Dolbenmaen, Trefriw, Castell Prysor, Llanfor, Llys Dinorwig, Pwllheli",
        "|| Who held them | The princes of Gwynedd, from Gruffudd ap Cynan to Llywelyn ap Gruffudd[[cite:gcc-lloyd-cemais-chapel,gcc-gh-dolbenmaen]]",
        "|| What is left | Mounds, moats, earthworks, churches and place names[[cite:gcc-gh-llysedwin,gcc-inv-prysor,gcc-inv-llanfor]]",
        "## The Princes on the Move",
        "A prince of Gwynedd did not sit in one palace all year. He travelled with his household round his land, staying at "
        "one court after another. Each cantref fed him with food renders twice a year, and every court had its own lands "
        "round it: pastures for the prince’s herds, the board land ploughed to feed his table, and the maerdref, the hamlet at "
        "the gates where the bondmen who worked that land lived under the maer biswail.[[cite:nfy-lloyd-llys]]",
        "The court itself was a group of timber buildings inside a strong wall. A porter kept the gate, a watchman stood guard "
        "from the evening horn until morning, and in the middle stood the neuadd, the great hall on its six wooden posts, where "
        "the prince ate with his household and listened to his poets.[[cite:nfy-lloyd-llys]] When the prince was away the "
        "court did not fall silent. His officers lived there, gathered his dues, kept his peace and held his courts of law.",
        "So when the prince rode from one commote to the next, he was not wandering. He was going round the very frame of his "
        "kingdom. Each llys was the place where a commote met its ruler, and where its people could see the prince in his hall. "
        "The nine courts on this page are less famous than Aberffraw, but each of them was once that meeting place for its own "
        "corner of Gwynedd.",
        "-> place-aberffraw.html | Aberffraw, the chief court of Gwynedd",
        "-> place-llysrhosyr.html | Llys Rhosyr, the court in Anglesey you can walk through",
        "-> place-llys-nefyn.html | Llys Nefyn, the court of Dinllaen",
        "## Llys Edwin, Northop: The Court of Tegeingl",
        "The journey begins in the east, in Tegeingl, the cantref between the Clwyd and the Dee. Its commotes were Rhuddlan, "
        "Coleshill and Prestatyn, and in the eleventh century its lord was Edwin, called lord or prince of Tegeingl, who died in "
        "1073. Edwin married Iwerydd, sister of Bleddyn ap Cynfyn, king of Gwynedd and Powys, and some pedigrees make him a "
        "descendant of Hywel Dda. He was remembered as the founder of one of the Fifteen Noble Tribes of North Wales, and many "
        "families of the north, the Mostyns among them, were proud to trace their line to him.[[cite:gcc-dwb-edwin]]",
        "Edwin’s house mattered to all of Gwynedd. His son Owain ab Edwin had a daughter, Angharad, the flaxen-haired, and about "
        "1095 she married Gruffudd ap Cynan, the king who won back Gwynedd. Their sons were Cadwallon, Owain and Cadwaladr, and "
        "one of their five daughters was Gwenllian, who married Gruffudd ap Rhys of Deheubarth.[[cite:gcc-lloyd-angharad]] "
        "So Owain Gwynedd, the greatest king of his age, was Edwin’s great-grandson through his mother. The line of Edwin ruled "
        "in the borderlands until the 1120s, when its last lands in Dyffryn Clwyd were joined to Gwynedd.[[cite:gcc-lloyd-tegeingl]]",
        "In the fields near Northop, which the Cymry called Llaneurgain after its first church of St Eurgain, lies Llys Edwin. "
        "It is a square moated site about 58 metres by 54, with stone footings inside it, a second moat to the south-west, a "
        "long hollow that may have been a fishpond, and earthworks that may mark a garden. It was dug in 1931, and the dig "
        "showed a moated house built and rebuilt over several phases, with finds from the late thirteenth and early fourteenth "
        "centuries. It may stand on the place of the fortified house of Edwin named in Domesday Book.[[cite:gcc-gh-llysedwin]]",
        "In Northop church, in the chapel of St Mary, the oldest of the monuments was long shown as the effigy of “Edwyn ab "
        "Gronow, Prince of Tegengl, who died in 1073”.[[cite:gcc-lewis-northop]] Between the church and the moat in the fields, "
        "Northop keeps the memory of a lord whose granddaughter was the mother of the princes of Gwynedd.",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, who married Angharad of Edwin’s line",
        "-> person-owain-gwynedd.html | Owain Gwynedd, Edwin’s great-grandson",
        "-> place-ewloe.html | Ewloe Castle, the princes’ castle in the same corner of Wales",
        "## Cemaes: The Court at the Top of Wales",
        "Now west, across the Menai, to the north coast of Anglesey. Here the commote of Talybolion had its court at "
        "Cemaes, which guarded the little harbour of Porth Wygyr. All through the Middle Ages that harbour was known as the "
        "northernmost point of Wales, and Gerald of Wales names it in his description of the country.[[cite:gcc-lloyd-anglesey]] "
        "A prince arriving at Cemaes stood at the very top of his land, looking out over the sea towards Man and Ireland.",
        "The court had its own church. Llywelyn ap Gruffudd, the last prince of independent Wales, gave the abbey of Aberconwy "
        "the royal chapels of Llanbadrig and Llanbeblig, which belonged to his courts of Cemaes and Caernarfon. He was a firm "
        "friend of the monks, and the Cistercian abbots stood by him and helped him with the business of his "
        "state.[[cite:gcc-lloyd-cemais-chapel]]",
        "Llanbadrig is one of the oldest names in Anglesey. Its church is dedicated to St Patrick, and the story told in the "
        "parish is that Patrick, on his way to Ireland, was held for a while in Anglesey and founded here, in the year 440, the "
        "first Christian church on the island. The church stands so close to the shore that the north-westerly gales once broke "
        "over it, and the islet of Ynys Badrig, a mile out to sea, is said to be the place from which Patrick sailed for "
        "Dublin.[[cite:gcc-lewis-llanbadrig]] When the prince heard Mass in the royal chapel of Cemaes, he was praying in a "
        "place that his people already counted as holy and ancient.",
        "## Penrhos Lligwy: The Court of Twrcelyn",
        "A few miles east along the same coast lies the commote of Twrcelyn, and its royal manor was at Penrhos "
        "Lligwy.[[cite:gcc-lloyd-anglesey]] This is a country thick with the past. In the churchyard stood very old carved "
        "stones,[[cite:t3d-lewis-penrhoslligwy]] and one stone from Penrhos Lligwy bears in Latin capitals the name "
        "Maccudecceti, one of the early Christian memorials of Anglesey.[[cite:gcc-lloyd-penrhos-stone]]",
        "Close by are the walls of Din Lligwy, a village of round and square stone buildings inside a stone wall, lived in "
        "during the third and fourth centuries and perhaps long before. Its people were farmers, and its walls were most "
        "likely built to hold their animals.[[cite:td2611e-cadw-dinlligwy]] Not far off is the little ruined chapel above the "
        "bay of Lligwy, and the huge capstone of the burial chamber that the country people called Arthur’s Quoit. The parish "
        "was also the home of Lewis Morris, the poet, scholar and map-maker, who lived with his parents at Pentrerianell; he was born in 1701 in the next parish, Llanfihangel Tre’r Beirdd.[[cite:t3d-lewis-penrhoslligwy,gcc-dwb-lmorris]]",
        "The prince’s court of Twrcelyn stood among all of this: an old farming land, with good soil and the sea close by. The "
        "renders of the commote, its corn and cattle, came here, and from here the prince’s officers ruled the north-east "
        "corner of the island.",
        "-> story-penrhosllugwy-villagers.html | The Villagers of Penrhosllugwy Who Took On the King",
        "-> place-dinlligwy.html | Din Lligwy, the old stone village nearby",
        "-> place-lligwy-burial-chamber.html | The Lligwy burial chamber",
        "-> place-llan-faes.html | Llan-faes, the court of Tindaethwy",
        "## Dolbenmaen: The First Court of Eifionydd",
        "Back on the mainland lies Eifionydd, named after Eifion, grandson of Cunedda. It lay between the river "
        "Erch and the great sands of the Traeth Mawr. In the time of the later princes the home of its lords was on the rock "
        "at Criccieth, but J. E. Lloyd wrote that “there is reason to think that the mound at Dolbenmaen marks the site of an "
        "earlier royal residence”.[[cite:gcc-lloyd-eifionydd]]",
        "That mound still stands. It is a steep, round tump about 36 metres across and over 6 metres high, on a low ridge "
        "beside the river Dwyfor, at a place where the river could be forded on an important road. Loose stones on it suggest "
        "that a stone building once stood on top. Dolbenmaen became the maerdref of the commote of Eifionydd, and it remained a "
        "royal home of the princes until about 1230, when Llywelyn the Great moved the court to Criccieth. The church of St "
        "Mary close by may have begun as the chapel of the llys.[[cite:gcc-gh-dolbenmaen]]",
        "Samuel Lewis, writing in the 1830s, saw it as “a circular artificial mound of earth, on which was a castle, apparently "
        "built to guard the pass of the valley”. Nearby, at Ystumcegid, are three great cromlechs, much older than any "
        "prince.[[cite:gcc-lewis-dolbenmaen]] The move from Dolbenmaen to Criccieth tells us something about Llywelyn the Great: "
        "he took the court of Eifionydd from a mound in the valley to a stone castle on a rock above the sea, fit for a prince "
        "who ruled nearly all of Wales.",
        "-> place-cricieth.html | Criccieth Castle, where the court moved",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "## Trefriw: Llywelyn’s Court in Nant Conwy",
        "East of Eryri lay the commote of Nant Conwy, running west of the river Conwy from Dolgarrog to its source. Dolwyddelan "
        "must once have been the chief stronghold of its lord, but by the end of the princes’ time the manor of Nant Conwy was "
        "at Trefriw, perched on the hillside just above the highest point that the tide reaches up the Conwy.[[cite:gcc-lloyd-arllechwedd]] "
        "Boats came up to Trefriw on the tide, and the village was the port for the whole valley.[[cite:f11a-lewis-trefriw]]",
        "Trefriw remembers Llywelyn the Great with love. It is said that he had a palace here, at a place called Gardd y "
        "Neuadd, the garden of the hall, where hewn stones were found and later built into a wall. And the church of St Mary at "
        "Trefriw, the story goes, was built by Llywelyn about 1230 “for the ease of his princess, who before was obliged to go "
        "on foot to Llanrhychwyn, a long walk among the mountains”.[[cite:f11a-lewis-trefriw]] The princess was his wife, Siwan. "
        "The people of Trefriw kept this picture of him: a husband building a church "
        "by his own hall so that his wife would not have to climb the hill to pray.",
        "-> town-trefriw.html | Trefriw",
        "-> place-dolwyddelan.html | Dolwyddelan Castle, the older stronghold of Nant Conwy",
        "-> person-siwan.html | Siwan, Llywelyn’s princess",
        "## Castell Prysor: The Court in the Mountains",
        "South of the Vale of Ffestiniog, in the wild country of Ardudwy, the road from Trawsfynydd to Bala climbs through Cwm "
        "Prysor. Here, about 100 yards from the little river Prysor, stands one of the strangest royal sites in Wales. It is a "
        "great mound built of the valley’s stones mixed with earth, and its sides were carefully faced with stones about the "
        "size of a man’s head. It is about 25 feet high and 40 feet across the top. On the north side is a small raised court, "
        "and beyond that another walled enclosure, both built at the same time as the mound.[[cite:gcc-inv-prysor]]",
        "The mound is set on a rock outcrop on a spur above the valley, and there are ruins of buildings, terraces and "
        "enclosures on both sides of it. It is thought to have been a princely court, a llys, perhaps raised by the princes "
        "before Llywelyn.[[cite:gcc-gh-prysor]] The Royal Commission, who visited in 1913, thought it was probably built by a "
        "Welsh ruler, possibly Gruffudd ap Cynan, as an answer to the Norman mound at Tomen y Mur a few miles away. Prysor lay "
        "in the royal forest of Eryri, and the chief forester most likely lived at the castle.[[cite:gcc-inv-prysor]]",
        "Lewis was told that urns and coins had been found near it, and some thought it Roman.[[cite:g23-lewis-trawsfynydd]] "
        "But it was a court of the princes of Gwynedd that the English king came to. After the fall of Llywelyn ap Gruffudd, "
        "Edward I stayed at Castell Prysor while he toured his new lands, and on 1 July 1284 he wrote a letter from "
        "it.[[cite:gcc-gh-prysor]] That he chose to stay there shows that the prince’s court in the mountains was still a "
        "place fit for a king.",
        "-> place-tomenymur.html | Tomen y Mur, the mound across the valley",
        "-> place-carndochan-castle.html | Castell Carndochan, Llywelyn’s castle above Llanuwchllyn",
        "## Llanfor: The Court of Penllyn",
        "Over the hills to the east lies Penllyn, the land at the head of Llyn Tegid. It was once part of Powys, and it came "
        "to Gwynedd in the days of Llywelyn ab Iorwerth.[[cite:gcc-lloyd-penllyn]] Penllyn is a land of old stories. Llywarch "
        "Hen, the warrior and poet, is said to have lived here in the sixth century and to have held his court on the mound "
        "near Llanfor church that bears his name. Caer Gai at the far end of the lake may have been the royal home that gave "
        "Penllyn its name, and in later times Bala was the chief stronghold of the district.[[cite:gcc-lloyd-penllyn]]",
        "At Llanfor the memory of Llywarch is everywhere. Rhiwaedog, the bloody slope, is said to be where he lost the last of "
        "his sons, and Pabell Llywarch Hen, the tent of Llywarch the Aged, is where he is said to have rested after the battle "
        "and finished his great lament for them.[[cite:gcc-lewis-llanfor]] Today the Pabell is a group of five tall stone "
        "pillars in a farmyard beside the churchyard, moved there before 1700. On the rising ground about 140 yards north of "
        "the church is a round earthwork, almost ringed by a bank up to 12 feet high with a ditch outside.[[cite:gcc-inv-llanfor]]",
        "In the time of the princes Llanfor was a place where the business of Gwynedd was done. In April 1274 Llywelyn ap "
        "Gruffudd, having called a grave matter before his council at Rhuddlan, named Llanfor in Penllyn as the place for the "
        "next hearing of it.[[cite:gcc-lloyd-llanfor-1274]] The Prince of Wales was ready to bring his council to this quiet "
        "village by the Dee, a sign of how much Penllyn counted in his rule.",
        "-> place-ybala.html | Bala, the town at the outlet of the lake",
        "-> place-caer-gai.html | Caer Gai, at the head of the lake",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## Llys Dinorwig: The Court of Is Gwyrfai",
        "Back in Arfon, the cantref facing Anglesey, the river Gwyrfai divided the land into two commotes, Uwch Gwyrfai and Is "
        "Gwyrfai. The men of Arfon were proud of their rights: they claimed to lead the van when the host of Gwynedd went to "
        "war, and to sleep in the great hall with the prince’s heir when they came to court.[[cite:gcc-lloyd-arfon]] The name "
        "Dinorwig is very old, and Lloyd thought it might keep the memory of the Ordovices, the ancient people of these "
        "mountains.[[cite:gcc-lloyd-dinorwig]]",
        "Not far from Llyn Padarn, Samuel Lewis saw the remains of Llys Dinorwig, “an ancient palace, and formerly the "
        "residence of Prince Llewelyn ab Grufydd”. In his account of the county he wrote that it was said to have been a "
        "palace of the last prince, who also had a home at Aber.[[cite:gcc-lewis-dinorwig]] On the hill above stands the much "
        "older fort of Dinas Dinorwig, and in the valley below rises Dolbadarn, the castle that the tenants of Is Gwyrfai "
        "helped to keep.[[cite:gcc-lewis-dinorwig,gcc-lloyd-arfon]]",
        "After 1282 the manor of Dinorwig passed to a Welshman, Gruffudd Llwyd of Tregarnedd in Anglesey.[[cite:gcc-lewis-dinorwig]] "
        "He was a great-grandson of Ednyfed Fychan, the steward of Llywelyn the Great, and the Welsh pedigrees call him lord of "
        "Tregarnedd and of Dinorwig. He became a knight and served as sheriff and forester in north Wales, and he died in "
        "1335.[[cite:gcc-dwb-gruffudd-llwyd]] So the old court of the princes stayed in the hands of one of the great families "
        "of Gwynedd.",
        "-> place-dolbadarn.html | Dolbadarn Castle, by Llyn Padarn",
        "-> town-llanberis.html | Llanberis",
        "## Pwllheli: The Court of Cafflogion",
        "Last comes Llŷn. Its southern commote ran along the shore of Cardigan Bay from St Tudwal’s Islands to the river "
        "Erch. It first bore the name of Afloeg, a son of Cunedda, and Afloegion became in time Gaflogion and Cafflogion. "
        "Pwllheli, written Porthely in the old survey called the Record of Caernarvon, was the ancient centre of this "
        "commote.[[cite:gcc-lloyd-llyn]] Across the peninsula, the court of Cymydmaen was at Neigwl, where a farm near "
        "Llandegwning still bears the name Maerdref.[[cite:gcc-lloyd-llyn]]",
        "Pwllheli had a fine harbour, and the princes’ centre grew into a town. In the next century Edward the Black Prince gave "
        "Pwllheli and Nefyn to Nigel de Lohareyn, and by a charter dated at Caernarfon made Pwllheli a free borough, with a "
        "market and two fairs.[[cite:t3a-lewis-pwllheli]] Like Nefyn on the north coast, Pwllheli on the south shows the "
        "pattern of Gwynedd: the old court of the commote became the town of the commote, and the market that had served the "
        "prince went on serving the people.",
        "-> town-pwllheli.html | Pwllheli",
        "-> place-llys-nefyn.html | Llys Nefyn, the court on the other side of Llŷn",
        "## A Land Held Together by Its Courts",
        "Put these nine courts on a map and the shape of Gwynedd appears. There is Llys Edwin on the Dee, Cemaes and Penrhos "
        "Lligwy on the northern shore of Anglesey, Trefriw on the tide of the Conwy, Llys Dinorwig under the mountains, "
        "Dolbenmaen at the ford of the Dwyfor, Pwllheli on its harbour, Castell Prysor in its high pass and Llanfor by Llyn "
        "Tegid. Each stood where the land and the roads met, and each was the centre of a commote.",
        "Together with Aberffraw, Llys Rhosyr, Llan-faes, Abergwyngregyn and Nefyn, they made a web of royal homes that bound "
        "Gwynedd together. When the prince came, a commote saw its ruler in its own hall. When he was gone, his officers stayed, "
        "and the court went on gathering the corn and cattle that kept his household and his warband.[[cite:gcc-lloyd-anglesey,nfy-lloyd-llys]] "
        "This is how the princes of Gwynedd held their land for two hundred years against a far larger kingdom.",
        "Most of these places are quiet now. A moat in a field at Northop, a mound by the Dwyfor, a heap of faced stones in Cwm "
        "Prysor, five pillars in a farmyard at Llanfor. But they are still there, and so are the names. Walk to any of them "
        "and you are standing where the princes of Gwynedd held court.",
        "## Read More",
        "-> royal-palaces.html | The royal palaces and courts of Wales",
        "-> place-garthcelyn.html | Garth Celyn, the court at Abergwyngregyn",
        "-> place-aberffraw.html | Aberffraw, the chief court of Gwynedd",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
    ],
    cy=[
        "Mae pawb yn gwybod enwau mawr cartrefi brenhinol Gwynedd: Aberffraw, Abergwyngregyn, Llys Rhosyr, Nefyn. Ond dim "
        "ond y dolenni mwyaf cofiadwy mewn cadwyn hir oedd y rheini. Roedd tywysogion Gwynedd yn rheoli gwlad o gantrefi a "
        "chymydau, a’r rheol oedd fod gan bob cwmwd ei lys ei hun, llys brenhinol lle deuai arglwydd y wlad i dderbyn yr hyn "
        "oedd yn ddyledus iddo gan bobl y cwmwd hwnnw, yn wŷr rhydd ac yn gaethion fel ei gilydd.[[cite:gcc-lloyd-anglesey]] "
        "Ychydig a adawodd llawer o’r llysoedd hyn ar eu hôl: tomen mewn cae, enw fferm, llinell mewn hen arolwg, stori a "
        "adroddir yn y plwyf. Mae’r dudalen hon yn casglu naw ohonynt, o eithaf gogledd Môn hyd lannau’r Ddyfrdwy, er mwyn i "
        "bob un gael ei le yn hanes y tywysogion.",
        "|| Y rheol | Roedd gan bob cwmwd ei lys neu ei dref frenhinol ei hun[[cite:gcc-lloyd-anglesey]]",
        "|| Y llysoedd | Llys Edwin, Cemaes, Penrhos Lligwy, Dolbenmaen, Trefriw, Castell Prysor, Llanfor, Llys Dinorwig, Pwllheli",
        "|| Pwy a’u daliai | Tywysogion Gwynedd, o Ruffudd ap Cynan hyd Lywelyn ap Gruffudd[[cite:gcc-lloyd-cemais-chapel,gcc-gh-dolbenmaen]]",
        "|| Beth sydd ar ôl | Tomenni, ffosydd, gwrthgloddiau, eglwysi ac enwau lleoedd[[cite:gcc-gh-llysedwin,gcc-inv-prysor,gcc-inv-llanfor]]",
        "## Y Tywysogion ar eu Taith",
        "Nid eisteddai tywysog Gwynedd mewn un palas drwy’r flwyddyn. Teithiai gyda’i lys o amgylch ei wlad, gan aros mewn un "
        "llys ar ôl y llall. Roedd pob cantref yn ei fwydo â thaliadau bwyd ddwywaith y flwyddyn, ac roedd gan bob llys ei "
        "diroedd ei hun o’i gwmpas: porfeydd i wartheg y tywysog, y tir bwrdd a erddid i fwydo ei fwrdd, a’r faerdref, y "
        "pentref wrth y pyrth lle trigai’r taeogion a weithiai’r tir hwnnw dan y maer biswail.[[cite:nfy-lloyd-llys]]",
        "Grŵp o adeiladau pren o fewn mur cryf oedd y llys ei hun. Cadwai porthor y porth, safai gwyliwr ar ddyletswydd o gorn "
        "yr hwyr hyd y bore, ac yn y canol safai’r neuadd, y neuadd fawr ar ei chwe philer pren, lle bwytâi’r tywysog gyda’i "
        "osgordd a gwrando ar ei feirdd.[[cite:nfy-lloyd-llys]] Pan fyddai’r tywysog i ffwrdd, nid âi’r llys yn dawel. Yno y "
        "trigai ei swyddogion, yn casglu ei ddyledion, yn cadw ei heddwch ac yn cynnal ei lysoedd barn.",
        "Felly pan farchogai’r tywysog o un cwmwd i’r nesaf, nid crwydro yr oedd. Roedd yn mynd o amgylch union fframwaith ei "
        "deyrnas. Pob llys oedd y fan lle cyfarfyddai cwmwd â’i reolwr, a lle gallai ei bobl weld y tywysog yn ei neuadd. Mae’r "
        "naw llys ar y dudalen hon yn llai enwog nag Aberffraw, ond bu pob un ohonynt unwaith yn fan cyfarfod felly i’w gornel "
        "ei hun o Wynedd.",
        "-> place-aberffraw.html | Aberffraw, prif lys Gwynedd",
        "-> place-llysrhosyr.html | Llys Rhosyr, y llys ym Môn y gallwch gerdded drwyddo",
        "-> place-llys-nefyn.html | Llys Nefyn, llys Dinllaen",
        "## Llys Edwin, Llaneurgain: Llys Tegeingl",
        "Mae’r daith yn dechrau yn y dwyrain, yn Nhegeingl, y cantref rhwng afon Clwyd a’r Ddyfrdwy. Ei gymydau oedd Rhuddlan, "
        "Cwnsyllt a Phrestatyn, ac yn yr unfed ganrif ar ddeg ei arglwydd oedd Edwin, a elwid yn arglwydd neu’n dywysog "
        "Tegeingl, a fu farw yn 1073. Priododd Edwin Iwerydd, chwaer Bleddyn ap Cynfyn, brenin Gwynedd a Phowys, ac mae rhai "
        "achau yn ei wneud yn ddisgynnydd i Hywel Dda. Fe’i cofid fel sylfaenydd un o Bymtheg Llwyth Gwynedd, ac roedd llawer o "
        "deuluoedd y Gogledd, y Mostyniaid yn eu plith, yn falch o olrhain eu hach iddo.[[cite:gcc-dwb-edwin]]",
        "Roedd tŷ Edwin yn bwysig i Wynedd gyfan. Roedd gan ei fab Owain ab Edwin ferch, Angharad walltwen, a thua 1095 "
        "priododd hi Ruffudd ap Cynan, y brenin a enillodd Wynedd yn ôl. Eu meibion oedd Cadwallon, Owain a Chadwaladr, ac un "
        "o’u pum merch oedd Gwenllian, a briododd Ruffudd ap Rhys o Ddeheubarth.[[cite:gcc-lloyd-angharad]] Felly roedd Owain "
        "Gwynedd, brenin mwyaf ei oes, yn or-ŵyr i Edwin drwy ei fam. Bu llinach Edwin yn rheoli yn y gororau hyd y 1120au, "
        "pan unwyd ei thiroedd olaf yn Nyffryn Clwyd â Gwynedd.[[cite:gcc-lloyd-tegeingl]]",
        "Yn y caeau ger Llaneurgain, a gafodd ei enw gan y Cymry o’i eglwys gyntaf i Eurgain sant, mae Llys Edwin. Safle sgwâr "
        "â ffos o’i amgylch ydyw, tua 58 metr wrth 54, â sylfeini carreg y tu mewn, ail ffos i’r de-orllewin, pant hir a all fod "
        "yn bwll pysgod, a gwrthgloddiau a all nodi gardd. Cloddiwyd yno yn 1931, a dangosodd y cloddio dŷ â ffos a godwyd ac "
        "a ailgodwyd dros sawl cyfnod, gyda darganfyddiadau o ddiwedd y drydedd ganrif ar ddeg a dechrau’r bedwaredd ganrif ar "
        "ddeg. Efallai ei fod ar safle tŷ caerog Edwin a enwir yn Llyfr Domesday.[[cite:gcc-gh-llysedwin]]",
        "Yn eglwys Llaneurgain, yng nghapel Mair, dangosid yr hynaf o’r cofebion ers amser fel delw “Edwyn ab Gronow, Tywysog "
        "Tegeingl, a fu farw yn 1073”.[[cite:gcc-lewis-northop]] Rhwng yr eglwys a’r ffos yn y caeau, mae Llaneurgain yn cadw cof "
        "am arglwydd yr oedd ei wyres yn fam i dywysogion Gwynedd.",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, a briododd Angharad o linach Edwin",
        "-> person-owain-gwynedd.html | Owain Gwynedd, gor-ŵyr Edwin",
        "-> place-ewloe.html | Castell Ewloe, castell y tywysogion yn yr un gornel o Gymru",
        "## Cemaes: Y Llys ar Ben Cymru",
        "Yn awr tua’r gorllewin, dros y Fenai, i arfordir gogleddol Môn. Yma roedd llys cwmwd Talybolion yng Nghemaes, a "
        "warchodai harbwr bach Porth Wygyr. Drwy’r Oesoedd Canol adwaenid yr harbwr hwnnw fel pwynt mwyaf gogleddol Cymru, ac "
        "mae Gerallt Gymro yn ei enwi yn ei ddisgrifiad o’r wlad.[[cite:gcc-lloyd-anglesey]] Pan gyrhaeddai tywysog Gemaes, "
        "safai ar union ben ei wlad, yn edrych allan dros y môr tua Manaw ac Iwerddon.",
        "Roedd gan y llys ei eglwys ei hun. Rhoddodd Llywelyn ap Gruffudd, tywysog olaf Cymru annibynnol, i abaty Aberconwy "
        "gapeli brenhinol Llanbadrig a Llanbeblig, a berthynai i’w lysoedd yng Nghemaes a Chaernarfon. Roedd yn gyfaill cadarn "
        "i’r mynaich, a safodd yr abadau Sistersaidd gydag ef a’i helpu ym musnes ei wladwriaeth.[[cite:gcc-lloyd-cemais-chapel]]",
        "Mae Llanbadrig ymhlith yr enwau hynaf ym Môn. Cysegrwyd ei heglwys i Badrig, a’r stori a adroddir yn y plwyf yw i "
        "Badrig, ar ei ffordd i Iwerddon, gael ei gadw am gyfnod ym Môn a sefydlu yma, yn y flwyddyn 440, yr eglwys Gristnogol "
        "gyntaf yn yr ynys. Saif yr eglwys mor agos at y lan nes bod stormydd y gogledd-orllewin yn arfer torri drosti, a "
        "dywedir mai o Ynys Badrig, filltir allan yn y môr, yr hwyliodd Padrig i Ddulyn.[[cite:gcc-lewis-llanbadrig]] Pan "
        "glywai’r tywysog yr offeren yng nghapel brenhinol Cemaes, roedd yn gweddïo mewn lle yr oedd ei bobl eisoes yn ei "
        "gyfrif yn sanctaidd ac yn hynafol.",
        "## Penrhos Lligwy: Llys Twrcelyn",
        "Ychydig filltiroedd i’r dwyrain ar hyd yr un arfordir mae cwmwd Twrcelyn, ac ym Mhenrhos Lligwy yr oedd ei faenor "
        "frenhinol.[[cite:gcc-lloyd-anglesey]] Mae hon yn wlad drwchus o hanes. Yn y fynwent safai hen gerrig "
        "arysgrifedig,[[cite:t3d-lewis-penrhoslligwy]] ac mae un garreg o Benrhos Lligwy yn dwyn mewn priflythrennau Lladin yr "
        "enw Maccudecceti, un o gofebion Cristnogol cynnar Môn.[[cite:gcc-lloyd-penrhos-stone]]",
        "Gerllaw mae muriau Din Lligwy, pentref o adeiladau carreg crwn a sgwâr o fewn mur carreg, lle bu pobl yn byw yn y "
        "drydedd a’r bedwaredd ganrif ac efallai ymhell cyn hynny. Ffermwyr oedd ei bobl, a chodwyd ei furiau i ddal eu "
        "hanifeiliaid yn fwyaf tebyg.[[cite:td2611e-cadw-dinlligwy]] Heb fod ymhell mae’r capel bach adfeiliedig uwchben bae "
        "Lligwy, a maen capan anferth y siambr gladdu a alwai pobl y wlad yn Goetan Arthur. Yma hefyd, ym Mhentre-eiriannell gyda’i rieni, y bu "
        "Lewis Morris yn byw, y bardd, yr ysgolhaig a’r gwneuthurwr mapiau; fe’i ganed yn 1701 yn y plwyf nesaf, Llanfihangel Tre’r Beirdd.[[cite:t3d-lewis-penrhoslligwy,gcc-dwb-lmorris]]",
        "Safai llys y tywysog yn Nhwrcelyn yng nghanol hyn i gyd: hen wlad amaeth, â phridd da a’r môr gerllaw. Deuai "
        "taliadau’r cwmwd, ei ŷd a’i wartheg, yma, ac oddi yma y rheolai swyddogion y tywysog gornel ogledd-ddwyreiniol yr "
        "ynys.",
        "-> story-penrhosllugwy-villagers.html | Pentrefwyr Penrhosllugwy a Heriodd y Brenin",
        "-> place-dinlligwy.html | Din Lligwy, yr hen bentref carreg gerllaw",
        "-> place-lligwy-burial-chamber.html | Siambr gladdu Lligwy",
        "-> place-llan-faes.html | Llan-faes, llys Tindaethwy",
        "## Dolbenmaen: Llys Cyntaf Eifionydd",
        "Yn ôl ar y tir mawr mae Eifionydd, a enwyd ar ôl Eifion, ŵyr Cunedda. Gorweddai rhwng afon Erch a thywod mawr y "
        "Traeth Mawr. Yng nghyfnod y tywysogion diweddarach roedd cartref ei harglwyddi ar y graig yng Nghricieth, ond "
        "ysgrifennodd J. E. Lloyd fod “rheswm dros gredu bod y domen yn Nolbenmaen yn nodi safle preswylfa frenhinol "
        "gynharach”.[[cite:gcc-lloyd-eifionydd]]",
        "Mae’r domen honno’n dal i sefyll. Twmpath serth, crwn ydyw, tua 36 metr ar draws a thros 6 metr o uchder, ar gefnen "
        "isel wrth afon Dwyfor, mewn man lle gellid croesi’r afon ar ffordd bwysig. Mae cerrig rhydd arni’n awgrymu bod "
        "adeilad carreg ar ei phen unwaith. Daeth Dolbenmaen yn faerdref cwmwd Eifionydd, a bu’n gartref brenhinol i’r "
        "tywysogion hyd tua 1230, pan symudodd Llywelyn Fawr y llys i Gricieth. Efallai mai capel y llys oedd eglwys Fair "
        "gerllaw ar y dechrau.[[cite:gcc-gh-dolbenmaen]]",
        "Gwelodd Samuel Lewis, yn ysgrifennu yn y 1830au, “domen gron o bridd wedi’i chodi gan ddyn, lle safai castell, a "
        "godwyd i warchod bwlch y dyffryn yn ôl pob golwg”. Gerllaw, yn Ystumcegid, mae tair cromlech fawr, yn llawer hŷn nag "
        "unrhyw dywysog.[[cite:gcc-lewis-dolbenmaen]] Mae’r symud o Ddolbenmaen i Gricieth yn dweud rhywbeth wrthym am "
        "Lywelyn Fawr: aeth â llys Eifionydd o domen yn y dyffryn i gastell carreg ar graig uwchben y môr, yn deilwng o "
        "dywysog a reolai bron Cymru gyfan.",
        "-> place-cricieth.html | Castell Cricieth, lle symudodd y llys",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Trefriw: Llys Llywelyn yn Nant Conwy",
        "I’r dwyrain o Eryri roedd cwmwd Nant Conwy, yn ymestyn i’r gorllewin o afon Conwy o Ddolgarrog hyd ei tharddiad. Mae’n "
        "rhaid mai Dolwyddelan fu unwaith brif amddiffynfa ei arglwydd, ond erbyn diwedd cyfnod y tywysogion roedd maenor Nant "
        "Conwy yn Nhrefriw, ar y llethr ychydig uwchlaw’r man uchaf y mae’r llanw’n ei gyrraedd ar afon "
        "Conwy.[[cite:gcc-lloyd-arllechwedd]] Deuai cychod i fyny i Drefriw ar y llanw, a’r pentref oedd porthladd yr holl "
        "ddyffryn.[[cite:f11a-lewis-trefriw]]",
        "Mae Trefriw yn cofio Llywelyn Fawr â chariad. Dywedir bod ganddo balas yma, mewn lle a elwir Gardd y Neuadd, lle "
        "cafwyd cerrig nadd a gafodd eu codi’n ddiweddarach i mewn i wal. A chodwyd eglwys Fair yn Nhrefriw, medd yr hanes, "
        "gan Lywelyn tua 1230 “er hwylustod i’w dywysoges, a fu cyn hynny’n gorfod cerdded i Lanrhychwyn, taith hir ymhlith y "
        "mynyddoedd”.[[cite:f11a-lewis-trefriw]] Y dywysoges oedd ei wraig, Siwan. Cadwodd pobl Trefriw y darlun hwn ohono: "
        "gŵr yn codi eglwys wrth ei neuadd ei hun fel na fyddai’n rhaid i’w wraig ddringo’r bryn i weddïo.",
        "-> town-trefriw.html | Trefriw",
        "-> place-dolwyddelan.html | Castell Dolwyddelan, hen amddiffynfa Nant Conwy",
        "-> person-siwan.html | Siwan, tywysoges Llywelyn",
        "## Castell Prysor: Y Llys yn y Mynyddoedd",
        "I’r de o Ddyffryn Ffestiniog, yng ngwlad wyllt Ardudwy, mae’r ffordd o Drawsfynydd i’r Bala yn dringo drwy Gwm "
        "Prysor. Yma, tua 100 llath o afon fach Prysor, saif un o’r safleoedd brenhinol rhyfeddaf yng Nghymru. Tomen fawr "
        "ydyw, wedi’i chodi o gerrig y cwm yn gymysg â phridd, a’i hochrau wedi’u hwynebu’n ofalus â cherrig tua maint pen dyn. "
        "Mae tua 25 troedfedd o uchder a 40 troedfedd ar draws y pen. Ar yr ochr ogleddol mae cwrt bach uchel, a thu hwnt "
        "iddo lloc arall â mur, y ddau wedi’u codi yr un pryd â’r domen.[[cite:gcc-inv-prysor]]",
        "Saif y domen ar frigiad craig ar drwyn uwchben y cwm, ac mae olion adeiladau, terasau a llociau ar ei dwy ochr. Credir "
        "mai llys tywysogaidd ydoedd, wedi’i godi efallai gan y tywysogion o flaen Llywelyn.[[cite:gcc-gh-prysor]] Credai’r "
        "Comisiwn Brenhinol, a ymwelodd yn 1913, mai rheolwr Cymreig a’i cododd yn ôl pob tebyg, Gruffudd ap Cynan efallai, yn "
        "ateb i domen y Normaniaid yn Nhomen y Mur ychydig filltiroedd i ffwrdd. Roedd Prysor yn Fforest frenhinol Eryri, ac "
        "yn y castell, yn fwyaf tebyg, y trigai’r prif fforestwr.[[cite:gcc-inv-prysor]]",
        "Clywodd Lewis fod wrnau a darnau arian wedi’u cael yn agos ato, a thybiai rhai ei fod yn Rhufeinig.[[cite:g23-lewis-trawsfynydd]] "
        "Ond llys tywysogion Gwynedd oedd y lle y daeth brenin Lloegr iddo. Wedi cwymp Llywelyn ap Gruffudd, arhosodd Edward I "
        "yng Nghastell Prysor wrth deithio ei diroedd newydd, ac ar 1 Gorffennaf 1284 ysgrifennodd lythyr oddi "
        "yno.[[cite:gcc-gh-prysor]] Mae’r ffaith iddo ddewis aros yno yn dangos bod llys y tywysog yn y mynyddoedd yn dal yn "
        "lle teilwng o frenin.",
        "-> place-tomenymur.html | Tomen y Mur, y domen dros y cwm",
        "-> place-carndochan-castle.html | Castell Carndochan, castell Llywelyn uwchben Llanuwchllyn",
        "## Llanfor: Llys Penllyn",
        "Dros y bryniau i’r dwyrain mae Penllyn, y wlad ym mhen Llyn Tegid. Bu unwaith yn rhan o Bowys, a daeth i Wynedd yn "
        "nyddiau Llywelyn ab Iorwerth.[[cite:gcc-lloyd-penllyn]] Gwlad hen straeon yw Penllyn. Dywedir i Lywarch Hen, y "
        "rhyfelwr a’r bardd, fyw yma yn y chweched ganrif a chynnal ei lys ar y domen ger eglwys Llanfor sy’n dwyn ei enw. "
        "Efallai mai Caer Gai ym mhen pellaf y llyn oedd y cartref brenhinol a roes i Benllyn ei enw, ac yn ddiweddarach y Bala "
        "oedd prif amddiffynfa’r fro.[[cite:gcc-lloyd-penllyn]]",
        "Yn Llanfor mae cof Llywarch ym mhobman. Dywedir mai yn Rhiwaedog y collodd yr olaf o’i feibion, ac mai ym Mhabell "
        "Llywarch Hen y gorffwysodd wedi’r frwydr a gorffen ei farwnad fawr iddynt.[[cite:gcc-lewis-llanfor]] Heddiw mae’r "
        "Babell yn grŵp o bum colofn garreg dal mewn buarth fferm wrth y fynwent, a symudwyd yno cyn 1700. Ar y tir uchel tua "
        "140 llath i’r gogledd o’r eglwys mae gwrthglawdd crwn, bron wedi’i amgylchynu gan glawdd hyd at 12 troedfedd o "
        "uchder a ffos y tu allan.[[cite:gcc-inv-llanfor]]",
        "Yng nghyfnod y tywysogion roedd Llanfor yn lle i wneud busnes Gwynedd. Ym mis Ebrill 1274, wedi galw mater difrifol "
        "gerbron ei gyngor yn Rhuddlan, enwodd Llywelyn ap Gruffudd Lanfor ym Mhenllyn fel y lle i’w wrando nesaf.[[cite:gcc-lloyd-llanfor-1274]] "
        "Roedd Tywysog Cymru yn barod i ddod â’i gyngor i’r pentref tawel hwn wrth y Ddyfrdwy, arwydd o gymaint yr oedd "
        "Penllyn yn ei gyfrif yn ei deyrnasiad.",
        "-> place-ybala.html | Y Bala, y dref ym mhen isaf y llyn",
        "-> place-caer-gai.html | Caer Gai, ym mhen y llyn",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Llys Dinorwig: Llys Is Gwyrfai",
        "Yn ôl yn Arfon, y cantref gyferbyn â Môn, rhannai afon Gwyrfai y wlad yn ddau gwmwd, Uwch Gwyrfai ac Is Gwyrfai. "
        "Roedd gwŷr Arfon yn falch o’u breintiau: hawlient flaenori pan âi llu Gwynedd i ryfel, a chysgu yn y neuadd fawr "
        "gydag edling y tywysog pan ddeuent i’r llys.[[cite:gcc-lloyd-arfon]] Mae’r enw Dinorwig yn hen iawn, a thybiai Lloyd y "
        "gallai gadw cof am yr Ordoficiaid, hen bobl y mynyddoedd hyn.[[cite:gcc-lloyd-dinorwig]]",
        "Heb fod ymhell o Lyn Padarn, gwelodd Samuel Lewis olion Llys Dinorwig, “hen balas, a chartref y Tywysog Llywelyn ap "
        "Gruffudd gynt”. Yn ei hanes am y sir ysgrifennodd y dywedid mai palas y tywysog olaf ydoedd, a oedd hefyd â chartref "
        "yn Aber.[[cite:gcc-lewis-dinorwig]] Ar y bryn uwchben saif caer lawer hŷn Dinas Dinorwig, ac yn y dyffryn islaw "
        "cyfyd Dolbadarn, y castell y helpai tenantiaid Is Gwyrfai i’w gynnal.[[cite:gcc-lewis-dinorwig,gcc-lloyd-arfon]]",
        "Wedi 1282 aeth maenor Dinorwig i Gymro, Gruffudd Llwyd o Dregarnedd ym Môn.[[cite:gcc-lewis-dinorwig]] Roedd yn "
        "or-ŵyr i Ednyfed Fychan, distain Llywelyn Fawr, ac mae’r achau Cymreig yn ei alw’n arglwydd Tregarnedd a Dinorwig. "
        "Daeth yn farchog a gwasanaethodd fel siryf a fforestwr yn y Gogledd, a bu farw yn 1335.[[cite:gcc-dwb-gruffudd-llwyd]] "
        "Felly arhosodd hen lys y tywysogion yn nwylo un o deuluoedd mawr Gwynedd.",
        "-> place-dolbadarn.html | Castell Dolbadarn, wrth Lyn Padarn",
        "-> town-llanberis.html | Llanberis",
        "## Pwllheli: Llys Cafflogion",
        "Yn olaf daw Llŷn. Ymestynnai ei chwmwd deheuol ar hyd glan Bae Ceredigion o Ynysoedd Tudwal hyd afon Erch. Enw Afloeg, "
        "un o feibion Cunedda, oedd arno gyntaf, a throdd Afloegion ymhen amser yn Gaflogion ac yn Gafflogion. Pwllheli, a "
        "ysgrifennwyd yn Porthely yn yr hen arolwg a elwir Record of Caernarvon, oedd hen ganolfan y cwmwd.[[cite:gcc-lloyd-llyn]] "
        "Ar draws y penrhyn roedd llys Cymydmaen yn Neigwl, lle mae fferm ger Llandegwning yn dal i ddwyn yr enw "
        "Maerdref.[[cite:gcc-lloyd-llyn]]",
        "Roedd gan Bwllheli harbwr da, a thyfodd canolfan y tywysogion yn dref. Yn y ganrif ddilynol rhoddodd Edward y Tywysog "
        "Du Bwllheli a Nefyn i Nigel de Lohareyn, a thrwy siarter a ddyddiwyd yng Nghaernarfon gwnaeth Bwllheli yn fwrdeistref "
        "rydd, â marchnad a dwy ffair.[[cite:t3a-lewis-pwllheli]] Fel Nefyn ar yr arfordir gogleddol, mae Pwllheli ar y de yn "
        "dangos patrwm Gwynedd: daeth hen lys y cwmwd yn dref y cwmwd, a daliodd y farchnad a fu’n gwasanaethu’r tywysog i "
        "wasanaethu’r bobl.",
        "-> town-pwllheli.html | Pwllheli",
        "-> place-llys-nefyn.html | Llys Nefyn, y llys yr ochr arall i Lŷn",
        "## Gwlad a Ddaliwyd ynghyd gan ei Llysoedd",
        "Rhowch y naw llys hyn ar fap ac mae siâp Gwynedd yn ymddangos. Dyna Lys Edwin ar y Ddyfrdwy, Cemaes a Phenrhos Lligwy "
        "ar lan ogleddol Môn, Trefriw ar lanw afon Conwy, Llys Dinorwig dan y mynyddoedd, Dolbenmaen wrth ryd y Ddwyfor, "
        "Pwllheli ar ei harbwr, Castell Prysor yn ei fwlch uchel a Llanfor wrth Lyn Tegid. Safai pob un lle cyfarfyddai’r tir "
        "a’r ffyrdd, a phob un oedd canol cwmwd.",
        "Gydag Aberffraw, Llys Rhosyr, Llan-faes, Abergwyngregyn a Nefyn, gwnaent we o gartrefi brenhinol a glymai Wynedd "
        "ynghyd. Pan ddeuai’r tywysog, gwelai cwmwd ei reolwr yn ei neuadd ei hun. Pan âi i ffwrdd, arhosai ei swyddogion, a "
        "daliai’r llys i gasglu’r ŷd a’r gwartheg a gynhaliai ei lys a’i osgordd.[[cite:gcc-lloyd-anglesey,nfy-lloyd-llys]] Fel "
        "hyn y daliodd tywysogion Gwynedd eu gwlad am ddau gan mlynedd yn erbyn teyrnas lawer mwy.",
        "Mae’r rhan fwyaf o’r lleoedd hyn yn dawel heddiw. Ffos mewn cae yn Llaneurgain, tomen wrth y Ddwyfor, pentwr o gerrig "
        "wedi’u hwynebu yng Nghwm Prysor, pum colofn mewn buarth yn Llanfor. Ond maen nhw yno o hyd, a’r enwau hefyd. Cerddwch "
        "at unrhyw un ohonynt ac rydych yn sefyll lle bu tywysogion Gwynedd yn cynnal llys.",
        "## Rhagor i’w Ddarllen",
        "-> royal-palaces.html | Palasau a llysoedd brenhinol Cymru",
        "-> place-garthcelyn.html | Garth Celyn, y llys yn Abergwyngregyn",
        "-> place-aberffraw.html | Aberffraw, prif lys Gwynedd",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
    ],
)
