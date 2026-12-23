"""The old Welsh texts (src/welshtexts.py), part seventeen: the poets of the princes after Cynddelw in the Myvyrian.

Ifan (17 November 2026): every old Welsh poem up to 1282 on its own page, Welsh in full with a long bilingual guide on
what it says and who it was for. This part gives Owain Cyfeiliog's englynion of the circuit of Wales, Daniel ap Llosgwrn
Mew's elegy for Owain Gwynedd, Gwynfardd Brycheiniog's awdl to the Lord Rhys, Gwilym Ryfel's two poems to Dafydd ab
Owain, and the love and war poems of Hywel ab Owain Gwynedd (12 pages). `EXTRA` adds the whole Welsh to three pages
already on the site: the Hirlas, Gwynfardd's song to Dewi and Hywel's gorhoffedd. Same shape and shared sources as
src/welshtexts_p.py. Welsh in src/welshtexts_q_text.py.
"""
from person_long_common import src
from poembox import full
from refs import B
from welshtexts_n import _WHERE, _MYV, _C, _NOTE_EN, _NOTE_CY, _MYVR, _ANWYL
from welshtexts_q_text import FULL

CITES = {
    "gg-dwb-hywel": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Hywel ab Owain Gwynedd",
                        "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The life of Hywel ab Owain Gwynedd, prince and poet.",
                        "Bywyd Hywel ab Owain Gwynedd, tywysog a bardd.", "https://biography.wales/article/s-HYWE-ABO-1170"),
    "gg-dwb-cyfeiliog": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Owain Cyfeiliog",
                            "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The life of Owain Cyfeiliog, prince of Powys and poet.",
                            "Bywyd Owain Cyfeiliog, tywysog Powys a bardd.", "https://biography.wales/article/s-OWAI-CYF-1130"),
    "gg-dwb-rhys": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Rhys ap Gruffudd",
                       "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The life of the Lord Rhys of Deheubarth.",
                       "Bywyd yr Arglwydd Rhys o’r Deheubarth.", "https://biography.wales/article/s-RHYS-APG-1132"),
}
_L = "[[cite:gg-lloyd2,gg-myv]]"


def _w(en, cy, h=("Who it was for", "I bwy y canwyd hi")):
    return (h[0], h[1], en, cy)


_WHO = {
    "teulu": _w("This poem is for Owain Cyfeiliog’s own teulu, the war band of his household, and Owain made it himself. Owain was prince of southern Powys from about 1160 until 1195, a warrior who held his land between the great powers of Gwynedd and Deheubarth, and the founder of the abbey of Strata Marcella in 1170. The heading calls these the englynion of the circuits of Wales: the rides the war band made from one district to the next, with a messenger sent ahead to say they were coming." + _L + "[[cite:gg-dwb-cyfeiliog]]",
                "Mae’r gerdd hon i deulu Owain Cyfeiliog ei hun, gosgordd ei lys, a’r tywysog a’i lluniodd. Roedd Owain yn dywysog de Powys o tua 1160 hyd 1195, yn rhyfelwr a ddaliodd ei dir rhwng grymoedd mawr Gwynedd a’r Deheubarth, ac yn sylfaenydd abaty Ystrad Marchell yn 1170. Mae’r pennawd yn eu galw’n englynion Cylchau Cymru: teithiau’r osgordd o un ardal i’r llall, gyda chennad yn mynd o’u blaen i ddweud eu bod ar eu ffordd." + _L + "[[cite:gg-dwb-cyfeiliog]]"),
    "owain": _w("Owain Gwynedd ruled Gwynedd from 1137 until his death in November 1170. He pushed the border of Gwynedd east to the Dee, stood against Henry II in 1157 and again in 1165, when the king’s great army broke up in the rain on the Berwyn, and he was the first Welsh ruler to call himself prince of the Welsh. Many poets mourned him; this elegy is the only poem of Daniel ap Llosgwrn Mew that has come down to us." + _L,
                "Rheolodd Owain Gwynedd Wynedd o 1137 hyd ei farw ym mis Tachwedd 1170. Gwthiodd ffin Gwynedd i’r dwyrain hyd at Ddyfrdwy, safodd yn erbyn Harri II yn 1157 ac eto yn 1165, pan chwalodd byddin fawr y brenin yn y glaw ar y Berwyn, a hwn oedd y rheolwr Cymreig cyntaf i’w alw ei hun yn dywysog y Cymry. Galarodd llawer o feirdd amdano; y farwnad hon yw’r unig gerdd gan Ddaniel ap Llosgwrn Mew sydd wedi dod i lawr atom." + _L),
    "rhys": _w("Rhys ap Gruffudd, the Lord Rhys, ruled Deheubarth from 1155 until 1197. From his court at Dinefwr he won back most of south-west Wales, rebuilt Cardigan castle in stone, gave lands to the abbeys of Strata Florida and Talley, and held at Cardigan at Christmas 1176 the gathering of poets and musicians that is remembered as the first eisteddfod." + _L + "[[cite:gg-dwb-rhys]]",
               "Rheolodd Rhys ap Gruffudd, yr Arglwydd Rhys, y Deheubarth o 1155 hyd 1197. O’i lys yn Ninefwr enillodd y rhan fwyaf o dde-orllewin Cymru yn ôl, ailadeiladodd gastell Aberteifi mewn carreg, rhoddodd diroedd i abatai Ystrad Fflur a Thalyllychau, a chynhaliodd yn Aberteifi adeg Nadolig 1176 y cynulliad o feirdd a cherddorion a gofir fel yr eisteddfod gyntaf." + _L + "[[cite:gg-dwb-rhys]]"),
    "dafydd": _w("Dafydd ab Owain Gwynedd was a son of Owain Gwynedd and Cristin. After his father’s death in 1170 he won the lands of Gwynedd east of the Conwy, and by 1175 he ruled most of Gwynedd. In 1174 he married Emma of Anjou, half-sister of Henry II, and he held his court at Rhuddlan. In the 1190s he lost his lands to his nephew Llywelyn ab Iorwerth, and he died in 1203." + _L,
                 "Roedd Dafydd ab Owain Gwynedd yn fab i Owain Gwynedd a Christin. Wedi marw ei dad yn 1170 enillodd diroedd Gwynedd i’r dwyrain o Gonwy, ac erbyn 1175 roedd yn rheoli’r rhan fwyaf o Wynedd. Yn 1174 priododd Emma o Anjou, hanner chwaer Harri II, a chadwai ei lys yn Rhuddlan. Yn y 1190au collodd ei diroedd i’w nai Llywelyn ab Iorwerth, a bu farw yn 1203." + _L),
    "love": _w("Hywel ab Owain Gwynedd made this poem for himself and for the women he loved. He was a prince who sang his own poems, about his land of Gwynedd and the girls of its courts, at a time when nearly every other poem of the princes’ courts was praise of a lord or an elegy. The heading in the old book names him as the poet." + _L + "[[cite:gg-dwb-hywel]]",
               "Lluniodd Hywel ab Owain Gwynedd y gerdd hon iddo’i hun ac i’r merched a garai. Tywysog oedd a ganai ei gerddi ei hun, am ei wlad, Gwynedd, a merched ei llysoedd, mewn oes pan oedd bron pob cerdd arall yn llysoedd y tywysogion yn foliant i arglwydd neu’n farwnad. Mae’r pennawd yn yr hen lyfr yn ei enwi’n fardd." + _L + "[[cite:gg-dwb-hywel]]"),
    "war": _w("Hywel ab Owain Gwynedd made this poem of war for his own people of Gwynedd. Hywel was a fighting prince as well as a poet: he held Ceredigion for his father for some years in the 1140s, and he rode in Owain Gwynedd’s wars on the border. The old book prints the poem under his name." + _L + "[[cite:gg-dwb-hywel]]",
              "Lluniodd Hywel ab Owain Gwynedd y gerdd ryfel hon i’w bobl ei hun yng Ngwynedd. Roedd Hywel yn dywysog a ymladdai yn ogystal â bardd: daliodd Geredigion i’w dad am rai blynyddoedd yn y 1140au, a marchogodd yn rhyfeloedd Owain Gwynedd ar y ffin. Mae’r hen lyfr yn argraffu’r gerdd dan ei enw." + _L + "[[cite:gg-dwb-hywel]]"),
}

_POETS = {
    "owain-c": ("Owain Cyfeiliog", "Owain Cyfeiliog",
                "Owain Cyfeiliog, prince of southern Powys, was a poet as well as a ruler. Gerald of Wales, who met him in 1188, praised him as a man of ready tongue. Two of his poems survive, the Hirlas and these englynion, both about his war band, and the Hirlas has been called one of the finest poems of the age. In 1195 he gave his lands to his son Gwenwynwyn and ended his days as a monk at Strata Marcella, where he died in 1197.[[cite:gg-dwb-cyfeiliog]]",
                "Roedd Owain Cyfeiliog, tywysog de Powys, yn fardd yn ogystal â rheolwr. Canmolodd Gerallt Gymro, a’i cyfarfu yn 1188, ei huotledd. Mae dwy o’i gerddi wedi goroesi, yr Hirlas a’r englynion hyn, y ddwy am ei osgordd, ac fe alwyd yr Hirlas yn un o gerddi gorau’r oes. Yn 1195 rhoddodd ei diroedd i’w fab Gwenwynwyn a gorffen ei ddyddiau’n fynach yn Ystrad Marchell, lle bu farw yn 1197.[[cite:gg-dwb-cyfeiliog]]"),
    "daniel": ("Daniel ap Llosgwrn Mew", "Daniel ap Llosgwrn Mew",
               "Daniel ap Llosgwrn Mew was a poet of Gwynedd in the time of Owain Gwynedd. Nothing else is known of his life, and only this one poem of his is known, copied into the Hendregadredd Manuscript, but it shows a poet who knew Owain well and grieved for him as a lord who had given him horses and gifts." + _C,
               "Bardd o Wynedd yn oes Owain Gwynedd oedd Daniel ap Llosgwrn Mew. Ni wyddys dim arall am ei fywyd, a dim ond y gerdd hon o’i waith sy’n hysbys, wedi’i chopïo i Lawysgrif Hendregadredd, ond mae’n dangos bardd a adwaenai Owain yn dda ac a alarai amdano fel arglwydd a roddodd iddo feirch a rhoddion." + _C),
    "gwynfardd": ("Gwynfardd Brycheiniog", "Gwynfardd Brycheiniog",
                  "Gwynfardd Brycheiniog, Gwynfardd of Brecon, sang in the second half of the 1100s. Two of his poems survive: this awdl to the Lord Rhys, and his long song to Dewi, which tells the life of the saint and names the churches of Dewi across the south. He is one of the few poets of the princes from south Wales whose work has come down to us." + _C,
                  "Canai Gwynfardd Brycheiniog yn ail hanner y 1100au. Mae dwy o’i gerddi wedi goroesi: yr awdl hon i’r Arglwydd Rhys, a’i gân hir i Ddewi, sy’n adrodd buchedd y sant ac yn enwi eglwysi Dewi ar draws y de. Mae’n un o’r ychydig o Feirdd y Tywysogion o’r de y daeth eu gwaith i lawr atom." + _C),
    "gwilym": ("Gwilym Ryfel", "Gwilym Ryfel",
               "Gwilym Ryfel, ‘Gwilym of war’, was a poet of Gwynedd in the 1170s. The poems of his printed here are both to Dafydd ab Owain. He was a master of the englyn chain, where each verse begins with the last word of the one before, and he wrote to his lord with an easy, warm voice." + _C,
               "Bardd o Wynedd yn y 1170au oedd Gwilym Ryfel. Mae’r ddwy gerdd o’i waith a argreffir yma i Ddafydd ab Owain. Roedd yn feistr ar y gadwyn englynion, lle mae pob pennill yn dechrau â gair olaf yr un o’i flaen, ac ysgrifennai at ei arglwydd mewn llais rhwydd a chynnes." + _C),
    "hywel": ("Hywel ab Owain Gwynedd", "Hywel ab Owain Gwynedd",
              "Hywel ab Owain Gwynedd was a son of Owain Gwynedd and Pyfog, an Irishwoman. He was a warrior who held Ceredigion for his father, and a poet who sang of the things he loved: the land of Gwynedd from the sea to Eryri, its courts, and the women he courted. He fell in battle at Pentraeth in Anglesey in 1170, soon after his father’s death, and his foster-brother Peryf ap Cedifor mourned him in verse. His gorhoffedd and his love poems are among the treasures of Welsh poetry.[[cite:gg-dwb-hywel]]",
              "Roedd Hywel ab Owain Gwynedd yn fab i Owain Gwynedd a Phyfog, Gwyddeles. Rhyfelwr ydoedd a ddaliodd Geredigion i’w dad, a bardd a ganai am y pethau a garai: gwlad Gwynedd o’r môr i Eryri, ei llysoedd, a’r merched a gâr. Syrthiodd mewn brwydr ym Mhentraeth ym Môn yn 1170, yn fuan wedi marw ei dad, a galarodd ei frawd maeth Peryf ap Cedifor amdano mewn cerdd. Mae ei orhoffedd a’i gerddi serch ymhlith trysorau barddoniaeth Gymraeg.[[cite:gg-dwb-hywel]]"),
}

_D = {"cyf": ("Made between 1160 and 1195", "Fe’i lluniwyd rhwng 1160 a 1195"), "70": ("Made in 1170", "Fe’i lluniwyd yn 1170"),
      "rhys": ("Made between 1160 and 1197", "Fe’i lluniwyd rhwng 1160 a 1197"), "dafydd": ("Made between 1170 and 1195", "Fe’i lluniwyd rhwng 1170 a 1195"),
      "hywel": ("Made before 1170", "Fe’i lluniwyd cyn 1170")}

# id: (EN, CY, date, for EN, for CY, who, poet, sum EN, sum CY, a EN, a CY, b EN, b CY, people, picture)
_P = {
    "owain-cyfeiliog-cylch": ("Owain Cyfeiliog: the circuit of Wales", "Owain Cyfeiliog: Cylchau Cymru", "cyf", "his own war band", "ei osgordd ei hun", "teulu", "owain-c",
        "Owain Cyfeiliog sends a messenger ahead of his war band from district to district around Wales: Ceredigion, Penweddig, Meirionnydd, Ardudwy, Llŷn, Arfon, Môn and back to Powys.",
        "Mae Owain Cyfeiliog yn anfon cennad o flaen ei osgordd o ardal i ardal o amgylch Cymru: Ceredigion, Penweddig, Meirionnydd, Ardudwy, Llŷn, Arfon, Môn ac yn ôl i Bowys.",
        "‘Teulu ywein llary’, the war band of generous Owain, a host that does not sleep: the poem opens with the riders on the road, asking which way they shall go. Then the prince gives his orders, englyn after englyn: ‘Dos was’, go, lad, quickly, and tell the lord of the land that we are coming. The messenger rides to the border of Ceredigion, to Penweddig, to Meirionnydd, to Ardudwy, to Llŷn, and through Arfon to Môn.",
        "‘Teulu ywein llary lluoet anhun’: mae’r gerdd yn agor â’r marchogion ar y ffordd, yn gofyn pa ffordd yr ânt. Yna mae’r tywysog yn rhoi ei orchmynion, englyn ar ôl englyn: ‘Dos was yn ebrwyt’, a dywed wrth wrda’r wlad ein bod yn dod. Mae’r gennad yn marchogaeth i derfyn Ceredigion, i Benweddig, i Feirionnydd, i Ardudwy, i Lŷn, a thrwy Arfon i Fôn.",
        "Halfway, the war band of Owain is named again, ‘dioleith lloegyr’, the scourge of England, rich in spoil, and the circuit turns home: to Rhos, to Llannerch, to Iâl and Maelor, to Cynllaith and Mechain, with the warning to keep the band together. It ends with Owain’s war band giving thanks: may we see the land of heaven, ‘kylch kymry kymerassam’, we have taken the circuit of Wales.",
        "Hanner ffordd, enwir teulu Owain eto, ‘hael hawl dioleith lloegyr’, yn llawn anrhaith, ac mae’r cylch yn troi tuag adref: i Ros, i Lannerch, i Iâl a Maelor, i Gynllaith a Mechain, gyda’r rhybudd i gadw’r osgordd ynghyd. Mae’n gorffen â theulu Owain yn diolch: ‘Poed gwlad nef a welam … kylch kymry kymerassam’.",
        ["owain-cyfeiliog"], "p:owain-cyfeiliog"),
    "daniel-marwnad-owain": ("Daniel ap Llosgwrn Mew’s elegy for Owain Gwynedd", "Marwnad Owain Gwynedd gan Ddaniel ap Llosgwrn Mew", "70", "Owain Gwynedd, prince of Gwynedd", "Owain Gwynedd, tywysog Gwynedd", "owain", "daniel",
        "A cry of grief for Owain Gwynedd, who died in 1170: ‘Alas, God, that death has come to the ruler of Gwynedd, the hope of its people’.",
        "Cri o alar am Owain Gwynedd, a fu farw yn 1170: ‘Ochafy duw o dyuod y leith llyw gwynet’.",
        "‘Ochafy duw’, alas, God: the elegy opens with the death of the ruler of Gwynedd, the hope of its people, and the grief that he will not come again. Then it remembers the man: Owain never had two words, never broke the law with anyone, made a full spoil of England, drove seven hosts before him and could not be stopped. He was generous, a shield to his land, strong in battle.",
        "‘Ochafy duw’: mae’r farwnad yn agor â marw llyw Gwynedd, gobaith ei phobl, a’r galar na ddaw eilwaith. Yna mae’n cofio’r gŵr: ‘Nyd oet wr dwy awr dwy areith’, ni thorrai gyfraith â neb, gwnâi ar Loegr ‘llwyr anreith’, gyrrai saith llu o’i flaen ac ‘ny ellid y oleith’. Roedd yn hael, yn darian i’w wlad, yn gadarn yn y gad.",
        "In the second half the poet speaks of his own grief: his heart burns at the memory as the meadow burns in the heat. No one in Christendom saw his equal, God never made his like, no mother nursed such a son. Owain gave him horses; now the sea floods and the mountain stream runs and he does not care. If a man could quarrel with God, he says, he would have cause, for God has taken his lord. It ends: ‘Cof Ewein ym callon yd uyt’, the memory of Owain will be in my heart, by day and by night.",
        "Yn yr ail hanner mae’r bardd yn sôn am ei alar ei hun: ‘Yd lysc vy ghallon yg cof meith’, fel y llysg y waun gan wres. Ni welodd neb o gred ei debyg, ni wnaeth Duw ei fath, ni fagodd mam fab ‘y heuelyt’. Rhoddodd Owain feirch iddo; nawr daw ‘llanw o uor a llif o uynyt’ ac nid yw’n malio. Pe gallai ymgeryddu â Duw, meddai, byddai ganddo achos, am iddo ddwyn ei arglwydd. Mae’n gorffen: ‘Cof Ewein ym callon yd uyt diunner vcher ac echwyt’.",
        ["owain-gwynedd"], "g:person-owain-gwynedd"),
    "gwynfardd-rhys": ("Gwynfardd Brycheiniog’s awdl to the Lord Rhys", "Awdl Gwynfardd Brycheiniog i’r Arglwydd Rhys", "rhys", "the Lord Rhys of Deheubarth", "yr Arglwydd Rhys o’r Deheubarth", "rhys", "gwynfardd",
        "A proud awdl to the Lord Rhys, the wise ruler of Dinefwr, whose hosts ride from Porth Ysgewin on the Severn to Porth Wygyr in Anglesey.",
        "Awdl falch i’r Arglwydd Rhys, rheolwr doeth Dinefwr, y mae ei luoedd yn marchogaeth o Borth Ysgewin ar Hafren i Borth Wygyr ym Môn.",
        "‘Vyn duw vyn nerthyad’, my God, my strength: the poet asks God’s help to sing Rhys from his chair. Then line after line begins ‘Kymhen’, wise: wise lord, wise in war and law, the wisest ruler that Jesus made. The poet counts the hosts of Rhys: seven battles and seven hundred, eight battles and eight hundred, nine, ten, the fairest there ever was, and the swift host of Rhys at the court of Dinefwr.",
        "‘Vyn duw vyn nerthyad’: mae’r bardd yn gofyn cymorth Duw i ganu Rhys ‘om cadeir’. Yna mae llinell ar ôl llinell yn dechrau â ‘Kymhen’: arglwydd doeth, doeth mewn rhyfel a chyfraith, ‘kymhenaf pennaeth yr wnaeth yessu’. Mae’r bardd yn rhifo lluoedd Rhys: ‘seith cad a seith cant’, wyth, naw, deg, ‘deccaf a fu’, a ‘niuer rys yn llys dinefwr’.",
        "Gwynfardd calls himself ‘traethadur prydein’, the spokesman of Britain, and the poem rises into a roll of the places Rhys fought for: Tegeingl and the land of the English, the Dee, the Severn, Aber Taradyr, the harbours of Ysgewin on the Severn sea and Porth Wygyr in Anglesey. It calls on the prophecy of Myrddin and the line of Cynan, the old foretelling that the Britons would win back their land, and sets Rhys at the head of it.",
        "Mae Gwynfardd yn ei alw ei hun yn ‘traethadur prydein’, ac mae’r gerdd yn codi’n rhestr o’r lleoedd yr ymladdai Rhys amdanynt: Tegeingl a ‘tir eingyl’, Dyfrdwy, Hafren, Aber Taradyr, ‘pyrth ysgewin’ a ‘porth wygyr y mon’. Mae’n galw ar ‘myrdin darogan’ ac ar ‘orwyr kynan’, yr hen ddarogan y câi’r Brythoniaid eu tir yn ôl, ac yn gosod Rhys ar ei ben.",
        ["yr-arglwydd-rhys"], "g:person-yr-arglwydd-rhys"),
    "gwilym-ryfel-hanpych": ("Gwilym Ryfel: ‘Hail, Dafydd’", "Gwilym Ryfel: ‘Hanpych well, Ddafydd’", "dafydd", "Dafydd ab Owain Gwynedd", "Dafydd ab Owain Gwynedd", "dafydd", "gwilym",
        "A short chain of englynion greeting Dafydd ab Owain Gwynedd a hundred times over.",
        "Cadwyn fer o englynion yn cyfarch Dafydd ab Owain Gwynedd ganwaith drosodd.",
        "‘Hanpych well dauyt’, hail, Dafydd: the poem greets the prince by name, the name of the king of Israel, and praises him as generous, with a red sword and a wide fame. ‘Mawr wrthyd vyg gobeith’, great is my hope in you, says the poet.",
        "‘Hanpych well dauyt’: mae’r gerdd yn cyfarch y tywysog wrth ei enw, enw brenin Israel, ac yn ei foli’n hael, ‘cletyfrut’, ‘clod ueith’. ‘Mawr wrthyd vyg gobeith’, medd y bardd.",
        "The verses are linked like a chain: ‘hael’ ends one and begins the next, ‘canhweith’, a hundred times, ends one and begins the next, and the last line comes back to the greeting it began with: ‘hanbych gwell’. It is a small poem, but it shows the craft of the englyn chain at its neatest.",
        "Mae’r penillion wedi’u cysylltu fel cadwyn: mae ‘hael’ yn gorffen un ac yn dechrau’r nesaf, mae ‘canhweith’ yn gorffen un ac yn dechrau’r nesaf, ac mae’r llinell olaf yn dod yn ôl at y cyfarchiad y dechreuodd ag ef: ‘hanbych gwell’. Cerdd fach yw hi, ond mae’n dangos crefft y gadwyn englynion ar ei thaclusaf.",
        ["owain-gwynedd"], "g:person-owain-gwynedd"),
    "gwilym-ryfel-dadolwch": ("Gwilym Ryfel’s reconciliation with Dafydd ab Owain", "Englynion dadolwch Gwilym Ryfel i Ddafydd ab Owain", "dafydd", "Dafydd ab Owain Gwynedd", "Dafydd ab Owain Gwynedd", "dafydd", "gwilym",
        "Englynion of reconciliation to Dafydd ab Owain Gwynedd: God gave him the strength of Hercules, the wisdom of Solomon and the beauty of Adam.",
        "Englynion dadolwch i Ddafydd ab Owain Gwynedd: rhoddodd Duw iddo nerth Ercwlff, doethineb Selyf a phryd Adda.",
        "A dadolwch is a poem to win back a lord’s favour, and this one opens: ‘Dauyt uab ywein bwyf vn uryd a thi’, Dafydd son of Owain, may I be of one mind with you. Then the poet lists the gifts of his lord: ‘Rotes duw dri dawn’, God gave three gifts, ‘nerth ercwlff’, the strength of Hercules, ‘doethineb sselyf’, the wisdom of Solomon, ‘a phryd adaf’, and the beauty of Adam.",
        "Cerdd i ennill ffafr arglwydd yn ôl yw dadolwch, ac mae hon yn agor: ‘Dauyt uab ywein bwyf vn uryd a thi’. Yna mae’r bardd yn rhestru doniau ei arglwydd: ‘Rotes duw dri dawn’, ‘nerth ercwlff’, ‘doethineb sselyf’, ‘a phryd adaf ar dauyt’.",
        "The englynion run on in a chain, each taking up the last word of the one before. Dafydd is a dragon, a hawk, a prince of the line of Maelgwn and Coel, the son of Owain; no one can strike harder than he, not even Benlli the giant. The poet asks again and again to be welcomed back, and ends: the best love a man can have is the love of eternal God, ‘a goreu eil gerennyt’, and the second best, after God’s, is Dafydd’s.",
        "Mae’r englynion yn rhedeg mewn cadwyn, pob un yn codi gair olaf yr un o’i flaen. Mae Dafydd yn ddraig, yn hebog, yn dywysog ‘maelgynig’ a ‘coeling’, ‘mab ywein’; ni all neb daro’n galetach nag ef, nid hyd yn oed ‘benlli gawr’. Mae’r bardd yn gofyn dro ar ôl tro am gael ei groesawu’n ôl, ac yn gorffen: ‘Goreu vn goreu gerennyt y dyn yr honn duw tragywyt, a goreu eil gerennyt wedyn ronn duw ronn dauyt’.",
        ["owain-gwynedd"], "g:person-owain-gwynedd"),
    "hywel-caraf-gaer-wen": ("Hywel ab Owain: ‘I love a white fort’", "Hywel ab Owain: ‘Caraf gaer wenglaer’", "hywel", "the woman he loved", "y ferch a garai", "love", "hywel",
        "Hywel rides to a white, shining fort by the sea to see the girl he loves, and calls himself a second Garwy Hir.",
        "Mae Hywel yn marchogaeth i gaer wen ddisglair ger y môr i weld y ferch a gâr, ac yn ei alw ei hun yn ail Arwy Hir.",
        "‘Karafy gaer wennglaer’, I love a white, shining fort: the poem opens with the fort above the sea and the gull over the water. Hywel wants to ride there, though love bring him grief, to see his sister’s gentle laughter and tell her how he has been wronged, and to see his lady, ‘llywy lliw tonn dylann’, fair as the colour of the waves of Dylan.",  # feelings-ok (quotation)
        "‘Karafy gaer wennglaer o du gwenylan’: mae’r gerdd yn agor â’r gaer uwch y môr a’r wylan dros y dŵr. Mae Hywel am farchogaeth yno, er i gariad ddod â gofid iddo, ‘y edrych uy chwaer chwerthin egwan’, ac i weld ei arglwyddes, ‘llywy lliw tonn dylann’.",
        "She came to him from her own land, the colour of shining snow on a high hill, and now he is weak with longing. The poem ends with a picture from the old stories: ‘Neud athwyf o nwyf yn eil garwy hir’, I have become with passion a second Garwy Hir, the great lover of Welsh tradition, for the fair one held in the court of Ogrfan, the court of Gwenhwyfar’s father.",
        "Daeth hi ato o’i gwlad ei hun, ‘lliw eiry llathyr oeruel ar vchel uann’, a nawr mae’n wan gan hiraeth. Mae’r gerdd yn gorffen â llun o’r hen chwedlau: ‘Neud athwyf o nwyf yn eil garwy hir’, cariad mawr y traddodiad Cymreig, i’r ferch deg ‘yn llys ogyruann’, llys tad Gwenhwyfar.",
        ["hywel-ab-owain"], "p:hywel-ab-owain"),
    "hywel-caraf-gaer-falch": ("Hywel ab Owain: ‘I love a proud-built fort’", "Hywel ab Owain: ‘Caraf gaer falchwaith’", "hywel", "the woman he loved", "y ferch a garai", "love", "hywel",
        "A fort on the shore with the waves breaking on it, a girl who shines, and a year in the wilds of Eryri.",
        "Caer ar y lan a’r tonnau’n torri arni, merch sy’n disgleirio, a blwyddyn yng ngwylltir Eryri.",
        "‘Carafy gaer ualchweith’, I love a proud-built fort in the curve of the shore, where my proud lonely one lives. Many come to it with their troubles, and the wild, loud wave beats against it. It is the chosen place of a bright lady, shining as she rises from the side of the sea.",  # feelings-ok (quotation)
        "‘Carafy gaer ualchweith or gyuylchi yny bylch a balchlun vy hun yndi’. Daw llawer ati, ac mae’r ‘anwar don lauar’ yn curo arni. Dyma ‘dewisle lywy’, yn ddisglair ‘y dwyre o du gweilgi’.",
        "Hywel speaks of a woman who shines this year, and a year in the wilds of Arfon in Eryri. He does not care for tents or silk; if she would, he says, he would go to her for the sake of poetry, and he would be no more than a night’s ride from her side.",
        "Mae Hywel yn sôn am ‘wreic a lewych ar eleni’ ac am ‘ulwyddyn yn ynyal aruon yn eryri’. Nid yw’n malio am bebyll na sidan; pe mynnai hi, meddai, âi ati ‘yr barddoni’, ac ni fyddai ond ‘nossweith’ o’i hochr.",
        ["hywel-ab-owain"], "p:hywel-ab-owain"),
    "hywel-asswynaf": ("Hywel ab Owain: a ride to the girl he loves", "Hywel ab Owain: taith at y ferch a gâr", "hywel", "the woman he loved", "y ferch a garai", "love", "hywel",
        "Hywel rides a bright grey horse to the fair green land of the girl he loves, and ends wounded by love.",
        "Mae Hywel yn marchogaeth march llwyd gloyw i wlad deg las y ferch a gâr, ac yn gorffen wedi’i glwyfo gan gariad.",
        "The poem opens with a ride: today, on a bright grey steed, Hywel will go to the fair green land of the girl he loves, to win her before death. Her colour, he says, is like the white spray of the waves, ‘gwenyc gwynlas’, and his memory is full of longing.",
        "Mae’r gerdd yn agor â thaith: heddiw, ar ‘uarch gloywliw glas’, aiff Hywel ‘y threiddyaw arnat geinwlat gynlas’. Mae ei lliw, meddai, fel ‘gwenyc gwynlas’, ac mae ei gof yn ‘hiraythawc’.",
        "Though he makes a whole order of praise for her, she gives him no peace. He asks the one Son of God, from the kingdom of heaven, for help, and the last line turns the poem on its head: before I could confess my love, ‘goddef gwae ui nam lias’, I suffer, woe is me, she has slain me.",
        "Er iddo wneud ‘vrdd o uolyant’ iddi, nid yw hi’n rhoi heddwch iddo. Mae’n gofyn i ‘vn mab duw o deyrnas nef’, ac mae’r llinell olaf yn troi’r gerdd ar ei phen: ‘Kyn addef goddef gwae ui nam lias’.",
        ["hywel-ab-owain"], "p:hywel-ab-owain"),
    "hywel-rhuddlan": ("Hywel ab Owain: when Rhuddlan burned", "Hywel ab Owain: pan losgai Rhuddlan", "hywel", "the men of Gwynedd", "gwŷr Gwynedd", "war", "hywel",
        "A short war poem: the ravens glad, the court of Rhuddlan burning, and a fleet seen from Caerwen by the Menai.",
        "Cerdd ryfel fer: y brain yn llawen, llys Rhuddlan yn llosgi, a llynges i’w gweld o Gaerwen ger Menai.",
        "Every line drives on with ‘pan’, when: when the ravens were glad, when blood ran, when there was war, when the red court of Rhuddlan was burnt and red flame flared up to heaven. Rhuddlan, on the Clwyd, was the old border fortress of Gwynedd, held and lost and won back by the princes over two hundred years.",
        "Mae pob llinell yn gyrru ymlaen â ‘pan’: ‘Pan vei lawen vrein pan vrysyei waed’, pan oedd rhyfel, ‘pan rudlan pan rudlys losgei’, a’r ‘rudflam’ yn fflamio ‘hyt nef’. Rhuddlan, ar Glwyd, oedd hen gaer ffin Gwynedd, a ddaliwyd, a gollwyd ac a enillwyd yn ôl gan y tywysogion dros ddau gan mlynedd.",
        "The fire could be seen easily from Caerwen by the Menai, the poet says, and the poem ends with a fleet, ‘trychanllog’, three hundred ships, on the third day of May, and a host that turned and fled. It is a picture of war on the coast of Gwynedd seen through the eyes of a prince who fought there.",
        "Roedd y tân ‘hawd gwelet’ o ‘gaer wenn geir emyl menei’, ac mae’r gerdd yn gorffen â llynges, ‘trychanllog’, ‘trydydyd o uei’, a llu a drodd ac a ffodd. Llun yw o ryfel ar arfordir Gwynedd trwy lygaid tywysog a ymladdodd yno.",
        ["hywel-ab-owain", "owain-gwynedd"], "g:place-menai"),
    "hywel-gorfynwy": ("Hywel ab Owain: two short poems of war", "Hywel ab Owain: dwy gerdd ryfel fer", "hywel", "the men of Gwynedd", "gwŷr Gwynedd", "war", "hywel",
        "Two short pieces of war on the border of England, printed one after the other in the old book; the second is headed ‘gorhoffedd’, a boast.",
        "Dwy gerdd ryfel fer ar ffin Lloegr, wedi’u hargraffu y naill ar ôl y llall yn yr hen lyfr; mae’r ail dan y pennawd ‘gorhoffedd’.",
        "The first piece is only three lines, a memory of a time when the French, the Normans, were attacked: ‘pan achubet freinc’. The second, headed ‘gorhoffet’, is a boast of eight lines: when weapons were raised in the wood of Gorfynwy, at the very border of England, and the ruin of its towns.",
        "Tair llinell yn unig yw’r gyntaf, atgof o adeg ‘pan achubet freinc’, pan ymosodwyd ar y Normaniaid. Mae’r ail, dan y pennawd ‘gorhoffet’, yn ymffrost o wyth llinell: ‘Pan vei aryf am varyf’, ‘yng goet gorvynwy yng gordibet lloegyr a llygru y threfet’.",
        "The boast ends in a run of red words: a hand on the cross as the host rushed on, the killing, the blade red with blood, a bloody shroud and a bloody field. Between the two poems this page prints three stars, to show where one ends and the other begins.",
        "Mae’r ymffrost yn gorffen â rhes o eiriau coch: ‘llaw ar groes’ wrth i’r llu ruthro, y lladd, y llafn ‘gwaetlet’, ‘gwaetlenn am venn’ a ‘gwaetlan’. Rhwng y ddwy gerdd mae’r dudalen hon yn argraffu tair seren, i ddangos lle mae’r naill yn gorffen a’r llall yn dechrau.",
        ["hywel-ab-owain"], "p:hywel-ab-owain"),
    "hywel-fy-newis": ("Hywel ab Owain: ‘My choice’", "Hywel ab Owain: ‘Fy newis i’", "hywel", "the woman he loved", "y ferch a garai", "love", "hywel",
        "‘My choice is a lady, fine and slender’: one of the best-loved love poems in Welsh, in praise of a girl and her pure Welsh.",
        "‘Fy newis i, rhiain firain feindeg’: un o’r cerddi serch mwyaf annwyl yn Gymraeg, yn moli merch a’i Chymraeg coeth.",
        "‘Vyn dewisy riein virein veindec’, my choice is a lady, fine and slender, tall and white in her mantle. The word ‘dewis’, choice, rings through the whole poem: my choice is to be with her, to share her secret and her gifts; my choice, fair one, is your company.",
        "‘Vyn dewisy riein virein veindec, hirwen yny llenn lliw ehoec’. Mae’r gair ‘dewis’ yn canu trwy’r gerdd gyfan: fy newis yw bod gyda hi, ‘am rin am rec’; ‘dewis yw gennyfy’.",
        "One line has become famous: ‘dy goeth gymraec’, your pure Welsh, the fine speech of the girl he loves. Then he asks her what she chooses, sitting silent, and answers himself: I have chosen a girl, and I do not regret it; ‘yawn yw dewissaw dewistyn dec’, it is right to choose a fair chosen one.",
        "Mae un llinell wedi dod yn enwog: ‘Y doeth yth gyuoeth dy goeth gymraec’. Yna mae’n gofyn iddi beth a ddewis hi, ‘dec y gostec’, ac yn ateb ei hun: ‘Dewisseisy vun ual nad attrec gennyf, yawn yw dewissaw dewistyn dec’.",
        ["hywel-ab-owain"], "p:hywel-ab-owain"),
    "hywel-caraf-amser-haf": ("Hywel ab Owain: ‘I love the summer time’", "Hywel ab Owain: ‘Caraf amser haf’", "hywel", "the woman he loved", "y ferch a garai", "love", "hywel",
        "Summer, a prince’s horses on the road, the apple tree in blossom, and a slender girl so light she could fall stepping on a rush.",
        "Haf, meirch tywysog ar y ffordd, y pren afalau yn ei flodau, a merch fain mor ysgafn y gallai syrthio wrth gamu ar frwynen.",
        "‘Karafy amsser haf’, I love the summer time, the trampling of the steeds, the joy of the brave before a brave lord, the foaming wave and the apple tree dressed in a new banner of blossom. The poet rides out with his white shield on his shoulder.",  # feelings-ok (quotation)
        "‘Karafy amsser haf amssathyr gorwyt’, ‘gorawenus glyw rac glew arglwyt’, ‘gorewynawc tonn’, a ‘gorwisgwys auall arall arwyt’. Mae’r bardd yn marchogaeth allan, ‘gorwenn uy ysgwyd ar uy ysgwyt’.",
        "‘Kereis ny gefeis’, I loved and did not win: the poem turns to the girl, tall and white, the colour of the white dawn at evening, so slight and frail that stepping on a rush she might almost fall. He has pleaded with her long, he says, and is foolish with love, and he ends by asking Jesus not to blame him for it.",
        "‘Kereis ny gefeis’: mae’r gerdd yn troi at y ferch, ‘hirwen’, ‘kyfeiliw gwenn wawr yn awr echwyt’, mor fain fel ‘wrth gamu brwynen breit na dygwyt’. Mae wedi ymbil â hi’n hir, meddai, ac mae’n ynfyd gan gariad, ac mae’n gorffen: ‘Nym ceryt yessu y cyfarwyt’.",
        ["hywel-ab-owain"], "p:hywel-ab-owain"),
}

FIGS, TEXTS, PAGES = {}, [], {}
_LINKS = [("texts.html#poems-princes-twelfth", "Owain Cyfeiliog, Hywel ab Owain and their fellow poets", "Owain Cyfeiliog, Hywel ab Owain a’u cyd-feirdd")]
_POET_LINK = {"owain-c": [("text-hirlas.html", "The Hirlas of Owain", "Hirlas Owain"), ("person-owain-cyfeiliog.html", "Owain Cyfeiliog", "Owain Cyfeiliog")],
              "hywel": [("text-gorhoffedd-hywel.html", "Hywel’s boast", "Gorhoffedd Hywel"), ("person-hywel-ab-owain.html", "Hywel ab Owain Gwynedd", "Hywel ab Owain Gwynedd")],
              "gwynfardd": [("text-canu-dewi.html", "Gwynfardd’s song to Dewi", "Canu Dewi Gwynfardd"), ("person-yr-arglwydd-rhys.html", "The Lord Rhys", "Yr Arglwydd Rhys")],
              "daniel": [("person-owain-gwynedd.html", "Owain Gwynedd", "Owain Gwynedd"), ("text-cynddelw-marwnad-owain.html", "Cynddelw’s elegy for Owain Gwynedd", "Marwnad Owain Gwynedd gan Gynddelw")],
              "gwilym": [("person-owain-gwynedd.html", "Owain Gwynedd, Dafydd’s father", "Owain Gwynedd, tad Dafydd")]}
_ORDER = list(_P)


def _next(i):
    n = _ORDER[(_ORDER.index(i) + 1) % len(_ORDER)]
    return [(f"text-{n}.html", _P[n][0], _P[n][1])]


for _id, (_en, _cy, _dk, _fen, _fcy, _wk, _pk, _sen, _scy, _a_en, _a_cy, _b_en, _b_cy, _ppl, _pic) in _P.items():
    _t = FULL[_id]
    _wh = _WHO[_wk]
    _po = _POETS[_pk]
    _den, _dcy = _D[_dk]
    FIGS[f"gg-{_id}"] = full((_en, _cy), _t, [], _WHERE, _MYV)
    TEXTS.append(dict(id=_id, en=_en, cy=_cy, date=_den, dateCy=_dcy, era="medieval", sumEn=_sen, sumCy=_scy,
                      kept=("The Hendregadredd Manuscript (NLW MS 6680B) and other copies, National Library of Wales",
                            "Llawysgrif Hendregadredd (LlGC 6680B) a chopïau eraill, Llyfrgell Genedlaethol Cymru"), pic=_pic))
    PAGES[_id] = dict(pEn=[
        f"|| Poet | {_po[0]}", f"|| For | {_fen}", f"|| Length | {len(_t)} lines in the printed Welsh",
        f"## {_wh[0]}", _wh[2], "## What it says", _a_en + _C, _b_en + _C,
        f"!! gg-{_id}", "## The poet", _po[2], "## The text on this page", _NOTE_EN,
    ], pCy=[
        f"|| Bardd | {_po[1]}", f"|| I | {_fcy}", f"|| Hyd | {len(_t)} o linellau yn y Gymraeg brintiedig",
        f"## {_wh[1]}", _wh[3], "## Beth mae’n ei ddweud", _a_cy + _C, _b_cy + _C,
        f"!! gg-{_id}", "## Y bardd", _po[3], "## Y testun ar y dudalen hon", _NOTE_CY,
    ], people=_ppl, links=_LINKS + _POET_LINK.get(_pk, []) + _next(_id))

# The whole Welsh added to pages already on the site (src/welshtexts_g.py)
_OLD = {"hirlas": ("The Hirlas of Owain", "Hirlas Owain"), "canu-dewi": ("Gwynfardd’s song to Dewi", "Canu Dewi gan Wynfardd"),
        "gorhoffedd-hywel": ("Hywel ab Owain Gwynedd’s boast", "Gorhoffedd Hywel ab Owain Gwynedd")}
EXTRA = {}
for _id, _t in _OLD.items():
    FIGS[f"gg-{_id}"] = full(_t, FULL[_id], [], _WHERE, _MYV)
    EXTRA[_id] = (["## The whole poem in Welsh", f"!! gg-{_id}", _NOTE_EN], ["## Y gerdd gyfan yn Gymraeg", f"!! gg-{_id}", _NOTE_CY])

_LLFARDD = (B, "Kathleen Anne Bramley and others (eds.)", "Gwaith Llywelyn Fardd I ac Eraill o Feirdd y Ddeuddegfed Ganrif",
            "Cyfres Beirdd y Tywysogion II, University of Wales Press, Cardiff, 1994",
            "The modern edition of the poems of Hywel ab Owain Gwynedd, Owain Cyfeiliog, Gwynfardd Brycheiniog, Gwilym Ryfel, Daniel ap Llosgwrn Mew and others.",
            "Yr argraffiad modern o gerddi Hywel ab Owain Gwynedd, Owain Cyfeiliog, Gwynfardd Brycheiniog, Gwilym Ryfel, Daniel ap Llosgwrn Mew ac eraill.")
_DWB = {"owain-c": ["owain-cyfeiliog"], "daniel": ["owain-gwynedd"], "gwynfardd": ["yr-arglwydd-rhys"], "gwilym": ["owain-gwynedd"], "hywel": ["hywel-ab-owain"]}
REFS = {f"text-{_id}": dict(dwb=_DWB[v[6]], items=[_MYVR, _ANWYL, _LLFARDD]) for _id, v in _P.items()}
