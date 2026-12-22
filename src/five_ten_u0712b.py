"""Ten-minute top-ups, batch u0712b (7 December 2026): the battle page Pencader (1041), the town page Pencader and the
person page Thomas and Walter Davies (the Stepney spare wheel). Lines go after the earlier write-ups (five_b18a.py for
the battle, five_b10c.py for the town, five_b8a.py for the brothers). Read from J. E. Lloyd's History of Wales (1911),
the Dictionary of Welsh Biography, Gerald of Wales's Description of Wales (Project Gutenberg), Cadw's reports, the
Disused Stations record of Pencader station, Amgueddfa Cymru's collections, People's Collection Wales and Grace's Guide."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LL1 = "https://archive.org/download/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_LL2 = "https://archive.org/download/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LLBY = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (Longmans, Green, 1911)",
         "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (Longmans, Green, 1911)")
_CADW_LB = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_MW = ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein")
_GG = ("Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History")

# ---------------------------------------------------------------- sources: the battle
_c("u0712b-lloyd-map", ("Lloyd, 1911", "Lloyd, 1911"), "A History of Wales, vol. II, pp. 357–360 (Gruffudd ap Llywelyn)", _LLBY,
   ("Border traditions kept by Walter Map give a vivid portrait of Gruffudd: as a youth sluggish and unadventurous, loafing round "
    "his father’s hearth, until one New Year’s Eve, driven out of doors by his sister’s reproaches, he stood by the wall of a house "
    "where pieces of beef were boiling in the cauldron and heard the cook say that one piece, however firmly he drove it down with "
    "his fork, always came to the top; Gruffudd took the words as prophetic of his own future and was from that moment another man. "
    "In 1039 Iago ab Idwal was slain by his own men and Gruffudd, the only son of Llywelyn ap Seisyll, stepped into his father’s place; only the late Brut y Saeson, Lloyd notes, claims Gruffudd had a part in Iago’s death. Lloyd notes Map probably confused the old Welsh New Year, 1 November, whose eve was a time for seeking omens. Lloyd gives him "
    "courage, persistence, a quick imagination and a cordial and easy manner; Map tells how, when Gruffudd and King Edward met to "
    "make peace, neither would cross the Severn first, until Edward entered the ferry-boat, and Gruffudd, won over by this humility, "
    "plunged into the water, embraced the boat and carried the king ashore on his shoulders.",
    "Mae traddodiadau’r gororau a gadwyd gan Walter Map yn rhoi darlun byw o Ruffudd: yn llanc diog a diantur, yn loetran wrth "
    "aelwyd ei dad, nes i’w chwaer ei yrru allan un Nos Galan, a safodd wrth wal tŷ lle roedd darnau o gig eidion yn berwi yn y "
    "crochan a chlywed y cogydd yn dweud bod un darn, er iddo ei wthio i lawr â’i fforc, yn codi i’r wyneb bob tro; cymerodd "
    "Gruffudd y geiriau’n broffwydoliaeth am ei ddyfodol ei hun ac o’r funud honno roedd yn ddyn arall. Yn 1039 lladdwyd Iago ab Idwal gan ei wŷr ei hun a chamodd Gruffudd, unig fab Llywelyn ap Seisyll, i le ei dad; dim ond y Brut y Saeson diweddar, noda Lloyd, sy’n honni bod gan Ruffudd ran ym marwolaeth Iago. Noda Lloyd i Map gymysgu, "
    "fwy na thebyg, â’r hen Galan Gaeaf, 1 Tachwedd, a’i noswyl yn adeg i chwilio am argoelion. Rhydd Lloyd iddo ddewrder, dyfalbarhad, "
    "dychymyg chwim a dull cynnes, rhwydd; mae Map yn adrodd sut, pan gyfarfu Gruffudd a’r Brenin Edward i wneud heddwch, na fynnai "
    "’run groesi Hafren yn gyntaf, nes i Edward fynd i’r cwch fferi, ac i Ruffudd, wedi’i ennill gan y gostyngeiddrwydd hwnnw, neidio "
    "i’r dŵr, cofleidio’r cwch a chario’r brenin i’r lan ar ei ysgwyddau."),
   _LL2)

_c("u0712b-lloyd-cantref", ("Lloyd, 1911", "Lloyd, 1911"), "A History of Wales, vol. I, pp. 266–267 (Cantref Mawr)", _LLBY,
   ("The Great Cantref was a broad upland region bounded by the Tywi, the Teifi and the Gwili; there was good land along the rivers, "
    "but most of the soil was covered with dense scrub, which gave excellent cover for fugitives and irregular troops and made "
    "Cantref Mawr a stronghold of Welsh independence after the coming of the Normans; it held seven commotes; Mabelfyw and Mabudryd, "
    "names of dynastic origin, lay along the Teifi, the first including Pencarreg, the second Pencader; Caeo, in the upper Cothi "
    "valley, was ‘the inmost retreat in a land where nature ever gave the sons of the soil her kindly, overshadowing protection’.",
    "Ardal ucheldirol eang oedd y Cantref Mawr rhwng Tywi, Teifi a Gwili; roedd tir da ar lan yr afonydd, ond prysgwydd trwchus "
    "oedd dros y rhan fwyaf o’r pridd, a hwnnw’n gysgod ardderchog i ffoaduriaid a milwyr afreolaidd ac yn gwneud y Cantref Mawr "
    "yn gadarnle annibyniaeth Gymreig wedi dyfod y Normaniaid; roedd ynddo saith cwmwd; roedd Mabelfyw a Mabudryd, enwau o darddiad "
    "teuluol, ar hyd Teifi, y cyntaf yn cynnwys Pencarreg, yr ail Bencader; Caeo, yn nyffryn uchaf Cothi, oedd ‘y lloches fewnol "
    "mewn gwlad lle rhoddai natur bob amser ei nawdd caredig, cysgodol i feibion y pridd’."),
   _LL1)

_c("u0712b-dwb-gruffudd", ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"),
   "GRUFFUDD ap LLYWELYN (died 1064), king of Gwynedd and overlord of all the Welsh",
   ("Benjamin Hudson, Dictionary of Welsh Biography, National Library of Wales",
    "Benjamin Hudson, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("One of the most successful British princes of the Middle Ages; the Book of Llandaff calls him ‘king of all Wales from end to "
    "end’; a grandson through his mother Angharad of Maredudd ab Owain; after Pencader his rivals looked across the Irish Sea: he "
    "was kidnapped by the Vikings of Dublin in 1042, and by David Powel’s Historie of Cambria the plot failed when the captives were "
    "freed by the Welsh as they were led to the ship; in 1044 Hywel ab Edwin brought a Viking force from Ireland and was defeated "
    "and slain at the Tywi; in 1055 Gruffudd killed Gruffudd ap Rhydderch and united the Welsh; with Ælfgar of Mercia he beat Ralph "
    "of Mantes two miles from Hereford on 24 October 1055; Harold Godwinson met them at Billingsley and made terms; Ælfgar’s "
    "daughter Ealdgyth married Gruffudd; King Edward ceded to him all Cheshire west of the Dee.",
    "Un o dywysogion mwyaf llwyddiannus Prydain yn yr Oesoedd Canol; geilw Llyfr Llandaf ef yn ‘frenin Cymru gyfan o ben bwy "
    "gilydd’; trwy ei fam Angharad roedd yn ŵyr i Faredudd ab Owain; wedi Pencader trodd ei elynion at Iwerddon am gymorth: "
    "cipiwyd ef gan Lychlynwyr Dulyn yn 1042, ac yn ôl Historie of Cambria David Powel methodd y cynllwyn pan ryddhawyd y caethion "
    "gan y Cymry wrth eu harwain at y llong; yn 1044 daeth Hywel ab Edwin â llu o Lychlynwyr o Iwerddon a’i drechu a’i ladd ar "
    "Dywi; yn 1055 lladdodd Gruffudd Ruffudd ap Rhydderch ac uno’r Cymry; gydag Ælfgar o Fersia trechodd Ralph o Mantes ddwy "
    "filltir o Henffordd ar 24 Hydref 1055; cyfarfu Harold Godwinson â hwy yn Billingsley a gwneud telerau; priododd Ealdgyth, "
    "merch Ælfgar, â Gruffudd; ildiodd y Brenin Edward iddo holl swydd Gaer i’r gorllewin o afon Dyfrdwy."),
   "https://biography.wales/article/s12-GRUF-APL-1063")

_c("u0712b-lloyd-end", ("Lloyd, 1911", "Lloyd, 1911"), "A History of Wales, vol. II, pp. 370–371 (the end of Gruffudd)", _LLBY,
   ("Gruffudd fell on 5 August 1063 (Florence of Worcester and the Annals of Ulster have 1064); it was the end of a career "
    "‘recognised alike by English and Welsh as one of exceptional brilliancy’; the English annalist: ‘He was king over all the "
    "Welsh race’; the Welsh chronicle styles him ‘head and shield and defender of the Britons’ and laments that ‘now was left in "
    "solitary glens the man erst deemed invincible, the winner of countless spoils and immeasurable victories, endlessly rich in "
    "gold and silver and precious stones and purple apparel’; he founded no dynasty, but bequeathed to the Welsh people ‘the "
    "priceless legacy of a revived national spirit’, so that in his vigour and daring the nation felt its youth renewed.",
    "Syrthiodd Gruffudd ar 5 Awst 1063 (mae gan Florence o Gaerwrangon ac Annales Ulster 1064); dyna ddiwedd gyrfa ‘a gydnabuwyd "
    "gan Sais a Chymro fel ei gilydd yn un o ddisgleirdeb eithriadol’; meddai’r croniclydd Seisnig: ‘Ef oedd brenin holl genedl "
    "y Cymry’; geilw’r cronicl Cymraeg ef yn ‘ben a tharian ac amddiffynnwr y Brytaniaid’ a galara ‘yn awr y gadawyd mewn glynnoedd "
    "unig y gŵr a dybid gynt yn anorchfygol, enillydd ysbail dirifedi a buddugoliaethau difesur, yn ddiderfyn gyfoethog o aur ac "
    "arian a meini gwerthfawr a dillad porffor’; ni sefydlodd linach, ond gadawodd i’r Cymry ‘gymynrodd amhrisiadwy ysbryd "
    "cenedlaethol adfywiedig’, fel y teimlai’r genedl ei hieuenctid wedi’i adnewyddu yn ei egni a’i feiddgarwch."),
   _LL2)

# ---------------------------------------------------------------- sources: the town
_c("u0712b-gerald-descr", ("Gerald, Description of Wales", "Gerallt, Disgrifiad o Gymru"),
   "The Description of Wales, book II, chapter 10, ‘In what manner this nation may resist and revolt’",
   ("Gerald of Wales, 1194; translated by Sir Richard Colt Hoare; Project Gutenberg",
    "Gerallt Gymro, 1194; cyfieithiad Syr Richard Colt Hoare; Project Gutenberg"),
   ("‘Being equally connected by birth with each nation, justice demands that we should argue on both sides’; if their princes "
    "were unanimous, or if they had only one prince, and that a good one, the nation in so strong a country could hardly ever be "
    "overcome; three things help them: a country well defended by nature, a people contented to live upon little, and nobles as "
    "well as commoners trained in arms; ‘the English fight for power, the Welsh for liberty … the Welsh patriots for their country’; "
    "during Henry II’s expedition against South Wales an old Welshman at Pencadair, ‘who had faithfully adhered to him’, was asked "
    "his opinion of the royal army, whether the rebels would resist, and what the end of the war would be; he answered that the "
    "nation might be harassed and weakened, ‘and it will often prevail by its laudable exertions; but it can never be totally "
    "subdued through the wrath of man, unless the wrath of God shall concur’; and that no other nation or language would answer "
    "for this corner of the earth on the day of judgement. It is the last passage of the book.",
    "‘Gan fy mod yn perthyn trwy waed i’r ddwy genedl fel ei gilydd, mae cyfiawnder yn mynnu dadlau ar y ddwy ochr’; pe bai eu "
    "tywysogion yn unfryd, neu pe bai ganddynt un tywysog yn unig, ac un da, prin y gellid byth orchfygu’r genedl mewn gwlad mor "
    "gadarn; mae tri pheth o’u plaid: gwlad wedi’i hamddiffyn gan natur, pobl sy’n fodlon byw ar ychydig, a bonedd a gwerin wedi’u "
    "dysgu mewn arfau; ‘mae’r Saeson yn ymladd am rym, y Cymry am ryddid … gwladgarwyr Cymru dros eu gwlad’; yn ystod ymgyrch Harri "
    "II yn erbyn y De gofynnwyd i hen Gymro ym Mhencadair, ‘a fu’n ffyddlon iddo’, beth a dybiai o fyddin y brenin, a wrthsafai’r "
    "gwrthryfelwyr, a beth fyddai diwedd y rhyfel; atebodd y gellid aflonyddu ar y genedl a’i gwanhau, ‘a bydd yn aml yn trechu "
    "trwy ei hymdrechion clodwiw; ond ni ellir byth ei llwyr ddarostwng trwy ddigofaint dyn, oni bydd digofaint Duw yn cytuno’; ac "
    "na fyddai’r un genedl nac iaith arall yn ateb dros y gornel hon o’r ddaear ar ddydd y farn. Dyma ddarn olaf y llyfr."),
   "https://www.gutenberg.org/ebooks/1092")

_c("u0712b-lloyd-pencarn", ("Lloyd, 1911", "Lloyd, 1911"), "A History of Wales, vol. II, pp. 512–513 and 553–554 (Henry II, 1163)", _LLBY,
   ("A prophecy current among the Welsh said that the crossing of the Ford of Pencarn, not far from Newport on the Usk, by a "
    "certain man of might would be of evil omen to the land; the ancient ford was by then usually passed over for another, but "
    "Henry’s horse, startled by a blast of the native trumpeters blown in the king’s honour, shied at the usual crossing and would "
    "not ford the stream until, cantering along the bank, it reached the ancient crossing; Henry passed through Glamorgan and Gower, "
    "through Carmarthen and the defiles of the Gwili, and came upon Rhys at Pencader. Lloyd’s translation of the old man: ‘I doubt "
    "not that now, as oftentimes of yore, this race of mine may be brought low and much broken by the might of English arms. Yet "
    "the wrath of man, if God’s anger be not added, will never utterly destroy it.’",
    "Roedd proffwydoliaeth ymhlith y Cymry y byddai croesi Rhyd Pencarn, heb fod ymhell o Gasnewydd ar Wysg, gan ryw ŵr nerthol "
    "yn argoel drwg i’r wlad; erbyn hynny anwybyddid yr hen ryd fel arfer o blaid un arall, ond dychrynwyd ceffyl Harri gan "
    "ganiad utgyrn y brodorion er anrhydedd i’r brenin, a gwrthododd groesi’r nant yn y man arferol nes iddo, gan duthio ar hyd y "
    "lan, gyrraedd yr hen ryd; aeth Harri trwy Forgannwg a Gŵyr, trwy Gaerfyrddin a cheunentydd Gwili, a dod ar Rys ym Mhencader. "
    "Cyfieithiad Lloyd o’r hen ŵr: ‘Nid wyf yn amau na ellir, yn awr fel mor aml gynt, ddwyn fy nghenedl yn isel a’i dryllio’n fawr "
    "gan rym arfau Lloegr. Eto ni lwyr ddinistria digofaint dyn hi, oni ychwanegir dicter Duw.’"),
   _LL2)

_c("u0712b-cadw-motte", ("Cadw", "Cadw"), "Castle Pencader (scheduled monument CM070)",
   ("Cadw, Scheduled Monuments, Full Report", "Cadw, Henebion Cofrestredig, Adroddiad Llawn"),
   ("A motte and bailey castle on a level promontory naturally defended by steep slopes with streams at the base on the north and "
    "east; the motte is a flat-topped mound about 40 metres in diameter and 5.5 metres high, with a summit about 24 metres across; "
    "a ditch about 13 metres across and 1.2 metres deep divides it from the bailey to the west, much of which is now taken by a "
    "school building; well preserved and of national importance, with a strong probability of buried structural evidence.",
    "Castell mwnt a beili ar bentir gwastad a amddiffynnir yn naturiol gan lethrau serth a nentydd wrth eu godre i’r gogledd a’r "
    "dwyrain; twmpath pen-gwastad tua 40 metr ar draws a 5.5 metr o uchder yw’r mwnt, a’i gopa tua 24 metr ar draws; mae ffos tua "
    "13 metr ar draws ac 1.2 metr o ddyfnder yn ei wahanu oddi wrth y beili i’r gorllewin, a llawer o hwnnw dan adeilad ysgol "
    "heddiw; mewn cyflwr da ac o bwys cenedlaethol, gyda thebygolrwydd cryf fod olion adeiladau wedi’u claddu yno."),
   "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=2765")

_c("u0712b-subbrit-pencader", ("Disused Stations", "Disused Stations"), "Pencader station",
   ("Nick Catford, Disused Stations (Subterranea Britannica)", "Nick Catford, Disused Stations (Subterranea Britannica)"),
   ("Opened 28 March 1864 when the Carmarthen and Cardigan Railway was extended from its temporary terminus at Conwil; closed to "
    "passengers 22 February 1965 and completely 6 September 1965; the village had a population of little more than 500, two shops "
    "and two pubs, farming the main industry, with two woollen mills close to the station; the station was built into the side of "
    "a valley; one of the larger goods yards on the southern part of the line, handling large quantities of timber; the Carmarthen "
    "and Cardigan Railway was incorporated on 1 July 1854; the 895-yard Pencader tunnel (also called Alltwalis or Dolgran tunnel), "
    "under the Brechfa Forest, was begun in spring 1857 and dug from four faces; many of the horses hauling away rock died of "
    "disease; the Manchester and Milford Railway opened between Lampeter and Pencader on 1 January 1866 and built an engine shed "
    "south of the station, closed 1918; after the line closed in September 1973 the track was lifted in 1975–1976.",
    "Agorwyd 28 Mawrth 1864 pan estynnwyd Rheilffordd Caerfyrddin ac Aberteifi o’i therfynfa dros dro yng Nghynwyl; caewyd i "
    "deithwyr 22 Chwefror 1965 ac yn llwyr 6 Medi 1965; roedd ychydig dros 500 o bobl yn y pentref, dwy siop a dwy dafarn, ffermio’n "
    "brif ddiwydiant, a dwy felin wlân yn ymyl yr orsaf; adeiladwyd yr orsaf i ochr y cwm; un o’r iardiau nwyddau mwyaf ar ran "
    "ddeheuol y lein, yn trin llawer iawn o goed; corfforwyd Rheilffordd Caerfyrddin ac Aberteifi ar 1 Gorffennaf 1854; dechreuwyd "
    "twnnel Pencader, 895 llath (twnnel Alltwalis neu Ddolgrân hefyd), dan Goedwig Brechfa, yng ngwanwyn 1857 a’i gloddio o bedwar "
    "wyneb; bu farw llawer o’r ceffylau a gariai’r graig o glefyd; agorodd Rheilffordd Manceinion ac Aberdaugleddau rhwng Llanbedr "
    "Pont Steffan a Phencader ar 1 Ionawr 1866 a chodi sied injans i’r de o’r orsaf, a gaewyd yn 1918; wedi cau’r lein ym Medi 1973 "
    "codwyd y cledrau yn 1975–1976."),
   "https://www.subbrit.org.uk/sb-sites/stations/p/pencader/index.shtml")

_c("u0712b-cadw-memorial", ("Cadw", "Cadw"), "Pencader War Memorial (listed building 81002, Grade II)", _CADW_LB,
   ("In the centre of the village at the junction of the B4459 with Station Road; probably put up in the 1920s by E. Jones, sculptor "
    "of Llanybydder, whose name is engraved on the plinth; modified about 1950 with a new red granite base; on a stepped concrete and "
    "Portland stone plinth, a tapering square polished red-granite base carries gold-lettered inscriptions for the fallen of the "
    "1914–18 and 1939–45 wars, and above it, on a Portland stone base, stands the statue of an infantryman; listed for its "
    "social-historical interest and as a well-detailed memorial in a prominent place; source: Steve Dubé, This Small Corner: A "
    "History of Pencader and District (2000).",
    "Yng nghanol y pentref lle mae’r B4459 yn cwrdd â Heol yr Orsaf; codwyd fwy na thebyg yn y 1920au gan E. Jones, cerflunydd o "
    "Lanybydder, y mae ei enw wedi’i dorri ar y plinth; newidiwyd tua 1950 â sylfaen newydd o wenithfaen coch; ar blinth grisiog o "
    "goncrit a charreg Portland, mae sylfaen sgwâr feinhaol o wenithfaen coch caboledig yn dwyn arysgrifau aur i’r rhai a syrthiodd "
    "yn rhyfeloedd 1914–18 a 1939–45, ac uwch ei ben, ar sylfaen o garreg Portland, saif cerflun o filwr traed; rhestrwyd am ei werth "
    "hanesyddol-gymdeithasol ac fel cofeb fanwl mewn lle amlwg; ffynhonnell: Steve Dubé, This Small Corner: A History of Pencader "
    "and District (2000)."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=81002")

_c("u0712b-lloyd-1130", ("Lloyd, 1911", "Lloyd, 1911"), "A History of Wales, vol. II, p. 428 (Carmarthen in 1130)", _LLBY,
   ("The one Exchequer record of Henry I’s reign to survive, the roll of 1130, shows Carmarthen as an important administrative centre "
    "where a considerable revenue was collected for the crown; among the entries, the men of Cantref Mawr owe a fine of forty "
    "shillings, and ‘Bleddyn of Mabudryd, the country around Pencader’, with his brothers, owes seven silver marks.",
    "Mae’r unig gofnod o Siecr teyrnasiad Harri I sydd wedi goroesi, rhôl 1130, yn dangos Caerfyrddin yn ganolfan weinyddol bwysig "
    "lle câi cryn incwm ei gasglu i’r goron; ymhlith y cofnodion, mae gwŷr y Cantref Mawr mewn dyled o ddirwy o ddeugain swllt, a "
    "‘Bleddyn o Fabudryd, y wlad o amgylch Pencader’, gyda’i frodyr, mewn dyled o saith marc arian."),
   _LL2)

# ---------------------------------------------------------------- sources: the brothers
_c("u0712b-cadw-llanellyhouse", ("Cadw", "Cadw"), "Llanelly House, 20 Vaughan Street / Bridge Street, Llanelli (listed building 11894, Grade I)",
   _CADW_LB,
   ("Dated 1714 on a rainwater head; built for Sir Thomas Stepney (1688–1744), fifth baronet, who acquired by marriage the Llanelly "
    "estate of the Vaughans of Golden Grove; apparently sold by the later eighteenth century and fallen into disrepair, it was bought about 1825 by William Chambers, founder of the South Wales Pottery in 1839; the most outstanding domestic building of its early Georgian type to survive in South Wales; it "
    "originally had extensive grounds behind it, running to the River Lliedi (Stepney Street and Park Street); these opened as a "
    "pleasure garden in 1857 and were built over from the later 1860s.",
    "Y dyddiad 1714 ar ben peipen law; codwyd i Syr Thomas Stepney (1688–1744), y pumed barwnig, a gafodd ystad Llanelli teulu "
    "Fychan y Gelli Aur trwy briodas; mae’n debyg iddo gael ei werthu erbyn diwedd y ddeunawfed ganrif a mynd yn adfail, a phrynwyd ef tua 1825 gan William Chambers, sylfaenydd Crochenwaith De Cymru yn 1839; yr adeilad domestig mwyaf rhagorol o’i fath Sioraidd cynnar sydd wedi goroesi yn Ne Cymru; yn wreiddiol "
    "roedd tiroedd helaeth y tu ôl iddo hyd at afon Lliedi (Stryd Stepney a Stryd y Parc); agorwyd y rhain yn ardd bleser yn 1857 "
    "a chodwyd adeiladau arnynt o ddiwedd y 1860au."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=11894")

_c("u0712b-cadw-arcade", ("Cadw", "Cadw"), "The Arcade, Stepney Street, Llanelli (listed building 11959, Grade II)", _CADW_LB,
   ("A shopping arcade of 1894–1895 by William Griffiths of Llanelli, with a three-storey front to Stepney Street in red brick with "
    "Bath stone dressings and a two-storey galleried arcade behind under a glazed roof on cast-iron rafters; the galleries have timber "
    "balustrades with bridges across at each end, and shopfronts with plate-glass windows below and offices above; ‘a good, little "
    "altered example of late C19 arcade’; source: Llanelly Guardian, 27 February 1892.",
    "Arcêd siopa o 1894–1895 gan William Griffiths o Lanelli, â ffrynt tri llawr i Stryd Stepney o frics coch ag addurniadau o garreg "
    "Caerfaddon ac arcêd ddeulawr â galerïau y tu ôl dan do gwydr ar ddistiau haearn bwrw; mae canllawiau pren i’r galerïau a phontydd "
    "ar draws ym mhob pen, a ffryntiau siop â ffenestri gwydr plât islaw a swyddfeydd uwchben; ‘enghraifft dda, heb ei newid fawr, o "
    "arcêd o ddiwedd y 19eg ganrif’; ffynhonnell: Llanelly Guardian, 27 Chwefror 1892."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=11959")

_c("u0712b-mw-wheel", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Stepney wheel (item 1992.299)", _MW,
   ("Early Stepney wheel, about 1908, made by Stepney Spare Motor Wheel Limited, Llanelli; two nut fastenings, four hollow metal "
    "tubes and two grips; metal; diameter 825 mm, height 135 mm, weight 13.15 kg; bought by the museum on 24 October 1992.",
    "Olwyn Stepney gynnar, tua 1908, a wnaed gan Stepney Spare Motor Wheel Limited, Llanelli; dau glymiad nyten, pedwar tiwb metel "
    "gwag a dau afael; metel; tryfesur 825 mm, uchder 135 mm, pwysau 13.15 kg; prynwyd gan yr amgueddfa ar 24 Hydref 1992."),
   "https://museum.wales/collections/online/object/5883c3e4-656b-3c95-9d88-e51cfe7dbfd2")

_c("u0712b-mw-share", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Stepney Spare Motor Wheel Ltd, share certificate (item 1995.341/1)", _MW,
   ("The Stepney Spare Motor Wheel Limited, £1 ordinary shares, 1907, printed by Harvey & Healing; black print on white paper with "
    "handwritten details; a large vignette of an early automobile stranded in a country lane, with two men trying to repair a "
    "puncture in heavy rain; an ornate border with wheels on the left; the company seal embossed on a red sticker; 50 £1 shares, "
    "certificate number 612, the shares numbered 72848 to 72897, dated 12 August 1907.",
    "The Stepney Spare Motor Wheel Limited, cyfranddaliadau cyffredin £1, 1907, argraffwyd gan Harvey & Healing; print du ar bapur "
    "gwyn a’r manylion mewn llawysgrifen; llun mawr o gar cynnar wedi’i ddal mewn lôn wledig, a dau ddyn yn ceisio trwsio twll mewn "
    "teiar yn y glaw trwm; ffin addurnol ag olwynion ar y chwith; sêl y cwmni wedi’i boglynnu ar label coch; 50 o gyfranddaliadau £1, "
    "tystysgrif rhif 612, y cyfranddaliadau wedi’u rhifo 72848 hyd 72897, dyddiedig 12 Awst 1907."),
   "https://museum.wales/collections/online/object/834629e6-d824-3e30-95d0-1f09484df862")

_c("u0712b-pcw-stepney", ("People’s Collection Wales", "Casgliad y Werin Cymru"),
   "The Stepney Spare Wheel and items from its workshops",
   ("People’s Collection Wales; item owned by Parc Howard Museum and Art Gallery, Llanelli",
    "Casgliad y Werin Cymru; eitem yn eiddo i Amgueddfa ac Oriel Gelf Parc Howard, Llanelli"),
   ("The Stepney Spare Wheel for motor cars was invented by T. M. Davies in 1904; with his brother Walter he owned an ironmongery "
    "business in Llanelli; cars were then made without spare wheels and he had the idea of a clamp-on device to act as one; it was "
    "instantly popular and produced in numbers at the Llanelli factory; sales abroad were aided by agencies and later a tyre factory "
    "in Walthamstow; from 1922 the company became Stepney Tyres Ltd and the Llanelli factory closed, as manufacturers began to supply "
    "spare wheels with their cars; items dated 1904–1922.",
    "Dyfeisiwyd Olwyn Sbâr Stepney i geir modur gan T. M. Davies yn 1904; roedd ganddo ef a’i frawd Walter fusnes nwyddau haearn yn "
    "Llanelli; gwneid ceir heb olwynion sbâr bryd hynny a chafodd ef y syniad o ddyfais i’w chlampio’n olwyn sbâr; bu’n boblogaidd ar "
    "unwaith a’i chynhyrchu’n niferus yn ffatri Llanelli; helpwyd y gwerthiant tramor gan asiantaethau ac yn nes ymlaen ffatri deiars "
    "yn Walthamstow; o 1922 daeth y cwmni’n Stepney Tyres Ltd a chaeodd ffatri Llanelli, wrth i’r gwneuthurwyr ddechrau rhoi olwynion "
    "sbâr gyda’u ceir; eitemau o 1904–1922."),
   "https://www.peoplescollection.wales/items/9275")

_c("u0712b-gg-tyres", ("Grace’s Guide", "Grace’s Guide"), "Stepney Spare Motor Wheel; Stepney Tyres", _GG,
   ("The company was registered on 25 November 1906; adverts for the Stepney Spare Motor Wheel run from March 1907 to November 1922, among them one in French in December 1911 and "
    "a run through the war years 1915 and 1916; an advert for the flange wheel in April 1913; Stepney Tyres, ‘of Stepney Works, "
    "Llanelly and Walthamstow’, car tyres, previously Stepney Spare Motor Wheel Ltd, with adverts of 1923, 1926 and 1927.",
    "Cofrestrwyd y cwmni ar 25 Tachwedd 1906; mae hysbysebion y Stepney Spare Motor Wheel yn rhedeg o Fawrth 1907 hyd Dachwedd 1922, yn eu plith un yn Ffrangeg ym "
    "Mhragfyr 1911 a chyfres trwy flynyddoedd rhyfel 1915 a 1916; hysbyseb i’r olwyn fflans yn Ebrill 1913; Stepney Tyres, ‘of "
    "Stepney Works, Llanelly and Walthamstow’, teiars ceir, Stepney Spare Motor Wheel Ltd gynt, â hysbysebion o 1923, 1926 a 1927."),
   "https://www.gracesguide.co.uk/Stepney_Tyres")

_c("u0712b-gg-davies", ("Grace’s Guide", "Grace’s Guide"), "Davies Brothers (of Llanelly)", _GG,
   ("Davies Brothers, of Stepney Works, Llanelly; in 1900 they advertised Sunbeam cycles, Clipper tyres and their own Stepney cycles "
    "(South Wales Daily News, 10 April 1900); in 1906 the firm was acquired by Stepney Spare Motor Wheel Ltd.",
    "Davies Brothers, Stepney Works, Llanelli; yn 1900 roeddent yn hysbysebu beiciau Sunbeam, teiars Clipper a’u beiciau Stepney eu "
    "hunain (South Wales Daily News, 10 Ebrill 1900); yn 1906 prynwyd y cwmni gan Stepney Spare Motor Wheel Ltd."),
   "https://www.gracesguide.co.uk/Davies_Brothers_(of_Llanelly)")


# ================================================================ Pencader, 1041 (battle)
ADD["battle:pencader1041"] = dict(
    en=[
        "## The Boy Who Watched the Cauldron",
        "To understand why Gruffudd ap Llywelyn kept coming back to the south, and why he would not give way at Pencader, it helps to know the story told of his youth. Walter Map, a writer of the Welsh border in the twelfth century, set down a tradition that the young Gruffudd was slow and unadventurous, content to sit by his father’s hearth while his kin despaired of him. One New Year’s Eve his sister’s reproaches drove him out of doors. It was a night of signs and omens, and Gruffudd stood against the wall of a house where a company was boiling great pieces of beef in the cauldron.[[cite:u0712b-lloyd-map]]",
        "‘Strange,’ said the cook, ‘but here is one piece which, however firmly I drive it down with my fork, always comes to the top.’ Gruffudd took the words as a sign of his own future, and from that night, Lloyd wrote, he was another man. Lloyd thought the night was probably the old Welsh New Year, the eve of the first of November, when people looked for omens of the year to come. The young man who heard the cook became a king of courage, persistence and quick imagination, with a cordial and easy manner, and the piece that always rose to the top is a fair picture of the man who came back again and again to the hills above the Teifi until the south was his.[[cite:u0712b-lloyd-map]]",
        "His chance came in 1039. Iago ab Idwal, king of Gwynedd, was slain by his own men, and Gruffudd, the only son of Llywelyn ap Seisyll, stepped into the place his father had once filled with such distinction. Lloyd was careful to add that only one late translation of the chronicle claims Gruffudd had any part in Iago’s death; the Irish annals simply say that Iago was killed by his own people. In that same year Gruffudd won at Rhyd-y-groes and first struck into the south.[[cite:u0712b-lloyd-map]]",
        "## A King Who Could Be Won Over",
        "Map tells another story that shows the warmer side of the victor of Pencader. Years later, when Gruffudd and King Edward of England came together to make peace on the banks of the Severn, neither would cross the river first, for fear it would be taken as owning the other his better. At last Edward put dignity aside and stepped into the ferry-boat. Gruffudd was so moved by that humility that he plunged into the water to meet the boat, embraced it as it came up, and carried the king ashore on his own shoulders. A man whose better nature could be roused like that, Lloyd judged, was a great deal more than a warrior.[[cite:u0712b-lloyd-map]]",
        "## The Great Cantref",
        "The ground over which Gruffudd and Hywel fought explains much of the story. Pencader lay in the commote of Mabudryd, one of seven commotes of Cantref Mawr, the Great Cantref, a broad upland country between the Tywi, the Teifi and the Gwili. Mabudryd and its neighbour Mabelfyw lay along the Teifi, and their names, as Lloyd pointed out, come from the old families who ruled them. There was good land along the rivers, but most of the country was covered with dense scrub and wood, ideal cover for men who knew it and a trap for those who did not.[[cite:u0712b-lloyd-cantref]]",
        "!! place-dinefwr",
        "Lloyd called Cantref Mawr a stronghold of Welsh independence, and its heart was Caeo in the upper valley of the Cothi, ‘the inmost retreat in a land where nature ever gave the sons of the soil her kindly, overshadowing protection’. A prince of Deheubarth who held these hills could not easily be driven out, and that is why Hywel ab Edwin, beaten at Pencader in 1041, was still lord of Dyfed and Ystrad Tywi the next year.[[cite:u0712b-lloyd-cantref]]",
        "## Taken by the Men of Dublin",
        "After Pencader, Gruffudd’s rivals looked across the Irish Sea for help. In 1042 Gruffudd himself was seized by the Vikings of Dublin. The Historie of Cambria of David Powel, which drew on a medieval Welsh chronicle, says the plot was laid by Cynan, son of the Iago whom Gruffudd had followed as king of Gwynedd, but that it failed: the Welsh fell on the raiders as they were leading their captives to the ships and set Gruffudd free.[[cite:u0712b-dwb-gruffudd]]",
        "Hywel ab Edwin tried the same road. In 1044 he came back with a Viking fleet from Ireland and sailed into the mouth of the Tywi. Gruffudd met him there, and Hywel was defeated and slain. So the struggle that had begun on the hills of Pencader ended on the shore below Carmarthen, and the king of Gwynedd had the crown of the south for which he had fought so long.[[cite:u0712b-dwb-gruffudd]]",
        "## From Pencader to All Wales",
        "Gruffudd had come to that struggle with a double claim. His father, Llywelyn ap Seisyll, came from Powys, fought his way to the kingship of Gwynedd about 1018 and won Deheubarth in 1022, the year before he died; his mother, Angharad, was a daughter of the great Maredudd ab Owain, king of Deheubarth. So when Gruffudd rode against Hywel ab Edwin at Pencader, he came not as a stranger from the north but as the grandson of a king of the south.[[cite:u0712b-dwb-gruffudd]]",
        "The south would not be his for good until 1055, when he overcame Gruffudd ap Rhydderch and united the Cymry (the Welsh) under his rule. The Book of Llandaff called him ‘king of all Wales from end to end’, and the Dictionary of Welsh Biography counts him one of the most successful British princes of the Middle Ages.[[cite:u0712b-dwb-gruffudd]]",
        "His victories were not only won at home. In October 1055, with his ally Ælfgar of Mercia, he beat the army of Earl Ralph, King Edward’s nephew, two miles from Hereford, and when Harold Godwinson came against them, Harold chose to make terms at Billingsley rather than fight. Gruffudd married Ealdgyth, Ælfgar’s daughter, and King Edward granted him all the land of Cheshire west of the Dee. The man who had won the battle of Pen Cadeir now stood on the English border as an equal of kings.[[cite:u0712b-dwb-gruffudd]]",
        "The next summer, on 16 June 1056, a new bishop of Hereford, Leofgar, once Harold’s own priest, led an army against him, and Gruffudd defeated him and he fell in the fighting. After that, the English chronicle says, Gruffudd became the under-king of King Edward, while John of Worcester says only that the two were reconciled. Either way, the border had learned to respect the king of Wales.[[cite:u0712b-dwb-gruffudd]]",
        "## Head and Shield of the Britons",
        "Gruffudd’s reign ended in 1063, when Harold’s great campaign drove him into the mountains of Gwynedd and he was betrayed and killed. Lloyd follows the English chronicle in dating his death to the fifth of August 1063; other chroniclers give 1064. English and Welsh alike, Lloyd wrote, recognised his career as one of exceptional brilliance. ‘He was king,’ said the English annalist, ‘over all the Welsh race.’[[cite:u0712b-lloyd-end]]",
        "The Welsh chronicle remembered him as ‘head and shield and defender of the Britons’, and mourned in words of rare feeling that the man once thought invincible, ‘the winner of countless spoils and immeasurable victories, endlessly rich in gold and silver and precious stones and purple apparel’, had been left in lonely glens. He founded no dynasty, but Lloyd believed he gave the Cymry something greater: ‘the priceless legacy of a revived national spirit’. In his vigour and daring, Lloyd wrote, the nation felt its youth renewed.[[cite:u0712b-lloyd-end]]",
        "That is why the short line in the Brut about the battle of Pen Cadeir matters. It records one of the first steps on the road that made Gruffudd king of all Wales, and I think the hills where Dyfed, Ceredigion and Ystrad Tywi meet deserve to be remembered as the place where the south was first won for him.",
    ],
    cy=[
        "## Y Llanc a Wyliodd y Crochan",
        "I ddeall pam y daliai Gruffudd ap Llywelyn i ddychwelyd i’r De, a pham na fynnai ildio ym Mhencader, mae’n help gwybod y stori a adroddid am ei ieuenctid. Cofnododd Walter Map, awdur o’r gororau yn y ddeuddegfed ganrif, draddodiad fod y Gruffudd ifanc yn araf a diantur, yn fodlon eistedd wrth aelwyd ei dad tra anobeithiai ei deulu amdano. Un Nos Galan gyrrwyd ef allan gan geryddon ei chwaer. Noson o arwyddion ac argoelion oedd hi, a safodd Gruffudd wrth wal tŷ lle roedd cwmni’n berwi darnau mawr o gig eidion yn y crochan.[[cite:u0712b-lloyd-map]]",
        "‘Rhyfedd,’ meddai’r cogydd, ‘ond dyma un darn sydd, er imi ei wthio i lawr yn galed â’m fforc, yn codi i’r wyneb bob tro.’ Cymerodd Gruffudd y geiriau’n arwydd o’i ddyfodol ei hun, ac o’r noson honno, meddai Lloyd, roedd yn ddyn arall. Tybiai Lloyd mai’r hen Galan Gaeaf oedd y noson fwy na thebyg, noswyl y cyntaf o Dachwedd, pan chwiliai pobl am argoelion y flwyddyn i ddod. Daeth y llanc a glywodd y cogydd yn frenin dewr, dyfal a dychmygus, a’i ddull yn gynnes a rhwydd, ac mae’r darn a godai i’r wyneb bob tro yn ddarlun teg o’r gŵr a ddaeth yn ôl dro ar ôl tro i’r bryniau uwchben Teifi nes bod y De yn eiddo iddo.[[cite:u0712b-lloyd-map]]",
        "Daeth ei gyfle yn 1039. Lladdwyd Iago ab Idwal, brenin Gwynedd, gan ei wŷr ei hun, a chamodd Gruffudd, unig fab Llywelyn ap Seisyll, i’r lle a lanwodd ei dad unwaith gyda chymaint o fri. Roedd Lloyd yn ofalus i ychwanegu mai un cyfieithiad diweddar o’r cronicl yn unig sy’n honni bod gan Ruffudd unrhyw ran ym marwolaeth Iago; dywed annalau Iwerddon yn syml i Iago gael ei ladd gan ei bobl ei hun. Yr un flwyddyn enillodd Gruffudd yn Rhyd-y-groes a tharo i’r De am y tro cyntaf.[[cite:u0712b-lloyd-map]]",
        "## Brenin y Gellid ei Ennill",
        "Mae Map yn adrodd stori arall sy’n dangos ochr gynhesach buddugwr Pencader. Flynyddoedd wedyn, pan ddaeth Gruffudd a’r Brenin Edward o Loegr ynghyd i wneud heddwch ar lannau Hafren, ni fynnai’r naill na’r llall groesi’r afon yn gyntaf, rhag i hynny gael ei gymryd yn gydnabyddiaeth mai’r llall oedd y gorau. O’r diwedd rhoes Edward ei urddas o’r neilltu a chamu i’r cwch fferi. Cymaint y cyffyrddwyd â Gruffudd gan y gostyngeiddrwydd hwnnw nes iddo neidio i’r dŵr i gyfarfod â’r cwch, ei gofleidio wrth iddo nesáu, a chario’r brenin i’r lan ar ei ysgwyddau ei hun. Roedd gŵr y gellid deffro’i natur well fel yna, barnai Lloyd, yn llawer mwy na rhyfelwr.[[cite:u0712b-lloyd-map]]",
        "## Y Cantref Mawr",
        "Mae’r tir lle bu Gruffudd a Hywel yn ymladd yn egluro llawer o’r stori. Roedd Pencader yng nghwmwd Mabudryd, un o saith cwmwd y Cantref Mawr, gwlad ucheldirol eang rhwng Tywi, Teifi a Gwili. Gorweddai Mabudryd a’i gymydog Mabelfyw ar hyd Teifi, ac mae eu henwau, fel y dangosodd Lloyd, yn dod o’r hen deuluoedd a’u llywodraethai. Roedd tir da ar lan yr afonydd, ond prysgwydd a choed trwchus oedd dros y rhan fwyaf o’r wlad, yn gysgod perffaith i’r rhai a’i hadwaenai ac yn fagl i’r rhai nad oeddent.[[cite:u0712b-lloyd-cantref]]",
        "!! place-dinefwr",
        "Galwodd Lloyd y Cantref Mawr yn gadarnle annibyniaeth Gymreig, a’i galon oedd Caeo yn nyffryn uchaf Cothi, ‘y lloches fewnol mewn gwlad lle rhoddai natur bob amser ei nawdd caredig, cysgodol i feibion y pridd’. Ni ellid gyrru’n hawdd o’r tir dywysog o’r Deheubarth a ddaliai’r bryniau hyn, a dyna pam yr oedd Hywel ab Edwin, a drechwyd ym Mhencader yn 1041, yn dal yn arglwydd Dyfed ac Ystrad Tywi y flwyddyn wedyn.[[cite:u0712b-lloyd-cantref]]",
        "## Cipio gan Wŷr Dulyn",
        "Wedi Pencader, trodd gelynion Gruffudd at Iwerddon am gymorth. Yn 1042 cipiwyd Gruffudd ei hun gan Lychlynwyr Dulyn. Dywed Historie of Cambria David Powel, a dynnai ar gronicl Cymraeg canoloesol, mai Cynan, mab yr Iago a olynodd Gruffudd yn frenin Gwynedd, a luniodd y cynllwyn, ond iddo fethu: ymosododd y Cymry ar yr ysbeilwyr wrth iddynt arwain eu caethion at y llongau a rhyddhau Gruffudd.[[cite:u0712b-dwb-gruffudd]]",
        "Rhoes Hywel ab Edwin gynnig ar yr un ffordd. Yn 1044 daeth yn ôl â llynges o Lychlynwyr o Iwerddon a hwylio i aber Tywi. Cyfarfu Gruffudd ag ef yno, a threchwyd a lladdwyd Hywel. Felly daeth yr ymdrech a ddechreuodd ar fryniau Pencader i ben ar y traeth islaw Caerfyrddin, a chafodd brenin Gwynedd goron y De y bu’n ymladd amdani cyhyd.[[cite:u0712b-dwb-gruffudd]]",
        "## O Bencader i Gymru Gyfan",
        "Daeth Gruffudd i’r frwydr honno â hawl ddwbl. Roedd ei dad, Llywelyn ap Seisyll, yn hanu o Bowys, ac enillodd frenhiniaeth Gwynedd trwy ymladd tua 1018 a’r Deheubarth yn 1022, y flwyddyn cyn ei farw; roedd ei fam, Angharad, yn ferch i Faredudd ab Owain fawr, brenin y Deheubarth. Felly pan farchogodd Gruffudd yn erbyn Hywel ab Edwin ym Mhencader, nid fel dieithryn o’r Gogledd y daeth ond fel ŵyr i frenin y De.[[cite:u0712b-dwb-gruffudd]]",
        "Ni fyddai’r De yn eiddo iddo am byth tan 1055, pan orchfygodd Ruffudd ap Rhydderch ac uno’r Cymry dan ei lywodraeth. Galwodd Llyfr Llandaf ef yn ‘frenin Cymru gyfan o ben bwy gilydd’, ac mae’r Bywgraffiadur Cymreig yn ei gyfrif yn un o dywysogion mwyaf llwyddiannus Prydain yn yr Oesoedd Canol.[[cite:u0712b-dwb-gruffudd]]",
        "Nid gartref yn unig yr enillodd ei fuddugoliaethau. Ym mis Hydref 1055, gyda’i gynghreiriad Ælfgar o Fersia, trechodd fyddin yr Iarll Ralph, nai’r Brenin Edward, ddwy filltir o Henffordd, a phan ddaeth Harold Godwinson yn eu herbyn, dewisodd Harold wneud telerau yn Billingsley yn hytrach nag ymladd. Priododd Gruffudd ag Ealdgyth, merch Ælfgar, a rhoddodd y Brenin Edward iddo holl dir swydd Gaer i’r gorllewin o afon Dyfrdwy. Safai’r gŵr a enillodd weith Pen Cadeir yn awr ar ffin Lloegr yn gydradd â brenhinoedd.[[cite:u0712b-dwb-gruffudd]]",
        "Yr haf canlynol, ar 16 Mehefin 1056, arweiniodd esgob newydd Henffordd, Leofgar, a fu gynt yn offeiriad i Harold ei hun, fyddin yn ei erbyn, a threchodd Gruffudd ef a syrthiodd yntau yn yr ymladd. Wedi hynny, meddai’r cronicl Seisnig, daeth Gruffudd yn is-frenin i’r Brenin Edward, tra dywed Ioan o Gaerwrangon yn unig fod y ddau wedi cymodi. Y naill ffordd neu’r llall, roedd y ffin wedi dysgu parchu brenin Cymru.[[cite:u0712b-dwb-gruffudd]]",
        "## Pen a Tharian y Brytaniaid",
        "Daeth teyrnasiad Gruffudd i ben yn 1063, pan yrrodd ymgyrch fawr Harold ef i fynyddoedd Gwynedd ac y bradychwyd ac y lladdwyd ef. Mae Lloyd yn dilyn y cronicl Seisnig wrth ddyddio’i farwolaeth i’r pumed o Awst 1063; mae croniclwyr eraill yn rhoi 1064. Roedd Sais a Chymro fel ei gilydd, meddai Lloyd, yn cydnabod ei yrfa yn un o ddisgleirdeb eithriadol. ‘Ef oedd brenin,’ meddai’r croniclydd Seisnig, ‘holl genedl y Cymry.’[[cite:u0712b-lloyd-end]]",
        "Cofiodd y cronicl Cymraeg ef fel ‘pen a tharian ac amddiffynnwr y Brytaniaid’, a galaru mewn geiriau o deimlad prin fod y gŵr a dybid unwaith yn anorchfygol, ‘enillydd ysbail dirifedi a buddugoliaethau difesur, yn ddiderfyn gyfoethog o aur ac arian a meini gwerthfawr a dillad porffor’, wedi’i adael mewn glynnoedd unig. Ni sefydlodd linach, ond credai Lloyd iddo roi rhywbeth mwy i’r Cymry: ‘cymynrodd amhrisiadwy ysbryd cenedlaethol adfywiedig’. Yn ei egni a’i feiddgarwch, meddai Lloyd, teimlai’r genedl ei hieuenctid wedi’i adnewyddu.[[cite:u0712b-lloyd-end]]",
        "Dyna pam y mae’r llinell fer yn y Brut am weith Pen Cadeir yn bwysig. Mae’n cofnodi un o’r camau cyntaf ar y ffordd a wnaeth Gruffudd yn frenin Cymru gyfan, ac rwy’n credu bod y bryniau lle mae Dyfed, Ceredigion ac Ystrad Tywi yn cwrdd yn haeddu eu cofio fel y man lle’r enillwyd y De iddo gyntaf.",
    ],
)


# ================================================================ Pencader (town)
ADD["town:town-pencader"] = dict(
    en=[
        "## The Old Man’s Whole Answer",
        "The words of the old man are usually quoted in part, but Gerald gives the whole scene, and it is worth reading in full. During Henry II’s expedition against South Wales, he writes, an old man of Pencadair ‘who had faithfully adhered to him’ was asked three things: what he thought of the royal army, whether the rebels would stand against it, and how the war would end. So the man who answered was no rebel shouting from the hills, but one of the king’s own company, and that makes his reply all the more striking.[[cite:u0712b-gerald-descr]]",
        "‘This nation, O king,’ he said, ‘may now, as in former times, be harassed, and in a great measure weakened and destroyed by your and other powers, and it will often prevail by its laudable exertions; but it can never be totally subdued through the wrath of man, unless the wrath of God shall concur.’ Only then did he come to the famous close, that no other nation and no other language would answer for this corner of the earth on the day of judgement.[[cite:u0712b-gerald-descr]]",
        "J. E. Lloyd put the same words into plainer English: ‘I doubt not that now, as oftentimes of yore, this race of mine may be brought low and much broken by the might of English arms. Yet the wrath of man, if God’s anger be not added, will never utterly destroy it.’ It is a calm answer, without boasting, from a man who knew both the strength of the king’s army and the strength of his own people.[[cite:u0712b-lloyd-pencarn]]",
        "## Gerald Argues Both Sides",
        "Gerald placed the old man at the very end of his Description of Wales, as the last word of a chapter on how the Cymry (the Welsh) might resist. He began that chapter by saying that, being connected by birth with both nations, justice demanded that he argue on both sides. If the princes of Wales were of one mind, he wrote, or if they had only one prince, and that a good one, a nation in so strong a country could hardly ever be overcome.[[cite:u0712b-gerald-descr]]",
        "He named three things in their favour: a country well defended by nature, a people content to live upon little, and nobles and common people alike trained in arms. ‘The English fight for power,’ he wrote, ‘the Welsh for liberty’, and he called the Cymry patriots fighting for their country. Then, to crown the argument, he told the story of Pencader. Of all the things he might have chosen to end his book, he chose the voice of an old man of this village.[[cite:u0712b-gerald-descr]]",
        "## The Ford of Pencarn",
        "The march that brought Henry II to Pencader in 1163 had a strange beginning. Lloyd tells of a prophecy current among the Cymry that if a certain man of might crossed the Ford of Pencarn, not far from Newport on the Usk, it would be an evil omen for the land. By then the old ford was usually passed by for another crossing, and people hoped the king would never use it.[[cite:u0712b-lloyd-pencarn]]",
        "But when the native trumpeters blew a great blast in the king’s honour, Henry’s horse took fright at the usual crossing and would not go into the water. It cantered along the bank until it came to the ancient ford, and there it crossed. From there, Lloyd wrote, the king went on unopposed through Glamorgan and Gower, through Carmarthen and up the narrow valleys of the Gwili, until he came to Pencader, where the Lord Rhys met him.[[cite:u0712b-lloyd-pencarn]]",
        "## The Commote of Mabudryd",
        "In the age of the princes Pencader lay in the commote of Mabudryd, one of the seven commotes of Cantref Mawr, the Great Cantref between the Tywi, the Teifi and the Gwili. Mabudryd and its neighbour Mabelfyw ran along the Teifi, Mabudryd holding Pencader and Mabelfyw holding Pencarreg, and Lloyd thought both names came from the families who once ruled them.[[cite:u0712b-lloyd-cantref]]",
        "It was hard country for an army. Along the rivers the land was good, but most of the cantref was covered with dense scrub and wood, the best of cover for men who knew the paths. Lloyd called Cantref Mawr a stronghold of Welsh independence after the Normans came, and it is no surprise that the dean of Cantref Mawr could lead the king’s knight astray in these very woods.[[cite:u0712b-lloyd-cantref]]",
        "The people of Mabudryd appear in the records of the Norman kings too. The one Exchequer roll of Henry I’s reign to survive, the roll of 1130, shows Carmarthen as a busy royal centre, and among its entries are the men of Cantref Mawr, owing a fine of forty shillings, and Bleddyn of Mabudryd, ‘the country around Pencader’, with his brothers, owing seven silver marks. It is the first time a man of this district steps out of the record by name.[[cite:u0712b-lloyd-1130]]",
        "## The Motte Today",
        "The castle mound that Gilbert de Clare raised in 1145 still stands, and Cadw protects it as a scheduled monument of national importance. It sits on a level promontory with steep slopes falling on the north and east to the streams below, which gave it natural defences on two sides. The motte is a flat-topped mound about 40 metres across and 5.5 metres high, with a summit some 24 metres wide.[[cite:u0712b-cadw-motte]]",
        "To the west a ditch about 13 metres wide divides the mound from the bailey, the yard where the garrison once lived and kept its horses. Much of the bailey now lies under a school building, so the children of Pencader learn their lessons on ground where the young sons of Gruffudd ap Rhys once stormed the walls in 1146. Cadw judges the mound well preserved, and likely to hold buried remains of its buildings still.[[cite:u0712b-cadw-motte]]",
        "## The Railway and the Tunnel",
        "The railway brought Pencader a new life in the nineteenth century. The Carmarthen and Cardigan Railway was set up by an Act of 1 July 1854, and its greatest task on the way north was a tunnel 895 yards long under the Brechfa Forest, between the valleys south-west of the village. Work began in the spring of 1857, digging from four faces at once, and many of the horses that hauled away the rock died of disease.[[cite:u0712b-subbrit-pencader]]",
        "Pencader station opened on 28 March 1864, when the line was carried on from its first stopping place at Conwil. It was built into the side of the valley, with a goods yard that was one of the larger on the line and handled great quantities of timber. On 1 January 1866 the Manchester and Milford Railway opened its line from Lampeter to Pencader, and built an engine shed beside the station, so that the village became a meeting place of two railways.[[cite:u0712b-subbrit-pencader]]",
        "In the years of the trains Pencader was a village of a little over 500 people, with two shops, two pubs, farms all around and two woollen mills close to the station. Passenger trains stopped on 22 February 1965 and the station closed completely that September. The line itself closed in 1973, and the track was lifted a few years later, but the tunnel still runs under the forest.[[cite:u0712b-subbrit-pencader]]",
        "## The Memorial at the Crossroads",
        "In the centre of the village, where the B4459 meets Station Road, stands Pencader’s war memorial. It was probably put up in the 1920s by E. Jones, a sculptor of Llanybydder, whose name is cut into the plinth, and about 1950 a new base of polished red granite was added, with the names of the fallen of both world wars in gold letters. On top, on a base of Portland stone, stands the statue of an infantryman.[[cite:u0712b-cadw-memorial]]",
        "Cadw listed the memorial in 2003 for its place in the life of the village. So Pencader keeps two kinds of memory side by side: the old man who told a king that his people would never be wholly overcome, and the young men of the village who went to war in the twentieth century and did not come home. Both belong to this small corner of the earth, and I think both are worth remembering when you stand at the crossroads beneath the castle mound.[[cite:u0712b-cadw-memorial]]",
    ],
    cy=[
        "## Ateb Cyfan yr Hen Ŵr",
        "Rhan yn unig o eiriau’r hen ŵr a ddyfynnir fel arfer, ond mae Gerallt yn rhoi’r olygfa gyfan, ac mae’n werth ei darllen i gyd. Yn ystod ymgyrch Harri II yn erbyn y De, meddai, gofynnwyd tri pheth i hen ŵr o Bencadair ‘a fu’n ffyddlon iddo’: beth a dybiai o fyddin y brenin, a fyddai’r gwrthryfelwyr yn sefyll yn ei herbyn, a sut y byddai’r rhyfel yn gorffen. Felly nid gwrthryfelwr yn gweiddi o’r bryniau oedd y gŵr a atebodd, ond un o gwmni’r brenin ei hun, ac mae hynny’n gwneud ei ateb yn fwy trawiadol fyth.[[cite:u0712b-gerald-descr]]",
        "‘Gellir aflonyddu ar y genedl hon, O frenin,’ meddai, ‘yn awr fel gynt, a’i gwanhau a’i dinistrio i raddau helaeth gennych chi a nerthoedd eraill, a bydd yn aml yn trechu trwy ei hymdrechion clodwiw; ond ni ellir byth ei llwyr ddarostwng trwy ddigofaint dyn, oni bydd digofaint Duw yn cytuno.’ Dim ond wedyn y daeth at y diweddglo enwog, na fyddai’r un genedl arall na’r un iaith arall yn ateb dros y gornel hon o’r ddaear ar ddydd y farn.[[cite:u0712b-gerald-descr]]",
        "Rhoddodd J. E. Lloyd yr un geiriau mewn Saesneg plaenach: ‘Nid wyf yn amau na ellir, yn awr fel mor aml gynt, ddwyn fy nghenedl yn isel a’i dryllio’n fawr gan rym arfau Lloegr. Eto ni lwyr ddinistria digofaint dyn hi, oni ychwanegir dicter Duw.’ Ateb tawel ydyw, heb ymffrost, gan ŵr a adwaenai nerth byddin y brenin a nerth ei bobl ei hun.[[cite:u0712b-lloyd-pencarn]]",
        "## Gerallt yn Dadlau’r Ddwy Ochr",
        "Gosododd Gerallt yr hen ŵr ar ddiwedd un ei Ddisgrifiad o Gymru, yn air olaf pennod ar sut y gallai’r Cymry wrthsefyll. Dechreuodd y bennod honno trwy ddweud, gan ei fod yn perthyn trwy waed i’r ddwy genedl, fod cyfiawnder yn mynnu iddo ddadlau ar y ddwy ochr. Pe bai tywysogion Cymru yn unfryd, meddai, neu pe bai ganddynt un tywysog yn unig, ac un da, prin y gellid byth orchfygu cenedl mewn gwlad mor gadarn.[[cite:u0712b-gerald-descr]]",
        "Enwodd dri pheth o’u plaid: gwlad wedi’i hamddiffyn yn dda gan natur, pobl sy’n fodlon byw ar ychydig, a bonedd a gwerin fel ei gilydd wedi’u dysgu mewn arfau. ‘Mae’r Saeson yn ymladd am rym,’ ysgrifennodd, ‘y Cymry am ryddid’, a galwodd y Cymry yn wladgarwyr yn ymladd dros eu gwlad. Yna, i goroni’r ddadl, adroddodd stori Pencader. O’r holl bethau y gallai fod wedi’u dewis i gloi ei lyfr, dewisodd lais hen ŵr o’r pentref hwn.[[cite:u0712b-gerald-descr]]",
        "## Rhyd Pencarn",
        "Cafodd y daith a ddaeth â Harri II i Bencader yn 1163 ddechreuad rhyfedd. Mae Lloyd yn sôn am broffwydoliaeth ymhlith y Cymry y byddai’n argoel drwg i’r wlad pe croesai rhyw ŵr nerthol Ryd Pencarn, heb fod ymhell o Gasnewydd ar Wysg. Erbyn hynny anwybyddid yr hen ryd fel arfer o blaid croesfan arall, a gobeithiai pobl na fyddai’r brenin byth yn ei defnyddio.[[cite:u0712b-lloyd-pencarn]]",
        "Ond pan ganodd utgorn-wyr y brodorion ganiad mawr er anrhydedd i’r brenin, dychrynodd ceffyl Harri wrth y groesfan arferol a gwrthod mynd i’r dŵr. Tuthiodd ar hyd y lan nes cyrraedd yr hen ryd, ac yno y croesodd. Oddi yno, meddai Lloyd, aeth y brenin rhagddo yn ddirwystr trwy Forgannwg a Gŵyr, trwy Gaerfyrddin ac i fyny ceunentydd cul Gwili, nes dod i Bencader, lle cyfarfu’r Arglwydd Rhys ag ef.[[cite:u0712b-lloyd-pencarn]]",
        "## Cwmwd Mabudryd",
        "Yn oes y tywysogion roedd Pencader yng nghwmwd Mabudryd, un o saith cwmwd y Cantref Mawr, rhwng Tywi, Teifi a Gwili. Ymestynnai Mabudryd a’i gymydog Mabelfyw ar hyd Teifi, Pencader ym Mabudryd a Phencarreg ym Mabelfyw, a thybiai Lloyd fod y ddau enw’n dod o’r teuluoedd a fu unwaith yn eu llywodraethu.[[cite:u0712b-lloyd-cantref]]",
        "Gwlad galed i fyddin oedd hi. Ar hyd yr afonydd roedd y tir yn dda, ond prysgwydd a choed trwchus oedd dros y rhan fwyaf o’r cantref, y cysgod gorau i wŷr a adwaenai’r llwybrau. Galwodd Lloyd y Cantref Mawr yn gadarnle annibyniaeth Gymreig wedi dyfod y Normaniaid, ac nid yw’n syndod y gallai deon y Cantref Mawr arwain marchog y brenin ar gyfeiliorn yn yr union goedwigoedd hyn.[[cite:u0712b-lloyd-cantref]]",
        "Mae pobl Mabudryd yn ymddangos yng nghofnodion brenhinoedd Normanaidd hefyd. Mae’r unig rôl Siecr o deyrnasiad Harri I sydd wedi goroesi, rhôl 1130, yn dangos Caerfyrddin yn ganolfan frenhinol brysur, ac ymhlith ei chofnodion mae gwŷr y Cantref Mawr, mewn dyled o ddirwy o ddeugain swllt, a Bleddyn o Fabudryd, ‘y wlad o amgylch Pencader’, gyda’i frodyr, mewn dyled o saith marc arian. Dyma’r tro cyntaf i ŵr o’r ardal hon gamu allan o’r cofnodion wrth ei enw.[[cite:u0712b-lloyd-1130]]",
        "## Y Mwnt Heddiw",
        "Mae’r twmpath castell a gododd Gilbert de Clare yn 1145 yn dal i sefyll, ac mae Cadw yn ei warchod yn heneb gofrestredig o bwys cenedlaethol. Saif ar bentir gwastad, a llethrau serth yn disgyn i’r gogledd a’r dwyrain at y nentydd islaw, gan roi amddiffynfa naturiol iddo ar ddwy ochr. Twmpath pen-gwastad tua 40 metr ar draws a 5.5 metr o uchder yw’r mwnt, a’i gopa tua 24 metr o led.[[cite:u0712b-cadw-motte]]",
        "I’r gorllewin mae ffos tua 13 metr o led yn gwahanu’r twmpath oddi wrth y beili, yr iard lle bu’r garsiwn yn byw ac yn cadw’i geffylau. Mae llawer o’r beili heddiw dan adeilad ysgol, felly mae plant Pencader yn dysgu eu gwersi ar dir lle bu meibion ifainc Gruffudd ap Rhys yn ymosod ar y muriau yn 1146. Barna Cadw fod y twmpath mewn cyflwr da, ac yn debyg o gadw olion ei adeiladau dan y ddaear o hyd.[[cite:u0712b-cadw-motte]]",
        "## Y Rheilffordd a’r Twnnel",
        "Daeth y rheilffordd â bywyd newydd i Bencader yn y bedwaredd ganrif ar bymtheg. Sefydlwyd Rheilffordd Caerfyrddin ac Aberteifi gan Ddeddf 1 Gorffennaf 1854, a’i thasg fwyaf ar y ffordd i’r gogledd oedd twnnel 895 llath o hyd dan Goedwig Brechfa, rhwng y cymoedd i’r de-orllewin o’r pentref. Dechreuwyd y gwaith yng ngwanwyn 1857, gan gloddio o bedwar wyneb ar unwaith, a bu farw llawer o’r ceffylau a gariai’r graig ymaith o glefyd.[[cite:u0712b-subbrit-pencader]]",
        "Agorodd gorsaf Pencader ar 28 Mawrth 1864, pan estynnwyd y lein o’i harhosfan gyntaf yng Nghynwyl. Fe’i hadeiladwyd i ochr y cwm, gydag iard nwyddau a oedd ymhlith y mwyaf ar y lein ac a driniai lawer iawn o goed. Ar 1 Ionawr 1866 agorodd Rheilffordd Manceinion ac Aberdaugleddau ei lein o Lanbedr Pont Steffan i Bencader, a chodi sied injans wrth ymyl yr orsaf, fel y daeth y pentref yn fan cyfarfod dwy reilffordd.[[cite:u0712b-subbrit-pencader]]",
        "Ym mlynyddoedd y trenau roedd Pencader yn bentref o ychydig dros 500 o bobl, gyda dwy siop, dwy dafarn, ffermydd o’i gwmpas a dwy felin wlân yn ymyl yr orsaf. Peidiodd y trenau teithwyr ar 22 Chwefror 1965 a chaeodd yr orsaf yn llwyr y mis Medi hwnnw. Caeodd y lein ei hun yn 1973, a chodwyd y cledrau ychydig flynyddoedd wedyn, ond mae’r twnnel yn dal i redeg dan y goedwig.[[cite:u0712b-subbrit-pencader]]",
        "## Y Gofeb wrth y Groesffordd",
        "Yng nghanol y pentref, lle mae’r B4459 yn cwrdd â Heol yr Orsaf, saif cofeb ryfel Pencader. Fe’i codwyd fwy na thebyg yn y 1920au gan E. Jones, cerflunydd o Lanybydder, y mae ei enw wedi’i dorri ar y plinth, a thua 1950 ychwanegwyd sylfaen newydd o wenithfaen coch caboledig, ag enwau’r rhai a syrthiodd yn y ddau ryfel byd mewn llythrennau aur. Ar y brig, ar sylfaen o garreg Portland, saif cerflun o filwr traed.[[cite:u0712b-cadw-memorial]]",
        "Rhestrodd Cadw y gofeb yn 2003 am ei lle ym mywyd y pentref. Felly mae Pencader yn cadw dau fath o gof ochr yn ochr: yr hen ŵr a ddywedodd wrth frenin na fyddai ei bobl byth yn cael eu llwyr orchfygu, a dynion ifainc y pentref a aeth i ryfel yn yr ugeinfed ganrif ac na ddaethant adref. Mae’r ddau yn perthyn i’r gornel fach hon o’r ddaear, ac rwy’n credu bod y ddau’n werth eu cofio pan safwch wrth y groesffordd dan y twmpath castell.[[cite:u0712b-cadw-memorial]]",
    ],
)


# ================================================================ Thomas and Walter Davies (Stepney)
ADD["person:stepney-davies"] = dict(
    en=[
        "## A Street Built on a Garden",
        "The street that gave its name to the spare wheel had a history of its own. Llanelly House, the great town house of the Stepney family, was built in 1714 for Sir Thomas Stepney, who had gained the Llanelly estate by marriage. Behind it lay wide grounds running down to the River Lliedi. In 1857 those grounds were opened as a pleasure garden, and from the later 1860s they were built over, and Stepney Street and Park Street rose where the gardens had been.[[cite:u0712b-cadw-llanellyhouse]]",
        "So the brothers’ shop stood on what had once been the Stepneys’ garden, in a street that was still young when they opened for business in 1895. It was a busy, confident street in a growing town of tinplate and coal, and the brothers were part of that confidence.[[cite:u0712b-cadw-llanellyhouse]]",
        "Llanelly House itself had already seen one Llanelli industry come and go. After the Stepneys sold it, it fell into disrepair, and about 1825 it was bought by William Chambers, who in 1839 founded the South Wales Pottery. Cadw counts the house the most outstanding early Georgian town house of its kind left in South Wales. A family name, a pottery, a street and finally a wheel: the Stepneys’ old house stands at the start of all of them.[[cite:u0712b-cadw-llanellyhouse]]",
        "## The Arcade on Stepney Street",
        "The brothers’ cycle shop was in the Stepney Street Arcade, and that building still stands. It was built in 1894 and 1895 to the design of William Griffiths of Llanelli, with a three-storey front of red brick and Bath stone facing the street. Behind the front a covered arcade runs back under a glass roof on cast-iron rafters, with galleries on both sides, timber balustrades and little bridges across at each end.[[cite:u0712b-cadw-arcade]]",
        "The shops below had plate-glass windows between slim columns, and offices opened off the galleries above. Cadw lists it as a good, little-altered arcade of the late nineteenth century. It was brand new when the Davies brothers set up there, and it is a fine place to stand and imagine the bicycles in the window and the first motorists of Llanelli coming in with their troubles.[[cite:u0712b-cadw-arcade]]",
        "## From Bicycles to Motor Cars",
        "Before there were motor cars to mend, there were bicycles, and the brothers did well by them. In April 1900 Davies Brothers of Stepney Works, Llanelly, were advertising in the South Wales Daily News: Sunbeam cycles, Clipper tyres and cycles of their own, already sold under the name Stepney. A firm that knew wheels, tyres and punctures from the bicycle trade was well placed to see what motorists needed when the first cars came to the roads of south Wales.[[cite:u0712b-gg-davies]]",
        "## A Wheel You Can Still See",
        "One of the brothers’ wheels is kept today by Amgueddfa Cymru, the national museum of Wales. It is an early Stepney wheel of about 1908, made by the Stepney Spare Motor Wheel company in Llanelli, and the museum bought it in 1992. It is all metal, with two nut fastenings, four hollow metal tubes and two grips to hold it fast against the wheel with the punctured tyre.[[cite:u0712b-mw-wheel]]",
        "Its size tells you something of early motoring. The wheel is about 32 inches across and weighs about 29 pounds, a heavy thing to lift from the running board and clamp in place at the side of a muddy road, but far easier than prising a tyre off its rim without tools. It is the very object that turned the name of a street in Llanelli into a word in half the world.[[cite:u0712b-mw-wheel]]",
        "## The Picture on the Share Certificate",
        "## How the Stepney Was Fitted",
        "It is worth picturing how the wheel was used. A motorist with a flat tyre did not take the wheel off at all. The Stepney, carried ready-inflated on the car, was set against the outside of the wheel with the punctured tyre and held fast by its clamps and grips, tightened by hand with butterfly thumb screws. Because its tyre was a little larger than the ordinary one, it could carry the car on to the next town, and the brothers could promise that no levers or spanners were needed and that the car did not even have to be jacked up.[[cite:u0712b-mw-wheel]]",
        "It was a get-you-home wheel, never meant for long use, and the punctured tyre could be mended at leisure once the journey was over. That simple idea, clamping a whole spare tyre to the side of the wheel instead of changing the tyre in the road, is what made the Stepney so popular so quickly.[[cite:u0712b-pcw-stepney]]",
        "The national museum also keeps a share certificate of the company, printed by Harvey and Healing and dated 12 August 1907, for fifty one-pound shares. It shows how the brothers sold their idea. Across the top is a large picture of an early motor car stranded in a country lane, while two men struggle to mend a puncture in pouring rain. Around it runs an ornate border with wheels down one side, and the company’s seal is pressed into a red disc in the corner.[[cite:u0712b-mw-share]]",
        "Anyone who bought a share could see at once what the Stepney was for. The rain, the lane and the stranded car were the dread of every early motorist, and the brothers’ wheel was the answer. The certificate is a small piece of advertising as much as a piece of finance, and it tells the story of the invention in a single picture.[[cite:u0712b-mw-share]]",
        "The numbers on it tell their own story. The fifty shares on this one certificate were numbered 72,848 to 72,897, so less than a year after the company was formed, tens of thousands of its shares had already been issued to people who believed in a wheel from Llanelli.[[cite:u0712b-mw-share]]",
        "## Selling to the World",
        "The company’s advertisements show how far the Stepney travelled. The first appeared in March 1907, only four months after the company was registered in November 1906, and they ran from 1907 to 1922 in the motoring papers, and in December 1911 there was one in French. In April 1913 the firm was advertising a new flange wheel, and the adverts went on through 1915 and 1916, in the middle of the First World War.[[cite:u0712b-gg-tyres]]",
        "## Stepney Tyres and Walthamstow",
        "Sales abroad were helped by agencies in many countries, and in time the firm opened a tyre factory in Walthamstow, in London. When car makers began to supply spare wheels with their cars, the patent spare wheel was no longer needed, and in 1922 the company became Stepney Tyres Ltd. The Llanelli factory closed, and the name went on as a maker of car tyres.[[cite:u0712b-pcw-stepney]]",
        "In the 1920s Stepney Tyres still described itself as being of Stepney Works, Llanelly, and Walthamstow, and its adverts appeared in 1923, 1926 and 1927. Even after the wheel itself had gone out of use, the company kept the Llanelli street in its name, and with it the memory of the two ironmongers who had begun it all.[[cite:u0712b-gg-tyres]]",
        "## Kept in Parc Howard",
        "Llanelli has not forgotten them. Parc Howard Museum and Art Gallery, the town’s own museum, keeps a Stepney spare wheel and items from its workshops, made between 1904 and 1922, and has shared pictures of them through People’s Collection Wales. The museum’s note gives the credit for the idea to T. M. Davies, working with his brother Walter, and says the invention was instantly popular and made in great numbers at the Llanelli factory.[[cite:u0712b-pcw-stepney]]",
        "Between the plaque at Highfield House, the arcade on Stepney Street, the wheel in the national collection and the pieces at Parc Howard, I think the brothers are well remembered in their own town. Their wheel lasted less than twenty years on the roads of Britain, but it made a little piece of Llanelli history into a word that is still spoken every day, far from Wales, whenever a driver has a flat tyre.",
    ],
    cy=[
        "## Stryd a Godwyd ar Ardd",
        "Roedd gan y stryd a roddodd ei henw i’r olwyn sbâr ei hanes ei hun. Codwyd Plas Llanelli, tŷ tref mawr teulu Stepney, yn 1714 i Syr Thomas Stepney, a gafodd ystad Llanelli trwy briodas. Y tu ôl iddo roedd tiroedd eang yn ymestyn i lawr at afon Lliedi. Yn 1857 agorwyd y tiroedd hynny’n ardd bleser, ac o ddiwedd y 1860au codwyd adeiladau arnynt, a chododd Stryd Stepney a Stryd y Parc lle bu’r gerddi.[[cite:u0712b-cadw-llanellyhouse]]",
        "Felly safai siop y brodyr ar yr hyn a fu unwaith yn ardd y Stepneys, mewn stryd a oedd yn dal yn ifanc pan agorwyd y busnes yn 1895. Stryd brysur, hyderus oedd hi mewn tref a dyfai ar dunplat a glo, ac roedd y brodyr yn rhan o’r hyder hwnnw.[[cite:u0712b-cadw-llanellyhouse]]",
        "Roedd Plas Llanelli ei hun eisoes wedi gweld un o ddiwydiannau Llanelli yn mynd a dod. Wedi i’r Stepneys ei werthu, aeth yn adfail, a thua 1825 fe’i prynwyd gan William Chambers, a sefydlodd yn 1839 Grochenwaith De Cymru. Mae Cadw yn cyfrif y tŷ yn dŷ tref Sioraidd cynnar mwyaf rhagorol o’i fath sydd ar ôl yn Ne Cymru. Enw teulu, crochendy, stryd ac yn olaf olwyn: mae hen dŷ’r Stepneys ar ddechrau pob un ohonynt.[[cite:u0712b-cadw-llanellyhouse]]",
        "## Yr Arcêd ar Stryd Stepney",
        "Roedd siop feiciau’r brodyr yn Arcêd Stryd Stepney, ac mae’r adeilad hwnnw’n dal i sefyll. Fe’i codwyd yn 1894 a 1895 i gynllun William Griffiths o Lanelli, â ffrynt tri llawr o frics coch a charreg Caerfaddon yn wynebu’r stryd. Y tu ôl i’r ffrynt mae arcêd dan do yn rhedeg yn ôl dan do gwydr ar ddistiau haearn bwrw, gyda galerïau ar y ddwy ochr, canllawiau pren a phontydd bach ar draws ym mhob pen.[[cite:u0712b-cadw-arcade]]",
        "Roedd gan y siopau islaw ffenestri gwydr plât rhwng colofnau main, ac agorai swyddfeydd oddi ar y galerïau uwchben. Mae Cadw yn ei rhestru’n arcêd dda o ddiwedd y bedwaredd ganrif ar bymtheg, heb ei newid fawr. Roedd yn newydd sbon pan sefydlodd y brodyr Davies yno, ac mae’n lle braf i sefyll a dychmygu’r beiciau yn y ffenestr a modurwyr cyntaf Llanelli yn dod i mewn â’u trafferthion.[[cite:u0712b-cadw-arcade]]",
        "## O Feiciau i Geir Modur",
        "Cyn bod ceir modur i’w trwsio roedd beiciau, a gwnaeth y brodyr yn dda ohonynt. Ym mis Ebrill 1900 roedd Davies Brothers, Stepney Works, Llanelli, yn hysbysebu yn y South Wales Daily News: beiciau Sunbeam, teiars Clipper a beiciau o’u gwneuthuriad eu hunain, a werthid eisoes dan yr enw Stepney. Roedd cwmni a adwaenai olwynion, teiars a thyllau o fasnach y beic mewn lle da i weld beth oedd ei angen ar fodurwyr pan ddaeth y ceir cyntaf i ffyrdd y De.[[cite:u0712b-gg-davies]]",
        "## Olwyn y Gallwch ei Gweld o Hyd",
        "Mae un o olwynion y brodyr yn cael ei chadw heddiw gan Amgueddfa Cymru. Olwyn Stepney gynnar o tua 1908 ydyw, a wnaed gan gwmni Stepney Spare Motor Wheel yn Llanelli, a phrynodd yr amgueddfa hi yn 1992. Metel yw hi i gyd, gyda dau glymiad nyten, pedwar tiwb metel gwag a dau afael i’w dal yn dynn wrth yr olwyn â’r teiar fflat.[[cite:u0712b-mw-wheel]]",
        "Mae ei maint yn dweud rhywbeth am foduro cynnar. Mae’r olwyn tua 32 modfedd ar draws ac yn pwyso tua 29 pwys, peth trwm i’w godi o’r astell droed a’i glampio yn ei le ar ochr ffordd fwdlyd, ond yn llawer haws na thynnu teiar oddi ar ei ymyl heb offer. Dyma’r union wrthrych a drodd enw stryd yn Llanelli yn air mewn hanner y byd.[[cite:u0712b-mw-wheel]]",
        "## Y Llun ar y Dystysgrif Gyfranddaliadau",
        "## Sut y Gosodid y Stepney",
        "Mae’n werth dychmygu sut y defnyddid yr olwyn. Nid oedd modurwr â theiar fflat yn tynnu’r olwyn o gwbl. Gosodid y Stepney, a gariai’n barod wedi’i chwythu ar y car, yn erbyn ochr allan yr olwyn â’r teiar fflat a’i dal yn dynn gan ei chlampiau a’i gafaelion, wedi’u tynhau â llaw â sgriwiau pili-pala. Gan fod ei theiar ychydig yn fwy na’r un arferol, gallai gario’r car ymlaen i’r dref nesaf, a gallai’r brodyr addo nad oedd angen trosolion na sbaneri ac nad oedd rhaid hyd yn oed godi’r car ar jac.[[cite:u0712b-mw-wheel]]",
        "Olwyn i’ch cael adref oedd hi, heb fwriad iddi bara’n hir, a gellid trwsio’r teiar fflat yn hamddenol wedi i’r daith ddod i ben. Y syniad syml hwnnw, clampio teiar sbâr cyfan wrth ochr yr olwyn yn lle newid y teiar ar y ffordd, a wnaeth y Stepney mor boblogaidd mor gyflym.[[cite:u0712b-pcw-stepney]]",
        "Mae’r amgueddfa genedlaethol hefyd yn cadw tystysgrif gyfranddaliadau gan y cwmni, a argraffwyd gan Harvey and Healing ac a ddyddiwyd 12 Awst 1907, am hanner cant o gyfranddaliadau punt. Mae’n dangos sut y gwerthai’r brodyr eu syniad. Ar draws y brig mae llun mawr o gar modur cynnar wedi’i ddal mewn lôn wledig, tra bo dau ddyn yn ymdrechu i drwsio twll mewn teiar yn y glaw mawr. O’i gwmpas mae ffin addurnol ag olwynion i lawr un ochr, ac mae sêl y cwmni wedi’i gwasgu i gylch coch yn y gornel.[[cite:u0712b-mw-share]]",
        "Gallai unrhyw un a brynai gyfranddaliad weld ar unwaith beth oedd pwrpas y Stepney. Y glaw, y lôn a’r car wedi’i ddal oedd ofn pob modurwr cynnar, ac olwyn y brodyr oedd yr ateb. Mae’r dystysgrif yn ddarn bach o hysbysebu gymaint ag o gyllid, ac mae’n adrodd stori’r ddyfais mewn un llun.[[cite:u0712b-mw-share]]",
        "Mae’r rhifau arni’n adrodd eu stori eu hunain. Rhifwyd yr hanner cant o gyfranddaliadau ar y dystysgrif hon yn 72,848 hyd 72,897, felly lai na blwyddyn wedi ffurfio’r cwmni roedd degau o filoedd o’i gyfranddaliadau eisoes wedi’u rhoi i bobl a gredai mewn olwyn o Lanelli.[[cite:u0712b-mw-share]]",
        "## Gwerthu i’r Byd",
        "Mae hysbysebion y cwmni’n dangos pa mor bell y teithiodd y Stepney. Ymddangosodd y cyntaf ym mis Mawrth 1907, bedwar mis yn unig wedi cofrestru’r cwmni ym mis Tachwedd 1906, ac roeddent yn ymddangos o 1907 hyd 1922 ym mhapurau’r moduro, ac ym mis Rhagfyr 1911 roedd un yn Ffrangeg. Ym mis Ebrill 1913 roedd y cwmni’n hysbysebu olwyn fflans newydd, ac aeth yr hysbysebion yn eu blaen trwy 1915 a 1916, yng nghanol y Rhyfel Byd Cyntaf.[[cite:u0712b-gg-tyres]]",
        "## Stepney Tyres a Walthamstow",
        "Helpwyd y gwerthiant tramor gan asiantaethau mewn llawer gwlad, ac ymhen amser agorodd y cwmni ffatri deiars yn Walthamstow, yn Llundain. Pan ddechreuodd gwneuthurwyr ceir roi olwynion sbâr gyda’u ceir, nid oedd angen yr olwyn sbâr batent mwyach, ac yn 1922 daeth y cwmni’n Stepney Tyres Ltd. Caeodd ffatri Llanelli, ac aeth yr enw yn ei flaen fel gwneuthurwr teiars ceir.[[cite:u0712b-pcw-stepney]]",
        "Yn y 1920au roedd Stepney Tyres yn dal i ddisgrifio’i hun fel cwmni Stepney Works, Llanelli, a Walthamstow, ac ymddangosodd ei hysbysebion yn 1923, 1926 a 1927. Hyd yn oed wedi i’r olwyn ei hun fynd o ddefnydd, cadwodd y cwmni stryd yn Llanelli yn ei enw, a chyda hi y cof am y ddau werthwr nwyddau haearn a ddechreuodd y cyfan.[[cite:u0712b-gg-tyres]]",
        "## Yn Ddiogel ym Mharc Howard",
        "Nid yw Llanelli wedi’u hanghofio. Mae Amgueddfa ac Oriel Gelf Parc Howard, amgueddfa’r dref ei hun, yn cadw olwyn sbâr Stepney ac eitemau o’i gweithdai, a wnaed rhwng 1904 a 1922, ac mae wedi rhannu lluniau ohonynt trwy Gasgliad y Werin Cymru. Mae nodyn yr amgueddfa yn rhoi’r clod am y syniad i T. M. Davies, yn gweithio gyda’i frawd Walter, ac yn dweud i’r ddyfais fod yn boblogaidd ar unwaith a’i gwneud yn niferus yn ffatri Llanelli.[[cite:u0712b-pcw-stepney]]",
        "Rhwng y plac ar Highfield House, yr arcêd ar Stryd Stepney, yr olwyn yn y casgliad cenedlaethol a’r eitemau ym Mharc Howard, rwy’n credu bod y brodyr yn cael eu cofio’n dda yn eu tref eu hunain. Parhaodd eu holwyn lai nag ugain mlynedd ar ffyrdd Prydain, ond gwnaeth ddarn bach o hanes Llanelli yn air a lefarir bob dydd o hyd, ymhell o Gymru, bob tro y caiff gyrrwr deiar fflat.",
    ],
)
