"""The old Welsh texts (src/welshtexts.py), part fifteen: the poems of Cynddelw Brydydd Mawr in full, first part.

Ifan (17 November 2026): every old Welsh poem up to 1282 on its own page, "Welsh in full, plus my guide", and "a long
bilingual guide on what it says and who it was for". This part gives Cynddelw's poems to Owain Gwynedd and to Madog ap
Maredudd of Powys and his family (16 pages), and adds the whole Welsh to the page already on the site for his elegy for
Madog (EXTRA, which src/welshtexts.py adds). The shape of each page is the same as src/welshtexts_n.py, whose sources,
note and patron paragraphs it shares. The Welsh is in src/welshtexts_o_text.py.
"""
from person_long_common import src
from poembox import full
from welshtexts_n import _WHERE, _MYV, _C, _NOTE_EN, _NOTE_CY, _WHO as _NWHO, _MYVR, _ANWYL
from refs import B
from welshtexts_o_text import FULL

CITES = {
    "gg-dwb-cynddelw": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Cynddelw Brydydd Mawr",
                           "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The life and work of Cynddelw Brydydd Mawr.",
                           "Bywyd a gwaith Cynddelw Brydydd Mawr.", "https://biography.wales/article/s-CYND-BRY-1155"),
}

_OW, _MA = _NWHO["owain"], _NWHO["madog"]
_WHO = {
    "owain": _OW, "madog": _MA,
    "teulu": ("Who it was for", "I bwy y canwyd hi",
              "A prince’s teulu was his war band, the young men of his household who rode and fought at his side. Madog ap Maredudd, the last king of the whole of Powys, died in 1160 after ruling for nearly thirty years, and these verses were made for his band in the days of their grief.[[cite:gg-dwb-madog,gg-myv]]",
              "Teulu tywysog oedd ei osgordd, gwŷr ifainc ei lys a farchogai ac a ymladdai wrth ei ochr. Bu farw Madog ap Maredudd, brenin olaf Powys gyfan, yn 1160 wedi teyrnasu am bron i ddeng mlynedd ar hugain, a lluniwyd y penillion hyn i’w deulu yn nyddiau eu galar.[[cite:gg-dwb-madog,gg-myv]]"),
    "owain-fychan": ("Who it was for", "I bwy y canwyd hi",
                     "Owain Fychan was a son of Madog ap Maredudd, king of Powys. After his father died in 1160 Powys was shared among Madog’s heirs, and Owain held his own lands in it until his death in 1187. Cynddelw, who had been his father’s poet, sang to him in his lifetime and mourned him when he died.[[cite:gg-lloyd2,gg-myv]]",
                     "Roedd Owain Fychan yn fab i Fadog ap Maredudd, brenin Powys. Wedi marw ei dad yn 1160 rhannwyd Powys rhwng etifeddion Madog, a daliodd Owain ei diroedd ei hun ynddi hyd ei farw yn 1187. Canodd Cynddelw, a fu’n fardd i’w dad, iddo yn ystod ei oes a galaru amdano pan fu farw.[[cite:gg-lloyd2,gg-myv]]"),
    "efa": ("Who it was for", "I bwy y canwyd hi",
            "Efa was a daughter of Madog ap Maredudd, king of Powys. Cynddelw, her father’s poet, made this rhieingerdd for her: a ‘maiden song’, the court poet’s praise of the beauty and grace of a noble lady. It is one of the oldest Welsh poems of its kind, and the poet gives it its name himself.[[cite:gg-dwb-madog,gg-myv]]",
            "Roedd Efa yn ferch i Fadog ap Maredudd, brenin Powys. Lluniodd Cynddelw, bardd ei thad, y rieingerdd hon iddi: mawl bardd llys i harddwch a gras uchelwraig. Mae’n un o’r cerddi Cymraeg hynaf o’i bath, ac mae’r bardd yn rhoi ei henw iddi ei hun.[[cite:gg-dwb-madog,gg-myv]]"),
    "llywelyn": ("Who it was for", "I bwy y canwyd hi",
                 "Llywelyn was the son of Madog ap Maredudd and his heir in Powys. The chronicles say he was killed in 1160, soon after his father died, and Gwalchmai mourned him in his elegy for Madog. These englynion come from his lifetime, when his huntsmen gave the poet a stag.[[cite:gg-lloyd2,gg-myv]]",
                 "Llywelyn oedd mab Madog ap Maredudd a’i etifedd ym Mhowys. Dywed y croniclau iddo gael ei ladd yn 1160, yn fuan wedi marw ei dad, a galarodd Gwalchmai amdano yn ei farwnad i Fadog. Daw’r englynion hyn o’i oes, pan roddodd ei gynyddion garw i’r bardd.[[cite:gg-lloyd2,gg-myv]]"),
    "cadwallon": ("Who it was for", "I bwy y canwyd hi",
                  "Cadwallon ap Madog ab Idnerth was lord of Maelienydd, in the hills of mid Wales, in the second half of the 1100s, and his family held that land for generations. He died in 1179. Cynddelw, who sang to the princes of every part of Wales, made this long elegy for him.[[cite:gg-lloyd2,gg-myv]]",
                  "Roedd Cadwallon ap Madog ab Idnerth yn arglwydd Maelienydd, ym mryniau canolbarth Cymru, yn ail hanner y 1100au, a daliodd ei deulu’r tir hwnnw am genedlaethau. Bu farw yn 1179. Lluniodd Cynddelw, a ganai i dywysogion pob rhan o Gymru, y farwnad hir hon iddo.[[cite:gg-lloyd2,gg-myv]]"),
}

_POET = ("Cynddelw Brydydd Mawr, ‘the great poet’, was the greatest poet of the twelfth century. He began as a poet of Madog ap Maredudd in Powys, and after Madog’s death in 1160 he sang to Owain Gwynedd, to the Lord Rhys of Deheubarth, to Owain Cyfeiliog and to the young Llywelyn ab Iorwerth. About 3,850 lines of his poetry survive, more than twice as many as of any other poet of his age.[[cite:gg-dwb-cynddelw]]",
         "Cynddelw Brydydd Mawr oedd bardd mwyaf y ddeuddegfed ganrif. Dechreuodd fel bardd i Fadog ap Maredudd ym Mhowys, ac wedi marw Madog yn 1160 canodd i Owain Gwynedd, i’r Arglwydd Rhys o’r Deheubarth, i Owain Cyfeiliog ac i Lywelyn ab Iorwerth ifanc. Mae tua 3,850 o linellau o’i farddoniaeth wedi goroesi, mwy na dwywaith cymaint ag o waith unrhyw fardd arall o’i oes.[[cite:gg-dwb-cynddelw]]")

_G = ("Made between 1160 and 1170", "Fe’i lluniwyd rhwng 1160 a 1170")
_B60 = ("Made before 1160", "Fe’i lluniwyd cyn 1160")
_OF = ("Made between 1160 and 1187", "Fe’i lluniwyd rhwng 1160 a 1187")

# id: (EN title, CY title, (date EN, date CY), for EN, for CY, who key, summary EN, summary CY, a EN, a CY, b EN, b CY, third or None, people, picture)
_P = {
    "cynddelw-owain-cyfrgain": (
        "Cynddelw’s praise of Owain Gwynedd: ‘I saw’", "Arwyrain Owain Gwynedd: ‘Gwelais’", _G, "Owain Gwynedd", "Owain Gwynedd", "owain",
        "Cynddelw lifts up Owain Gwynedd and his wars, from Tegeingl to Rhuddlan and Pembroke, in a long run of lines that begin ‘Gwelais’, I saw.",
        "Mae Cynddelw yn dyrchafu Owain Gwynedd a’i ryfeloedd, o Degeingl i Ruddlan a Phenfro, mewn rhes hir o linellau sy’n dechrau â ‘Gwelais’.",
        "‘Ardwyreaf hael hwyl gyfrgain yg cad’: I exalt the generous one, fair in the course of battle. Line after line begins ‘Yn ail’, as the poet piles new praise on new praise, ‘yn ail gair moliant moli Owain’. Then comes the war with the English over Tegeingl, and the dragons of the east and the west meet." + _C,
        "‘Ardwyreaf hael hwyl gyfrgain yg cad.’ Mae llinell ar ôl llinell yn dechrau ag ‘Yn ail’, wrth i’r bardd bentyrru mawl ar fawl, ‘yn ail gair moliant moli Owain’. Yna daw’r rhyfel â’r Saeson am Degeingl, ac mae dreigiau’r dwyrain a’r gorllewin yn cyfarfod." + _C,
        "Then the battles come, line after line beginning ‘Gwelais’, I saw: the battle of Aberteifi, which the poet sets beside the battle of Badon, the slaughter of the Saxons, Rhuddlan with its red tide, the host before Pembroke and Penard, and the fighting above the wood of Llwyfain." + _C,
        "Yna daw’r brwydrau, llinell ar ôl llinell yn dechrau â ‘Gwelais’: gwaith Aberteifi, a osodir gan y bardd wrth ochr gwaith Faddon, lladdfa’r Saeson, Rhuddlan a’i rhuddlanw, y llu o flaen Penfro a Phenard, a’r ymladd ‘uwch coed Llwyfain’." + _C,
        ("Badon is the battle where Arthur won his great victory over the Saxons, and Llwyfain the wood where Urien and Owain of Rheged fought in Taliesin’s song. Cynddelw sets Owain Gwynedd beside the greatest heroes of the old poems.[[cite:gg-myv]]",
         "Baddon yw’r frwydr lle enillodd Arthur ei fuddugoliaeth fawr ar y Saeson, a Llwyfain yw’r coed lle ymladdodd Urien ac Owain Rheged yng nghân Taliesin. Mae Cynddelw yn gosod Owain Gwynedd wrth ochr arwyr mwyaf yr hen gerddi.[[cite:gg-myv]]"),
        ["owain-gwynedd", "cynddelw", "arthur"], "g:person-owain-gwynedd"),
    "cynddelw-owain-diachor": (
        "Owain Gwynedd’s wars by sea and land", "Arwyrain Owain Gwynedd: ‘hael hawl diachor’", _G, "Owain Gwynedd", "Owain Gwynedd", "owain",
        "A song of Owain’s wars, from Arfon and the bosom of the sea to the Teifi, Môn, Bangor and the Alun, which ends with poet and prince greeting each other.",
        "Cân i ryfeloedd Owain, o Arfon a mynwes y môr i Deifi, Môn, Bangor ac Alun, sy’n gorffen â’r bardd a’r tywysog yn cyfarch ei gilydd.",
        "‘Ardwyreaf hael hawl diachor.’ Line after line begins ‘Aer’, battle: the battle on the shore between Arfon and the bosom of the sea, the battle before the city. Then the lines begin ‘Oed’, it was: the English without counsel, the fleet on the water, the battles of Môn and of Bangor, the valleys red around the Teifi, the fierce fight for the cattle by the Alun." + _C,
        "‘Ardwyreaf hael hawl diachor.’ Mae llinell ar ôl llinell yn dechrau ag ‘Aer’: yr aer ar y traeth ‘rwng Arfon peues a mynwes mor’, yr aer o flaen y ddinas. Yna mae’r llinellau’n dechrau ag ‘Oed’: Lloegr heb gyngor, y llynges ar y dŵr, gwaith Môn a gwaith Bangor, yr ystrad yn goch am Deifi, yr ymladd ffyrnig am alaf wrth Alun." + _C,
        "In the second half every line begins ‘Teyrn’ or ‘Arglwydd’, king or lord. Owain has the strength of Hercules, and Cynddelw says he will never go to another lord against his counsel. It ends with poet and prince greeting each other: ‘Hanpych well o honaf’, hail to you from me." + _C,
        "Yn yr ail hanner mae pob llinell yn dechrau â ‘Teyrn’ neu ‘Arglwydd’. Mae gan Owain rym Ercwl, ac mae Cynddelw yn dweud nad â byth at arglwydd arall yn erbyn ei gyngor. Mae’n gorffen â’r bardd a’r tywysog yn cyfarch ei gilydd: ‘Hanpych well o honaf’." + _C,
        None, ["owain-gwynedd", "cynddelw"], "g:person-owain-gwynedd"),
    "cynddelw-owain-einion": (
        "Owain, of the line of Einion Yrth", "Owain, o hil Einion Yrth", _G, "Owain Gwynedd", "Owain Gwynedd", "owain",
        "‘I exalt the generous one of the line of Einion Yrth’: Owain, victor in the battles of Ceredigion, who gives his wealth to the bards.",
        "‘Ardwyreaf hael o hil Einion Yrth’: Owain, buddugol ym mrwydrau Ceredigion, sy’n rhoi ei gyfoeth i’r beirdd.",
        "It opens ‘Ardwyreaf hael o hil Einiawn Yrth’, of the line of Einion Yrth son of Cunedda, and his gates are never shut. Owain, it says, won the battles of Ceredigion, and the Cymry owe him honour. He gives his wealth to proud bards: ‘a dyryd ei fudd i feirdd’." + _C,
        "Mae’n agor ag ‘Ardwyreaf hael o hil Einiawn Yrth’, ac ni chaeir ei byrth. Enillodd Owain, medd y gerdd, gadau Ceredigion, ac mae’r Cymry’n ddyledus iddo am eu parch. Mae’n rhoi ei gyfoeth i feirdd balch: ‘a dyryd ei fud i feird’." + _C,
        "Cynddelw says he would go to seek this lord, and he names Owain beside Caswallon and Dyfnwal, the old kings of Britain. It ends with the battle of Maes Carned and the strength of the line of Merfyn." + _C,
        "Mae Cynddelw yn dweud yr âi i geisio’r arglwydd hwn, ac mae’n enwi Owain wrth ochr Caswallon a Dyfnwal, hen frenhinoedd Prydain. Mae’n gorffen â gwaith Maes Carned a nerth llinach Merfyn." + _C,
        None, ["owain-gwynedd", "cynddelw"], "g:person-owain-gwynedd"),
    "cynddelw-marwnad-owain": (
        "Cynddelw’s elegy for Owain Gwynedd", "Marwnad Owain Gwynedd gan Gynddelw", ("Sung in 1170", "Canwyd yn 1170"), "Owain Gwynedd", "Owain Gwynedd", "owain",
        "Cynddelw’s long lament for Owain Gwynedd, who died in 1170: the dragon of the prophecy, the lion of the land, the lord of Britain.",
        "Galarnad hir Cynddelw am Owain Gwynedd, a fu farw yn 1170: draig y ddarogan, llew’r wlad, arglwydd Prydain.",
        "‘Cadwedig ym cof codiant o’m arglwydd’: the glory of my lord is kept in memory. Cynddelw mourns the dragon of the old prophecy, the lion of the land, and the sorrow of the bards who have lost their lord." + _C,
        "‘Cadwedig ym cof codiant om arglwyd.’ Mae Cynddelw yn galaru am ddraig yr hen ddarogan, llew’r wlad, a thristwch y beirdd a gollodd eu harglwydd." + _C,
        "Over nearly three hundred lines the elegy names Gwynedd and the Gwyndyd, Môn, Emrys and the whole of Britain, and remembers the hosts Owain led into battle, many as the stars. It ends with a prayer for joy and light for him." + _C,
        "Dros bron i dri chant o linellau mae’r farwnad yn enwi Gwynedd a’r Gwyndyd, Môn, Emrys a holl Brydain, ac yn cofio’r lluoedd a arweiniodd Owain i’r gad, ‘rif ser’. Mae’n gorffen â gweddi am lawenydd a goleuni iddo: ‘Boed llawenyd boed lleufer’." + _C,
        ("It is the longest poem in this part of the old book. Cynddelw had come north to Gwynedd after the death of Madog ap Maredudd in 1160, and Owain was his chief patron for the last ten years of his reign.[[cite:gg-dwb-cynddelw,gg-myv]]",
         "Hi yw’r gerdd hiraf yn y rhan hon o’r hen lyfr. Roedd Cynddelw wedi dod i’r gogledd i Wynedd ar ôl marw Madog ap Maredudd yn 1160, ac Owain oedd ei brif noddwr am ddeng mlynedd olaf ei deyrnasiad.[[cite:gg-dwb-cynddelw,gg-myv]]"),
        ["owain-gwynedd", "cynddelw"], "g:person-owain-gwynedd"),
    "cynddelw-amryson": (
        "The contest for the chief poet’s place in Powys", "Amryson Cynddelw a Seisyll Bryffwrch", _B60, "Madog ap Maredudd, king of Powys", "Madog ap Maredudd, brenin Powys", "madog",
        "Cynddelw’s part in his contest of verse with Seisyll Bryffwrch, for the place of chief poet at the court of Madog ap Maredudd.",
        "Rhan Cynddelw yn ei ymryson â Seisyll Bryffwrch, am bencerddiaeth llys Madog ap Maredudd.",
        "The heading in the printed book says this was a contention between Cynddelw and Seisyll Bryffwrch for the pencerddiaeth, the place of chief poet, at the court of Madog ap Maredudd, and that Cynddelw began it. He praises the riders of the lord of Powys and says it is the bards’ blessing to live in their time." + _C,
        "Mae’r pennawd yn y llyfr printiedig yn dweud mai amryson oedd hwn rhwng Cynddelw a Seisyll Bryffwrch am bencerddiaeth llys Madog ap Maredudd, ac mai Cynddelw a’i dechreuodd. Mae’n moli marchogion arglwydd Powys ac yn dweud mai ‘gwynfyd beird bod yn eu hoes’." + _C,
        "Then he makes his claim: he would be pencerdd, the head of the choir of poets, heard by all. ‘Rym gelwir’, I am called, he says, strong and quick and skilled in song, ‘yn brydydd, yn brifardd dysg’, a poet and a chief bard of learning." + _C,
        "Yna mae’n gwneud ei hawl: byddai’n bencerdd, pen y côr, a glywir yn hysbys. ‘Rym gelwir’, meddai, yn fyrf ac yn fysg ac yn gelfydd, ‘yn brydyd yn brifard dysg’." + _C,
        None, ["madog-ap-maredudd", "cynddelw"], "p:madog-ap-maredudd"),
    "cynddelw-arwyrain-madog": (
        "Cynddelw’s praise of Madog ap Maredudd", "Arwyrain Madog ap Maredudd gan Gynddelw", _B60, "Madog ap Maredudd, king of Powys", "Madog ap Maredudd, brenin Powys", "madog",
        "Cynddelw lifts up Madog of Powys with a song ‘of nine parts’, and calls on the bards to rise and sing with him.",
        "Mae Cynddelw yn dyrchafu Madog o Bowys â chân ‘o naw ran’, ac yn galw ar y beirdd i godi a chanu gydag ef.",
        "‘Ardwyreaf naf o naw ran fy ngherdd’: I exalt the lord with the nine parts of my song. He praises Madog as a hero with the courage of Ogrfan, father of Gwenhwyfar in the old stories, lord as far as the Aran, and calls him ‘Pedrydawg Fadawg’, Madog lord of the four quarters." + _C,
        "‘Ardwyreaf naf o naw ran fy ngherd.’ Mae’n moli Madog fel gwron â gwryd Ogrfan, tad Gwenhwyfar yn yr hen chwedlau, gwledig hyd Aran, ac yn ei alw’n ‘Pedrydawg Fadawg’." + _C,
        "At the end Cynddelw turns to the other poets of the court: ‘Cyfodwch, cenwch genyf o’m ban’, rise and sing with me from my high place, the chief poet of the court leading the song." + _C,
        "Ar y diwedd mae Cynddelw yn troi at feirdd eraill y llys: ‘Cyfodwch cenwch cenyf o’m ban’, y pencerdd yn arwain y gân." + _C,
        None, ["madog-ap-maredudd", "cynddelw"], "p:madog-ap-maredudd"),
    "cynddelw-tri-englyn-madog": (
        "Three englynion to Madog: the court of Llech Ysgar", "Tri englyn i Fadog: llys Llech Ysgar", _B60, "Madog ap Maredudd, king of Powys", "Madog ap Maredudd, brenin Powys", "madog",
        "Three short verses on Madog’s court at Llech Ysgar: its high hill, its strong men, its horns and wine and gold.",
        "Tri phennill byr am lys Madog yn Llech Ysgar: ei fryn uchel, ei wŷr cedyrn, ei gyrn a’i win a’i aur.",
        "‘Madawg a’i ceidw can urdas’: Madog keeps it with honour. The first verse sets the court on a hill without fear or oppression, high in privilege, at Llech Ysgar, a place of the battle-cry." + _C,
        "‘Madawg ai ceidw can urdas.’ Mae’r pennill cyntaf yn gosod y llys ar fryn diormes, bre uchel ei braint, yn Llech Ysgar, lle trydar." + _C,
        "The second fills the hall: many men, strong men, horns, songs after the drinking of wine, bright gold in the hands of the lords. The last says the feast is held there on the holy days, and ends with the name: ‘ym myw Madawg hael’, in the life of generous Madog." + _C,
        "Mae’r ail yn llenwi’r neuadd: lliaws dyn, cedyrn, cyrn, gwawd wedi gwirawd gwin, aur llathr yn llaw deon. Mae’r olaf yn dweud y porthir y wledd yno ar y gwyliau, ac yn gorffen â’r enw: ‘ym myw Madawg hael’." + _C,
        None, ["madog-ap-maredudd", "cynddelw"], "p:madog-ap-maredudd"),
    "cynddelw-englynion-madog": (
        "Englynion to Madog: ‘In the field’", "Englynion i Fadog: ‘Ym maes’", _B60, "Madog ap Maredudd, king of Powys", "Madog ap Maredudd, brenin Powys", "madog",
        "A chain of englynion on the fields of Madog’s battles, each opening ‘Ym maes’, in the field.",
        "Cadwyn o englynion am feysydd brwydrau Madog, pob un yn agor ag ‘Ym maes’.",
        "Verse after verse opens ‘Ym maes’, in the field: the field where the poet rode with a red blade at his thigh, the field of the crosses where the lords rode on bay horses, generous men with swift red swords." + _C,
        "Mae pennill ar ôl pennill yn agor ag ‘Ym maes’: y maes lle marchogodd y bardd â rhudlafn ar ei glun, maes y croesau lle croesodd y deon ar feirch gwinau, haelon â chleddyfau rhuddion clau." + _C,
        "The englynion name Llywelyn, Madog’s son, among the riders, and end with a thought for the life of man: in Madog’s lifetime no one dared cross his border, and there is nothing in the world but from God." + _C,
        "Mae’r englynion yn enwi Llywelyn, mab Madog, ymhlith y marchogion, ac yn gorffen â meddwl am fywyd dyn: ym mywyd Madog ni feiddiai undyn groesi ei derfyn, ac nid oes ‘dim o’r byd namyn o Dduw’." + _C,
        None, ["madog-ap-maredudd", "cynddelw"], "p:madog-ap-maredudd"),
    "cynddelw-teulu-madog": (
        "The war band of Madog", "Englynion i Deulu Madog", ("Made in 1160", "Fe’u lluniwyd yn 1160"), "the war band of Madog ap Maredudd", "teulu Madog ap Maredudd", "teulu",
        "Englynion to Madog’s war band, made when Madog died, on hearing the noise of their grief.",
        "Englynion i deulu Madog, a luniwyd pan fu farw Madog, wrth glywed eu godwrf.",
        "The heading says Cynddelw sang these to the teulu, the war band, of Madog ap Maredudd when Madog died, on hearing their tumult. Every verse opens ‘Godwryf a glywaf’, I hear a tumult: on the plain of Maelienydd, at the bounds of the Saxons." + _C,
        "Mae’r pennawd yn dweud i Gynddelw ganu’r rhain i deulu Madog ap Maredudd pan fu farw Madog, wrth glywed eu godwrf. Mae pob pennill yn agor â ‘Godwryf a glywaf’: ar glawr Maelienydd, wrth derfyn y Saeson." + _C,
        "In each verse the band is ‘teulu Madawc’: like the band of Benlli Gawr, a wall of the dragon, the wall of Britain. The last verse calls them the third of the Three Faithful War Bands of the Triads, their shields holed in the great fighting." + _C,
        "Ym mhob pennill y llu yw ‘teulu Madawc’: fel teulu Benlli Gawr, mur dragon, mur Prydain. Mae’r pennill olaf yn eu galw’n ‘trydyt tri diweir deulu’ y Trioedd, a’u hysgwyddau’n dyllog yn y terfysg mawr." + _C,
        None, ["madog-ap-maredudd", "cynddelw"], "p:madog-ap-maredudd"),
    "cynddelw-englynion-owain-fychan": (
        "Englynion to Owain Fychan ap Madog", "Englynion i Owain Fychan ap Madog", _OF, "Owain Fychan ap Madog", "Owain Fychan ap Madog", "owain-fychan",
        "Englynion to Owain son of Madog ap Maredudd: his battles, his gold, and the bond between poet and lord.",
        "Englynion i Owain fab Madog ap Maredudd: ei frwydrau, ei aur, a’r cwlwm rhwng bardd ac arglwydd.",
        "‘Ywein aer dilein’: Owain, destroyer in battle, with blades beyond number and the rush of blood. He won his land, says Cynddelw, not by sleeping." + _C,
        "‘Ywein aer dilein a dylif yg gawr.’ Enillodd ei dir, medd Cynddelw, nid trwy hunaw, nid trwy gysgu." + _C,
        "Then the poet speaks of himself: Owain has never turned him away, and without him he would not be content. The last verses set Owain in gold, a golden pillar of heroes in battle, and end ‘Ergryd byd bid rhag Ewein’, let the world tremble before Owain." + _C,
        "Yna mae’r bardd yn sôn amdano’i hun: ni throdd Owain ef ymaith erioed, a hebddo ni fyddai’n fodlon. Mae’r penillion olaf yn gosod Owain mewn aur, ‘eurgolofyn arwr’, ac yn gorffen ag ‘Ergryd byd bid rac Ewein’." + _C,
        None, ["madog-ap-maredudd", "cynddelw"], "p:madog-ap-maredudd"),
    "cynddelw-awdl-owain-fychan": (
        "A short awdl to Owain Fychan", "Awdl fer i Owain Fychan", _OF, "Owain Fychan ap Madog", "Owain Fychan ap Madog", "owain-fychan",
        "Three lines to Owain son of Madog: the fine horseman, raised up over all.",
        "Tair llinell i Owain fab Madog: y marchog mygr, wedi’i ddyrchafu uwchlaw pawb.",
        "In the printed book this awdl is only three lines long: ‘Ewein arwyrein yr oroed ar bawb’, Owain raised up over all, a fine horseman, a good lord, of honoured upbringing." + _C,
        "Yn y llyfr printiedig dim ond tair llinell yw’r awdl hon: ‘Ewein arwyrein yr oroet ar bawb’, marchog mygr, arglwydd da, o fagwraeth fygedfawr." + _C,
        "It may be the opening of a longer poem that the old copy did not keep. It stands between Cynddelw’s englynion to Owain and his long praise of him." + _C,
        "Efallai mai dechrau cerdd hwy na chadwodd yr hen gopi mohoni yw hi. Saif rhwng englynion Cynddelw i Owain a’i arwyrain hir iddo." + _C,
        None, ["madog-ap-maredudd", "cynddelw"], "p:madog-ap-maredudd"),
    "cynddelw-arwyrain-owain-fychan": (
        "Cynddelw’s praise of Owain Fychan", "Arwyrain Owain Fychan ap Madog", _OF, "Owain Fychan ap Madog", "Owain Fychan ap Madog", "owain-fychan",
        "Cynddelw lifts up Owain son of Madog: a dragon, a joyful lion, the scourge of Lloegr, his shield known in four languages.",
        "Mae Cynddelw yn dyrchafu Owain fab Madog: draig, llew llawen, dilein Lloegr, ei ysgwyd yn hysbys mewn pedair iaith.",
        "‘Ardwyreaf dreic o drud veith awen’: I exalt a dragon with the long song of a bold muse. Owain is a joyful lion, gold-handed, ‘llary Ywein, Lloegr dilein’, generous Owain, destroyer of Lloegr, and his shield is known in four languages." + _C,
        "‘Ardwyreaf dreic o drud veith awen.’ Mae Owain yn llew llawen, eurllaw, ‘llary ywein lloegyr dilein’, a’i ysgwyd yn hysbys mewn pedair iaith." + _C,
        "Cynddelw ends speaking for himself: he is not poor, for he has his song; the bards ride to Owain on red horses, and the poet would not spend a night without him." + _C,
        "Mae Cynddelw yn gorffen gan sôn amdano’i hun: ‘nyd wyf dlawd om gwawd’; mae’r beirdd yn marchogaeth at Owain ar feirch rhudd, ac ni threuliai’r bardd noson hebddo." + _C,
        None, ["madog-ap-maredudd", "cynddelw"], "p:madog-ap-maredudd"),
    "cynddelw-marwnad-owain-fychan": (
        "Cynddelw’s elegy for Owain Fychan", "Marwnad Owain Fychan ap Madog", ("Sung in 1187", "Canwyd yn 1187"), "Owain Fychan ap Madog", "Owain Fychan ap Madog", "owain-fychan",
        "Cynddelw mourns Owain son of Madog, lord in Mochnant, and the loss of the poets’ patron.",
        "Mae Cynddelw yn galaru am Owain fab Madog, arglwydd ym Mochnant, a cholli noddwr y beirdd.",
        "‘Lleith Ywein’, the death of Owain, a feast for ravens, opens the elegy. Cynddelw speaks of the grief of his kin, the loss of a wise lord of a hundred men, and names Mochnant, his land." + _C,
        "‘Lleith ywein llith brein’ sy’n agor y farwnad. Mae Cynddelw yn sôn am alar ei geraint, colli ‘call argledyr cant’, ac yn enwi Mochnant, ei wlad." + _C,
        "Silence is not easy at his loss, the poet says, and the poets have become captives without him. ‘Och nad byw keinllyw’, alas that the fair leader is not alive." + _C,
        "Nid hawdd tewi o’i golli, medd y bardd, ac mae’r ‘kertoryon neud ynt geith’. ‘Och nad byw keinllyw kynlleith.’" + _C,
        None, ["madog-ap-maredudd", "cynddelw"], "p:madog-ap-maredudd"),
    "rhieingerdd-efa": (
        "Cynddelw’s maiden song for Efa", "Rhieingerdd Efa ferch Madog", _B60, "Efa ferch Madog ap Maredudd", "Efa ferch Madog ap Maredudd", "efa",
        "A rhieingerdd, a song in praise of a noble lady: Efa, daughter of Madog ap Maredudd, fair as the foam of the water.",
        "Rhieingerdd i uchelwraig: Efa, merch Madog ap Maredudd, teg fel ewyn dŵr.",
        "‘Gorvynawc drythyll’, it opens: the poet carries a proud song to the one he praises, as he praised her before. She is like the foam of the water whirled by the wind, her Welsh soft and fair from the court of the valley, as bright as the dawn, as white as the snow on Epynt." + _C,
        "‘Gorvynawc drythyll goruynt a dygaf’, mae’n agor. Mae hi fel ewyn dŵr a drowyd gan y gwynt, ‘Kymraec laesdec o lys dyfrynt’, mor oleu â’r wawr, o liw eira gorwyn Epynt." + _C,
        "The poet names his own work, ‘Rieingert Eua’, Efa’s maiden song, and says his mind is far off in the land of Caerwys, longing for her. It ends asking how long he must go on praying to her." + _C,
        "Mae’r bardd yn enwi ei waith ei hun, ‘Rieingert Eua’, ac yn dweud bod ei gof ymhell ‘yg Caerwys dir’, yn hiraethu amdani. Mae’n gorffen gan ofyn pa hyd y mae’n rhaid iddo ymbil arni." + _C,
        None, ["madog-ap-maredudd", "cynddelw"], "p:madog-ap-maredudd"),
    "cynddelw-corn-llywelyn": (
        "The horn of Llywelyn: englynion to his huntsmen", "Corn Llywelyn: englynion i’w gynyddion", _B60, "the huntsmen of Llywelyn ap Madog", "cynyddion Llywelyn ap Madog", "llywelyn",
        "Cynddelw’s englynion to the huntsmen of Llywelyn ap Madog, for a stag they gave him: verse on the horn of the hunt.",
        "Englynion Cynddelw i gynyddion Llywelyn ap Madog, am garw a roesant iddo: penillion am gorn yr helfa.",
        "The heading says Cynddelw sang these to the huntsmen of Llywelyn son of Madog ap Maredudd, and to his horn, because they had given him a stag. The verses are full of the sound of the hunt: proud the huntsman, loud his cry when the horns are blown together." + _C,
        "Mae’r pennawd yn dweud i Gynddelw ganu’r rhain i gynyddion Llywelyn fab Madog ap Maredudd, ac i’w gorn, am iddynt roi carw iddo. Mae’r penillion yn llawn sŵn yr helfa: ‘pan ganer cyrn cydawr’." + _C,
        "Then every line begins ‘Corn’: the horn of Llywelyn, wide at the mouth and curved at the tip, a horn after the kill, a joyful horn, a horn sounding behind the greyhounds." + _C,
        "Yna mae pob llinell yn dechrau â ‘Corn’: corn Llywelyn, ‘bon ehang blaen hang’, corn wedi llad, corn llawen, corn ‘yn ol gellgwn’." + _C,
        None, ["madog-ap-maredudd", "cynddelw"], "p:madog-ap-maredudd"),
    "cynddelw-marwnad-cadwallon": (
        "Cynddelw’s elegy for Cadwallon ap Madog", "Marwnad Cadwallon ap Madog", ("Sung in 1179", "Canwyd yn 1179"), "Cadwallon ap Madog, lord of Maelienydd", "Cadwallon ap Madog, arglwydd Maelienydd", "cadwallon",
        "A long lament for Cadwallon ap Madog, lord of Maelienydd, which ends in a prayer for his place in heaven.",
        "Galarnad hir am Gadwallon ap Madog, arglwydd Maelienydd, sy’n gorffen â gweddi am ei le yn y nef.",
        "Cynddelw asks God for the gift of song to sing the elegy of Cadwallon, ‘as Morfran sang the elegy of Einion’. He remembers the gifts of his lord, mead and curly-maned horses, and says his tears are many at his death." + _C,
        "Mae Cynddelw yn gofyn i Dduw am ddawn awen ‘y ganu marwnad y gadwallawn, mai pan gant Moruran marwnad Einyawn’. Mae’n cofio rhoddion ei arglwydd, medd a meirch crychrawn, ac yn dweud bod ei ddagrau’n ddigrawn." + _C,
        "Over two hundred lines he mourns the dragon of his people. It ends in Latin and Welsh, ‘Deus Dominus’, praying that God will take Cadwallon, a pillar of the Britons, into the fair home of heaven among the angels." + _C,
        "Dros ddau gant o linellau mae’n galaru am ddraig ei bobl. Mae’n gorffen yn Lladin ac yn Gymraeg, ‘Deus Dominus’, gan weddïo y bydd Duw yn derbyn Cadwallon ‘yg kein adef nef nawt eggylyon’." + _C,
        None, ["cynddelw"], "g:trea-red-book"),
}

FIGS, TEXTS, PAGES = {}, [], {}
_LINKS = [("person-cynddelw.html", "Cynddelw Brydydd Mawr", "Cynddelw Brydydd Mawr"),
          ("texts.html#poems-cynddelw", "Every poem of Cynddelw", "Pob cerdd gan Gynddelw")]
_ORDER = list(_P)


def _next(i):
    n = _ORDER[(_ORDER.index(i) + 1) % len(_ORDER)]
    return [(f"text-{n}.html", _P[n][0], _P[n][1])]


for _id, (_en, _cy, (_den, _dcy), _fen, _fcy, _wk, _sen, _scy, _a_en, _a_cy, _b_en, _b_cy, _th, _ppl, _pic) in _P.items():
    _w = FULL[_id]
    _wh = _WHO[_wk]
    FIGS[f"gg-{_id}"] = full((_en, _cy), _w, [], _WHERE, _MYV)
    TEXTS.append(dict(id=_id, en=_en, cy=_cy, date=_den, dateCy=_dcy, era="medieval", sumEn=_sen, sumCy=_scy,
                      kept=("The Hendregadredd Manuscript (NLW MS 6680B) and other copies, National Library of Wales",
                            "Llawysgrif Hendregadredd (LlGC 6680B) a chopïau eraill, Llyfrgell Genedlaethol Cymru"), pic=_pic))
    _extra = [("text-marwnad-madog.html", "Cynddelw’s elegy for Madog ap Maredudd", "Marwnad Madog ap Maredudd")] if "madog" in _ppl[0] else []
    PAGES[_id] = dict(pEn=[
        "|| Poet | Cynddelw Brydydd Mawr", f"|| For | {_fen}", f"|| Length | {len(_w)} lines in the printed Welsh",
        f"## {_wh[0]}", _wh[2], "## What it says", _a_en, _b_en] + ([_th[0]] if _th else []) + [
        f"!! gg-{_id}", "## The poet", _POET[0], "## The text on this page", _NOTE_EN,
    ], pCy=[
        "|| Bardd | Cynddelw Brydydd Mawr", f"|| I | {_fcy}", f"|| Hyd | {len(_w)} o linellau yn y Gymraeg brintiedig",
        f"## {_wh[1]}", _wh[3], "## Beth mae’n ei ddweud", _a_cy, _b_cy] + ([_th[1]] if _th else []) + [
        f"!! gg-{_id}", "## Y bardd", _POET[1], "## Y testun ar y dudalen hon", _NOTE_CY,
    ], people=_ppl, links=_LINKS + _extra + _next(_id))

FIGS["gg-marwnad-madog"] = full(("Cynddelw’s elegy for Madog ap Maredudd", "Marwnad Madog ap Maredudd"), FULL["marwnad-madog"], [], _WHERE, _MYV)
EXTRA = {"marwnad-madog": (["## The whole poem in Welsh", "!! gg-marwnad-madog", _NOTE_EN], ["## Y gerdd gyfan yn Gymraeg", "!! gg-marwnad-madog", _NOTE_CY])}

_GBT3 = (B, "Nerys Ann Jones and Ann Parry Owen (eds.)", "Gwaith Cynddelw Brydydd Mawr", "Cyfres Beirdd y Tywysogion III and IV, University of Wales Press, Cardiff, 1991 and 1995",
         "The modern edition of all Cynddelw’s poems, with notes.", "Yr argraffiad modern o holl gerddi Cynddelw, gyda nodiadau.")
REFS = {f"text-{_id}": dict(dwb=["cynddelw"], items=[_MYVR, _ANWYL, _GBT3]) for _id in _P}
