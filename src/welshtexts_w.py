"""The old Welsh texts (src/welshtexts.py), part twenty-three: the poems of Y Prydydd Bychan, with Einion ap Madog ap
Rhahawd's awdl to Gruffudd ap Llywelyn and Gwernen ap Clyddno's englynion, in full.

Ifan (17 November 2026): every old Welsh poem up to 1282 on its own page, Welsh in full with a long bilingual guide on
what it says and who it was for. This part gives the poems printed in the Myvyrian after Phylip Brydydd: Y Prydydd
Bychan's elegies and englynion for the lords of Deheubarth, the sons, grandsons and great-grandsons of the Lord Rhys, and his
englynion to Owain Goch of Gwynedd; then Einion ap Madog's awdl and Gwernen's englynion, printed after them. Y Prydydd
Bychan's elegy for Madog has no heading of its own in the Myvyrian, only the poet's name, so it is split from the elegy
for Rhys ap Llywelyn above it. His englynion for Goronwy ab Ednyfed survive only as broken words ('Englynion ar goll')
and get no page. Death dates are checked against Brut y Tywysogion (src/library_texts/brut-tywysogion.json). Same shape
and shared sources as src/welshtexts_v.py. Welsh in src/welshtexts_w_text.py.
"""
from poembox import full
from welshtexts_n import _WHERE, _MYV, _C, _NOTE_EN, _NOTE_CY, _MYVR, _ANWYL
from welshtexts_s import _GBT6
from welshtexts_u import _GBT7
from welshtexts_v import _WHO as _VWHO
from welshtexts_w_text import FULL

CITES = {}
_L = "[[cite:gg-lloyd2,gg-myv]]"


def _w(en, cy, h=("Who it was for", "I bwy y canwyd hi")):
    return (h[0], h[1], en, cy)


_WHO = {
    "rhysieuanc": _VWHO["rhysieuanc"],
    "rhysgryg": _VWHO["rhysgryg"],
    "owain-goch": _VWHO["owain-goch"],
    "maredudd": _w("Maredudd ab Owain was the son of Owain ap Gruffudd and a great-grandson of the Lord Rhys. He held lands in "
                   "Ceredigion and stood with Llywelyn ap Gruffudd in the wars of the 1250s. When he died at Llanbadarn Fawr in "
                   "March 1265, the chronicle called him the defender of all Deheubarth and the counsellor of all Wales; he was "
                   "buried in the chapter house of the monks at Strata Florida." + _L,
                   "Roedd Maredudd ab Owain yn fab i Owain ap Gruffudd ac yn orŵyr i’r Arglwydd Rhys. Daliai diroedd yng "
                   "Ngheredigion a safodd gyda Llywelyn ap Gruffudd yn rhyfeloedd y 1250au. Pan fu farw yn Llanbadarn Fawr ym "
                   "mis Mawrth 1265, galwodd y cronicl ef yn amddiffynnwr holl Ddeheubarth ac yn gynghorwr holl Gymru; fe’i "
                   "claddwyd yng nghabidyldy’r mynachod yn Ystrad Fflur." + _L),
    "owain": _w("Owain ap Gruffudd was a son of Gruffudd ap Rhys and a grandson of the Lord Rhys. With his brother Rhys Ieuanc "
                "he won back lands in Deheubarth, and when Rhys died in 1222 Owain took a share of his lands. The chronicle "
                "calls him wise, generous and praiseworthy. He died at Strata Florida in January 1236 and was buried beside his "
                "brother in the chapter house of the monks. His son was Maredudd ab Owain." + _L,
                "Roedd Owain ap Gruffudd yn fab i Ruffudd ap Rhys ac yn ŵyr i’r Arglwydd Rhys. Gyda’i frawd Rhys Ieuanc "
                "enillodd diroedd yn y Deheubarth yn ôl, a phan fu farw Rhys yn 1222 cafodd Owain ran o’i diroedd. Mae’r "
                "cronicl yn ei alw’n ddoeth, yn hael ac yn glodfawr. Bu farw yn Ystrad Fflur ym mis Ionawr 1236 ac fe’i "
                "claddwyd wrth ochr ei frawd yng nghabidyldy’r mynachod. Ei fab oedd Maredudd ab Owain." + _L),
    "morgan": _w("Morgan was a son of the Lord Rhys. The chronicle says that at the end of 1251 he died at Strata Florida, "
                 "after taking the habit of a monk. The poem calls him the son of Rhys, ‘Mab rys’, of the golden line of the "
                 "Lord Rhys, and the armoured hawk of Dinefwr, his father’s old court." + _L,
                 "Roedd Morgan yn fab i’r Arglwydd Rhys. Mae’r cronicl yn dweud iddo farw ar ddiwedd 1251 yn Ystrad Fflur, wedi "
                 "cymryd abid mynach. Mae’r gerdd yn ei alw’n ‘Mab rys’, o ‘eurglawr yr arglwyt rys’, ac yn "
                 "‘Llurycwalch dinefwr’, hen lys ei dad." + _L),
    "cynan": _w("The heading names him Cynan ap Hywel. The poem calls him the leader of Dyfed, ‘Pennyadur dewrvur dyued’, a "
                "raider of England and its foe, who made war in Rhos; his warband have lost their lord, and the poets ask what "
                "they will do now." + _C,
                "Mae’r pennawd yn ei enwi’n Gynan ap Hywel. Mae’r gerdd yn ei alw’n ‘Pennyadur dewrvur dyued’, yn ‘Preityad "
                "lloegyr’ ac yn ‘Gelyn lloegyr’, a wnaeth ryfel yn Rhos; collodd ei osgordd ei harglwydd, ac mae’r beirdd yn "
                "gofyn beth a wnânt yn awr." + _C),
    "rhysfoel": _w("The heading names them Rhys Foel and Samson, sons of Meurig. The poem mourns the two together and ties them "
                   "to Llannarth in Ceredigion, ‘llawr llannarth’: two brothers of a family of lords there, known only from this "
                   "elegy." + _C,
                   "Mae’r pennawd yn eu henwi’n Rhys Foel a Samson, meibion Meurig. Mae’r gerdd yn galaru am y ddau ynghyd ac yn "
                   "eu cysylltu â Llannarth yng Ngheredigion, ‘llawr llannarth’: dau frawd o deulu o arglwyddi yno, a "
                   "adwaenir o’r farwnad hon yn unig." + _C),
    "rhysllyw": _w("The heading names him Rhys ap Llywelyn. The poem calls him ‘Vab llywelyn’, the dragon of Gwynionydd in "
                   "Ceredigion, and a steward, ‘distein’, a high officer of a lord’s court. It ends with the cold news coming to "
                   "‘euruab ywein’, the golden son of Owain: probably Maredudd ab Owain, his lord." + _C,
                   "Mae’r pennawd yn ei enwi’n Rhys ap Llywelyn. Mae’r gerdd yn ei alw’n ‘Vab llywelyn’, yn ‘dreic gwynnyonyt’ "
                   "ac yn ‘distein’, swyddog uchel yn llys arglwydd. Mae’n gorffen gyda’r newydd oer yn dod at ‘euruab ywein’: "
                   "Maredudd ab Owain, ei arglwydd, mae’n debyg." + _C),
    "madog": _w("The poem names him ‘Madawc mon’ and tells of a man who served a lord: he fell wounded before his eagle, ‘ger "
                "bron y eryr’, and he was always about his lord’s business. In the Myvyrian his elegy follows Rhys ap "
                "Llywelyn’s with only the poet’s name for a heading, so nothing more of him is recorded." + _C,
                "Mae’r gerdd yn ei enwi’n ‘Madawc mon’ ac yn sôn am ŵr a wasanaethai arglwydd: fe’i clwyfwyd ‘ger bron y "
                "eryr’, ac roedd bob amser ar neges ei arglwydd. Yn y Myvyrian daw ei farwnad ar ôl marwnad Rhys ap "
                "Llywelyn gydag enw’r bardd yn unig yn bennawd, felly ni chofnodir dim mwy amdano." + _C),
    "bleddyn": _w("The heading names him Bleddyn Dwywg, ‘Bletynt Dwywc’. He is known only from this short elegy: a man true to "
                  "his word all his life, generous and brave, mourned by a poet who loved him." + _C,
                  "Mae’r pennawd yn ei enwi’n Fleddyn Dwywg, ‘Bletynt Dwywc’. Fe’i hadwaenir o’r farwnad fer hon yn unig: gŵr "
                  "cywir ei air ar hyd ei oes, hael a dewr, y galarodd bardd a’i carai amdano." + _C),
    "gwen": _w("The heading names him Gwên ap Goronwy. The poem calls him a lord of the lords of Powys, ‘Vnben o vnbyn powys’, "
               "fierce against the English, and a patron who fed the poets who praised him." + _C,
               "Mae’r pennawd yn ei enwi’n Wên ap Goronwy. Mae’r gerdd yn ei alw’n ‘Vnben o vnbyn powys’, yn ‘wenwynic wrth "
               "seis’, ac yn noddwr a fagai’r beirdd a’i molai." + _C),
    "llywap": _w("The heading names him Llywelyn ap Rhys. The poem mourns a lord with children, quiet and wise in counsel, who "
                 "rode to battle ‘Yn llyw coch a melyn’, a leader in red and yellow." + _C,
                 "Mae’r pennawd yn ei enwi’n Llywelyn ap Rhys. Mae’r gerdd yn galaru am arglwydd â phlant, tawel a doeth ei "
                 "gyngor, a farchogai i’r gad ‘Yn llyw coch a melyn’." + _C),
    "blegywryd": _w("The heading names him Blegywryd. The poem says he lies at Strata Florida, ‘llan ystrat flur’, the abbey "
                    "where the princes of Deheubarth were buried, and that God has chosen him for heaven." + _C,
                    "Mae’r pennawd yn ei enwi’n Flegywryd. Mae’r gerdd yn dweud ei fod yn gorwedd yn ‘llan ystrat flur’, yr "
                    "abaty lle claddwyd tywysogion y Deheubarth, a bod Duw wedi ei ddewis i’r nef." + _C),
    "gruffudd": _w("Gruffudd ap Llywelyn was the eldest son of Llywelyn the Great, by Tangwystl. A great warrior, he was held in "
                   "prison from 1228 to 1234; after his father’s death he was held again, from 1241 by Henry III in London, and "
                   "on 1 March 1244 he fell to his death trying to escape from the Tower of London on a rope. He was the father "
                   "of Owain Goch, Llywelyn ap Gruffudd and Dafydd." + _L,
                   "Roedd Gruffudd ap Llywelyn yn fab hynaf i Lywelyn Fawr, o Dangwystl. Yn rhyfelwr mawr, fe’i cadwyd yn y "
                   "carchar o 1228 hyd 1234; wedi marw ei dad fe’i daliwyd eto, o 1241 gan Harri III yn Llundain, ac ar 1 "
                   "Mawrth 1244 syrthiodd i’w farw wrth geisio dianc o Dŵr Llundain ar raff. Ef oedd tad Owain Goch, Llywelyn "
                   "ap Gruffudd a Dafydd." + _L),
    "death": _w("These englynion are for everyone who hears them. They ask where the dead have gone, and end by calling on "
                "Jesus." + _C,
                "Mae’r englynion hyn i bawb sy’n eu clywed. Maent yn gofyn i ble’r aeth y meirw, ac yn gorffen drwy alw ar "
                "Iesu." + _C),
}

_POETS = {
    "pb": ("Y Prydydd Bychan", "Y Prydydd Bychan",
           "Y Prydydd Bychan, ‘the little poet’, sang between about 1220 and 1270 in Deheubarth, for the sons, grandsons and "
           "great-grandsons of the Lord Rhys and the men of their courts: Rhys Ieuanc, Owain ap Gruffudd and his son Maredudd, "
           "Rhys Gryg and Morgan ap Rhys. The heading of one of his poems calls him ‘o Deheubarth’, of Deheubarth, when he "
           "sang to Owain Goch of Gwynedd. Most of his work is elegy, in chains of englynion, each one taking up the last word "
           "of the one before." + _C,
           "Canai’r Prydydd Bychan rhwng tua 1220 a 1270 yn y Deheubarth, i feibion, wyrion a gorwyrion yr Arglwydd Rhys a gwŷr eu "
           "llysoedd: Rhys Ieuanc, Owain ap Gruffudd a’i fab Maredudd, Rhys Gryg a Morgan ap Rhys. Mae pennawd un o’i gerddi "
           "yn ei alw’n fardd o Ddeheubarth pan ganodd i Owain Goch o Wynedd. Marwnadau yw’r rhan fwyaf o’i waith, mewn "
           "cadwyni o englynion, pob un yn codi gair olaf yr un o’i flaen." + _C),
    "em": ("Einion ap Madog ap Rhahawd", "Einion ap Madog ap Rhahawd",
           "Einion ap Madog ap Rhahawd sang in the first half of the 1200s. One poem of his survives, this awdl to Gruffudd "
           "ap Llywelyn, all on the one rhyme ‘-wg’." + _C,
           "Canai Einion ap Madog ap Rhahawd yn hanner cyntaf y 1200au. Un gerdd o’i eiddo sydd wedi goroesi, yr awdl hon i "
           "Ruffudd ap Llywelyn, i gyd ar yr un odl ‘-wg’." + _C),
    "gw": ("Gwernen ap Clyddno", "Gwernen ap Clyddno",
           "Gwernen ap Clyddno is known only from these englynion, printed among the Poets of the Princes in the Myvyrian."
           + _C,
           "Adwaenir Gwernen ap Clyddno o’r englynion hyn yn unig, a argraffwyd ymhlith Beirdd y Tywysogion yn y "
           "Myvyrian." + _C),
}

_D = {"22": ("Made in 1222", "Fe’i lluniwyd yn 1222"),
      "mar": ("Made between 1236 and 1265", "Fe’i lluniwyd rhwng 1236 a 1265"),
      "65": ("Made in 1265", "Fe’i lluniwyd yn 1265"),
      "own": ("Made before 1236", "Fe’i lluniwyd cyn 1236"),
      "35": ("Made in 1236", "Fe’i lluniwyd yn 1236"),
      "34": ("Made in 1234", "Fe’i lluniwyd yn 1234"),
      "51": ("Made in 1251", "Fe’i lluniwyd yn 1251"),
      "pb": ("Made between about 1220 and 1270", "Fe’i lluniwyd rhwng tua 1220 a 1270"),
      "og": ("Made between 1246 and 1282", "Fe’i lluniwyd rhwng 1246 a 1282"),
      "em": ("Made before 1244", "Fe’i lluniwyd cyn 1244"),
      "age": ("Made in the age of the princes", "Fe’i lluniwyd yn oes y tywysogion")}

_MAR = ("Maredudd ab Owain", "Maredudd ab Owain")
# id: (EN, CY, date, for EN, for CY, who, poet, sum EN, sum CY, a EN, a CY, b EN, b CY, people, picture)
_P = {
    "pb-marwnad-rhys-ieuanc": ("Y Prydydd Bychan’s elegy for Rhys Ieuanc", "Marwnad Rhys Ieuanc gan y Prydydd Bychan", "22",
        "Rhys Ieuanc, grandson of the Lord Rhys", "Rhys Ieuanc, ŵyr yr Arglwydd Rhys", "rhysieuanc", "pb",
        "‘Colled gwr arwr’: linked englynion for the young lord of Deheubarth, a wall of the host in iron armour, whose broken shield the poets mourn.",
        "‘Colled gwr arwr’: englynion cadwynog i arglwydd ifanc y Deheubarth, mur llu mewn arfwisg haearn, y mae’r beirdd yn galaru am ei darian ddrylliedig.",
        "‘Colled gwr arwr aruawc chwyrn yg cad’, the loss of a hero, armed and swift in battle, the poem begins: a man in strong iron, ‘Yg cadarnwisc heyrn’, the wall of the host, a golden king. He came of a line of mead-horns, ‘Mab metgyrn’, a gentle and generous king; he was the son of Gruffudd of the red blade, ‘Mab gruffut llauynrut’, who led the hosts of Rhos, ‘Rys gyrchyad tra moroet’, Rhys who struck across the seas.",
        "‘Colled gwr arwr aruawc chwyrn yg cad / Yg cadarnwisc heyrn’, mae’r gerdd yn dechrau: ‘Mur toryf aerdoryf eurdeyrn’. Roedd yn ‘Mab metgyrn teyrn tawel ut mwynuawr’, yn ‘Mab gruffut llauynrut lluoet ros gyrcheid’, yn ‘Rys gyrchyad tra moroet’.",
        "Each englyn takes up the last words of the one before. Rhys was a man of armies, the dawn of hosts; the poet likens him to Gwalchmai, a lion of the war-cry with a broad shield. He spread a feast for the ravens, ‘arlwy gwlet branhes’, before peace was bought, and fame came to him before his grave. ‘Doeth y ueirt oe vyned’: his poets grieve at his going, for the great shield of the host, ‘Am ysgwyt gawr vawr vur ked’, broken now.",
        "Mae pob englyn yn codi geiriau olaf yr un o’i flaen. Roedd Rhys yn ‘Gwr bytin gwawr bytinoet’; mae’r bardd yn ei gymharu â ‘gwalchmei’, yn ‘Llew gawr ysgwyduawr’. Gwnâi ‘arlwy gwlet branhes / Kyn prynu tangnhefet’, ac roedd yn ‘Penn clod kyn noe vod yw vet’. ‘Doeth y ueirt oe vyned / Am ysgwyt gawr vawr vur ked / Am ysgwyd vriwdoll golled’.",
        ["yr-arglwydd-rhys"], "g:place-strataflorida"),
    "pb-maredudd-aestromrut": ("Y Prydydd Bychan’s englynion to Maredudd ab Owain: the red shield", "Englynion y Prydydd Bychan i Faredudd ab Owain: ‘Maredut aestromrut’", "mar",
        _MAR[0], _MAR[1], "maredudd", "pb",
        "‘Maredut aestromrut’: Maredudd of the heavy red shield and the sharp spear, the warrior hawk who kept his fine land by battle.",
        "‘Maredut aestromrut’: Maredudd y darian goch drom a’r waywffon lem, y gwalch rhyfel a gadwodd ei wlad deg drwy frwydr.",
        "‘Maredut aestromrut troch’, Maredudd of the heavy red shield, the englynion open, with a sharp spear, ‘Par awchlym’, a golden lion in the war-cry of blades. He is the son of Owain, ‘Mab ywein’, quick to the land of the ravens; a fierce dragon who kept his fine land by battle, ‘Gwychwlad o gad a gedwis’.",
        "‘Maredut aestromrut troch / Par awchlym wych lith gwyach’, mae’r englynion yn agor: ‘Eurwawr llew yg gawr llauyndrwch’. Mae’n ‘Mab ywein bro goeluein brys’, yn ‘Gwychyrlym dreic’, a ‘Gwychwlad o gad a gedwis’.",
        "‘Cadw varedut’, keep Maredudd, the poet prays, the strong one of the golden host. His sword is bright in his bravery, his fame and victory and arms are proud; he is the golden warden of the fort. The englynion end on his horsemanship, ‘Oesawc varchawc veirch gydueid’, his proud red shield, and the lord himself: ‘Rutbar vawruar varedut’, Maredudd of the red spear and the great wrath.",
        "‘Cadw varedut cadyr eurdoryf’, mae’r bardd yn gweddïo. Mae’n ‘Balch glod ac aruod ac aryf’, yn ‘Eurvro gadw gadarn dinac’. Mae’r englynion yn gorffen ar ei farchogaeth, ‘Oesawc varchawc veirch gydueid’, ar ‘Aes valchliw rut eurvriw’, ac ar yr arglwydd ei hun: ‘Rutbar vawruar varedut’.",
        [], "g:place-dinefwr"),
    "pb-maredudd-prut": ("Y Prydydd Bychan’s englynion to Maredudd ab Owain: the pillar of the Welsh", "Englynion y Prydydd Bychan i Faredudd ab Owain: ‘colofyn kymry’", "mar",
        _MAR[0], _MAR[1], "maredudd", "pb",
        "‘Gwlad roc diofyn colofyn kymry’: Maredudd as the fearless pillar of the Welsh, an eagle of brave men, generous to his poet.",
        "‘Gwlad roc diofyn colofyn kymry’: Maredudd yn golofn ddi-ofn y Cymry, eryr y dewrion, hael wrth ei fardd.",
        "‘Maredut ut prut praflu’, Maredudd, wise lord of a mighty host, the englynion begin, and the poet thanks him: ‘Kefeis nyd kyfyg dy vro’, I have had of you, your land is not narrow. He is a wise ruler of a wide realm, and the fearless pillar of the Welsh, ‘diofyn colofyn kymry’; a proud Welsh hawk, a dragon of lords, a hero swift of hand.",
        "‘Maredut ut prut praflu / Kefeis nyd kyfyg dy vro’, mae’r englynion yn dechrau. Mae’n ‘Gwledic doeth kyuoeth kyfa’, yn ‘diofyn colofyn kymry’, yn ‘Kymreisc walch balch bennadur’, yn ‘Dreic vnbynn aervyn arwr’.",
        "He is the son of Owain of the great uproar, ‘Mab ywein mawrdwryf’; the poet’s lord is joyful, but hard against his enemies, ‘Gwrth gas wrth y gassogyon’, and every land he fights over is laid waste. He is the golden pillar of battle, ‘Eurbost cad’, a strong eagle of brave men, ‘Eryr cadyr dewrwyr kadarn’, and the englynion close on Maredudd himself, proud and wise.",
        "Mae’n ‘Mab ywein mawrdwryf arraet’; mae ‘Gwr yw uy llyw gorllawen’, ond ‘Gwrth gas wrth y gassogyon’, a ‘Diffeith pob gwlad gad gynnyt’. Mae’n ‘Eurbost cad aerbyst kedyrn’, yn ‘Eryr cadyr dewrwyr kadarn’, ac mae’r englynion yn cau ar Faredudd ei hun: ‘Balchgoeth uawrdoeth varedut’.",
        [], "g:holy-llanbadarn"),
    "pb-maredudd-oesuyrr": ("Y Prydydd Bychan’s englynion to Maredudd ab Owain: the wisdom of Uthr’s son", "Englynion y Prydydd Bychan i Faredudd ab Owain: ‘Pwyll mab vthyr’", "mar",
        _MAR[0], _MAR[1], "maredudd", "pb",
        "Maredudd with ‘Pwyll mab vthyr’, the wisdom of Arthur son of Uthr: a dragon called the turmoil of England, to whom hostages are given.",
        "Maredudd â ‘Pwyll mab vthyr’: draig a elwir yn derfysg Lloegr, y rhoddir gwystlon iddo.",
        "‘Oesuyrr dy alon’, short-lived are your enemies, Maredudd, the englynion open. He has the wisdom of the son of Uthr, ‘Pwyll mab vthyr’, King Arthur, a lord terrible on the hillside, his spear breaking in the colour of blood. Of the line of Owain, he has the right to every land; the poet sees his host feeding the ravens, the men of Bernicia falling, and the dragon blades flashing.",
        "‘Oesuyrr dy alon aesuriw varedut’, mae’r englynion yn agor. Mae ganddo ‘Pwyll mab vthyr rwyf aruthr riw’, yn ‘Pwyllawc par dryllyawc’; mae’n ‘Hil ywein hawl fynnu / Pob gwlad’. Mae’r bardd yn ei weld ‘Yn llu yth weled yn llithyaw branhes / A bryneich yn cwytaw’, a’r ‘llafneu dreiclyaw’.",
        "He is called the turmoil of England, ‘Teruysc lloegyr y gelwir’; Welsh hostages are given to him, ‘Kymreisc wystlon a wystlir’, and the Welsh yield him land. Maredudd is a lord of gifts who shields the host from England, a dragon whom no one can match. The poet ends with a wish for him: ‘Ath gynnhar wlad yth gynnhoes’, may your land love you all your life.",
        "‘Teruysc lloegyr y gelwir / Kymreisc wystlon a wystlir’, a ‘Kymry ae dyry roc dir’. Mae Maredudd yn ‘mawrvut meic’, yn ‘Ardwy llu’, yn ‘Dreic agkynnwys’. Mae’r bardd yn gorffen â dymuniad: ‘Ath gynnhar wlad yth gynnhoes’.",
        [], "g:place-dinefwr"),
    "pb-maredudd-gwalch": ("Y Prydydd Bychan’s englynion to Maredudd ab Owain: the hawk of Tewdwr’s line", "Englynion y Prydydd Bychan i Faredudd ab Owain: ‘Gwalch o lin dewdwr’", "mar",
        _MAR[0], _MAR[1], "maredudd", "pb",
        "‘Gwalch dewrualch o lin dewdwr’: Maredudd the hawk of the line of Tewdwr, whose seven battles left no ground in Dyfed untrodden.",
        "‘Gwalch dewrualch o lin dewdwr’: Maredudd, gwalch llinach Tewdwr, na adawodd ei saith brwydr unman yn Nyfed heb ei sathru.",
        "‘Gwalch’, hawk, each of the first three lines of the first englyn begins: a hawk with a great following, a hawk of the golden shield, a brave proud hawk of the line of Tewdwr, ‘o lin dewdwr’, the old kings of Deheubarth. His word is unbroken like a relic of the faith, ‘Didwn y eir ual creir cred’, and his spear is fierce as a wild dragon’s.",
        "‘Gwalch yssym amyl y niuer / Gwalch eurgalch aergun gyuor / Gwalch dewrualch o lin dewdwr’, mae’r englyn cyntaf yn dechrau. Mae ‘Didwn y eir ual creir cred’, a ‘Twn y bar dreic anwar drud’.",
        "The son of Owain went out for great fame, the poet says, and there was no place on the floor of Dyfed, ‘Ny bu le ar lawr dyued’, that his seven battles did not tread. His hand is calm on the red blade; he is a lion who will not let England rest, and neither the English nor force nor death can hold him: ‘Nys geill seis na threis na thranc’.",
        "‘Aeth mab ywein prein prifglod’, ac ‘Ny bu le ar lawr dyued / Ny bei sathyr gan y seithgad’. Mae ‘Difraw y law ar lafyn rut’; mae’n ‘Llew ny ad lloegyr’, a ‘Nys geill seis na threis na thranc’. Mae’n gorffen: ‘Mut mwynfut mygyr gwaerut gwalch’.",
        [], "g:place-dinefwr"),
    "pb-maredudd-fragment": ("Y Prydydd Bychan’s englynion to Maredudd ab Owain: a fragment", "Englynion y Prydydd Bychan i Faredudd ab Owain: dryll", "mar",
        _MAR[0], _MAR[1], "maredudd", "pb",
        "Only one englyn survives of a longer chain for Maredudd, the battle dragon at the head of his host; the rest is lost.",
        "Dim ond un englyn sydd ar ôl o gadwyn hwy i Faredudd, draig y gad ar flaen ei lu; collwyd y gweddill.",
        "This chain of englynion for Maredudd ab Owain is broken: the Myvyrian prints one englyn and the first words of the next, and then notes that the rest is lost. What survives is a picture of the lord leading his men. ‘Kyrch a due uy llyw llew gwyth’, my lord, a lion of wrath, led an attack, the battle of Maredudd.",
        "Mae’r gadwyn hon o englynion i Faredudd ab Owain yn ddrylliog: mae’r Myvyrian yn argraffu un englyn a geiriau cyntaf y nesaf, ac yna’n nodi bod y gweddill ar goll. Darlun o’r arglwydd yn arwain ei wŷr sydd ar ôl: ‘Kyrch a due uy llyw llew gwyth / Kad vt uaredut valch deith’.",
        "‘Oet aerdreic penn eic pann aeth’, he was a battle dragon at the head of his host when he went out, and ‘Oet agro pennuro pan doeth’, when he came back. The last line breaks off after three words, ‘Doeth brut varedut’, wise Maredudd, and there the copy ends.",
        "‘Oet aerdreic penn eic pann aeth / Oet agro pennuro pan doeth’. Mae’r llinell olaf yn torri ar ôl tri gair, ‘Doeth brut varedut’, ac yno mae’r copi’n gorffen.",
        [], "g:holy-llanbadarn"),
    "pb-marwnad-maredudd": ("Y Prydydd Bychan’s elegy for Maredudd ab Owain", "Marwnad Maredudd ab Owain gan y Prydydd Bychan", "65",
        _MAR[0], _MAR[1], "maredudd", "pb",
        "‘Am varedut vut vawrged’: grief for Maredudd, wall of the townsfolk, of the line of Rhys ap Tewdwr, who struck at Dinbych.",
        "‘Am varedut vut vawrged’: galar am Faredudd, mur y dinasyddion, o linach Rhys ap Tewdwr, a ymosododd ar Ddinbych.",
        "‘Am varedut vut vawrged’, for Maredudd of the great gifts, the poem begins, woe to his kindred: the loss of a lord came like poison. Maredudd was the wall of the townsfolk, ‘mur dineswr’, a fighter in Rhos of the line of Rhys ap Tewdwr, ‘O lin rys ab Tewdwr’. ‘Maredut men na welir’: Maredudd who is not seen now, woe to his people and his land.",
        "‘Am varedut vut vawrged / Gwae y genetyl gwawr gogoned’, mae’r gerdd yn dechrau. Roedd Maredudd yn ‘mur dineswr’, yn ‘gynnifwr ar ros / O lin rys ab Tewdwr’. ‘Maredut men na welir / Mygyrdrud gwae y dud ae dir’.",
        "He had the bearing of his father Owain, ‘Rwysc ywein’; he attacked Dinbych, ‘Dinbych y kyrchws’, with an attack that would not turn back, against the English town. He was fair, ‘Oet tec’, bright in purpose and worthy of praise; brave Maredudd, ‘Oet glew maredut’, with a spear like a lion’s in his hand. The poem ends where it began, on a great loss: ‘Aruoll mawrgoll maredut’.",
        "Roedd ganddo ‘Rwysc ywein’; ‘Dinbych y kyrchws kyrch diatrec prut’, yn erbyn y ‘dyfyndref saesnec’. ‘Oet tec rwyf rwysc oliffer / Oet cleu darpar clod dirper / Oet glew maredut’. Mae’r gerdd yn gorffen lle dechreuodd, ar golled fawr: ‘Aruoll mawrgoll maredut’.",
        [], "g:place-strataflorida"),
    "pb-owain-ap-gruffudd": ("Y Prydydd Bychan’s englynion to Owain ap Gruffudd", "Englynion y Prydydd Bychan i Owain ap Gruffudd ap Rhys", "own",
        "Owain ap Gruffudd ap Rhys", "Owain ap Gruffudd ap Rhys", "owain", "pb",
        "‘Ywein rutlein rot edmyc’: Owain of the red spear, destroyer of England, feeder of ravens, a dragon of whom no one need fear.",
        "‘Ywein rutlein rot edmyc’: Owain y waywffon goch, distryw Lloegr, porthwr brain, draig ddiogel.",
        "‘Ywein rutlein rot edmyc’, Owain of the red spear, famous for his gifts, the englynion begin: a king of the slain, a fortress of a kingdom. ‘Doeth id yth wlad leityad leifyn’, a killer of men has come to your land, the poet tells him, tribute across the seas; the lord of Dyfed spends his wealth in fear of you.",
        "‘Ywein rutlein rot edmyc / Ged ysgein gad ddiysgoc’, mae’r englynion yn dechrau: ‘Teyrnet leith’, ‘Teyrnas dinas dinac’. ‘Doeth id yth wlad leityad leifyn / Trethoet tros uoroet’, a ‘Treul ked rwyf dyfed rac dy ofyn’.",
        "He is the destroyer of England, ‘Lloegyr distryw’, a fine strong leader; ‘Ywein borthyad brein’, Owain who feeds the ravens. ‘Dragon a volafy’, a dragon I praise, the poet says, a dragon called safe; he is the bound of the Angles, a shield for the borders, his spear pouring blood like a waterfall, ‘gwaed raeadyr’. The chain ends on his name: ‘Rwyf gawr awytuawr ywein’.",
        "Mae’n ‘Lloegyr distryw cadarnllyw coeth’; ‘Ywein borthyad brein bronddor’. ‘Dragon a volafy naf ner / Dreic ddiogel y gelwir’; mae’n ‘Teruysc eingyl’, ‘Teruyn gadw taryan’, ac mae ‘gwaed raeadyr’ o’i waywffon. Mae’r gadwyn yn gorffen ar ei enw: ‘Rwyf gawr awytuawr ywein’.",
        [], "g:place-dinefwr"),
    "pb-marwnad-owain-ap-gruffudd": ("Y Prydydd Bychan’s elegy for Owain ap Gruffudd", "Marwnad Owain ap Gruffudd ap Rhys gan y Prydydd Bychan", "35",
        "Owain ap Gruffudd ap Rhys", "Owain ap Gruffudd ap Rhys", "owain", "pb",
        "‘Neud marw ywein’: Owain is dead and his bed is the earth; a poet who has lost his lord asks that heaven be his end.",
        "‘Neud marw ywein’: mae Owain wedi marw a’r pridd yw ei wely; mae bardd a gollodd ei arglwydd yn gofyn mai’r nef fydd ei ddiwedd.",
        "‘Gwr kymrwyn y dwyn gwawr kymry neud marw’, a man of sad taking, the lord of the Welsh is dead, the poem opens: ‘Ywein prein neud prit wely’, Owain of the ravens, his bed is clay. ‘arglwyt’, my lord, the poet calls him: generous, red-swordsman, I have lost him. Owain was the wall of his people and their land; ‘Vy naf poed nef y diwet’, my lord, may heaven be his end.",
        "‘Gwr kymrwyn y dwyn gwawr kymry neud marw / Ywein prein neud prit wely’, mae’r gerdd yn agor. ‘Vy by arglwyt rwyt rut glet ry golleis’, medd y bardd. Roedd Owain yn ‘vur glyw a gwlet’; ‘Vy naf poed nef y diwet’.",
        "Tears fall from longing, ‘Hidyl uyt deigr o hiraeth’; he was a battle dragon at the head of his host when he went. He was fair, a golden pillar, mighty, a youth both fierce in war and gentle; now the ruler of kings is not alive, he is in his grave, ‘Teyrnllyw nyd byw neud bed’. The poet mourns the wall of the shore of Llwchwr and the lion of Dinefwr, and ends on Owain’s long fame: ‘Meith bias yn was ac yn wr’, long his honour, as a youth and as a man.",
        "‘Hidyl uyt deigr o hiraeth’; ‘Aerdreic oet benn eic ban aeth’. ‘Oet tec eurbost’, ‘Oet aergwyn oet oergwyn was’; yn awr ‘Teyrnllyw nyd byw neud bed’. Mae’r bardd yn galaru am y ‘mur traeth llychwr’ ac am ‘Llew gwychddrud dineuwr’, ac yn gorffen: ‘Meith bias yn was ac yn wr’.",
        [], "g:place-strataflorida"),
    "pb-marwnad-rhys-gryg": ("Y Prydydd Bychan’s elegy for Rhys Gryg", "Marwnad Rhys Gryg gan y Prydydd Bychan", "34",
        "Rhys Gryg, son of the Lord Rhys", "Rhys Gryg, mab yr Arglwydd Rhys", "rhysgryg", "pb",
        "‘Llawer deigyr’: many tears for Rhys Gryg, lord of Dinefwr, buried beside St Davids, a king in iron whose hand was a relic to his hosts.",
        "‘Llawer deigyr’: llawer deigryn am Rys Gryg, arglwydd Dinefwr, a gladdwyd ger Tyddewi, brenin mewn haearn yr oedd ei law’n grair i’w luoedd.",
        "‘Llawer deigyr hydyruer ar hynt’, many a strong tear runs, the poem begins, for Rhys at the churchyard. He was the ruler of Dinefwr, a lion in battle, king and king’s right, ‘brenhin ae breint’; Rhys was a king of wealth and a feeder of ravens. ‘Neud aeth’, the dragon has gone, and the poet is in grief, a captive of sorrow.",
        "‘Llawer deigyr hydyruer ar hynt / Hityl am rys ryssua mynwent’, mae’r gerdd yn dechrau. Roedd yn ‘Llyw dinefwr’, yn ‘Llew trin ae brenhin ae breint’; roedd ‘Breinyawc rys brenhin kyuoeth / Brein borthyad’. ‘Neud ethym am dreic neud aeth’, ac mae’r bardd ‘ym brwyn’.",
        "‘Aeth rys uab rys’, Rhys son of Rhys has gone to his end, ‘Ger myniw’, beside St Davids. The poet remembers seeing him, a king in iron, ‘Teyrn yn heyrn’, the ruler of a host all his life, and proud and hoarse of speech, ‘Balchgryc barabyl’, playing on the name Gryg, the hoarse. The poem ends: ‘Creir oet y luoet y law’, his hand was a relic to his hosts.",
        "‘Aeth rys uab rys ros breityaw / Yw diwet’, ‘Ger myniw’. Mae’r bardd yn cofio ei weld, ‘Teyrn yn heyrn yn hart’, ‘Rwyf llu tra vu y vywyd’, ac yn ‘Balchgryc barabyl’, gan chwarae ar yr enw Gryg. Mae’r gerdd yn gorffen: ‘Creir oet y luoet y law’.",
        ["rhys-gryg", "yr-arglwydd-rhys"], "g:place-stdavids"),
    "pb-marwnad-morgan": ("Y Prydydd Bychan’s elegy for Morgan ap Rhys", "Marwnad Morgan ap Rhys gan y Prydydd Bychan", "51",
        "Morgan, son of the Lord Rhys", "Morgan, mab yr Arglwydd Rhys", "morgan", "pb",
        "‘Digrawn ar uyg grut dagreu am vorgant’: tears on the poet’s cheek for Morgan, son of the Lord Rhys, the armoured hawk of Dinefwr.",
        "‘Digrawn ar uyg grut dagreu am vorgant’: dagrau ar rudd y bardd am Forgan, mab yr Arglwydd Rhys, gwalch llurig Dinefwr.",
        "‘Morgant achvre cant mor echrys myned’, Morgan, how terrible his going, the poem begins. He was a true protector of his land, of the golden line of the Lord Rhys, ‘yr arglwyt rys’; ‘Mab rys’, son of Rhys, the golden pillar of a court. Death came for him, and his hand that was a pledge in every quarter is gone.",
        "‘Morgant achvre cant mor echrys myned’, mae’r gerdd yn dechrau. Roedd yn ‘argledyr gwir dir dilys / Ar eurglawr yr arglwyt rys’; ‘Mab rys eurbost llys aerbeir yn arueu’. ‘Due angheu’, ac aeth y llaw a oedd yn llw ym mhob cyfeiriad.",
        "‘Digrawn ar uyg grut dagreu am vorgant’, there are tears enough on my cheek for Morgan, the poet says. He was the armoured hawk of Dinefwr, ‘Llurycwalch dinefwr’, a lion of the land of the kings of Tewdwr’s line, swift of hand and brave. The poem ends on the dragon lost to every dragon, and on a great loss: ‘Aruoll mawrgwyt goll morgant’.",
        "‘Digrawn ar uyg grut dagreu am vorgant / Neum kynwant clwyfyant cleu’. Roedd yn ‘Llurycwalch dinefwr / Llew tir teyrnuro dewdwr / Llaw esgud’. Mae’r gerdd yn gorffen: ‘Ar pob dreic ys ramant / Erwan dolur mur milcant / Aruoll mawrgwyt goll morgant’.",
        ["yr-arglwydd-rhys"], "g:place-strataflorida"),
    "pb-marwnad-cynan": ("Y Prydydd Bychan’s elegy for Cynan ap Hywel", "Marwnad Cynan ap Hywel gan y Prydydd Bychan", "pb",
        "Cynan ap Hywel", "Cynan ap Hywel", "cynan", "pb",
        "‘Marw kynan’: the leader of Dyfed and the enemy of England is dead, and the poets of the world ask what they will do now.",
        "‘Marw kynan’: mae arweinydd Dyfed a gelyn Lloegr wedi marw, ac mae beirdd y byd yn gofyn beth a wnânt yn awr.",
        "‘Dyfed’ is the poem’s first word, and its last, ‘dyued’: the englynion are a ring around the land Cynan led. ‘Marw kynan’, Cynan is dead, a gift of ten lands, a raider of battles. ‘Gelyn lloegyr a darvu’, the enemy of England has come to an end; his warband grieve, for they have lost their lord, ‘Eu harglwyt collassant’, and the poet asks, ‘beirt byd ba wnant’, the poets of the world, what will they do?",
        "‘Dyfed’ yw gair cyntaf y gerdd, a’r olaf, ‘dyued’: mae’r englynion yn gylch o amgylch y wlad a arweiniai Cynan. ‘Marw kynan kynhwan cawt / Dawn degwlad’. ‘Gelyn lloegyr a darvu’; ‘Teuluoet kyhoet kwynyant’, ‘Eu harglwyt collassant’, a ‘Dwys ym bryd beirt byd ba wnant’.",
        "‘Marw kynan vab hywel’, Cynan son of Hywel is dead; may the fair land of heaven be where he goes. He made war in Rhos, ‘Cannos gwnaeth yn ros ryuel’, a raider of England, ‘Preityad lloegyr’, who made England bend, ‘Plygu lloegyr a oruc’. Death took the best of men, a cauldron of gifts, the chief of the poets of the land, and the englynion close on the leader of Dyfed: ‘Pennyadur dewrvur dyued’.",
        "‘Marw kynan vab hywel / Kein wlad nef boed efyt el’. ‘Cannos gwnaeth yn ros ryuel’; roedd yn ‘Preityad lloegyr’, a ‘Plygu lloegyr a oruc’. ‘Due agheu yr goreu’, ‘Peir rotyon’, ‘Pennyal beirt’, ac mae’r englynion yn cau: ‘Pennyadur dewrvur dyued’.",
        [], "g:anci-carn-ingli"),
    "pb-marwnad-rhys-foel-samson": ("Y Prydydd Bychan’s elegy for Rhys Foel and Samson", "Marwnad Rhys Foel a Samson, meibion Meurig, gan y Prydydd Bychan", "pb",
        "Rhys Foel and Samson, sons of Meurig", "Rhys Foel a Samson, meibion Meurig", "rhysfoel", "pb",
        "Two brothers of Llannarth mourned together: Rhys, the poet’s lord, and Samson of the blade, both taken by death as all the children of Adam are.",
        "Dau frawd o Lannarth y galerir amdanynt ynghyd: Rhys, arglwydd y bardd, a Samson y llafn, y ddau wedi’u dwyn gan angau fel holl blant Adda.",
        "Rhys has gone, and Samson too, ‘Aeth samswn’, the wall of the hosts, the gentle lord of the land, the great son of Meurig, ‘mab mawr meuryc’. ‘Kolli rys’, the loss of Rhys is a great grief to the poet, a great loss to the lord of the land of Llannarth, ‘llawr llannarth’; Samson was a hawk of that land, a proud hawk of the hosts.",
        "‘Aeth samswn blyngrwn blyc / Mur llauyndur lluoet edmyc / Mwyndud llawr mab mawr meuryc’. ‘Kolli rys rwystud barth / Colled rwy ym rwyf diwarth / Coll mawr ar wawr llawr llannarth’. Roedd Samson yn ‘Gwalch o barth llannarth’, yn ‘gwalch rwyt eurvalch ragor’.",
        "Death is certain, the poet says; it has fought the children of Adam, ‘Plant adaf ry amuc’, and the tears run. He grieves for Samson, a leader with a blade, a lion without fault, and for the hawks of the line of the two brothers, proud horsemen in battle. The poem ends with Rhys, ‘Enwawc rutbar votawc rys’, famous Rhys of the red spear.",
        "Mae angau’n sicr: ‘Agheu ry diheu’, ‘Plant adaf ry amuc’, ac mae’r ‘Hityl deigyr’. Mae’n galaru am ‘Samswn llyw llauyndwn llew dinam’, ac am weilch eu llinach, yn ‘Anwar yn aer’. Mae’r gerdd yn gorffen gyda Rhys: ‘Enwawc rutbar votawc rys’.",
        [], "g:holy-llanbadarn"),
    "pb-marwnad-rhys-ap-llywelyn": ("Y Prydydd Bychan’s elegy for Rhys ap Llywelyn", "Marwnad Rhys ap Llywelyn gan y Prydydd Bychan", "pb",
        "Rhys ap Llywelyn", "Rhys ap Llywelyn", "rhysllyw", "pb",
        "‘Colleisy rys’: the poet has lost Rhys, the steward who gave him red-gold clothing, and tells Christ he chose well.",
        "‘Colleisy rys’: collodd y bardd Rys, y distain a roddai iddo ddillad aur coch, ac mae’n dweud wrth Grist iddo ddewis yn dda.",
        "‘Ducost rys ar urys oe uro’, you took Rhys in haste from his land, the poem begins, speaking to Christ, and it is bitter to me; ‘Da y dewisseisty hwnnw’, you chose that one well, Christ, king on high. Many poets in praise-song grieve at his death; ‘Marw rys’, Rhys is dead, a famous dragon, and longing has made the poet sad.",
        "‘Ducost rys ar urys oe uro / Dic ym oe dwyn’, mae’r gerdd yn dechrau, gan siarad â Christ: ‘Da y dewisseisty hwnnw / Yth uytin grist urenhin vry’. ‘Llawer kertawr gwawr gwawdueith’ sy’n galaru, ‘Marw rys dreic enwerys drud’, ac ‘Am gwnaeth drwy hiraeth dristyd’.",
        "‘Colleisy rys’, I have lost Rhys, son of Llywelyn, ‘Vab llywelyn’, a lion of war, a man who honoured me and gave me red-gold clothing, ‘Ac am rotei rut eurwisc’. He was a dragon of Gwynionydd and a steward, a dawn of Britain. It is cold news, the poem ends, to the golden son of Owain, ‘Chwetyl oer y euruab ywein’, and to all his land that he has been taken.",
        "‘Colleisy rys colled nym peisc / Vab llywelyn llew aerffysc / Gwr am parchei parch dilesc / Ac am rotei rut eurwisc’. Roedd yn ‘dreic gwynnyonyt’ ac yn ‘distein gwawr prydein prut’. Mae’n gorffen: ‘Chwetyl oer y euruab ywein / Ae gyfoeth a doeth oe dwyn’.",
        [], "g:holy-llanbadarn"),
    "pb-marwnad-madog": ("Y Prydydd Bychan’s elegy for Madog", "Marwnad Madog gan y Prydydd Bychan", "pb",
        "Madog, ‘Madawc mon’", "Madog, ‘Madawc mon’", "madog", "pb",
        "A fighting man who fell before his lord: Madog, fine of tongue and wise, always about his master’s business, of the line of Cam.",
        "Gŵr ymladd a syrthiodd gerbron ei arglwydd: Madog, coeth ei dafod a doeth, bob amser ar neges ei feistr, o lwyth Cam.",
        "‘Madawc mon mal kynnifywr’, Madog was a warrior, the poem begins, a lord’s man, strong for his lord, with a bright spear; ‘Bu briw ger bron y eryr’, he was wounded before his eagle, and it was a cold loss to his eagle. ‘Dwyn madawc’, the taking of Madog, a dragon of fortune, brave from his own house.",
        "‘Madawc mon mal kynnifywr / Bu gwletawc oe nerthawc ner’, mae’r gerdd yn dechrau; ‘Bu briw ger bron y eryr / Oe eryr bu oer golled’. ‘Dwyn madawc dreic vodawc drud’.",
        "His fame was no worse for his spear; he was praised by poets. ‘Oet tauawd coeth doeth digrif’, he was fine of tongue, wise and delightful, ‘Ar lles pob neges oe naf’, for the good of every errand of his lord, and strong beside his lord. He was brave, of the line of Cam, ‘o lwyth y cam’, famous in battle, a lion with a red spear, and the poem ends on his name: ‘Oet llew gawr madawc mawr mon’.",
        "‘Oe wayw nyd oet waeth y glod’; ‘Oet tauawd coeth doeth digrif / Ar lles pob neges oe naf / Kyd ae naf cadarn yg grym’. Roedd yn ‘glew lew o lwyth y cam’, yn ‘brif enwawc brwydyr’, yn ‘Llew gwrthgloch’, ac mae’r gerdd yn gorffen: ‘Oet llew gawr madawc mawr mon’.",
        [], "g:holy-talley"),
    "pb-marwnad-bleddyn": ("Y Prydydd Bychan’s elegy for Bleddyn", "Marwnad Bleddyn gan y Prydydd Bychan", "pb",
        "Bleddyn, ‘Bletynt Dwywc’", "Bleddyn, ‘Bletynt Dwywc’", "bleddyn", "pb",
        "A short elegy for Bleddyn, true to his word all his life, generous and brave, and a prayer that God be gentle with him.",
        "Marwnad fer i Fleddyn, cywir ei air ar hyd ei oes, hael a dewr, a gweddi ar i Dduw fod yn dyner wrtho.",
        "‘O dwyn bletynt o duw nef’, for God of heaven’s taking of Bleddyn, the poem begins, for the loss of a true man, ‘O goll kywir’. ‘Glud yw herw hiraeth arnaf’, longing clings to me, tears for a brave and delightful man, ‘wr glew digrif’. Bleddyn was a wolf in battle; ‘Oet kywir y eir erioed’, his word was always true; he was generous and never mean.",
        "‘O dwyn bletynt o duw nef / O goll kywir aruoll cof’, mae’r gerdd yn dechrau; ‘Glud yw herw hiraeth arnaf / Glyw deigyr am wr glew digrif’. Roedd ‘Vletyn vleit trin’; ‘Oet kywir y eir erioed / Oet hael talym ddiwael’.",
        "Bleddyn kept his great fame, and found it before a proud lord, the poet says; now he has a feast that never fails. The poem ends with a prayer to the Son of God through the strength of the saints: ‘Boed gwar wrth vlaengar vletynt’, may he be gentle with Bleddyn, who was first in the fight; and so it comes back to its first words, the taking of Bleddyn.",
        "‘Ragor glod rugyl y kedwis / Rac bron balch naf y kafas’; yn awr ‘Can kauas kyuet dichwant’. Mae’r gerdd yn gorffen â gweddi: ‘Mab duw naf drwy nerth seint / Boed gwar wrth vlaengar vletynt’.",
        [], "g:holy-talley"),
    "pb-marwnad-gwen": ("Y Prydydd Bychan’s elegy for Gwên ap Goronwy", "Marwnad Gwên ap Goronwy gan y Prydydd Bychan", "pb",
        "Gwên ap Goronwy", "Gwên ap Goronwy", "gwen", "pb",
        "‘Marw am wen lawen’: an elegy for a lord of Powys, fierce against the English, whose word was a relic of the faith; parts of it are lost.",
        "‘Marw am wen lawen’: marwnad i arglwydd o Bowys, ffyrnig yn erbyn y Saeson, yr oedd ei air yn grair ffydd; collwyd rhannau ohoni.",
        "‘Marw am wen lawen lawch kyrt’, cheerful Gwên is dead, who sheltered songs, the poem begins: an elegy without falsehood, the poet says, and now he will fail for want of his song. Gwên was a cheerful lord with a broken shield, fair in gifts, a hawk among hawks, proud with his white shield. ‘Vu wen wenwynic wrth seis’: he was fierce, poisonous, against the English.",
        "‘Marw am wen lawen lawch kyrt / Marwnad heb plyc hirddryc hart’, mae’r gerdd yn dechrau. Roedd ‘Gwen lawen lyw ysgwyduolch’, yn ‘tec am rec am rwyf gweilch’. ‘Vu wen wenwynic wrth seis’.",
        "He was ‘Vnben o vnbyn powys’, a lord of the lords of Powys, and poets were fed by praising him, ‘Mygyrveirt magwyd oe voli’. Some lines here are broken in the copy, and the Myvyrian marks the gaps. ‘Y eir oet creir crededun’, his word was a relic of the faith, the poet says, and the poem ends: ‘Eryr mur mawrwyr neud marw’, the eagle, the wall of great men, is dead.",
        "Roedd yn ‘Vnben o vnbyn powys’, a ‘Mygyrveirt magwyd oe voli’. Mae rhai llinellau’n ddrylliog yn y copi, ac mae’r Myvyrian yn nodi’r bylchau. ‘Y eir oet creir crededun’, ac mae’r gerdd yn gorffen: ‘Eryr mur mawrwyr neud marw’.",
        [], "g:place-mathrafal"),
    "pb-marwnad-llywelyn-ap-rhys": ("Y Prydydd Bychan’s elegy for Llywelyn ap Rhys", "Marwnad Llywelyn ap Rhys gan y Prydydd Bychan", "pb",
        "Llywelyn ap Rhys", "Llywelyn ap Rhys", "llywap", "pb",
        "‘Colli llywelyn’: a heavy gravestone shuts in a gentle lord, quiet in counsel, a leader in red and yellow.",
        "‘Colli llywelyn’: mae maen bedd trwm yn cau am arglwydd mwyn, tawel ei gyngor, arweinydd mewn coch a melyn.",
        "‘Colli llywelyn’, the loss of Llywelyn, a lion and a defence, the poem begins; ‘Maenvet trwm ae gwarchae’, a heavy gravestone shuts him in. It is no light matter to his kin, and his children, if they understand it, grieve. ‘Hityl uyt deigyr o hiraeth’, tears fall for longing for a proud hawk in battle.",
        "‘Colli llywelyn llew argae mwynvawr / Maenvet trwm ae gwarchae’, mae’r gerdd yn dechrau. ‘Oe genetyl nyd chwetyl chwarae / Ae blant os gwytant ys gwae’. ‘Hityl uyt deigyr o hiraeth’ am ‘Aerwalch aruod ualch’.",
        "Llywelyn was ready in counsel, ‘Llywelyn anhepcor’, the one who could not be spared; quiet and noble, a strong horseman of steady mind. ‘Llew traws ny wneid treis ae gar’, a strong lion who did no violence to his kin. He was a loving hawk, a leader in red and yellow, ‘Yn llyw coch a melyn’; the poem ends in praise of generous Llywelyn, and the last line is broken in the copy.",
        "Roedd yn ‘Llywelyn anhepcor / Tawedawc breinyawc brondor’, yn ‘Caduarchawc pyllawc’. ‘Llew traws ny wneid treis ae gar’. Roedd yn ‘carannawc walch’, ‘Yn llyw coch a melyn’; mae’r gerdd yn gorffen â ‘Haelrwy lawryt lywelyn’, ac mae’r llinell olaf yn ddrylliog yn y copi.",
        [], "g:place-dinefwr"),
    "pb-marwnad-blegywryd": ("Y Prydydd Bychan’s elegy for Blegywryd", "Marwnad Blegywryd gan y Prydydd Bychan", "pb",
        "Blegywryd", "Blegywryd", "blegywryd", "pb",
        "‘Marw blegywryt’: a hawk of a warrior buried at Strata Florida, whose death is a blow to the poet’s heart, chosen by God for heaven.",
        "‘Marw blegywryt’: gwalch o ryfelwr a gladdwyd yn Ystrad Fflur, y mae ei farw’n ergyd i galon y bardd, wedi ei ddewis gan Dduw i’r nef.",
        "‘Marw blegywryt bla wrthot galon’, Blegywryd is dead, a plague to my heart, the poem begins: I am in endless grief for a proud war-hawk. A fair wise man, a good man, a lord, is gone; Blegywryd was a lion of the battle line, ‘Llew oestrawt llan ystrat flur’, now at Strata Florida.",
        "‘Marw blegywryt bla wrthot galon / Wyf galar anoruot’, mae’r gerdd yn dechrau, am ‘Aerwalch balch’. Roedd yn ‘Dewr argletyr da wr arglwyd’; mae ‘Llew oestrawt llan ystrat flur’.",
        "‘Ger flur’, by the Fflur, the poet’s sorrow cannot be cured; God the King made him, ‘Duw ury dewr urenhin ae gwnaeth’. He was a fine, wise man of chosen worth, and heaven has chosen the hawk, ‘Neut dethol gwalch nef’, for his faithful service. He was a lord of feasts of wine and mead, and the poem ends on a great cry at his death: ‘Lief gawr oe vawr varwolaeth’.",
        "‘Ger flur yr dolur dilen’; ‘Duw ury dewr urenhin ae gwnaeth’. Roedd yn ‘Gwr coeth gweryt doeth dethol’, a ‘Neut dethol gwalch nef’, ‘Oe gywreint wassanaeth’. Roedd yn ‘Llyw gwled gwin a med’, ac mae’r gerdd yn gorffen: ‘Lief gawr oe vawr varwolaeth’.",
        [], "g:place-strataflorida"),
    "pb-owain-goch": ("Y Prydydd Bychan’s englynion to Owain Goch", "Englynion y Prydydd Bychan i Owain Goch ap Gruffudd", "og",
        "Owain Goch, son of Gruffudd ap Llywelyn", "Owain Goch, mab Gruffudd ap Llywelyn", "owain-goch", "pb",
        "A poet of the south praises Owain Goch of Gwynedd: son of Gruffudd, of the might of the sons of Beli, an eagle of Môn and Eryri.",
        "Bardd o’r de’n moli Owain Goch o Wynedd: mab Gruffudd, o nerth meibion Beli, eryr Môn ac Eryri.",
        "‘Gwynet kein reuet’, fair Gwynedd, the englynion begin, with the son of Gruffudd, ‘Mab gruffut’, a hawk in his armour in battle, the joy of the middle land. ‘Gwledic gwychyr hydric gwychnaws yw ywein’, Owain is a fierce, brave and noble lord, of the line of kings, ‘O lin breyennin’, a fortress of a hawk, a Welshman.",
        "‘Gwynet kein reuet cann rad nyth arllut / Mab gruffut mawrvut mad’, mae’r englynion yn dechrau: ‘Gorvlwng walch yg calch yg cad’. ‘Gwledic gwychyr hydric gwychnaws yw ywein’, ‘O lin breyennin trin traws’, yn ‘terwynwalch gymro’.",
        "The poet gives Owain the might of the sons of Beli, ‘Angert ueibyon beli’, the old kings of Britain, and the eagles of Môn and Eryri, ‘Mon eryron eryri’. He is brave in arms while still young, ‘Drud yn arueu yn yeuanc’, a terror to the French, the Normans; he is ‘Gwawr llundein’, the hero of London, a lion in the fray, and the chain closes on him as the trust and lord of Gwynedd: ‘Hyder gwendud ner gwendyd’.",
        "Mae’r bardd yn rhoi i Owain ‘Angert ueibyon beli’ a ‘Mon eryron eryri’. Mae’n ‘Drud yn arueu yn yeuanc’, yn ‘Dreic llys fraw drwc ar lles franc’; mae’n ‘Gwawr llundein llew yg gryd’, ac mae’r gadwyn yn cau: ‘Hyder gwendud ner gwendyd’.",
        ["llywelyn-ap-gruffudd", "gruffudd-ap-llywelyn-fawr"], "g:place-dolbadarn"),
    "einion-ap-madog-gruffudd": ("Einion ap Madog ap Rhahawd’s awdl to Gruffudd ap Llywelyn", "Awdl Einion ap Madog ap Rhahawd i Ruffudd ap Llywelyn", "em",
        "Gruffudd ap Llywelyn, son of Llywelyn the Great", "Gruffudd ap Llywelyn, mab Llywelyn Fawr", "gruffudd", "em",
        "‘Pennaf yw gruffut pennaeth rwg deu uor’: Gruffudd, chief between two seas, eagle of the men of Gwynedd, who made blood flow above Trallwng in Elfael.",
        "‘Pennaf yw gruffut pennaeth rwg deu uor’: Gruffudd, eryr gwŷr Gwynedd, a barodd i waed lifo uwchben Trallwng yn Elfael.",
        "‘Arddwyreafy hael’, I will exalt a generous one, the awdl begins, in one long run on the rhyme ‘-wg’. He is the eagle of the men of Gwynedd, ‘Eryr gwyr gwynet’; a lord of Cricieth, ‘Pendefic crukyeith’, a leader of Britain worthy of song. ‘Pennaf yw gruffut pennaeth rwg deu uor’, Gruffudd is the chief of chiefs between two seas, and the land is trampled before his brave attack.",
        "‘Arddwyreafy hael hwylglod ellwg / Arddunyant toruoet’, mae’r awdl yn dechrau, mewn un rhediad hir ar yr odl ‘-wg’. Mae’n ‘Eryr gwyr gwynet’, yn ‘Pendefic crukyeith’, yn ‘Pennyadur prydein prydest deilwg’. ‘Pennaf yw gruffut pennaeth rwg deu uor’.",
        "It is his way to attack, ‘Gnawd yd gyrch’, like a flame of fire; he fought the French, ‘ar freinc’, and made blood flow above Trallwng in Elfael, ‘vch trallwg Eluael’, where there was a hard fight. The poet ends with a prayer: may God bring him at the last to a worthy end, an unbowed dragon, ‘Yn tec adef nef’, in the fair home of heaven.",
        "‘Gnawd yd gyrch kynnygyn oe gynnif’, ‘pan gyrch fflamdan’; ymladdodd ‘ar freinc’, a ‘Gwnaeth drallif gwyar vch trallwg Eluael / Pan fu ymdrafael drud’. Mae’r bardd yn gorffen â gweddi: ‘Gwnaed dduw y ddiwet ef ddifefyl hebrwg’, ‘Yn tec adef nef nawt orddillwg’.",
        ["gruffudd-ap-llywelyn-fawr", "llywelyn-fawr"], "g:cast-criccieth"),
    "gwernen-englynion": ("Gwernen ap Clyddno’s englynion: where have they gone?", "Englynion Gwernen ap Clyddno", "age",
        "Everyone who hears them", "Pawb sy’n eu clywed", "death", "gw",
        "‘Kwddedynt’: where have they gone? Three englynion on the dead, who are not seen the next day, ending with a cry to Jesus.",
        "‘Kwddedynt’: i ble’r aethant? Tri englyn am y meirw, na welir drannoeth, yn gorffen â chri at Iesu.",
        "The englynion open with a question, ‘Kwddedynt’, where have they gone? It is natural to ask news of the wise, ‘Gnawt gouyn chwedel y ddoeth’. Great God, you take a man away every night, ‘Mawr dduw a ddyckych beunoeth’, so poor that he is not seen the next day, ‘Mor wael na welir dranoeth’.",
        "Mae’r englynion yn agor â chwestiwn, ‘Kwddedynt’. ‘Gnawt gouyn chwedel y ddoeth’. ‘Mawr dduw a ddyckych beunoeth / Mor wael na welir dranoeth’.",
        "The next day, once a man has gone, no one sees him for all the asking, ‘Nas gwyl neb yr gouyn’; it is a grief to tell, a long loss, ‘hirgoll dyn’. The man you take, from hard pain, the poet says, from the moment he goes from here, has a claim on God; and the last line calls on generous Jesus: ‘Hael iessu kwd cv kwdda’, where, oh where?",
        "‘Tranoeth or pan el trwm ddylyn ys gwael / Nas gwyl neb yr gouyn’; ‘Dolur adrawd’, ‘Diuancoll dygyn hirgoll dyn’. ‘Y dyn a ddyckych o ddygyn troua poen / Or pan el o ddyma’, ac mae’r llinell olaf yn galw ar Iesu: ‘Hael iessu kwd cv kwdda’.",
        [], "g:trea-red-book"),
}

FIGS, TEXTS, PAGES = {}, [], {}
_LINKS = [("texts.html#poems-prydydd-bychan", "Every poem of Y Prydydd Bychan, Einion ap Madog and Gwernen",
           "Pob cerdd gan y Prydydd Bychan, Einion ap Madog a Gwernen")]
_PLINK = {"pb": [("texts.html#poems-bleddyn-phylip", "Every poem of Bleddyn Fardd, Gruffudd ap Gwrgenau and Phylip Brydydd",
                  "Pob cerdd gan Fleddyn Fardd, Gruffudd ap Gwrgenau a Phylip Brydydd")]}
_SF = ("place-strataflorida.html", "Strata Florida", "Ystrad Fflur")
_WLINK = {"rhysieuanc": [("person-yr-arglwydd-rhys.html", "The Lord Rhys", "Yr Arglwydd Rhys"), _SF],
          "maredudd": [_SF, ("place-llanbadarn.html", "Llanbadarn Fawr", "Llanbadarn Fawr")],
          "owain": [_SF, ("person-yr-arglwydd-rhys.html", "The Lord Rhys", "Yr Arglwydd Rhys")],
          "rhysgryg": [("person-rhys-gryg.html", "Rhys Gryg", "Rhys Gryg"), ("place-stdavids.html", "St Davids", "Tyddewi")],
          "morgan": [("person-yr-arglwydd-rhys.html", "The Lord Rhys", "Yr Arglwydd Rhys"), ("place-dinefwr.html", "Dinefwr", "Dinefwr")],
          "blegywryd": [_SF],
          "owain-goch": [("text-owain-goch.html", "Hywel Foel’s poems for Owain Goch", "Cerddi Hywel Foel i Owain Goch"),
                         ("place-dolbadarn.html", "Dolbadarn Castle", "Castell Dolbadarn")],
          "gruffudd": [("person-gruffudd-ap-llywelyn-fawr.html", "Gruffudd ap Llywelyn", "Gruffudd ap Llywelyn"),
                       ("person-llywelyn-fawr.html", "Llywelyn the Great", "Llywelyn Fawr")]}
_ORDER = list(_P)


def _next(i):
    n = _ORDER[(_ORDER.index(i) + 1) % len(_ORDER)]
    return [(f"text-{n}.html", _P[n][0], _P[n][1])]


for _id, (_en, _cy, _dk, _fen, _fcy, _wk, _pk, _sen, _scy, _a_en, _a_cy, _b_en, _b_cy, _ppl, _pic) in _P.items():
    _t = FULL[_id]
    _n = sum(1 for x in _t if x != "* * *")
    _wh = _WHO[_wk]
    _den, _dcy = _D[_dk]
    _po = _POETS[_pk]
    FIGS[f"gg-{_id}"] = full((_en, _cy), _t, [], _WHERE, _MYV)
    TEXTS.append(dict(id=_id, en=_en, cy=_cy, date=_den, dateCy=_dcy, era="medieval", sumEn=_sen, sumCy=_scy,
                      kept=("The Hendregadredd Manuscript (NLW MS 6680B) and other copies, National Library of Wales",
                            "Llawysgrif Hendregadredd (LlGC 6680B) a chopïau eraill, Llyfrgell Genedlaethol Cymru"), pic=_pic))
    PAGES[_id] = dict(pEn=[
        f"|| Poet | {_po[0]}", f"|| For | {_fen}", f"|| Length | {_n} lines in the printed Welsh",
        f"## {_wh[0]}", _wh[2], "## What it says", _a_en + _C, _b_en + _C,
        f"!! gg-{_id}", "## The poet", _po[2], "## The text on this page", _NOTE_EN,
    ], pCy=[
        f"|| Bardd | {_po[1]}", f"|| I | {_fcy}", f"|| Hyd | {_n} o linellau yn y Gymraeg brintiedig",
        f"## {_wh[1]}", _wh[3], "## Beth mae’n ei ddweud", _a_cy + _C, _b_cy + _C,
        f"!! gg-{_id}", "## Y bardd", _po[3], "## Y testun ar y dudalen hon", _NOTE_CY,
    ], people=_ppl, links=_LINKS + _PLINK.get(_pk, []) + _WLINK.get(_wk, []) + _next(_id))

EXTRA = {}
_DWB = {"rhysieuanc": ["yr-arglwydd-rhys"], "owain": ["yr-arglwydd-rhys"], "morgan": ["yr-arglwydd-rhys"],
        "rhysgryg": ["rhys-gryg"], "owain-goch": ["llywelyn-ap-gruffudd"], "gruffudd": ["gruffudd-ap-llywelyn-fawr", "llywelyn-fawr"]}
_BOOK = {"pb": [_GBT7], "em": [_GBT6], "gw": []}
REFS = {f"text-{_id}": dict(dwb=_DWB.get(v[5], []), items=[_MYVR, _ANWYL] + _BOOK[v[6]]) for _id, v in _P.items()}
