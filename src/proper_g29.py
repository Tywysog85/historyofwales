"""Proper sources replacing the old Wikipedia chips (Ifan, 17 Nov 2026), group g29: src/event_more_saints.py (Llanelwy to Offa’s Dyke)."""
CITES = {}

_DWB = ("Dictionary of Welsh Biography", "Y Bywgraffiadur")


def _dwb_by(author_en, author_cy=None):
    return (f"{author_en}, Dictionary of Welsh Biography, National Library of Wales",
            f"{author_cy or author_en}, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")


# ---- Death of Saint David ----
CITES["g29-dwb-dewi"] = dict(short=_DWB, t="DAVID (DEWI), Saint, founder and abbot-bishop of S. Davids, and patron saint of Wales",
    by=_dwb_by("Thomas Jones"),
    note=("He is named with Cadog and Gildas in the Catalogue of the Saints of Ireland (about 730), and the Martyrology of Oengus (about 800) keeps his feast on 1 March; churches bear his name in South Wales, Brittany, Cornwall and south-west England; early in the tenth century Armes Prydein makes him the spiritual leader of the Welsh; Rhygyfarch wrote his Life about 1090, and the earliest version of the Welsh Life is in the Book of the Anchorite of Llanddewi Brefi (1346); Gwynfardd Brycheiniog sang an awdl to him, and Iolo Goch, Lewis Glyn Cothi and many others odes; in 1398 Archbishop Arundel ordered his feast kept throughout the province; Calixtus II made two pilgrimages to St Davids worth one to Rome; revived in the eighteenth century by the patriotic societies, his day became the national festival of the Welsh.",
          "Fe’i henwir gyda Chadog a Gildas yng Nghatalog Saint Iwerddon (tua 730), ac mae Martyroleg Oengus (tua 800) yn cadw ei ŵyl ar 1 Mawrth; mae eglwysi’n dwyn ei enw yn Ne Cymru, Llydaw, Cernyw a de-orllewin Lloegr; yn gynnar yn y ddegfed ganrif mae Armes Prydein yn ei wneud yn arweinydd ysbrydol y Cymry; ysgrifennodd Rhygyfarch ei Fuchedd tua 1090, ac mae’r fersiwn cynharaf o’r Fuchedd Gymraeg yn Llyfr yr Ancr o Landdewi Brefi (1346); canodd Gwynfardd Brycheiniog awdl iddo, ac Iolo Goch, Lewys Glyn Cothi a llawer eraill gywyddau; yn 1398 gorchmynnodd yr Archesgob Arundel gadw ei ŵyl drwy’r dalaith; gwnaeth Calixtus II ddwy bererindod i Dyddewi’n gyfwerth ag un i Rufain; wedi’i hadfywio yn y ddeunawfed ganrif gan y cymdeithasau gwladgarol, daeth ei ddydd yn ŵyl genedlaethol y Cymry."),
    url="https://biography.wales/article/s-DEWI-SAN-0600", url_cy="https://bywgraffiadur.cymru/article/s-DEWI-SAN-0600")

CITES["g29-rees-dewideath"] = dict(short=("The Welsh Life of Dewi", "Buchedd Dewi"),
    t="Lives of the Cambro British Saints: the Life of Saint David (the Welsh Life, in English), pp. 415–417",
    by=("W. J. Rees (ed. and trans.), Lives of the Cambro British Saints (Llandovery, 1853)", "W. J. Rees (gol. a chyf.), Lives of the Cambro British Saints (Llanymddyfri, 1853)"),
    note=("On his last Sunday David sang mass and preached to a greater crowd than was ever seen in one place, and said: ‘Lords, brethren, and sisters, be joyful, and keep your faith and belief, and perform the small things which you have heard and seen with me’; on the Tuesday night a host of angels filled the city, and on that Tuesday, the first day of March, Jesus Christ took his soul.",
          "Ar ei Sul olaf canodd Dewi’r offeren a phregethu i dyrfa fwy nag a welwyd erioed mewn un lle, a dweud: ‘Arglwyddi, brodyr a chwiorydd, byddwch lawen a chedwch eich ffydd a’ch cred, a gwnewch y pethau bychain a glywsoch ac a welsoch gennyf i’; nos Fawrth llanwyd y ddinas gan lu o angylion, ac ar y dydd Mawrth hwnnw, y dydd cyntaf o Fawrth, cymerodd Iesu Grist ei enaid."),
    url="https://archive.org/stream/livesofthecambro00reesuoft/livesofthecambro00reesuoft_djvu.txt", lang="en")

CITES["g29-stdavids-shrine"] = dict(short=("St Davids Cathedral", "Eglwys Gadeiriol Tyddewi"), t="St David’s Shrine",
    by=("St Davids Cathedral", "Eglwys Gadeiriol Tyddewi"),
    note=("In the twelfth century Pope Calixtus II declared St Davids a place of pilgrimage, and the medieval shrine was built in the presbytery, close to the High Altar; he held that two pilgrimages to St Davids equalled one to Rome, and three one to Jerusalem; the shrine was destroyed at the Reformation, but pilgrims have kept coming.",
          "Yn y ddeuddegfed ganrif cyhoeddodd y Pab Calixtus II Dyddewi’n gyrchfan pererinion, a chodwyd y gysegrfa ganoloesol yn y presbyteri, yn ymyl yr Allor Fawr; daliai fod dwy bererindod i Dyddewi’n gyfwerth ag un i Rufain, a thair ag un i Jerwsalem; dinistriwyd y gysegrfa adeg y Diwygiad, ond mae pererinion wedi dal i ddod."),
    url="https://stdavidscathedral.org.uk/discover/points/st-davids-shrine", lang="en")

CITES["g29-stdavids-history"] = dict(short=("St Davids Cathedral", "Eglwys Gadeiriol Tyddewi"), t="The History of the Cathedral",
    by=("St Davids Cathedral", "Eglwys Gadeiriol Tyddewi"),
    note=("The cathedral’s own history: Bishop William Barlow, at St Davids from 1536 to 1547, did away with the shrine of St David and removed and destroyed or dispersed the relics and treasures of the cathedral.",
          "Hanes yr eglwys gadeiriol ei hun: gwnaeth yr Esgob William Barlow, yn Nhyddewi o 1536 hyd 1547, i ffwrdd â chysegrfa Dewi Sant a symud a dinistrio neu wasgaru creiriau a thrysorau’r eglwys gadeiriol."),
    url="https://www.stdavidscathedral.org.uk/node/122", lang="en")

CITES["g29-laws-roma"] = dict(short=("Laws, Little England beyond Wales", "Laws, Little England beyond Wales"),
    t="The History of Little England beyond Wales and the Non-Kymric Colony settled in Pembrokeshire",
    by=("Edward Laws (London, 1888)", "Edward Laws (Llundain, 1888)"),
    note=("St Davids became the most famous shrine in Wales, remembered in the line ‘Roma semel quantum dat bis Menevia tantum’.",
          "Daeth Tyddewi’n gysegrfa enwocaf Cymru, a gofid hynny yn y llinell ‘Roma semel quantum dat bis Menevia tantum’."),
    url="https://archive.org/details/b21781023", lang="en")

# ---- Taliesin sings for Urien ----
CITES["g29-dwb-taliesin"] = dict(short=_DWB, t="TALIESIN, a bard who sang in the second half of the 6th century",
    by=_dwb_by("Ifor Williams"),
    note=("Ifor Williams: about a dozen ancient poems in the Book of Taliesin, to Urien and his son Owain, to Gwallawg ap Lleenawg and to Cynan Garwyn ap Brochfael, father of the Selyf killed at the battle of Chester; by his own words Taliesin was not one of Urien’s subjects but journeyed to the kings of the North to praise them, so that his home may be taken to be Wales, and, since the praise of Cynan king of Powys, ‘the old extensive Powys’, is his, Powys, the part of Wales nearest Strathclyde and the best place from which to set out for Elfed (Elmet, near Leeds), Gwallawg, Rheged and Urien; if any of Taliesin’s genuine work survives it is in that older dozen, a wealth of material for the beginnings of Welsh bardic poetry and of the Welsh language itself.",
          "Ifor Williams: rhyw ddwsin o hen gerddi yn Llyfr Taliesin, i Urien a’i fab Owain, i Wallawg ab Lleenawg ac i Gynan Garwyn ap Brochfael, tad y Selyf a laddwyd ym mrwydr Caer; yn ôl ei eiriau ei hun nid oedd Taliesin yn un o ddeiliaid Urien ond teithiodd at deyrnedd y Gogledd i’w clodfori, fel y gellir rhoi ei gartref yng Nghymru, a chan mai ef biau moliant Cynan brenin Powys, ‘yr hen Bowys helaeth’, ym Mhowys, y rhan o Gymru nesaf at Ystrad Clud a’r man hwylusaf i gychwyn am Elfed (ger Leeds), Gwallawg, Rheged ac Urien; os erys dim o gerdd ddilys Taliesin, yn y dwsin hŷn hwnnw y mae, cyfoeth o ddefnydd ar gyfer dechreuadau cerdd dafod Gymraeg a’r Gymraeg ei hun."),
    url="https://biography.wales/article/s-TALI-ESI-0575", url_cy="https://bywgraffiadur.cymru/article/c-TALI-ESI-0575")

CITES["g29-triads-pen54"] = dict(short=("The Welsh Triads", "Trioedd Ynys Prydain"), t="The Welsh Triads of Peniarth MS 54, in English",
    by=("Mary Jones, Celtic Literature Collective", "Mary Jones, Celtic Literature Collective"),
    note=("Triad 7, the Three Bull-Princes of the Island of Prydain: Elmwr son of Cadeir, Cynhafal son of Argat and Afaon son of Taliesin, ‘three sons of bards’; triad 30, the Three Atrocious Assassinations: Eidyn son of Einygan, who slew Aneirin Gwawdrud, ‘the supreme of bards’, Llawgat Trumbargawt, who slew Afaon son of Taliesin, and Llovan Llawdino, who slew Urien son of Cynfarch.",
          "Triawd 7, Tri Tharw Unben Ynys Prydain: Elmwr fab Cadeir, Cynhafal fab Argad ac Afaon fab Taliesin, ‘tri meib beirdd’; triawd 30, y Tri Anfad Gyflafan: Eidyn fab Einygan a laddodd Aneirin Gwawdrydd, ‘mechdeyrn beirdd’, Llawgad Trwm Bargawd a laddodd Afaon fab Taliesin, a Llofan Llaw Ddifro a laddodd Urien fab Cynfarch."),
    url="https://www.maryjones.us/ctexts/triads2.html", lang="en")

# ---- Wales accepts the Roman Easter ----
CITES["g29-rees-cybi"] = dict(short=("The Life of Saint Cybi", "Buchedd Cybi"),
    t="Lives of the Cambro British Saints: the Life of Saint Cybi, pp. 495–501",
    by=("W. J. Rees (ed. and trans.), Lives of the Cambro British Saints (Llandovery, 1853)", "W. J. Rees (gol. a chyf.), Lives of the Cambro British Saints (Llanymddyfri, 1853)"),
    note=("Back in Cornwall after his years with Hilary of Poitiers, Cybi was asked whether he would be king of the Cornishmen, ‘but he would not accept the power of the present world’; later, when King Maelgwn, who reigned over the provinces of North Wales, hunted a goat to Cybi’s cottage and the two contended, the king ‘could not resist the servant of God’ and ‘granted his castle to Almighty God, and holy Cybi, as an offering of perpetual alms’; there Cybi died on the sixth of the Ides of November.",
          "Yn ôl yng Nghernyw wedi ei flynyddoedd gyda Hilari o Poitiers, gofynnwyd i Gybi a fyddai’n frenin ar y Cernywiaid, ‘ond ni fynnai dderbyn awdurdod y byd presennol’; yn ddiweddarach, pan hela’r Brenin Maelgwn, a deyrnasai ar daleithiau Gogledd Cymru, afr at gaban Cybi ac i’r ddau ymryson, ‘ni allai wrthsefyll gwas Duw’ a ‘rhoddodd ei gaer i Dduw Hollalluog a Chybi sanctaidd, yn rhodd o elusen dragwyddol’; yno y bu Cybi farw ar y chweched o Idau Tachwedd."),
    url="https://archive.org/stream/livesofthecambro00reesuoft/livesofthecambro00reesuoft_djvu.txt", lang="en")

CITES["g29-bbc-eglwysybedd"] = dict(short=("BBC News, 2024", "BBC News, 2024"), t="Anglesey: Roman and medieval past unearthed in churchyard dig",
    by=("Dale Spridgeon, Local Democracy Reporting Service, BBC News, 22 June 2024", "Dale Spridgeon, Local Democracy Reporting Service, BBC News, 22 Mehefin 2024"),
    note=("Digging at Eglwys y Bedd in St Cybi’s churchyard, Holyhead: Heneb’s archaeologist said the Roman fort was built to defend the island from attacks by sea, probably from Ireland, in the late third to early fourth century, that Cybi is thought to have founded a community of monks there in the sixth century, and that Eglwys y Bedd is thought to mark his original burial place.",
          "Cloddio yn Eglwys y Bedd ym mynwent Sant Cybi, Caergybi: dywedodd archaeolegydd Heneb mai i amddiffyn yr ynys rhag ymosodiadau o’r môr, o Iwerddon yn ôl pob tebyg, y codwyd y gaer Rufeinig ar ddiwedd y drydedd ganrif neu ddechrau’r bedwaredd, y credir i Gybi sefydlu cymuned o fynachod yno yn y chweched ganrif, ac y credir bod Eglwys y Bedd yn nodi ei fan claddu gwreiddiol."),
    url="https://www.bbc.co.uk/news/articles/cpvvgqevdxlo", lang="en")

CITES["g29-lloyd-merfyn"] = dict(short=("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter X, §2, p. 323 and note 12",
    by=("John Edward Lloyd (London, 1911)", "John Edward Lloyd (Llundain, 1911)"),
    note=("On the death of Hywel ap Rhodri Molwynog in 825 Merfyn Frych took the throne of Gwynedd and the royal seat of Aberffraw; Lloyd’s note: ‘Merfyn is the “Mermini regis” of Hist. Britt. c. 16’.",
          "Ar farw Hywel ap Rhodri Molwynog yn 825 cipiodd Merfyn Frych orsedd Gwynedd a llys brenhinol Aberffraw; nodyn Lloyd: ‘Merfyn yw “Mermini regis” Hist. Britt. c. 16’."),
    url="https://archive.org/details/historyofwalesfr01lloyuoft", lang="en")

# ---- Offa’s Dyke ----
CITES["g29-bbc-coastpath"] = dict(short=("BBC News, 2012", "BBC News, 2012"), t="Wales Coast Path officially opens with events in Cardiff, Aberystwyth and Flint",
    by=("BBC News, May 2012", "BBC News, Mai 2012"),
    note=("‘The world’s first coastal path to cover an entire country’ was opened in Wales; it runs 870 miles (1,400 km) from the mouth of the Dee in Flintshire to Chepstow, and links with the Offa’s Dyke Path to make a route of 1,030 miles (1,660 km) around the whole of Wales.",
          "Agorwyd ‘llwybr arfordir cyntaf y byd i gwmpasu gwlad gyfan’ yng Nghymru; mae’n rhedeg 870 milltir (1,400 km) o aber Dyfrdwy yn Sir y Fflint hyd Gas-gwent, ac yn cysylltu â Llwybr Clawdd Offa i wneud llwybr o 1,030 milltir (1,660 km) o gwmpas Cymru gyfan."),
    url="https://www.bbc.co.uk/news/uk-wales-17968524", lang="en")

CITES["g29-walesonline-lonelyplanet"] = dict(short=("WalesOnline", "WalesOnline"), t="Wales’ coastline named ‘the greatest region on Earth in 2012’ by traveller’s bible Lonely Planet",
    by=("WalesOnline", "WalesOnline"),
    note=("Lonely Planet’s Best in Travel 2012, which picks ten countries, ten regions and ten cities, put the coast of Wales in top spot as ‘the greatest region on Earth to visit in 2012’, because Wales was to become the first country with a footpath along its entire coastline.",
          "Rhoddodd Best in Travel 2012 Lonely Planet, sy’n dewis deg gwlad, deg rhanbarth a deg dinas, arfordir Cymru ar y brig fel ‘y rhanbarth gorau ar y Ddaear i ymweld ag ef yn 2012’, am fod Cymru ar fin bod y wlad gyntaf â llwybr troed ar hyd ei harfordir cyfan."),
    url="https://www.walesonline.co.uk/news/wales-news/wales-coastline-named-the-greatest-1807621", lang="en")

# ---- Urien besieges Lindisfarne ----
CITES["g29-hb-urien"] = dict(short=("History of the Britons", "Historia Brittonum"), t="History of the Britons (Historia Brittonum), chapters 61–65",
    by=("Nennius, trans. J. A. Giles, Internet Medieval Sourcebook, Fordham University", "Nennius, cyf. J. A. Giles, Internet Medieval Sourcebook, Prifysgol Fordham"),
    note=("§63: against Hussa fought four kings, Urien, Ryderthen (Rhydderch), Gualllauc (Gwallawg) and Morcant; Theodoric fought bravely with his sons against Urien, ‘but at that time sometimes the enemy and sometimes our countrymen were defeated, and he shut them up three days and three nights in the island of Metcaut’; on an expedition he was murdered at the instance of Morcant, ‘out of envy, because he possessed so much superiority over all the kings in military science’; Edwin was baptised with twelve thousand of his subjects, and ‘it was Rum Map Urbgen’ who baptised them; §64: Oswald slew Catgublaun (Cadwallon), king of Guenedot, in the battle of Catscaul; in the time of the great mortality Catgualart (Cadwaladr) was king among the Britons, succeeding his father.",
          "§63: yn erbyn Hussa ymladdodd pedwar brenin, Urien, Ryderthen (Rhydderch), Gualllauc (Gwallawg) a Morcant; ymladdodd Theodoric yn ddewr gyda’i feibion yn erbyn Urien, ‘ond bryd hynny weithiau’r gelyn ac weithiau ein cydwladwyr a orchfygid, a chaeodd ef hwy dridiau a theirnos yn ynys Metcaut’; ar ymgyrch fe’i llofruddiwyd ar anogaeth Morcant, ‘o genfigen, am fod ganddo gymaint o ragoriaeth ar yr holl frenhinoedd mewn gwyddor rhyfel’; bedyddiwyd Edwin gyda deuddeng mil o’i ddeiliaid, ac ‘Rum Map Urbgen’ a’u bedyddiodd; §64: lladdodd Oswald Gatgublaun (Cadwallon), brenin Gwynedd, ym mrwydr Catscaul; yn amser y marwolaeth fawr Catgualart (Cadwaladr) oedd brenin y Brythoniaid, yn olynu ei dad."),
    url="https://sourcebooks.web.fordham.edu/basis/nennius-full.asp", lang="en")

CITES["g29-bbc-owain"] = dict(short=("BBC Wales History", "BBC Wales History"), t="Owain, or the Lady of the Fountain",
    by=("BBC Wales History", "BBC Wales History"),
    note=("One of the three Welsh romances that go with the Mabinogion, found in the White Book of Rhydderch and the Red Book of Hergest; its hero Owain is based on the historical Owain mab Urien; versions of the tale were popular in the days of chivalry across Europe, above all Chrétien de Troyes’s Old French poem Yvain, le Chevalier au Lion.",
          "Un o’r tair rhamant Gymraeg sy’n mynd gyda’r Mabinogion, yn Llyfr Gwyn Rhydderch a Llyfr Coch Hergest; mae ei harwr Owain wedi’i seilio ar Owain ab Urien hanesyddol; roedd fersiynau o’r chwedl yn boblogaidd yn oes sifalri ar draws Ewrop, yn bennaf oll gerdd Hen Ffrangeg Chrétien de Troyes, Yvain, le Chevalier au Lion."),
    url="https://www.bbc.co.uk/wales/history/sites/themes/society/myths_owain.shtml", lang="en")

CITES["g29-mj-graves"] = dict(short=("The Stanzas of the Graves", "Englynion y Beddau"), t="The Stanzas of the Graves (Englynion y Beddau), the Black Book of Carmarthen XIX",
    by=("trans. W. F. Skene, Mary Jones, Celtic Literature Collective", "cyf. W. F. Skene, Mary Jones, Celtic Literature Collective"),
    note=("‘The grave of Owain ab Urien in a secluded part of the world, / Under the sod of Llan Morvael; / In Abererch, that of Rhydderch Hael’; also the graves of Gwallawg Hir in Carrawg and of Cynon son of Clydno Eiddyn.",
          "‘Bedd Owain ab Urien ym mhedryollt byd, / dan dywarchen Llanforfael; / yn Abererch, Rhydderch Hael’; hefyd beddau Gwallawg Hir yng Ngharrawg a Chynon fab Clydno Eiddyn."),
    url="https://www.maryjones.us/ctexts/bbc19.html", lang="en")

# ---- Gwenfrewi’s well ----
CITES["g29-lbs-buchedd-gwenfrewi"] = dict(short=("Buchedd Gwenfrewi", "Buchedd Gwenfrewi"),
    t="Buchedd Gwenfrewi, from Llanstephan MS. 34 (end of the sixteenth century), printed in The Lives of the British Saints, vol. IV, appendix, pp. 397–423",
    by=("S. Baring-Gould and John Fisher (London, 1913)", "S. Baring-Gould a John Fisher (Llundain, 1913)"),
    note=("The Welsh Life of Gwenfrewi: Beuno set her on one of the stones at the well, still lying in its channel and called Maen Beuno, and told her God had given her three gifts, among them that whoever sought deliverance in her name for any just cause would have it at the first, second or third asking; after seven years at the well she went by Deifer at Bodfari and Sadwrn at Henllan to Gwytherin, to the abbot Eleri.",
          "Buchedd Gymraeg Gwenfrewi: gosododd Beuno hi ar un o’r meini wrth y ffynnon, sydd yno o hyd yn ei gofer ac a elwir Maen Beuno, a dywedodd fod Duw wedi rhoi iddi dri pheth, yn eu plith y câi pwy bynnag a geisiai waredigaeth yn ei henw am unrhyw achos cyfiawn hi y waith gyntaf, yr ail neu’r drydedd; wedi saith mlynedd wrth y ffynnon aeth heibio i Ddeifer ym Modfari a Sadwrn yn Henllan i Wytherin, at yr abad Eleri."),
    url="https://archive.org/details/livesofbritishsa04bariuoft")

CITES["g29-cadw-426"] = dict(short=("Cadw listed building 426", "Adeilad rhestredig Cadw 426"),
    t="St Winifride’s Chapel and Well, Holywell (listed building 426, Grade I)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("Built about 1500–10 in place of an earlier church at the well, with Lady Margaret, Countess of Richmond and mother of Henry VII, as benefactor; successive kings were drawn to the well; there were attempts to stop the pilgrims, and the chapel was made a schoolroom in 1723, but by the later 19th century the well flourished again, until a mining accident in 1917 lessened its water; the well basin is star-shaped, under a vault whose central boss is said to show the life of the saint; a major place of pilgrimage, the only shrine in Britain to have survived the Reformation.",
          "Fe’i codwyd tua 1500–10 yn lle eglwys gynharach wrth y ffynnon, gyda’r Arglwyddes Margaret, Iarlles Richmond a mam Harri VII, yn noddwr; denwyd brenhinoedd y naill ar ôl y llall at y ffynnon; bu ymdrechion i atal y pererinion, a gwnaed y capel yn ysgoldy yn 1723, ond erbyn diwedd y 19eg ganrif roedd y ffynnon yn ffynnu eto, nes i ddamwain mwyngloddio yn 1917 leihau ei dŵr; mae basn y ffynnon ar ffurf seren, dan gromen y dywedir bod ei chnap canol yn dangos buchedd y santes; cyrchfan pererindod fawr, yr unig gysegrfa ym Mhrydain a oroesodd y Diwygiad."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=426", lang="en")

CITES["g29-pcw-archgwenfrewi"] = dict(short=("People’s Collection Wales", "Casgliad y Werin Cymru"), t="Arch Gwenfrewi",
    by=("People’s Collection Wales", "Casgliad y Werin Cymru"),
    note=("Arch Gwenfrewi, ‘St Winefride’s reliquary casket’, was a tent-shaped oak chest of the late eighth century, about 11 inches high when whole, once at Gwytherin, where the saint was buried about 635.",
          "Cist dderw ar ffurf pabell o ddiwedd yr wythfed ganrif oedd Arch Gwenfrewi, creirfa’r santes, tua 11 modfedd o uchder pan oedd yn gyfan, a fu gynt yng Ngwytherin, lle claddwyd y santes tua 635."),
    url="https://www.peoplescollection.wales/items/43867", lang="en")

# ---- Melangell at Pennant ----
CITES["g29-cadw-7634"] = dict(short=("Cadw listed building 7634", "Adeilad rhestredig Cadw 7634"),
    t="Church of St Melangell, Cwm Pennant, Llangynog (listed building 7634, Grade I)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("In a legend of high importance in Welsh tradition, St Melangell (in Latin Monacella) saved a hare hunted by Brochwel, a prince of Powys, and founded a nunnery here; the legend is carved on the frieze of the 15th-century screen; the round churchyard and the setting point to an origin before the Middle Ages; the stone church was probably built by Rhirid Flaidd, and the ‘ecclesia de Pennant’ is first recorded in 1254; its apse covered a prominent grave, and excavation found graves under the north side and the apse; the shrine, a fine Norman monument of 1160–70, drew pilgrims, well established by the 15th century; it was probably broken up at the Reformation, rebuilt from fragments in the church walls and lychgate, and set in the centre of the chancel in the restoration of 1989–92; the tower was rebuilt in 1876–7; two 14th-century effigies lie in the chancel.",
          "Mewn chwedl o bwys mawr yn nhraddodiad Cymru, achubodd Santes Melangell (Monacella yn Lladin) ysgyfarnog a helid gan Frochwel, tywysog ym Mhowys, a sefydlodd leiandy yma; mae’r chwedl wedi’i cherfio ar ffris sgrin y 15fed ganrif; mae’r fynwent gron a’r safle yn awgrymu tarddiad cyn yr Oesoedd Canol; mae’n debyg mai Rhirid Flaidd a gododd yr eglwys gerrig, a chofnodir yr ‘ecclesia de Pennant’ gyntaf yn 1254; roedd ei habsid dros fedd amlwg, a chafodd cloddio feddau dan yr ochr ogleddol a’r absid; denai’r gysegrfa, cofeb Normanaidd gain o 1160–70, bererinion, a hynny’n hen arfer erbyn y 15fed ganrif; mae’n debyg iddi gael ei thorri adeg y Diwygiad, fe’i hailgodwyd o ddarnau ym muriau’r eglwys a’r porth mynwent, a’i gosod yng nghanol y gangell yn adferiad 1989–92; ailgodwyd y tŵr yn 1876–7; mae dau gerflun beddrod o’r 14eg ganrif yn y gangell."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=7634", lang="en")

CITES["g29-dwb-rhirid"] = dict(short=_DWB, t="RHIRID FLAIDD (fl. 1160), nobleman and warrior",
    by=_dwb_by("Thomas Jones Pierce"),
    note=("Rhirid held lands in Mochnant and Penllyn, at Pennant Melangell and Rhiwaedog; Cynddelw Brydydd Mawr, the chief poet of Powys under Madog ap Maredudd, sang three poems to him, calling him a proprietor in Pennant and ‘Priodawr Pennant pennaf’, the greatest of landowners; he was a leading nobleman and a noted warrior, greatly favoured in the courts of Powys.",
          "Daliai Rhirid diroedd ym Mochnant a Phenllyn, ym Mhennant Melangell a Rhiwaedog; canodd Cynddelw Brydydd Mawr, prif fardd Powys dan Fadog ap Maredudd, dair cerdd iddo, gan ei alw’n briodor ym Mhennant ac yn ‘Priodawr Pennant pennaf’; roedd yn uchelwr blaenllaw ac yn rhyfelwr enwog, mawr ei barch yn llysoedd Powys."),
    url="https://biography.wales/article/s-RHIR-FLA-1160", url_cy="https://bywgraffiadur.cymru/article/s-RHIR-FLA-1160")

CITES["g29-lewis-pennant"] = dict(short=("Lewis, Topographical Dictionary, 1849", "Lewis, Topographical Dictionary, 1849"),
    t="Pennant, or Pennant-Melangell, in A Topographical Dictionary of Wales",
    by=("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), British History Online",
        "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), British History Online"),
    note=("The village lies near the source of the Tanat and takes its adjunct from St Monacella, called by the Welsh Melangell; she had spent fifteen years in a small cell among the rocks near the church when Brochwel Ysgithrog of Powys gave her lands, with the privilege of sanctuary for all who fled there; Iorwerth Drwyndwn, eldest son of Owain Gwynedd, fled there for shelter; carved woodwork in the church shows her legend, and of the two worn effigies, local tradition holds one to be Iorwerth and the other Monacella.",
          "Saif y pentref ger tarddiad afon Tanad a chaiff ei enw o Santes Monacella, a elwir gan y Cymry yn Felangell; roedd wedi treulio pymtheng mlynedd mewn cell fechan ymhlith y creigiau ger yr eglwys pan roddodd Brochwel Ysgithrog o Bowys diroedd iddi, gyda braint noddfa i bawb a ffoai yno; ffodd Iorwerth Drwyndwn, mab hynaf Owain Gwynedd, yno am loches; mae gwaith coed cerfiedig yn yr eglwys yn dangos ei chwedl, ac o’r ddau gerflun beddrod treuliedig, mae traddodiad lleol yn dal mai Iorwerth yw un a Monacella’r llall."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp308-318", lang="en")

# ---- Beuno at Clynnog Fawr ----
CITES["g29-lbs-beuno-raised"] = dict(short=("Lives of the British Saints", "Lives of the British Saints"),
    t="The Lives of the British Saints, vol. IV, appendix, p. 374: S. Beuno",
    by=("S. Baring-Gould and John Fisher (London, 1913)", "S. Baring-Gould a John Fisher (Llundain, 1913)"),
    note=("Two old Welsh lists of those Beuno is said to have raised from the dead: the older, in Harleian MS. 3325, names seven, among them Gwenfrewi and Aelhaearn; the other, in Additional MS. 31055 and Peniarth MS. 75, names six, again with Aelhaearn and Gwenfrewi.",
          "Dwy hen restr Gymraeg o’r rhai y dywedir i Beuno eu codi o farw: mae’r hynaf, yn llawysgrif Harleian 3325, yn enwi saith, yn eu plith Gwenfrewi ac Aelhaearn; mae’r llall, yn llawysgrif Additional 31055 a Pheniarth 75, yn enwi chwech, eto gydag Aelhaearn a Gwenfrewi."),
    url="https://archive.org/details/livesofbritishsa04bariuoft")

CITES["g29-lloyd-clynnog"] = dict(short=("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, p. 235 and note 35, and p. 351 and note 116",
    by=("John Edward Lloyd (London, 1911)", "John Edward Lloyd (Llundain, 1911)"),
    note=("The two chief sanctuaries of Arfon were Bangor and Clynnog; the clas of Celynnog Fawr was little inferior to Bangor, with lands in Llŷn and Anglesey, and St Beuno, its founder, was reckoned among the mightiest of saints; not long before Lloyd wrote, the whole countryside brought its children to Beuno’s Well to be healed and paid a yearly tribute to Cyff Beuno, Beuno’s Chest, for the good of their flocks and herds; Clynnog is Celynnog, ‘the hamlet of holly trees’; the Danish raiders, drawn by the plunder of the great churches, fell on Clynnog in 978.",
          "Dwy brif noddfa Arfon oedd Bangor a Chlynnog; nid oedd clas Celynnog Fawr fawr llai ei bwys na Bangor, gyda thiroedd yn Llŷn a Môn, a chyfrifid Sant Beuno, ei sylfaenydd, ymhlith y cryfaf o’r saint; ychydig cyn i Lloyd ysgrifennu, dygai’r holl wlad ei phlant i Ffynnon Beuno i’w hiacháu a thalu teyrnged flynyddol i Gyff Beuno er lles eu praidd a’u gyrroedd; Celynnog yw Clynnog, ‘pentref y coed celyn’; ymosododd y Daniaid, a ddenid gan ysbail yr eglwysi mawr, ar Glynnog yn 978."),
    url="https://archive.org/details/historyofwalesfr01lloyuoft", lang="en")

# ---- Tewdrig at Tintern ----
CITES["g29-liber-tewdrig"] = dict(short=("Book of Llandaf", "Llyfr Llandaf"),
    t="The Liber Landavensis, Llyfr Teilo: the grant of King Meurig son of Tewdrig, pp. 383–385",
    by=("trans. W. J. Rees, Society for the Publication of Ancient Welsh Manuscripts (Llandovery, 1840)", "cyf. W. J. Rees, Cymdeithas Llawysgrifau Cymreig (Llanymddyfri, 1840)"),
    note=("King Tewdrig ruled in peace and justice and gave up his kingdom to his son Meurig for a hermit’s life among the rocks of Tintern; while he reigned he was never overcome, for when the enemy saw his face they fled; when the Saxons invaded against Meurig an angel foretold that they would flee as far as Pwll Brochwael and not return for thirty years, and that he would be wounded by a single stroke at Rhyd Tintern and die in peace in three days; he stood armed in the battle on the bank of the Wye near the ford of Tintern, the enemy fled, but one threw a lance and wounded him; two yoked stags drew his carriage, and wherever they rested fountains flowed, until near the Severn a most clear fountain flowed, the carriage broke, and he died; Meurig built there an oratory and cemetery, consecrated by St Oudoceus, and gave the whole territory to Llandaf for his father’s soul; the editor’s note: the place is now Mathern, by the Pwll Meurig brook near where the Wye meets the Severn.",
          "Teyrnasai’r Brenin Tewdrig mewn heddwch a chyfiawnder a rhoddodd ei deyrnas i’w fab Meurig er mwyn byw’n feudwy ymhlith creigiau Tyndyrn; tra teyrnasai ni orchfygwyd ef erioed, oherwydd pan welai’r gelyn ei wyneb, ffoent; pan ymosododd y Saeson ar Feurig rhagfynegodd angel y ffoent hyd Bwll Brochwael ac na ddychwelent am ddeng mlynedd ar hugain, ac y câi ef ei glwyfo ag un ergyd yn Rhyd Tyndyrn a marw mewn heddwch ymhen tridiau; safodd yn arfog yn y frwydr ar lan Gwy ger rhyd Tyndyrn, ffodd y gelyn, ond taflodd un waywffon a’i glwyfo; tynnai dau garw dan iau ei gerbyd, a lle bynnag y gorffwysent llifai ffynhonnau, nes i ffynnon loyw iawn darddu ger Hafren, i’r cerbyd dorri, ac iddo farw; cododd Meurig yno fyfyrfa a mynwent, a gysegrwyd gan Sant Euddogwy, a rhoi’r holl diriogaeth i Landaf er lles enaid ei dad; nodyn y golygydd: Matharn yw’r lle bellach, ger nant Pwll Meurig lle llifa Gwy i Hafren."),
    url="https://archive.org/details/liberlandavensi00reesgoog", lang="en")

CITES["g29-lloyd-tewdrig"] = dict(short=("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 274 and 279",
    by=("John Edward Lloyd (London, 1911)", "John Edward Lloyd (Llundain, 1911)"),
    note=("About 630 Meurig ap Tewdrig held not only Glywysing but also Gwent, the land between the Usk and the Wye; the story ran that his father Tewdrig was mortally wounded fighting the English at the ford of Tintern on the Wye, and the Wye most probably now formed the border between the two peoples for a long way from its mouth; Meurig was succeeded in due course by his grandson Morgan ab Athrwys; Merthyr Tewdrig, or Mathern, was among the rich manors of the bishop of Llandaf in Gwent.",
          "Tua 630 daliai Meurig ap Tewdrig nid yn unig Glywysing ond hefyd Went, y tir rhwng Wysg a Gwy; yn ôl yr hanes clwyfwyd ei dad Tewdrig yn angheuol wrth ymladd yn erbyn y Saeson yn rhyd Tyndyrn ar afon Gwy, a’r tebyg yw mai Gwy oedd bellach y ffin rhwng y ddwy genedl am bellter mawr o’i haber; olynwyd Meurig maes o law gan ei ŵyr Morgan ab Athrwys; roedd Merthyr Tewdrig, neu Fatharn, ymhlith maenorau cyfoethog esgob Llandaf yng Ngwent."),
    url="https://archive.org/details/historyofwalesfr01lloyuoft", lang="en")

# ---- Cadwaladr ----
CITES["g29-dwb-cadwaladr"] = dict(short=_DWB, t="CADWALADR (died 664), prince",
    by=_dwb_by("John Edward Lloyd"),
    note=("Son of Cadwallon ap Cadfan; after Cadwallon’s death in 633 Gwynedd fell to Cadafael ap Cynfedw, whose rule seems to have ended at Winwaed in 654; Cadwaladr then came into his own, and Lloyd puts his death in the great pestilence of 664; he became a great figure in bardic lore: that he would return to lead his people to victory over the Saxons became a commonplace of the cywyddau brud; Henry VII claimed descent from him ‘in the twenty second degree’, and the red dragon of Cadwaladr was one of the three standards Henry offered at St Paul’s in 1485; as Cadwaladr the Blessed he is patron saint of Llangadwaladr in Anglesey, Llangadwaladr in Denbighshire, and Bishton, once Llangadwaladr, in Monmouthshire.",
          "Mab Cadwallon ap Cadfan; wedi marw Cadwallon yn 633 aeth Gwynedd i Gadafael ap Cynfedw, y daeth ei deyrnasiad i ben, mae’n debyg, yn Winwaed yn 654; yna cafodd Cadwaladr ei eiddo, ac mae Lloyd yn rhoi ei farw yn haint mawr 664; daeth yn ffigur mawr yn llên y beirdd: daeth ei ddychwelyd i arwain ei bobl i fuddugoliaeth dros y Saeson yn gyffredin yn y cywyddau brud; hawliodd Harri VII ei fod yn disgyn ohono ‘yn yr ail radd ar hugain’, ac roedd draig goch Cadwaladr yn un o’r tair baner a offrymodd Harri yn eglwys Sant Paul yn 1485; fel Cadwaladr Fendigaid ef yw nawddsant Llangadwaladr ym Môn, Llangadwaladr yn Sir Ddinbych, a Bishton, a fu’n Llangadwaladr, yn Sir Fynwy."),
    url="https://biography.wales/article/s-CADW-APC-0615", url_cy="https://bywgraffiadur.cymru/article/s-CADW-APC-0615")

CITES["g29-brut-681"] = dict(short=("Brut y Tywysogion", "Brut y Tywysogion"), t="Brut y Tywysogion, or The Chronicle of the Princes, years 681 and 683",
    by=("trans. Thomas Jones, Mary Jones, Celtic Literature Collective", "cyf. Thomas Jones, Mary Jones, Celtic Literature Collective"),
    note=("The chronicle opens: ‘681. Six hundred and eighty one was the year of Christ, when the great mortality took place through the whole island of Britain’, and ‘in that year Cadwalader the Blessed, son of Cadwallon, son of Cadvan, king of the Britons, died at Rome, on the twelfth day of May; as Myrddin had previously prophesied’; after him Ivor son of Alan ruled the Britons.",
          "Mae’r cronicl yn agor: ‘681. Chwe chant ac wyth deg ac un oedd blwyddyn Crist, pan fu’r marwolaeth mawr drwy holl ynys Prydain’, ac ‘yn y flwyddyn honno bu farw Cadwaladr Fendigaid, mab Cadwallon, mab Cadfan, brenin y Brythoniaid, yn Rhufain, ar y deuddegfed dydd o Fai; fel y proffwydodd Myrddin gynt’; wedi ef rheolodd Ifor fab Alan y Brythoniaid."),
    url="https://maryjones.us/ctexts/brut_y_tywysogion.html", lang="en")

CITES["g29-geoffrey-cadwaladr"] = dict(short=("Geoffrey of Monmouth", "Sieffre o Fynwy"), t="Histories of the Kings of Britain, book XII, chapters 14–18",
    by=("Geoffrey of Monmouth, trans. Sebastian Evans (J. M. Dent, 1904)", "Sieffre o Fynwy, cyf. Sebastian Evans (J. M. Dent, 1904)"),
    note=("After famine and pestilence Cadwallader sailed to Armorica, to King Alan; when he was fitting out his fleet to win back his kingdom, ‘the Voice of an Angel spake unto him in thunder’, forbidding it, ‘for that God had willed the Britons should no longer reign in Britain before that time should come whereof Merlin had prophesied unto Arthur’; the people of the Britons should possess the island again when they had brought his relics from Rome into Britain; he went to Rome, was confirmed by Pope Sergius and died there, in Geoffrey’s reckoning in 689.",
          "Wedi newyn a haint hwyliodd Cadwaladr i Lydaw, at y Brenin Alan; pan oedd yn paratoi ei lynges i ennill ei deyrnas yn ôl, ‘llefarodd Llais Angel wrtho mewn taran’, gan ei wahardd, am fod Duw wedi mynnu na theyrnasai’r Brythoniaid ym Mhrydain mwyach cyn dyfod yr amser a broffwydodd Myrddin i Arthur; câi pobl y Brythoniaid feddu’r ynys eto pan ddygent ei greiriau o Rufain i Brydain; aeth i Rufain, cadarnhawyd ef gan y Pab Sergius a bu farw yno, yn 689 yn ôl cyfrif Sieffre."),
    url="https://archive.org/details/geoffreyofmonmou00geofuoft", lang="en")

CITES["g29-usk-1401"] = dict(short=("Adam of Usk", "Adda o Frynbuga"), t="Chronicon Adae de Usk, A.D. 1377–1421, p. 240: Owain Glyndŵr’s letter to the king of Scotland",
    by=("ed. and trans. Sir Edward Maunde Thompson (London, 1904)", "gol. a chyf. Syr Edward Maunde Thompson (Llundain, 1904)"),
    note=("Owain’s letter of 1401 to the king of Scotland: Brutus begat Albanact, Locrine and Camber, and ‘the issue of the same Camber reigned royally down to Cadwalladar, who was the last crowned king of my people, and from whom I, your simple cousin, am descended in direct line’; ‘from this tyranny and bondage the prophecy saith that I shall be delivered’.",
          "Llythyr Owain yn 1401 at frenin yr Alban: Brutus a genhedlodd Albanact, Locrinus a Chamber, a ‘theyrnasodd hil Camber yn frenhinol hyd Gadwaladr, brenin coronog olaf fy mhobl, yr wyf fi, dy gefnder syml, yn disgyn ohono mewn llinach union’; ‘o’r gormes a’r caethiwed hwn, medd y broffwydoliaeth, y’m gwaredir’."),
    url="https://archive.org/details/chroniconadaedeu00adamuoft", lang="en")

CITES["g29-nct-llangadwaladr"] = dict(short=("National Churches Trust", "National Churches Trust"), t="Llangadwaladr: St Cadwaladr",
    by=("National Churches Trust, from information provided by the church", "National Churches Trust, o wybodaeth gan yr eglwys"),
    note=("About 615 the kings of Gwynedd founded a royal monastery at Llangadwaladr; the church was called Eglwys Ael and stayed in the crown’s hands until 1920; it is best known as the burial place of King Cadfan, whose stone in the north wall reads ‘CATAMANUS REX SAPIENTISIMUS OPINATISIMUS OMNIUM REGUM’, ‘King Cadfan, the wisest and most renowned of all kings’; Cadfan’s grandson Cadwaladr the Blessed is thought to have retired there as a monk, and when he died his body was brought back to Eglwys Ael, which was renamed Llangadwaladr in his honour; the east window, almost the only medieval stained glass on Anglesey, shows Cadwaladr at its centre.",
          "Tua 615 sefydlodd brenhinoedd Gwynedd fynachlog frenhinol yn Llangadwaladr; galwyd yr eglwys yn Eglwys Ael ac arhosodd yn nwylo’r goron hyd 1920; fe’i hadwaenir orau fel man claddu’r Brenin Cadfan, y mae ei garreg ym mur y gogledd yn darllen ‘CATAMANUS REX SAPIENTISIMUS OPINATISIMUS OMNIUM REGUM’, ‘Cadfan Frenin, doethaf a mwyaf clodfawr yr holl frenhinoedd’; credir i ŵyr Cadfan, Cadwaladr Fendigaid, encilio yno’n fynach, a phan fu farw dygwyd ei gorff yn ôl i Eglwys Ael, a ailenwyd yn Llangadwaladr er anrhydedd iddo; mae’r ffenestr ddwyreiniol, bron yr unig wydr lliw canoloesol ym Môn, yn dangos Cadwaladr yn ei chanol."),
    url="https://www.nationalchurchestrust.org/church/st-cadwaladr-llangadwaladr", lang="en")

# ---- The Tywyn stone ----
CITES["g29-morgan-towyn"] = dict(short=("Morgan, Place-names (1912)", "Morgan, Enwau lleoedd (1912)"), t="The Place-names of Wales: Towyn",
    by=("Thomas Morgan, 2nd edition, Newport, 1912", "Thomas Morgan, ail argraffiad, Casnewydd, 1912"),
    note=("Morgan takes the right form to be Tywyn, from tywodyn, sand, so that the name means a place of sands; some translate tywyn as sea-shore or sea-land; the place lies near the shore and was a noted bathing-place, and Hugh Owen was born at Bronyclydwr near by in 1637.",
          "Mae Morgan yn cymryd mai Tywyn yw’r ffurf gywir, o tywodyn, sef mai ystyr yr enw yw lle tywodlyd; mae rhai’n cyfieithu tywyn fel glan y môr neu dir y môr; saif y lle ger y traeth ac roedd yn lle ymdrochi enwog, a ganed Hugh Owen ym Mronyclydwr gerllaw yn 1637."),
    url="https://archive.org/stream/cu31924028086621/cu31924028086621_djvu.txt", lang="en")

CITES["g29-bbc-talyllyn"] = dict(short=("BBC News, 2003", "BBC News, 2003"), t="Facelift for ‘Thomas’ station",
    by=("BBC News, 14 March 2003", "BBC News, 14 Mawrth 2003"),
    note=("The Talyllyn Railway runs between the seaside town of Tywyn and the village of Abergynolwyn; the original structure of its Wharf Station at Tywyn dates from about 1865; the Rev. Wilbert Awdry based his Thomas the Tank Engine stories on his time as a volunteer on the line in the early 1950s; a Heritage Lottery grant was given to rebuild the station with a museum.",
          "Mae Rheilffordd Talyllyn yn rhedeg rhwng tref glan môr Tywyn a phentref Abergynolwyn; mae adeilad gwreiddiol ei Gorsaf y Wharf yn Nhywyn yn dyddio o tua 1865; seiliodd y Parch. Wilbert Awdry ei straeon Thomas y Tanc ar ei amser yn wirfoddolwr ar y lein ddechrau’r 1950au; rhoddwyd grant Loteri Treftadaeth i ailgodi’r orsaf gydag amgueddfa."),
    url="http://news.bbc.co.uk/2/hi/uk_news/wales/2847945.stm", lang="en")

# ---- Cadwallon defeats Northumbria ----
CITES["g29-geoffrey-cadwallon"] = dict(short=("Geoffrey of Monmouth", "Sieffre o Fynwy"), t="Histories of the Kings of Britain, book XII, chapters 7, 8 and 14",
    by=("Geoffrey of Monmouth, trans. Sebastian Evans (J. M. Dent, 1904)", "Sieffre o Fynwy, cyf. Sebastian Evans (J. M. Dent, 1904)"),
    note=("Peanda, king of the Mercians, besieged Brian in Exeter; Cadwallo landed with ten thousand men whom King Solomon of Armorica had put under his command, fell on the besiegers, took Peanda prisoner and routed his army, and Peanda submitted, gave hostages and pledged himself to fight with him against the Saxons; Cadwallo then marched on Edwin, who was slain at Hevenfeld with his son Offrid; Cadwallader’s mother was Peanda’s sister on her father’s side.",
          "Gwarchaeodd Peanda, brenin y Mersiaid, ar Brian yng Nghaerwysg; glaniodd Cadwallon gyda deng mil o wŷr a roddodd y Brenin Selyf o Lydaw dan ei awdurdod, ymosod ar y gwarchaewyr, cymryd Peanda’n garcharor a gyrru ei fyddin ar ffo, ac ymostyngodd Peanda, rhoi gwystlon ac addo ymladd gydag ef yn erbyn y Saeson; yna aeth Cadwallon yn erbyn Edwin, a laddwyd yn Hevenfeld gyda’i fab Offrid; roedd mam Cadwaladr yn chwaer i Peanda o du ei thad."),
    url="https://archive.org/details/geoffreyofmonmou00geofuoft", lang="en")

CITES["g29-triads-redbook"] = dict(short=("The Welsh Triads, Red Book", "Trioedd Ynys Prydain, y Llyfr Coch"), t="The Hergest Triads: Three Red-Speared Bards, Three Kings sprung from Villeins, Three Defilements of the Severn",
    by=("Mary Jones, Celtic Literature Collective, from the Red Book of Hergest", "Mary Jones, Celtic Literature Collective, o Lyfr Coch Hergest"),
    note=("The Three Red-Speared Bards of the Island of Britain: Dygynnelw, bard of Owain son of Urien, Arouan, and ‘Afan Ferddig, bard of Cadwallawn son of Cadfan’; the Three Kings sprung from Villeins include Cadafel son of Cynfeddw in Gwynedd; the first Defilement of the Severn was ‘Cadwallawn when he went to the Action of Digoll, and the forces of Cymry with him; and Edwin on the other side’.",
          "Tri Phaladrfardd Ynys Prydain: Dygynnelw, bardd Owain fab Urien, Arofan, ac ‘Afan Ferddig, bardd Cadwallawn fab Cadfan’; ymhlith y Tri Brenin a fu o Feibion Eillion mae Cadafael fab Cynfeddw yng Ngwynedd; Budr cyntaf Hafren oedd ‘Cadwallawn pan aeth i Gad Digoll, a llu Cymru gydag ef; ac Edwin o’r parth arall’."),
    url="https://www.maryjones.us/ctexts/triads1.html", lang="en")

# ---- Battle of Chester ----
CITES["g29-lloyd-chester"] = dict(short=("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 179–182 and notes 68–80",
    by=("John Edward Lloyd (London, 1911)", "John Edward Lloyd (Llundain, 1911)"),
    note=("Near Chester, about 615, Æthelfrith won his most famous victory over the Britons; Bede gives no date but says Augustine had died long before, which rules out the 605 and 607 of the Anglo-Saxon Chronicles; Harleian MS. 3859 puts ‘Gueith cair legion’ in 613; Tigernach records ‘the battle of Caire Legion, where holy men were slain, and Solon son of Conan, king of the Britons, fell, and King Cetula fell’; Bede tells of the monks of Bangor praying after a three days’ fast under the protection of one Brocmail, and of twelve hundred slain; Æthelfrith’s victory cost him dear, he withdrew from the district, and in 616 he fell by the Idle against Rædwald of East Anglia; the leader of the Cymry was Selyf son of Cynan Garwyn son of Brochwel Ysgithrog, of the old line of Powys and natural defender of the Dee valley, named in the Welsh and Irish notices as the most notable of the slain, and counted in a Triad among the heroes avenged from their graves; A. N. Palmer thought a second battle might underlie the ‘Gwaith Perllan Fangor’ of the Triads; Iago ap Beli, whose death the same annal records, had probably withdrawn to a monastery.",
          "Ger Caer, tua 615, enillodd Æthelfrith ei fuddugoliaeth enwocaf dros y Brythoniaid; nid yw Beda’n rhoi dyddiad ond dywed fod Awstin wedi marw ymhell cynt, sy’n diystyru 605 a 607 Croniclau’r Eingl-Sacsoniaid; mae llawysgrif Harley 3859 yn gosod ‘Gueith cair legion’ yn 613; mae Tigernach yn cofnodi ‘brwydr Caire Legion, lle lladdwyd gwŷr sanctaidd, a syrthiodd Solon fab Conan, brenin y Brythoniaid, a syrthiodd y Brenin Cetula’; mae Beda’n adrodd am fynaich Bangor yn gweddïo wedi ympryd tridiau dan nawdd un Brocmail, ac am ddeuddeg cant a laddwyd; costiodd y fuddugoliaeth yn ddrud i Æthelfrith, enciliodd o’r ardal, ac yn 616 syrthiodd ger afon Idle yn erbyn Rædwald o East Anglia; arweinydd y Cymry oedd Selyf fab Cynan Garwyn fab Brochwel Ysgithrog, o hen linach Powys ac amddiffynnydd naturiol dyffryn Dyfrdwy, a enwir yn y cofnodion Cymreig a Gwyddelig fel y pennaf o’r lladdedigion, ac a gyfrifir mewn Triad ymhlith yr arwyr a ddialwyd o’u beddau; tybiai A. N. Palmer y gallai ail frwydr fod y tu ôl i ‘Waith Perllan Fangor’ y Trioedd; roedd Iago ap Beli, y cofnodir ei farw yn yr un flwyddnod, wedi encilio i fynachlog yn ôl pob tebyg."),
    url="https://archive.org/details/historyofwalesfr01lloyuoft", lang="en")

CITES["g29-lloyd-cymry"] = dict(short=("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, p. 164 and the note to chapter VI, §1, ‘The Name Cymry’, pp. 191–192",
    by=("John Edward Lloyd (London, 1911)", "John Edward Lloyd (Llundain, 1911)"),
    note=("In the long struggle against the English advance in the North, Brython and Goidel seem to have cast aside old distinctions and taken the common name ‘Combroges’, ‘fellow-countrymen’, fighting for freedom under one gwledig; so the name Cymry reached the North, where it is still kept in Cumberland, ‘the land of the Cymry’; Zeuss first proposed the Combroges derivation in 1853 and it is now generally adopted; Cambria is the Latinised form of Cymru; ‘Cymro’, ‘Cymraes’ and ‘Cymry’ are fairly common in the Welsh Laws, whose terms are no doubt ancient.",
          "Yn y frwydr hir yn erbyn ymlediad y Saeson yn y Gogledd, ymddengys i’r Brython a’r Gwyddel fwrw ymaith hen wahaniaethau a chymryd yr enw cyffredin ‘Combroges’, ‘cyd-wladwyr’, gan ymladd dros ryddid dan un gwledig; felly y cyrhaeddodd yr enw Cymry y Gogledd, lle’i cedwir o hyd yn Cumberland, ‘gwlad y Cymry’; Zeuss a gynigiodd darddiad Combroges gyntaf yn 1853 ac fe’i derbynnir yn gyffredinol bellach; Cambria yw ffurf Ladin Cymru; mae ‘Cymro’, ‘Cymraes’ a ‘Cymry’ yn weddol gyffredin yn y Cyfreithiau Cymreig, y mae eu termau yn ddiau yn hen."),
    url="https://archive.org/details/historyofwalesfr01lloyuoft", lang="en")
