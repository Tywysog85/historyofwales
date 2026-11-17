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
    note=("Ifor Williams: about a dozen ancient poems in the Book of Taliesin, to Urien and his son Owain, to Gwallawg ap Lleenawg and to Cynan Garwyn ap Brochfael, father of the Selyf killed at the battle of Chester; by his own words Taliesin was not one of Urien’s subjects but journeyed to the kings of the North to praise them, so that his home may be taken to be Wales, and, since the praise of Cynan king of Powys, ‘the old extensive Powys’, is his, Powys, the part of Wales nearest Strathclyde and the best place from which to set out for Elfed (Elmet, near Leeds), Gwallawg, Rheged and Urien.",
          "Ifor Williams: rhyw ddwsin o hen gerddi yn Llyfr Taliesin, i Urien a’i fab Owain, i Wallawg ab Lleenawg ac i Gynan Garwyn ap Brochfael, tad y Selyf a laddwyd ym mrwydr Caer; yn ôl ei eiriau ei hun nid oedd Taliesin yn un o ddeiliaid Urien ond teithiodd at deyrnedd y Gogledd i’w clodfori, fel y gellir rhoi ei gartref yng Nghymru, a chan mai ef biau moliant Cynan brenin Powys, ‘yr hen Bowys helaeth’, ym Mhowys, y rhan o Gymru nesaf at Ystrad Clud a’r man hwylusaf i gychwyn am Elfed (ger Leeds), Gwallawg, Rheged ac Urien."),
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
    by=("BBC News, 5 May 2012", "BBC News, 5 Mai 2012"),
    note=("‘The world’s first coastal path to cover an entire country’ was opened in Wales; it runs 870 miles (1,400 km) from the mouth of the Dee in Flintshire to Chepstow, and links with the Offa’s Dyke Path to make a route of 1,030 miles (1,660 km) around the whole of Wales.",
          "Agorwyd ‘llwybr arfordir cyntaf y byd i gwmpasu gwlad gyfan’ yng Nghymru; mae’n rhedeg 870 milltir (1,400 km) o aber Dyfrdwy yn Sir y Fflint hyd Gas-gwent, ac yn cysylltu â Llwybr Clawdd Offa i wneud llwybr o 1,030 milltir (1,660 km) o gwmpas Cymru gyfan."),
    url="https://www.bbc.co.uk/news/uk-wales-17968524", lang="en")

CITES["g29-walesonline-lonelyplanet"] = dict(short=("WalesOnline", "WalesOnline"), t="Wales’ coastline named ‘the greatest region on Earth in 2012’ by traveller’s bible Lonely Planet",
    by=("WalesOnline", "WalesOnline"),
    note=("Lonely Planet’s Best in Travel 2012, which picks ten countries, ten regions and ten cities, put the coast of Wales in top spot as ‘the greatest region on Earth to visit in 2012’, because Wales was to become the first country with a footpath along its entire coastline.",
          "Rhoddodd Best in Travel 2012 Lonely Planet, sy’n dewis deg gwlad, deg rhanbarth a deg dinas, arfordir Cymru ar y brig fel ‘y rhanbarth gorau ar y Ddaear i ymweld ag ef yn 2012’, am fod Cymru ar fin bod y wlad gyntaf â llwybr troed ar hyd ei harfordir cyfan."),
    url="https://www.walesonline.co.uk/news/wales-news/wales-coastline-named-the-greatest-1807621", lang="en")
