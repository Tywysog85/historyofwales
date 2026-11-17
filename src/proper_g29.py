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
    url="https://www.peoplescollection.wales/items/43867", url_cy="https://www.casgliadywerin.cymru/items/43867")
