"""Proper sources replacing the old Wikipedia chips (Ifan, 17 Nov 2026), group g50: src/person_long_kings.py,
src/person_long_medieval.py, src/person_long_medieval_b.py."""
CITES = {}

_LLOYD1_BY = ("John Edward Lloyd (London: Longmans, Green, 1911); Internet Archive", "John Edward Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LLOYD1_URL = "https://archive.org/details/historyofwalesfr01lloyuoft"
_LLOYD2_URL = "https://archive.org/details/historyofwalesfr02lloyuoft"
_BRUT_BY = ("Brut y Tywysogion (Red Book of Hergest version), trans. John Williams ab Ithel, Rolls Series, 1860; text at Mary Jones’s Celtic Literature Collective",
            "Brut y Tywysogion (fersiwn Llyfr Coch Hergest), cyf. John Williams ab Ithel, Rolls Series, 1860; testun yng nghasgliad Mary Jones, Celtic Literature Collective")
_BRUT_URL = "https://maryjones.us/ctexts/brut_y_tywysogion.html"
_AC_BY = ("Internet Medieval Sourcebook, Fordham University (Paul Halsall, 1998), from the Harleian manuscript, with later additions marked",
          "Internet Medieval Sourcebook, Prifysgol Fordham (Paul Halsall, 1998), o lawysgrif Harley, gydag ychwanegiadau diweddarach wedi’u nodi")
_AC_URL = "https://sourcebooks.web.fordham.edu/source/annalescambriae.asp"

# --- person_long_kings: Elfoddw ---
CITES["g50-ac-elfoddw"] = dict(short=("Annals of Wales", "Annales Cambriae"), t="Annales Cambriae (the Annals of Wales), the years 768 and 809",
    by=_AC_BY,
    note=("768: ‘Easter is changed among the Britons on the Lord’s day, Elfoddw, servant of God, emending it.’ 809: ‘Elfoddw archbishop in the Gwynedd region went to the Lord.’",
          "768: ‘Newidir y Pasg ymhlith y Brythoniaid ar ddydd yr Arglwydd, ac Elfoddw, gwas Duw, yn ei ddiwygio.’ 809: ‘Aeth Elfoddw, archesgob ym mro Gwynedd, at yr Arglwydd.’"),
    url=_AC_URL, lang="en")
CITES["g50-brut-elfoddw"] = dict(short=("Brut y Tywysogion", "Brut y Tywysogion"), t="Brut y Tywysogion, or the Chronicle of the Princes, the years 768 and 809",
    by=_BRUT_BY,
    note=("768: ‘Seven hundred and seventy was the year of Christ, when the Easter of the Britons was altered by the command of Elbod, a man of God.’ 809: ‘And, a year after that, died Elbod, archbishop of Gwynedd.’",
          "768: ‘Saith gant a deg a thrigain oedd oed Crist pan newidiwyd Pasg y Brythoniaid drwy orchymyn Elbod, gŵr Duw.’ 809: ‘A blwyddyn wedi hynny bu farw Elbod, archesgob Gwynedd.’"),
    url=_BRUT_URL, lang="en")

# --- person_long_kings: Elisedd, Cyngen ---
CITES["g50-lloyd1-powys"] = dict(short=("Lloyd, History of Wales", "Lloyd, History of Wales"), t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter VII, ‘The Cantrefs of Powys’, pp. 242–245",
    by=_LLOYD1_BY,
    note=("The family which governed Powys from about 600 to 850 traced its origin to Cadell Ddyrnllug; Elise, to whose memory ‘Eliseg’s Pillar’ was raised, was the son of Gwylog and of Sanan, daughter of Noe ab Arthur of Dyfed; he flourished in the middle of the eighth century and, as far as can be told from old readings of the now worn inscription, waged successful war against the English; his grandson Cadell died king of Powys in 808 and was followed by his son Cyngen; in 822 Powys was overrun by the English, but Cyngen, who set up the cross to his great-grandfather, held Iâl and speaks of the whole realm of Powys as under his sway; after a long reign he died on pilgrimage at Rome in or about 854, the last king of Powys of the line of Cadell; the inscription is known only from Edward Llwyd’s copy, the monument is of a Mercian type, and ‘Eliseg’ is probably a misreading for the old form of Elisedd, Elise and Elis; Iâl, with the pillar ‘which told of the valour of King Elise’, was the heart of northern Powys.",
          "Olrheiniai’r teulu a fu’n rheoli Powys o tua 600 hyd 850 ei dras i Gadell Ddyrnllug; roedd Elise, y codwyd ‘Piler Eliseg’ er cof amdano, yn fab i Wylog ac i Sanan, merch Noe ab Arthur o Ddyfed; blodeuai yng nghanol yr wythfed ganrif ac, hyd y gellir barnu o hen ddarlleniadau o’r arysgrif sydd bellach wedi treulio, bu’n rhyfela’n llwyddiannus yn erbyn y Saeson; bu farw ei ŵyr Cadell yn frenin Powys yn 808 a’i ddilyn gan ei fab Cyngen; yn 822 goresgynnwyd Powys gan y Saeson, ond daliai Cyngen, a gododd y groes i’w hen daid, Iâl, ac mae’n sôn am holl deyrnas Powys fel petai dan ei awdurdod; wedi teyrnasiad hir bu farw ar bererindod yn Rhufain yn 854 neu tua hynny, yr olaf o frenhinoedd Powys o linach Cadell; dim ond o gopi Edward Llwyd yr adwaenir yr arysgrif, mae’r gofeb o fath Mersiaidd, ac mae ‘Eliseg’ yn debyg o fod yn gamddarlleniad o hen ffurf Elisedd, Elise ac Elis; Iâl, gyda’r piler ‘a adroddai am wrhydri’r Brenin Elise’, oedd calon gogledd Powys."),
    url=_LLOYD1_URL, lang="en")
CITES["g50-brut-powys"] = dict(short=("Brut y Tywysogion", "Brut y Tywysogion"), t="Brut y Tywysogion, or the Chronicle of the Princes, the years 808 to 854",
    by=_BRUT_BY,
    note=("808: ‘Rein, king of Dyved, died; and Cadell, king of Powys.’ 815: ‘Griffri, son of Cyngen, son of Cadell, was slain, through the treachery of his brother Elisse.’ 823: ‘the castle of Dyganwy was destroyed by the Saxons. And then the Saxons took the kingdom of Powys into their possession.’ 854: ‘Cyngen, king of Powys, died in Rome.’",
          "808: ‘bu farw Rhain, brenin Dyfed, a Chadell, brenin Powys.’ 815: ‘lladdwyd Griffri fab Cyngen fab Cadell drwy frad ei frawd Elise.’ 823: ‘dinistriwyd castell Degannwy gan y Saeson, ac yna cymerodd y Saeson deyrnas Powys i’w meddiant.’ 854: ‘bu farw Cyngen, brenin Powys, yn Rhufain.’"),
    url=_BRUT_URL, lang="en")

# --- person_long_kings: Cadell ap Rhodri ---
CITES["g50-lloyd1-cadell"] = dict(short=("Lloyd, History of Wales", "Lloyd, History of Wales"), t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter X, ‘The Age of the Sea-Rovers’, pp. 326–334",
    by=_LLOYD1_BY,
    note=("Rhodri left six sons and his realm was divided between them; Anarawd as the eldest took Anglesey and the nearby parts of Gwynedd, and Cadell most probably received ‘a substantial domain in South Wales, where his descendants ruled for many generations’; Asser shows the sons of Rhodri working together against the other dynasties of the south, and Hyfaidd of Dyfed dreaded ‘the violence of the new lords of Seisyllwg’; in 895 Anarawd plundered Ceredigion and Ystrad Tywi, a blow aimed most probably at his brother Cadell; Merfyn died in 904, Cadell in 909 (or 910) and Anarawd in 916; Hywel Dda was the son of Cadell ap Rhodri, and he and his younger brother Clydog ruled Seisyllwg when they submitted to Edward the Elder in 918; no king of Dyfed appears after the death in 904 of Llywarch ap Hyfaidd, the last of the old line, and Hywel married his daughter Elen, so that Dyfed came into the hands of Cadell’s eldest son; Clydog died two years after 918, and Seisyllwg joined to Dyfed formed the kingdom of Deheubarth, from the Dyfi to the Tawe, the kingdom of Rhys ap Tewdwr and of Rhys ap Gruffudd; one prince only among the rulers of medieval Wales was honoured by later ages with the title ‘Good’.",
          "Gadawodd Rhodri chwe mab a rhannwyd ei deyrnas rhyngddynt; cymerodd Anarawd, yr hynaf, Fôn a’r rhannau cyfagos o Wynedd, a chafodd Cadell, yn ôl pob tebyg, ‘diriogaeth sylweddol yn Ne Cymru, lle bu ei ddisgynyddion yn rheoli am genedlaethau lawer’; dengys Asser feibion Rhodri’n cydweithio yn erbyn llinachau eraill y de, ac roedd Hyfaidd o Ddyfed yn ofni trais ‘arglwyddi newydd Seisyllwg’; yn 895 ysbeiliodd Anarawd Geredigion ac Ystrad Tywi, ergyd at ei frawd Cadell yn ôl pob tebyg; bu farw Merfyn yn 904, Cadell yn 909 (neu 910) ac Anarawd yn 916; roedd Hywel Dda yn fab i Gadell ap Rhodri, ac ef a’i frawd iau Clydog oedd yn rheoli Seisyllwg pan ymostyngasant i Edward yr Hynaf yn 918; nid oes brenin ar Ddyfed wedi marw Llywarch ap Hyfaidd, yr olaf o’r hen linach, yn 904, a phriododd Hywel ei ferch Elen, fel y daeth Dyfed i ddwylo mab hynaf Cadell; bu farw Clydog ddwy flynedd wedi 918, ac o uno Seisyllwg â Dyfed y ffurfiwyd teyrnas Deheubarth, o’r Ddyfi hyd y Tawe, teyrnas Rhys ap Tewdwr a Rhys ap Gruffudd; dim ond un tywysog ymhlith rheolwyr Cymru’r Oesoedd Canol a anrhydeddwyd gan yr oesoedd wedyn â’r teitl ‘Da’."),
    url=_LLOYD1_URL, lang="en")
