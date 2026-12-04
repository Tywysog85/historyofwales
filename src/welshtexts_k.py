"""The old Welsh texts (src/welshtexts.py), part eleven: 31 poems of the Book of Taliesin printed in full, one page each.

Ifan (17 November 2026): "i want every old welsh poem on the site. all of them", and "print everything from the old
manuscripts and books" from the old printed editions. These are the 31 poems of the Book of Taliesin (Peniarth 2,
written about 1350) that had no page yet. Each page has a long guide (who it was for, what it says: src/welshtexts_k_guide.py) and the whole poem: the Welsh as W. F.
Skene printed it in The Four Ancient Books of Wales (1868, vol. 2) and the English translation made for him by Robert
Williams of Rhydycroesau (vol. 1). Both are out of copyright. The texts are in src/welshtexts_k_text.py.

Every guide says only what the poem itself says, or what the printed editions say about it.
"""
from person_long_common import src
from poembox import full
from refs import P, B
from welshtexts_k_text import FULL
from welshtexts_k_guide import G as _G, POET_EN as _POET_EN, POET_CY as _POET_CY

_SK1 = "https://archive.org/details/fourancientbooks01skenuoft"
_SK2 = "https://archive.org/details/fourancientbooks02skenuoft"
_EV10 = "https://archive.org/details/facsimiletextofb00evanuoft"
_EV15 = "https://archive.org/details/cu31924068919541"

CITES = {
    "tl-skene1": src("Skene 1868", "Skene 1868", "The Four Ancient Books of Wales, vol. 1",
                     "W. F. Skene, The Four Ancient Books of Wales, 1868", "W. F. Skene, The Four Ancient Books of Wales, 1868",
                     "The English translation of the Book of Taliesin, made by Robert Williams of Rhydycroesau.",
                     "Cyfieithiad Saesneg Llyfr Taliesin, gwaith Robert Williams o Rydycroesau.", _SK1),
    "tl-skene2": src("Skene 1868", "Skene 1868", "The Four Ancient Books of Wales, vol. 2",
                     "W. F. Skene, The Four Ancient Books of Wales, 1868", "W. F. Skene, The Four Ancient Books of Wales, 1868",
                     "The Welsh text of the Book of Taliesin, printed from the manuscript, with notes.",
                     "Testun Cymraeg Llyfr Taliesin, wedi’i argraffu o’r llawysgrif, gyda nodiadau.", _SK2, lang="cy"),
    "tl-evans10": src("Evans 1910", "Evans 1910", "Facsimile & Text of the Book of Taliesin",
                      "J. Gwenogvryn Evans, 1910", "J. Gwenogvryn Evans, 1910",
                      "The whole manuscript printed letter by letter, page by page, with pictures of its pages.",
                      "Y llawysgrif gyfan wedi’i hargraffu lythyren wrth lythyren, dudalen wrth dudalen, gyda lluniau o’i thudalennau.", _EV10, lang="cy"),
    "tl-evans15": src("Evans 1915", "Evans 1915", "Poems from the Book of Taliesin",
                      "J. Gwenogvryn Evans, 1915", "J. Gwenogvryn Evans, 1915",
                      "The poems again, with Evans’s own readings and translation.",
                      "Y cerddi eto, gyda darlleniadau a chyfieithiad Evans ei hun.", _EV15),
}

_WHERE = ("The Four Ancient Books of Wales, W. F. Skene, 1868: Welsh text vol. 2, translation by Robert Williams vol. 1",
          "The Four Ancient Books of Wales, W. F. Skene, 1868: y testun Cymraeg yng nghyfrol 2, cyfieithiad Robert Williams yng nghyfrol 1")

# id: (English title, Welsh title, kind EN, kind CY, summary EN, summary CY, [paragraph EN, paragraph CY] x2)
_P = {
    "marwnad-y-milfeib": (
        "The elegy of the thousand sons", "Marwnad y Milfeib", "a long religious poem", "cerdd grefyddol hir",
        "A long prayer to the Trinity that calls up the hosts of the saints of the whole world, from Bethlehem and Rome to Armorica.",
        "Gweddi hir i’r Drindod sy’n galw ar luoedd saint y byd i gyd, o Fethlehem a Rhufain hyd Lydaw.",
        "The poet begins with a prayer to the Trinity and asks to be ready before his soul leaves his body. Then, verse after verse, he calls on ‘the number of the saints’: the nine orders of heaven, the apostles and martyrs, the children slain by Herod, and the saints of Jerusalem, Rome, Alexandria, Armorica and the East.[[cite:tl-skene1]]",
        "Mae’r bardd yn dechrau â gweddi i’r Drindod ac yn gofyn am fod yn barod cyn i’w enaid adael ei gorff. Yna, bennill ar ôl pennill, mae’n galw ar ‘nifer y saint’: naw urdd y nef, yr apostolion a’r merthyron, y plant a laddwyd gan Herod, a saint Caersalem, Rhufain, Alecsandria, Llydaw a’r Dwyrain.[[cite:tl-skene1]]",
        "The ‘thousand sons’ of the title are the holy innocents of Bethlehem. Lines of Latin from the hymns of the church are woven into the Welsh, and the poem ends by asking that the poet’s soul be counted among the saints in heaven.[[cite:tl-skene1,tl-skene2]]",
        "Y ‘milfeib’ yn y teitl yw plant diniwed Bethlehem. Mae llinellau Lladin o emynau’r eglwys wedi’u gweu i’r Gymraeg, ac mae’r gerdd yn gorffen drwy ofyn am gael cyfrif enaid y bardd ymhlith y saint yn y nef.[[cite:tl-skene1,tl-skene2]]"),
    "buarth-beirdd": (
        "The fold of the bards", "Buarth Beirdd", "a poem of the bard’s craft", "cerdd am grefft y bardd",
        "Taliesin mocks the vain bards of his day and boasts of his own art: “I am a clear singer; I am steel; I am a druid.”",
        "Mae Taliesin yn gwawdio beirdd ofer ei ddydd ac yn ymffrostio yn ei gelfyddyd ei hun: “Wyf i ganiad, wyf dur, wyf derwydd.”",
        "The poet thinks about the empty songs of the bards of Britain and the ‘fold of the bards’, the place where poets are tested. He answers them with a list of what he is: a harmonious singer, steel, a druid, a craftsman, a serpent, love.[[cite:tl-skene1]]",
        "Mae’r bardd yn ystyried caneuon gwag beirdd Prydain a ‘buarth y beirdd’, y lle y profir y beirdd ynddo. Mae’n eu hateb â rhestr o’r hyn ydyw: canwr cytûn, dur, derwydd, crefftwr, sarff, cariad.[[cite:tl-skene1]]",
        "He tells the poor bards that they sing by rote and do not know the deep things of song. The poem ends with a prayer to the son of Mary. It is one of several poems in the book in which Taliesin speaks as the master of all poets.[[cite:tl-skene1,tl-skene2]]",
        "Mae’n dweud wrth y beirdd gwael eu bod yn canu ar eu cof heb wybod pethau dwfn y gân. Mae’r gerdd yn gorffen â gweddi i fab Mair. Mae’n un o sawl cerdd yn y llyfr lle mae Taliesin yn siarad fel meistr yr holl feirdd.[[cite:tl-skene1,tl-skene2]]"),
    "addfwynau-taliesin": (
        "The fair things of Taliesin", "Addfwynau Taliesin", "a poem of good things", "cerdd am bethau da",
        "A list of the pleasant things of life, each line beginning ‘Addfwyn’: the harvest, the sun, a feast, a fine horse, and the Welsh tongue.",
        "Rhestr o bethau dymunol bywyd, pob llinell yn dechrau ag ‘Addfwyn’: y cynhaeaf, yr haul, gwledd, march hardd, a’r iaith Gymraeg.",
        "Every pair of lines begins with the word ‘addfwyn’, pleasant or fair. The poet names the good things of the world one after another: a feast with mead horns, berries at harvest time, wheat on the stalk, the sun in the sky, a horse with a thick mane, a wedding ring.[[cite:tl-skene1]]",
        "Mae pob cwpled yn dechrau â’r gair ‘addfwyn’. Mae’r bardd yn enwi pethau da’r byd y naill ar ôl y llall: gwledd gyda chyrn medd, aeron adeg cynhaeaf, gwenith ar y gwelltyn, yr haul yn yr wybren, march â mwng trwchus, modrwy briodas.[[cite:tl-skene1]]",
        "Among them he names Cymraeg, the Welsh language itself, and at the end the best of all: the Communion, and the Creator in heaven. It is one of the most loved poems in the book.[[cite:tl-skene1,tl-skene2]]",
        "Yn eu plith mae’n enwi’r Gymraeg ei hun, ac ar y diwedd y gorau oll: y Cymun, a’r Creawdwr yn y nef. Mae’n un o gerddi mwyaf hoff y llyfr.[[cite:tl-skene1,tl-skene2]]"),
    "deus-duw": (
        "God, God of creation", "Dews Duw", "a long religious poem", "cerdd grefyddol hir",
        "A great hymn to God the Creator, which looks forward to the Day of Judgement and the end of the world.",
        "Emyn mawr i Dduw’r Creawdwr, sy’n edrych ymlaen at Ddydd y Farn a diwedd y byd.",
        "The poem opens in praise of God the maker, ‘ruler, strengthener of blood’, and of Christ Jesus who guards his people. Nobody has been born, says the poet, who is equal to God.[[cite:tl-skene1]]",
        "Mae’r gerdd yn agor drwy foli Duw’r gwneuthurwr, ‘rhwyf, nerthwr gwaed’, a Christ Iesu sy’n gwarchod ei bobl. Ni aned neb, medd y bardd, sy’n gydradd â Duw.[[cite:tl-skene1]]",
        "Then it turns to the Day of Judgement: the trumpets, the dead rising, the wind and the lightning, and the fire that will end the world. Its last lines pray that the poet may come safe through that day to the Creator.[[cite:tl-skene1,tl-skene2]]",
        "Yna mae’n troi at Ddydd y Farn: yr utgyrn, y meirw’n codi, y gwynt a’r mellt, a’r tân a ddaw â’r byd i ben. Mae ei llinellau olaf yn gweddïo am i’r bardd ddod yn ddiogel drwy’r dydd hwnnw at y Creawdwr.[[cite:tl-skene1,tl-skene2]]"),
    "angar-cyfyndawd": (
        "The unloving fellowship", "Angar Cyfyndawd", "a long poem of the bard’s learning", "cerdd hir am ddysg y bardd",
        "The longest poem of its kind in the book: Taliesin sets riddles before the other bards and tells of the Awen, the gift of poetry.",
        "Cerdd hiraf o’i bath yn y llyfr: mae Taliesin yn gosod posau gerbron y beirdd eraill ac yn sôn am yr Awen, rhodd yr awen farddol.",
        "A bard is here, the poem begins, who has not yet sung what he will sing. Then Taliesin asks question after question that only a true poet could answer: why is a stone hard, why is a thorn sharp, where does the night go, what holds up the world?[[cite:tl-skene1]]",
        "Mae bardd yma, medd dechrau’r gerdd, nad yw eto wedi canu’r hyn a gân. Yna mae Taliesin yn gofyn cwestiwn ar ôl cwestiwn na allai neb ond gwir fardd eu hateb: pam mae carreg yn galed, pam mae draenen yn finiog, i ble’r â’r nos, beth sy’n dal y byd?[[cite:tl-skene1]]",
        "Along the way it names Elphin, Gwydion, Ogyrfen and Aeneas, and it tells how the Awen came from the cauldron. At over 250 lines it is one of the longest poems in the manuscript.[[cite:tl-skene1,tl-skene2]]",
        "Ar y ffordd mae’n enwi Elffin, Gwydion, Ogyrfen ac Eneas, ac mae’n dweud sut y daeth yr Awen o’r pair. Gyda mwy na 250 o linellau mae’n un o gerddi hiraf y llawysgrif.[[cite:tl-skene1,tl-skene2]]"),
    "daronwy": (
        "Daronwy", "Daronwy", "a poem of wonders", "cerdd o ryfeddodau",
        "A dark poem that asks what tree is greater than Daronwy, and names the magic wand of Mathonwy.",
        "Cerdd dywyll sy’n gofyn pa bren sy’n fwy na Daronwy, ac sy’n enwi hudlath Mathonwy.",
        "The poem begins with a prayer that God keep the heavens from a great flood. Then it asks what tree is greater than Daronwy, and speaks of the light of the men of Goronwy and the magic wand of Mathonwy, which grew in the wood.[[cite:tl-skene1]]",
        "Mae’r gerdd yn dechrau â gweddi ar i Dduw gadw’r nefoedd rhag dilyw mawr. Yna mae’n gofyn pa bren sy’n fwy na Daronwy, ac yn sôn am oleuni gwŷr Goronwy a hudlath Mathonwy, a dyfodd yn y coed.[[cite:tl-skene1]]",
        "Mathonwy is the father of Math in the Fourth Branch of the Mabinogi. The poem goes on to the Cymry and Prydain, the strangers in the land and a hope for Cynan. Nobody is sure who or what Daronwy was.[[cite:tl-skene1,tl-skene2]]",
        "Mathonwy yw tad Math ym Mhedwaredd Gainc y Mabinogi. Mae’r gerdd yn mynd ymlaen at y Cymry a Phrydain, y dieithriaid yn y tir a gobaith am Gynan. Nid oes neb yn sicr pwy neu beth oedd Daronwy.[[cite:tl-skene1,tl-skene2]]"),
    "cadau-gwallawg": (
        "The battles of Gwallawg", "Cadau Gwallawg", "a poem of praise to a king", "cerdd fawl i frenin",
        "A praise poem to Gwallawg son of Lleenawg, king of Elmet in the Old North, and the battles he won.",
        "Cerdd fawl i Wallawg fab Lleenawg, brenin Elfed yn yr Hen Ogledd, a’r brwydrau a enillodd.",
        "Gwallawg son of Lleenawg was a king of the Britons of the North, named with Urien in the old histories as one of the kings who fought the Angles. The poem praises him in the name of the Ruler of heaven: his princely spear, his care for his friends, and the gratitude of Prydain.[[cite:tl-skene1]]",
        "Roedd Gwallawg fab Lleenawg yn frenin ar Frythoniaid y Gogledd, a enwir gydag Urien yn yr hen hanesion yn un o’r brenhinoedd a ymladdodd yn erbyn yr Eingl. Mae’r gerdd yn ei foli yn enw Rhwyf y nef: ei waywffon dywysogaidd, ei ofal am ei gyfeillion, a diolch Prydain.[[cite:tl-skene1]]",
        "It names the battles of his life, at Eiddyn and in Aeron, in Mona and in Brycheiniog, and ends by wishing that he will have a place in heaven. The Book of Taliesin keeps a second poem to him, The excellence of Gwallawg.[[cite:tl-skene1,tl-skene2]]",
        "Mae’n enwi brwydrau ei fywyd, yn Eiddyn ac yn Aeron, ym Môn ac ym Mrycheiniog, ac yn gorffen drwy ddymuno lle iddo yn y nef. Mae Llyfr Taliesin yn cadw ail gerdd iddo, Rhagoriaeth Gwallawg.[[cite:tl-skene1,tl-skene2]]"),
    "glaswawd-taliesin": (
        "Taliesin’s song of praise", "Glaswawd Taliesin", "a poem of prophecy", "cerdd ddarogan",
        "A poem of battles to come on the Menai and the Conwy, and of the Cymry rising with Cynan and Cadwaladr.",
        "Cerdd am frwydrau i ddod ar y Fenai a’r Gonwy, ac am y Cymry’n codi gyda Chynan a Chadwaladr.",
        "Messengers have come to the poet, and he sees war ahead: a battle on the Menai, more on the Conwy, the strokes of Edern, fleets in the river and three nights of fighting.[[cite:tl-skene1]]",
        "Mae negeswyr wedi dod at y bardd, ac mae’n gweld rhyfel o’i flaen: brwydr ar y Fenai, rhagor ar y Gonwy, ergydion Edern, llongau yn yr afon a thair noson o ymladd.[[cite:tl-skene1]]",
        "It names Anarawd, Cynan and Cadwaladr, the heroes the Welsh looked for to lead them, and it ends with the Saxons driven out and the Cymry glad again. It belongs with the other poems of prophecy in the book, such as the Great Prophecy of Britain.[[cite:tl-skene1,tl-skene2]]",
        "Mae’n enwi Anarawd, Cynan a Chadwaladr, yr arwyr y disgwyliai’r Cymry iddynt eu harwain, ac mae’n gorffen â’r Saeson wedi’u gyrru allan a’r Cymry’n llawen eto. Mae’n perthyn i gerddi darogan eraill y llyfr, megis Armes Prydein Fawr.[[cite:tl-skene1,tl-skene2]]"),
    "cadair-taliesin": (
        "The chair of Taliesin", "Cadair Taliesin", "a poem of the bard’s craft", "cerdd am grefft y bardd",
        "Taliesin claims the bard’s chair and lists what goes into the cauldron of poetry, from honey and clover to the gift of the druids.",
        "Mae Taliesin yn hawlio cadair y bardd ac yn rhestru’r hyn sy’n mynd i bair yr awen, o fêl a meillion i ddawn y derwyddon.",
        "‘I am the one who stirs the praise of God the Ruler,’ the poem begins. Taliesin says what a true poet needs: the Awen at evening, the breast of an astrologer, and no fear of the loud bards around him. He is not a dumb artist, he says, but known among the bards of the people.[[cite:tl-skene1]]",
        "‘Myfi yw’r un sy’n deffro mawl Duw’r Rhwyf,’ medd dechrau’r gerdd. Mae Taliesin yn dweud beth sydd ei angen ar wir fardd: yr Awen gyda’r hwyr, bron sywedydd, a dim ofn y beirdd swnllyd o’i gwmpas. Nid crefftwr mud mohono, meddai, ond un amlwg ymhlith beirdd y bobl.[[cite:tl-skene1]]",
        "Then comes a long list of the things of the cauldron: the golden pipes of Lleu, the herbs of the physician, wine from Rome, honey and clover, and mead horns, ‘the gift of the druids’. The poem also names Myrddin.[[cite:tl-skene1,tl-skene2]]",
        "Yna daw rhestr hir o bethau’r pair: pibau aur Lleu, llysiau’r meddyg, gwin o Rufain, mêl a meillion, a chyrn medd, ‘dawn y derwyddon’. Mae’r gerdd hefyd yn enwi Myrddin.[[cite:tl-skene1,tl-skene2]]"),
    "canu-y-gwynt": (
        "The song of the wind", "Canu y Gwynt", "a riddle poem", "cerdd bos",
        "One of the oldest riddles in Welsh: ‘Guess who it is’, a strong creature without flesh or bone, head or feet. The answer is the wind.",
        "Un o’r posau hynaf yn Gymraeg: ‘Dechymic pwy yw’, creadur cadarn heb gig nac asgwrn, pen na thraed. Yr ateb yw’r gwynt.",
        "‘Guess who it is,’ the poem begins: a creature made before the Flood, strong, without flesh or bone, veins or blood, head or feet. It is in the field and in the wood, on sea and on land; it is never seen, it is loud and it is dumb, it is good and it is bad.[[cite:tl-skene1]]",
        "‘Dechymic pwy yw,’ medd dechrau’r gerdd: creadur a grëwyd cyn y Dilyw, cadarn, heb gig nac asgwrn, gwythiennau na gwaed, pen na thraed. Mae yn y maes ac yn y coed, ar y môr ac ar y tir; ni welir byth mohono, mae’n llafar ac mae’n fud, mae’n dda ac mae’n ddrwg.[[cite:tl-skene1]]",
        "The answer, the wind, is the title the scribe gave it. The second half of the poem turns to the Creator who made the wind and all things, to the seven stars and to the fall of Lucifer, and ends with a prayer to ‘Our Father’.[[cite:tl-skene1,tl-skene2]]",
        "Yr ateb, y gwynt, yw’r teitl a roddodd y copïydd iddi. Mae ail hanner y gerdd yn troi at y Creawdwr a wnaeth y gwynt a phob peth, at y saith seren ac at gwymp Lwsiffer, ac yn gorffen â gweddi i ‘Ein Tad’.[[cite:tl-skene1,tl-skene2]]"),
    "calchfynydd": (
        "News has come from Calchfynydd", "Cychwedl a ddoddyw o Galchfynydd", "a poem of war in the Old North", "cerdd ryfel o’r Hen Ogledd",
        "A poem of raids and battles in the Old North: news from Calchfynydd, cattle driven off, and fighting by the Clyde.",
        "Cerdd am gyrchoedd a brwydrau yn yr Hen Ogledd: newyddion o Galchfynydd, gwartheg wedi’u gyrru ymaith, ac ymladd ger afon Clud.",
        "‘News has come to me from Calchfynydd,’ the poet begins: there has been a raid, worthy of praise, and the people are full of war. He calls for the cattle of the son of Idno to come to Dyfed, and tells of an expedition to the land of Gwyddno.[[cite:tl-skene1]]",
        "‘Cychwedl a ddoddyw ataf o Galchfynydd,’ medd y bardd: bu cyrch, teilwng o fawl, ac mae’r bobl yn llawn rhyfel. Mae’n galw am i wartheg mab Idno ddod i Ddyfed, ac yn sôn am ymgyrch i dir Gwyddno.[[cite:tl-skene1]]",
        "The poem goes on to the men of the Clyde and Alclud, the battle at the meeting of Gwrgun, Owain and the land of Rheged. It is one of the poems of the book that keeps the names of the kingdoms of the Britons of the North.[[cite:tl-skene1,tl-skene2]]",
        "Mae’r gerdd yn mynd ymlaen at wŷr Clud ac Alclud, y frwydr yng nghyfarfod Gwrgun, Owain a thir Rheged. Mae’n un o gerddi’r llyfr sy’n cadw enwau teyrnasoedd Brythoniaid y Gogledd.[[cite:tl-skene1,tl-skene2]]"),
    "canu-y-medd": (
        "The song of the mead", "Canu y Medd", "a poem of praise and thanks", "cerdd fawl a diolch",
        "A short song in praise of mead, ‘which the bees collect’, and of God who gave every good thing, with a wish for Elffin’s freedom.",
        "Cân fer i foli’r medd, ‘a gasgl y gwenyn’, a Duw a roddodd bob peth da, gyda dymuniad am ryddid Elffin.",
        "The poet adores the Ruler who made heaven, water and every gift. He wishes that Maelgwn of Môn may be merry with mead from the foaming horns, the pure drink that the bees collect but do not enjoy themselves.[[cite:tl-skene1]]",
        "Mae’r bardd yn addoli’r Rhwyf a wnaeth y nef, y dŵr a phob rhodd. Mae’n dymuno i Faelgwn Môn fod yn llawen gan fedd o’r cyrn ewynnog, y ddiod bur a gasgl y gwenyn heb ei mwynhau eu hunain.[[cite:tl-skene1]]",
        "Then he prays to the lord of the land of peace to free Elffin from exile, and thanks the man who gave him wine, ale and mead and fine horses. It links with the tale of Taliesin, in which the young poet wins his master Elffin’s freedom.[[cite:tl-skene1,tl-skene2]]",
        "Yna mae’n gweddïo ar arglwydd gwlad hedd i ryddhau Elffin o alltudiaeth, ac yn diolch i’r gŵr a roddodd iddo win, cwrw a medd a meirch hardd. Mae’n cysylltu â hanes Taliesin, lle mae’r bardd ifanc yn ennill rhyddid ei feistr Elffin.[[cite:tl-skene1,tl-skene2]]"),
    "canu-y-cwrw": (
        "The song of the ale", "Canu y Cwrw", "a poem of praise", "cerdd fawl",
        "A song to the God who made the barley and the ale, which turns to the warriors and kings of the Cymry who drank it.",
        "Cân i’r Duw a wnaeth yr haidd a’r cwrw, sy’n troi at ryfelwyr a brenhinoedd y Cymry a’i hyfai.",
        "The poem praises the one ‘who chained the wind’, who made the summer sun and the crops. It tells how the barley is grown, steeped and brewed into ale, and how the ale is brought to the feast.[[cite:tl-skene1]]",
        "Mae’r gerdd yn moli’r un ‘a gadwynodd y gwynt’, a wnaeth haul yr haf a’r cnydau. Mae’n dweud sut y tyfir yr haidd, ei fwydo a’i fragu’n gwrw, a sut y dygir y cwrw i’r wledd.[[cite:tl-skene1]]",
        "Then it remembers the men of the Cymry: Urien and Caradog, the men of Gododdin, Maelgwn and Ynyr, the men of Gwent and Mynyw. Like the Song of the Mead, it is a song of the hall, where poet and warriors drank together.[[cite:tl-skene1,tl-skene2]]",
        "Yna mae’n cofio gwŷr y Cymry: Urien a Charadog, gwŷr Gododdin, Maelgwn ac Ynyr, gwŷr Gwent a Mynyw. Fel Canu y Medd, cân y neuadd yw hi, lle’r yfai’r bardd a’r rhyfelwyr gyda’i gilydd.[[cite:tl-skene1,tl-skene2]]"),
    "plaau-yr-aifft": (
        "The plagues of Egypt", "Plaau yr Aifft", "a religious poem from the Bible", "cerdd grefyddol o’r Beibl",
        "The ten plagues of Egypt told one by one in short Welsh lines, from the frogs and the flies to the death of the firstborn.",
        "Deg pla’r Aifft wedi’u hadrodd fesul un mewn llinellau Cymraeg byr, o’r llyffantod a’r pryfed i farwolaeth y cyntafanedig.",
        "The poem tells the story of Exodus. God took vengeance on the people of Pharaoh for the Hebrews, and sent ten plagues before the Egyptians were drowned in the sea.[[cite:tl-skene1]]",
        "Mae’r gerdd yn adrodd stori Exodus. Dialodd Duw ar bobl Pharo dros yr Hebreaid, ac anfonodd ddeg pla cyn i’r Eifftiaid foddi yn y môr.[[cite:tl-skene1]]",
        "Each plague has its own lines: the fish dying, the frogs filling rivers and houses, the gnats, the flies, the death of the animals, the sores, the hail, the locusts, the darkness and the death of the firstborn. It ends in praise of Christ.[[cite:tl-skene1,tl-skene2]]",
        "Mae gan bob pla ei linellau ei hun: y pysgod yn marw, y llyffantod yn llenwi afonydd a thai, y gwybed, y pryfed, marwolaeth yr anifeiliaid, y cornwydydd, y cenllysg, y locustiaid, y tywyllwch a marwolaeth y cyntafanedig. Mae’n gorffen drwy foli Crist.[[cite:tl-skene1,tl-skene2]]"),
    "llath-moesen": (
        "The rod of Moses", "Llath Moesen", "a religious poem", "cerdd grefyddol",
        "A poem of praise to Christ, born of Mary of the rod of Jesse, which names Solomon, Herod and the rivers of Paradise.",
        "Cerdd fawl i Grist, a aned o Fair o wialen Jesse, sy’n enwi Solomon, Herod ac afonydd Paradwys.",
        "The poem praises Christ the Ruler, who sits on the lap of Mary, and the rods of Jesse from which he came. It remembers the temple of Solomon and the prophets who foretold the birth of Jesus.[[cite:tl-skene1]]",
        "Mae’r gerdd yn moli Crist y Rhwyf, sy’n eistedd ar lin Mair, a gwiail Jesse y daeth ohonynt. Mae’n cofio teml Solomon a’r proffwydi a ragfynegodd enedigaeth Iesu.[[cite:tl-skene1]]",
        "It names Herod and Nazareth, Ethiopia and the Nile, and the rod of Moses that gives the poem its name. The Welsh of the second half is among the hardest in the book, and the old translation often has to guess.[[cite:tl-skene1,tl-skene2]]",
        "Mae’n enwi Herod a Nasareth, Ethiopia a’r Neil, a gwialen Moses sy’n rhoi ei henw i’r gerdd. Mae Cymraeg yr ail hanner ymhlith y caletaf yn y llyfr, ac mae’r hen gyfieithiad yn aml yn gorfod dyfalu.[[cite:tl-skene1,tl-skene2]]"),
    "canu-y-meirch": (
        "The song of the horses", "Canu y Meirch", "a poem of wonders", "cerdd o ryfeddodau",
        "A poem of fire and dawn that names the famous horses of the heroes of the Britons, among them Arthur’s.",
        "Cerdd o dân a gwawr sy’n enwi meirch enwog arwyr y Brythoniaid, yn eu plith un Arthur.",
        "The poem opens with fire breaking out with matchless fury, the fiery light of dawn, higher than every cloud. The poet praises it above the earth and speaks of the wedding feast of Llŷr.[[cite:tl-skene1]]",
        "Mae’r gerdd yn agor â thân yn torri allan yn ddigymar, golau tanllyd y wawr, yn uwch na phob cwmwl. Mae’r bardd yn ei foli uwchlaw’r ddaear ac yn sôn am wledd briodas Llŷr.[[cite:tl-skene1]]",
        "Then it names the horses of the heroes, one after another: the horses of Caradog, of Gwythur and Gwarddur, of Morial and Rhydderch, of Constantine, and the horse of Arthur. Lists of famous horses were part of the learning of the Welsh poets, as in the Triads of the Horses.[[cite:tl-skene1,tl-skene2]]",
        "Yna mae’n enwi meirch yr arwyr, y naill ar ôl y llall: meirch Caradog, Gwythur a Gwarddur, Morial a Rhydderch, Cystennin, a march Arthur. Roedd rhestrau o feirch enwog yn rhan o ddysg beirdd Cymru, fel yn Nhrioedd y Meirch.[[cite:tl-skene1,tl-skene2]]"),
    "y-gofeisws-byd": (
        "The making of the world", "Y Gofeisws Byd", "a poem on Alexander the Great", "cerdd am Alecsander Fawr",
        "A poem on Alexander the Great: his wars with Darius, his golden chains, and the lands of the world he ruled.",
        "Cerdd am Alecsander Fawr: ei ryfeloedd â Dareius, ei gadwynau aur, a thiroedd y byd a reolodd.",
        "The poem praises a king who ruled his country well and was generous, and who broke Darius three times in battle. This is Alexander the Great, the conqueror of the ancient world, well known to the Welsh poets from the learning of the church.[[cite:tl-skene1]]",
        "Mae’r gerdd yn moli brenin a reolodd ei wlad yn dda ac a fu’n hael, ac a dorrodd Ddareius deirgwaith mewn brwydr. Alecsander Fawr yw hwn, concwerwr yr hen fyd, a oedd yn adnabyddus i feirdd Cymru o ddysg yr eglwys.[[cite:tl-skene1]]",
        "It tells how he was held in golden fetters, how death came for him, and it lists the lands he took: Syria and Persia, Babylon and the lands of Europe. It goes with the poem that follows it in the book, Alexander the Great.[[cite:tl-skene1,tl-skene2]]",
        "Mae’n dweud sut y daliwyd ef mewn llyffetheiriau aur, sut y daeth angau ato, ac mae’n rhestru’r tiroedd a gymerodd: Syria a Phersia, Babilon a thiroedd Ewrop. Mae’n mynd gyda’r gerdd sy’n ei dilyn yn y llyfr, Rhyfeddaf na Chiawr.[[cite:tl-skene1,tl-skene2]]"),
    "ar-clawr-elfydd": (
        "On the face of the earth", "Ar Clawr Elfydd", "a short religious poem", "cerdd grefyddol fer",
        "Twelve lines in praise of Christ, son of God and son of Mary, ending with the Cross as a breastplate against every harm.",
        "Deuddeg llinell i foli Crist, mab Duw a mab Mair, yn gorffen â’r Groes yn llurig rhag pob niwed.",
        "On the face of the earth, the poem begins, his equal was not born: three persons in one God, son of the Godhead and son of the manhood, son of the blessed Mary, of the race of Adam and Abraham.[[cite:tl-skene1]]",
        "Ar glawr elfydd, medd dechrau’r gerdd, ni aned ei gyfryw: tri pherson mewn un Duw, mab y Duwdod a mab y dyndod, mab Mair fendigaid, o hil Adda ac Abraham.[[cite:tl-skene1]]",
        "He healed the blind and the deaf with a word. The poem confesses the sins of the people and ends by calling on the Cross of Christ as a shining breastplate and a city of protection. It is one of the shortest poems in the book.[[cite:tl-skene1,tl-skene2]]",
        "Iachaodd y dall a’r byddar â gair. Mae’r gerdd yn cyffesu pechodau’r bobl ac yn gorffen drwy alw ar Groes Crist yn llurig ddisglair ac yn ddinas nawdd. Mae’n un o gerddi byrraf y llyfr.[[cite:tl-skene1,tl-skene2]]"),
    "rhyfeddaf-na-chiawr": (
        "Alexander the Great", "Rhyfeddaf na Chiawr", "a poem on Alexander the Great", "cerdd am Alecsander Fawr",
        "Alexander goes under the sea and above the wind in search of knowledge: one of the oldest Welsh tellings of his travels.",
        "Alecsander yn mynd dan y môr ac uwch y gwynt i chwilio am wybodaeth: un o’r adroddiadau Cymraeg hynaf am ei deithiau.",
        "‘I wonder,’ the poem begins, that the coming of the giant ruler Alexander the Great is not proclaimed from heaven to earth. Alexander, lord of multitudes, eminent for sword strokes, went under the sea to seek knowledge.[[cite:tl-skene1]]",
        "‘Rhyfeddaf,’ medd dechrau’r gerdd, na chyhoeddir o’r nef i’r ddaear ddyfodiad y rhwyf cawr Alecsander Fawr. Aeth Alecsander, arglwydd lluoedd, enwog am ei drawiadau cleddyf, dan y môr i chwilio am wybodaeth.[[cite:tl-skene1]]",
        "He went above the wind too, carried between two griffins, to see the world from on high. The poem ends with his death, for all his knowledge. These stories of Alexander were read across Europe, and here they are in Welsh verse.[[cite:tl-skene1,tl-skene2]]",
        "Aeth uwch y gwynt hefyd, wedi’i gario rhwng dau grifft, i weld y byd o’r uchelder. Mae’r gerdd yn gorffen â’i farwolaeth, er ei holl wybodaeth. Darllenid y storïau hyn am Alecsander ledled Ewrop, a dyma nhw ar gân Gymraeg.[[cite:tl-skene1,tl-skene2]]"),
    "ad-duw-meiddad": (
        "God who holds all things", "Ad Duw Meiddad", "a religious poem", "cerdd grefyddol",
        "A prayer to God the merciful, who saved Moses at the Red Sea, with the great men of the Bible and Alexander among them.",
        "Gweddi i Dduw trugarog, a achubodd Moses wrth y Môr Coch, gyda gwŷr mawr y Beibl ac Alecsander yn eu plith.",
        "The poem calls on God the possessor and ruler, the merciful one, who led the hosts of Moses through the sea while Pharaoh’s host was drowned. In God’s country of heaven, it says, there is no weariness and no want, and no one is an enemy to another.[[cite:tl-skene1]]",
        "Mae’r gerdd yn galw ar Dduw meddiannydd a rheolwr, y trugarog, a arweiniodd luoedd Moses drwy’r môr tra boddwyd llu Pharo. Yng ngwlad nef Duw, meddai, nid oes blinder nac eisiau, ac nid yw neb yn elyn i’w gilydd.[[cite:tl-skene1]]",
        "Then it names those God helped or who failed without him: David and Solomon, the sons of Jacob, Abel and Cain, Jonah at Nineveh, and Alexander, who would not have been strong without God’s friendship. It ends with Mary and a prayer for a place in the cities of heaven.[[cite:tl-skene1,tl-skene2]]",
        "Yna mae’n enwi’r rhai a gynorthwyodd Duw neu a fethodd hebddo: Dafydd a Solomon, meibion Jacob, Abel a Chain, Jona yn Ninefe, ac Alecsander, na fyddai’n gryf heb gyfeillgarwch Duw. Mae’n gorffen â Mair a gweddi am le yn ninasoedd y nef.[[cite:tl-skene1,tl-skene2]]"),
    "rhagoriaeth-gwallawg": (
        "The excellence of Gwallawg", "Rhagoriaeth Gwallawg", "a poem of praise to a king", "cerdd fawl i frenin",
        "The second poem to Gwallawg son of Lleenawg: the poet sings to the gwledig who never refuses, from Caer Clud to Caer Caradog.",
        "Yr ail gerdd i Wallawg fab Lleenawg: mae’r bardd yn canu i’r gwledig nad yw byth yn gwrthod, o Gaer Glud hyd Gaer Garadog.",
        "In the name of the Ruler of heaven, the poet sings of a prince who stood above the hosts of Nudd and Nwython. He will not praise against the custom of the bards of the Britons, he says, and he longs to sing to the gwledig, the ruler who never refuses a poet.[[cite:tl-skene1]]",
        "Yn enw Rhwyf y nef, mae’r bardd yn canu am dywysog a safai uwchlaw lluoedd Nudd a Nwython. Ni folianna’n groes i arfer beirdd y Brythoniaid, meddai, ac mae’n dyheu am ganu i’r gwledig, y rheolwr nad yw byth yn gwrthod bardd.[[cite:tl-skene1]]",
        "The poem praises Gwallawg’s open hand and his mead at the end of summer, and the lands he held from Caer Clud to Caer Caradog. It goes with The battles of Gwallawg earlier in the book.[[cite:tl-skene1,tl-skene2]]",
        "Mae’r gerdd yn moli llaw agored Gwallawg a’i fedd ar ddiwedd haf, a’r tiroedd a ddaliai o Gaer Glud hyd Gaer Garadog. Mae’n mynd gyda Chadau Gwallawg yn gynharach yn y llyfr.[[cite:tl-skene1,tl-skene2]]"),
    "marwnad-ercwlf": (
        "The death-song of Hercules", "Marwnad Ercwlf", "an elegy", "marwnad",
        "A short elegy for Ercwlf, Hercules, the hero of the Greeks, who did not fear death and raised the four pillars.",
        "Marwnad fer i Ercwlf, Hercules, arwr y Groegiaid, nad ofnai angau ac a gododd y pedair colofn.",
        "The elements changed like night into day, the poem says, when Ercwlf came. He said that he did not value death, and the shield of the Mordei broke upon him.[[cite:tl-skene1]]",
        "Newidiodd yr elfennau fel nos yn ddydd, medd y gerdd, pan ddaeth Ercwlf. Dywedodd nad oedd yn prisio angau, a thorrodd tarian y Mordai arno.[[cite:tl-skene1]]",
        "It remembers the four columns of equal length, with gold along them, that Ercwlf set up: the Pillars of Hercules at the edge of the known world. It ends with a prayer for mercy. Skene printed it as the death-song of ‘Erof’; the poem itself names Ercwlf.[[cite:tl-skene1,tl-skene2]]",
        "Mae’n cofio’r pedair colofn gyfuwch, ag aur ar eu hyd, a gododd Ercwlf: Colofnau Hercules ar gyrion y byd hysbys. Mae’n gorffen â gweddi am drugaredd. Argraffodd Skene hi fel marwnad ‘Erof’; Ercwlf a enwir yn y gerdd ei hun.[[cite:tl-skene1,tl-skene2]]"),
    "marwnad-madawg": (
        "The death-song of Madog", "Marwnad Madawg", "an elegy", "marwnad",
        "An elegy for Madog son of Uthr, ‘the joy of the wall’, a fortress of feasting and good company before he was slain.",
        "Marwnad i Fadog fab Uthr, ‘llawen y mur’, caer o wledda a chymdeithas cyn ei ladd.",
        "Madog, the poem says, was the joy of the wall, a fortress of plenty, games and company before he was laid in the grave. He was the son of Uthr, the father of Arthur, so he was Arthur’s brother.[[cite:tl-skene1]]",
        "Madog, medd y gerdd, oedd llawen y mur, caer o ddigonedd, chwaraeon a chwmni cyn ei roi yn y bedd. Roedd yn fab i Uthr, tad Arthur, felly roedd yn frawd i Arthur.[[cite:tl-skene1]]",
        "It tells how Erof the cruel came and caused the treachery against Jesus, and how the earth shook and the elements grew dark. It ends with a prayer that the poet be kept from Uffern. With the poem to Ercwlf before it, it is one of a small group of elegies for heroes of old.[[cite:tl-skene1,tl-skene2]]",
        "Mae’n dweud sut y daeth Erof greulon ac achosi’r brad yn erbyn Iesu, a sut y crynodd y ddaear ac y tywyllodd yr elfennau. Mae’n gorffen â gweddi ar i’r bardd gael ei gadw rhag Uffern. Gyda’r gerdd i Ercwlf o’i blaen, mae’n un o grŵp bach o farwnadau i arwyr gynt.[[cite:tl-skene1,tl-skene2]]"),
    "marwnad-corroi": (
        "The death-song of Cú Roí son of Dáire", "Marwnad Corroi fab Dairy", "an elegy", "marwnad",
        "An elegy for Cú Roí son of Dáire, an Irish hero, ‘lord of the southern sea’: a sign of the old links between Wales and Ireland.",
        "Marwnad i Corroi fab Dairy, arwr o Iwerddon, ‘arglwydd y môr deheuol’: arwydd o’r hen gysylltiadau rhwng Cymru ac Iwerddon.",
        "‘Thy large fountain fills the river,’ the poem begins, and each verse comes back to the death-song of Corroi, which stirs the poet. Corroi son of Dayry, lord of the southern sea, was killed, and his praise was great.[[cite:tl-skene1]]",
        "‘Dy ffynnon fawr a leinw’r afon,’ medd dechrau’r gerdd, ac mae pob pennill yn dod yn ôl at farwnad Corroi, sy’n cyffroi’r bardd. Lladdwyd Corroi fab Dairy, arglwydd y môr deheuol, a mawr oedd ei fawl.[[cite:tl-skene1]]",
        "Corroi is Cú Roí mac Dáire of the Irish stories, and the ‘Cocholyn’ named in the poem is the Irish hero Cú Chulainn. A Welsh poem for an Irish hero shows how the stories of the two lands were shared.[[cite:tl-skene1,tl-skene2]]",
        "Corroi yw Cú Roí mac Dáire y chwedlau Gwyddelig, a’r ‘Cocholyn’ a enwir yn y gerdd yw’r arwr Gwyddelig Cú Chulainn. Mae cerdd Gymraeg i arwr o Iwerddon yn dangos sut y rhannwyd storïau’r ddwy wlad.[[cite:tl-skene1,tl-skene2]]"),
    "marwnad-aeddon": (
        "The death-song of Aeddon of Môn", "Marwnad Aeddon o Fôn", "an elegy", "marwnad",
        "An elegy for Aeddon, a lord of Môn, ‘the isle of the good bowls’, whose land the poet mourns.",
        "Marwnad i Aeddon, arglwydd ym Môn, ‘ynys y gwyn bebyll’, y mae’r bardd yn galaru am ei dir.",
        "The isle of Môn is troubled, the poem begins, Môn of the good bowls and the brave men, with the Menai as its door. The poet has drunk wine and bragget from a brother who has gone, and no one will be his equal.[[cite:tl-skene1]]",
        "Mae ynys Môn mewn cythrwfl, medd dechrau’r gerdd, Môn y bowliau da a’r gwŷr dewr, a’r Fenai yn ddrws iddi. Mae’r bardd wedi yfed gwin a bragod gan frawd a aeth, ac ni fydd neb yn gydradd ag ef.[[cite:tl-skene1]]",
        "It names Math and Gwydion and Amaethon of the Fourth Branch of the Mabinogi, and asks again and again who will take Aeddon’s place. It ends with a prayer that he be in heaven with Christ.[[cite:tl-skene1,tl-skene2]]",
        "Mae’n enwi Math, Gwydion ac Amaethon o Bedwaredd Gainc y Mabinogi, ac yn gofyn dro ar ôl tro pwy a gymer le Aeddon. Mae’n gorffen â gweddi ar iddo fod yn y nef gyda Christ.[[cite:tl-skene1,tl-skene2]]"),
    "cein-gyfeddwch": (
        "Fair feasting", "Cein Gyfeddwch", "a poem of prophecy", "cerdd ddarogan",
        "A poem of feasting and golden horns around a caer between two lakes, which ends in a prophecy of victory for the Cymry.",
        "Cerdd o wledda a chyrn aur o gwmpas caer rhwng dau lyn, sy’n gorffen â darogan buddugoliaeth i’r Cymry.",
        "‘A bright festivity about the two lakes,’ the poem begins, and each line picks up the last word of the line before: the lake, the side, the caer, the liquor, the golden horns.[[cite:tl-skene1]]",
        "‘Cein gyfeddwch am y ddau lyn,’ medd dechrau’r gerdd, ac mae pob llinell yn codi gair olaf y llinell o’i blaen: y llyn, yr ystlys, y gaer, y gwirod, y cyrn aur.[[cite:tl-skene1]]",
        "Then it turns to war: the Gwyddyl and the Picts, the Norsemen on the coast, Eryri and the river Dyfi, and the children of Beli son of Mynogan. It foretells that the Britons will win again.[[cite:tl-skene1,tl-skene2]]",
        "Yna mae’n troi at ryfel: y Gwyddyl a’r Ffichti, y Llychlynwyr ar yr arfordir, Eryri ac afon Dyfi, a phlant Beli fab Mynogan. Mae’n darogan y bydd y Brythoniaid yn ennill eto.[[cite:tl-skene1,tl-skene2]]"),
    "rhydyrchafwy-duw": (
        "May God raise us up", "Rhydyrchafwy Duw", "a poem of prophecy", "cerdd ddarogan",
        "A prophecy of the Britons rising together, with the men of Môn and Gwynedd, Powys and Ceredigion of one mind.",
        "Darogan am y Brythoniaid yn codi gyda’i gilydd, gyda gwŷr Môn a Gwynedd, Powys a Cheredigion o’r un meddwl.",
        "May God raise up over the people of the Britons, the poem begins, a sign of gladness from Môn. It sees the men of Gwynedd, Powys and Ceredigion as two hosts of one mind and one word, joined together.[[cite:tl-skene1]]",
        "Bydded i Dduw godi uwch pobl y Brythoniaid, medd dechrau’r gerdd, arwydd o lawenydd o Fôn. Mae’n gweld gwŷr Gwynedd, Powys a Cheredigion yn ddau lu o’r un meddwl a’r un gair, wedi’u huno.[[cite:tl-skene1]]",
        "It names places of Wales, Llyn Aeron, the rivers Tywi and Teifi and Llys Llonion, and it foresees Cadwallon and Idwal and the Saxons driven back. It is one of the prophecy poems of the book.[[cite:tl-skene1,tl-skene2]]",
        "Mae’n enwi lleoedd yng Nghymru, Llyn Aeron, afonydd Tywi a Theifi a Llys Llonion, ac yn rhagweld Cadwallon ac Idwal a’r Saeson wedi’u gyrru’n ôl. Mae’n un o gerddi darogan y llyfr.[[cite:tl-skene1,tl-skene2]]"),
    "y-drindod-dragwyddol": (
        "The eternal Trinity", "Y Drindod Dragwyddol", "a religious poem", "cerdd grefyddol",
        "A short poem on God’s making of the world, of Adam and Eve, and of the twelve sons of Israel.",
        "Cerdd fer am Dduw’n creu’r byd, Adda ac Efa, a deuddeg mab Israel.",
        "The eternal Trinity made the elements, the poem begins, and after the elements made Adam, and after Adam made Eve. Then the mighty Spirit made the blessed Israel.[[cite:tl-skene1]]",
        "Gwnaeth y Drindod dragwyddol yr elfennau, medd dechrau’r gerdd, ac ar ôl yr elfennau gwnaeth Adda, ac ar ôl Adda gwnaeth Efa. Yna gwnaeth yr Ysbryd nerthol Israel fendigaid.[[cite:tl-skene1]]",
        "The poem dwells on the twelve sons of Israel, nursed by three mothers, and their twelve towns. It ends with Christ, son of Mary, and with friendship with the Creator.[[cite:tl-skene1,tl-skene2]]",
        "Mae’r gerdd yn aros gyda deuddeg mab Israel, a fagwyd gan dair mam, a’u deuddeg tref. Mae’n gorffen â Christ, mab Mair, ac â chyfeillgarwch â’r Creawdwr.[[cite:tl-skene1,tl-skene2]]"),
    "romani-kar": (
        "Truly I shall have a Roman friend", "Yn Wir Dymbi Romani Kar", "a poem of prophecy", "cerdd ddarogan",
        "A long prophecy of war in which Cadwaladr rises, the Cymry of every land join together and the Britons win back their island.",
        "Darogan hir o ryfel lle mae Cadwaladr yn codi, Cymry pob gwlad yn uno a’r Brythoniaid yn ennill eu hynys yn ôl.",
        "‘Truly I shall have a Roman friend,’ the poem begins, and it sees an army, the noise of horses and ravens over the battlefield. Then comes its great cry: let Cadwaladr rise, ardent and shining, before the hosts.[[cite:tl-skene1]]",
        "‘Yn wir dymbi romani kar,’ medd dechrau’r gerdd, ac mae’n gweld byddin, sŵn meirch a chigfrain uwch maes y gad. Yna daw ei llef fawr: coded Cadwaladr, yn danbaid ac yn ddisglair, gerbron y lluoedd.[[cite:tl-skene1]]",
        "It names the lands of the Britons, Gwynedd and Deheubarth, Dyfed and Môn, and their allies from Iwerddon, and it foresees the Angles of Lloegr driven back over the Hafren. Cadwaladr, the last great king of the Britons, was the hero for whom Welsh prophecy waited for centuries.[[cite:tl-skene1,tl-skene2]]",
        "Mae’n enwi tiroedd y Brythoniaid, Gwynedd a Deheubarth, Dyfed a Môn, a’u cynghreiriaid o Iwerddon, ac mae’n rhagweld Eingl Lloegr wedi’u gyrru’n ôl dros Hafren. Cadwaladr, brenin mawr olaf y Brythoniaid, oedd yr arwr y bu darogan Cymru’n aros amdano am ganrifoedd.[[cite:tl-skene1,tl-skene2]]"),
    "canu-y-byd-mawr": (
        "The song of the great world", "Canu y Byd Mawr", "a poem of the bard’s learning", "cerdd am ddysg y bardd",
        "Taliesin’s poem of the great world: the seven senses God made in man, the seven planets, and the three parts of the earth.",
        "Cerdd Taliesin am y byd mawr: y saith synnwyr a wnaeth Duw yn y dyn, y saith blaned, a thair rhan y ddaear.",
        "The poet adores the Father who put a soul in his head and made his seven senses out of fire and earth, water and air, mist, flowers and the south wind. He names each sense in turn.[[cite:tl-skene1]]",
        "Mae’r bardd yn addoli’r Tad a roddodd enaid yn ei ben ac a wnaeth ei saith synnwyr o dân a daear, dŵr ac awyr, niwl, blodau a gwynt y de. Mae’n enwi pob synnwyr yn ei dro.[[cite:tl-skene1]]",
        "Then he turns to the heavens and the earth: the seven planets, among them Venus and Saturn, the sun and the moon, and the three parts of the world, Asia, Africa and Europe. Taliesin names himself and Elffin in the poem.[[cite:tl-skene1,tl-skene2]]",
        "Yna mae’n troi at y nefoedd a’r ddaear: y saith blaned, yn eu plith Gwener a Sadwrn, yr haul a’r lleuad, a thair rhan y byd, Asia, Affrica ac Ewrop. Mae Taliesin yn ei enwi ei hun ac Elffin yn y gerdd.[[cite:tl-skene1,tl-skene2]]"),
    "canu-y-byd-bychan": (
        "The song of the little world", "Canu y Byd Bychan", "a poem of the bard’s learning", "cerdd am ddysg y bardd",
        "A short poem of questions: what holds the world up, and on what would it fall? The answer is the Spirit of God and the four evangelists.",
        "Cerdd fer o gwestiynau: beth sy’n dal y byd i fyny, ac ar beth y syrthiai? Yr ateb yw Ysbryd Duw a’r pedwar efengylwr.",
        "‘The beautiful I sing of, I will sing,’ the poem begins. The poet thinks about the world and asks the bards a question they have never answered: what holds the world up, so that it does not fall into emptiness, and if it fell, on what would it fall?[[cite:tl-skene1]]",
        "‘Y teg a ganaf, mi a ganaf,’ medd dechrau’r gerdd. Mae’r bardd yn meddwl am y byd ac yn gofyn cwestiwn i’r beirdd na atebwyd erioed: beth sy’n dal y byd i fyny, rhag iddo syrthio i’r gwacter, ac os syrthiai, ar beth y syrthiai?[[cite:tl-skene1]]",
        "His answer is the four evangelists, Matthew, Mark, Luke and John, who hold up the world through the grace of the Spirit. It goes with The song of the great world before it.[[cite:tl-skene1,tl-skene2]]",
        "Ei ateb yw’r pedwar efengylwr, Mathew, Marc, Luc ac Ioan, sy’n dal y byd i fyny drwy ras yr Ysbryd. Mae’n mynd gyda Chanu y Byd Mawr o’i blaen.[[cite:tl-skene1,tl-skene2]]"),
}

FIGS = {}
TEXTS = []
PAGES = {}

_NOTE_EN = ("The Welsh is printed as W. F. Skene printed it from the manuscript in 1868, in the old spelling of the scribe. "
            "The English beside it is the translation made for Skene by Robert Williams of Rhydycroesau. It keeps close to the "
            "words, and in the hardest lines it can only guess, so scholars today read some lines differently. J. Gwenogvryn "
            "Evans printed the whole manuscript again, letter by letter, in 1910.[[cite:tl-skene2,tl-evans10]]")
_NOTE_CY = ("Mae’r Gymraeg wedi’i hargraffu fel yr argraffodd W. F. Skene hi o’r llawysgrif yn 1868, yn hen orgraff y copïydd. "
            "Y Saesneg wrth ei hochr yw’r cyfieithiad a wnaed i Skene gan Robert Williams o Rydycroesau. Mae’n cadw’n agos at y "
            "geiriau, ac yn y llinellau anoddaf ni all ond dyfalu, felly mae ysgolheigion heddiw’n darllen rhai llinellau’n wahanol. "
            "Argraffodd J. Gwenogvryn Evans y llawysgrif gyfan eto, lythyren wrth lythyren, yn 1910.[[cite:tl-skene2,tl-evans10]]")

_LINKS = [("book-taliesin.html", "The Book of Taliesin", "Llyfr Taliesin"), ("person-taliesin.html", "Taliesin", "Taliesin"),
          ("texts.html#poems-taliesin", "Every poem of the Book of Taliesin", "Pob cerdd yn Llyfr Taliesin")]

for _id, (_en, _cy, _ken, _kcy, _sen, _scy, _a_en, _a_cy, _b_en, _b_cy) in _P.items():
    _num, _w, _t = FULL[_id]
    FIGS[f"tl-{_id}"] = full((_en, _cy), _w, _t,
                             (f"Book of Taliesin {_num}. " + _WHERE[0], f"Llyfr Taliesin {_num}. " + _WHERE[1]), _SK2)
    TEXTS.append(dict(id=_id, en=_en, cy=_cy, date="Written down about 1350", dateCy="Ysgrifennwyd tua 1350", era="medieval",
                      sumEn=_sen, sumCy=_scy,
                      kept=("The Book of Taliesin (Peniarth 2), National Library of Wales", "Llyfr Taliesin (Peniarth 2), Llyfrgell Genedlaethol Cymru"),
                      pic="g:trea-book-taliesin"))
    PAGES[_id] = dict(pEn=[
        f"|| Book | the Book of Taliesin, poem {_num}",
        f"|| Kind | {_ken}",
        f"|| Length | {len(_w)} lines in Welsh",
        "## Who it was for", _G[_id][0],
        "## What it says", _a_en, _b_en, _G[_id][2],
        f"!! tl-{_id}",
        "## The poet", _POET_EN,
        "## The text on this page",
        _NOTE_EN,
    ], pCy=[
        f"|| Llyfr | Llyfr Taliesin, cerdd {_num}",
        f"|| Math | {_kcy}",
        f"|| Hyd | {len(_w)} o linellau yn Gymraeg",
        "## I bwy y canwyd hi", _G[_id][1],
        "## Beth mae’n ei ddweud", _a_cy, _b_cy, _G[_id][3],
        f"!! tl-{_id}",
        "## Y bardd", _POET_CY,
        "## Y testun ar y dudalen hon",
        _NOTE_CY,
    ], people=["taliesin"], links=_LINKS)

_SKENE = (P, "W. F. Skene (ed.), translations by D. Silvan Evans and Robert Williams", "The Four Ancient Books of Wales",
          "two volumes, Edmonston and Douglas, Edinburgh, 1868",
          "The Welsh text of the Book of Taliesin with an English translation. The text these pages print.",
          "Testun Cymraeg Llyfr Taliesin gyda chyfieithiad Saesneg. Y testun a argreffir ar y tudalennau hyn.", _SK1)
_EVANS10 = (P, "J. Gwenogvryn Evans (ed.)", "Facsimile & Text of the Book of Taliesin", "Llanbedrog, 1910",
            "The manuscript printed letter by letter.", "Y llawysgrif wedi’i hargraffu lythyren wrth lythyren.", _EV10)
_EVANS15 = (P, "J. Gwenogvryn Evans (ed. and trans.)", "Poems from the Book of Taliesin", "Llanbedrog, 1915",
            "The poems with Evans’s own readings and translation.", "Y cerddi gyda darlleniadau a chyfieithiad Evans ei hun.", _EV15)
_HAYCOCK = (B, "Marged Haycock (ed. and trans.)", "Legendary Poems from the Book of Taliesin", "CMCS Publications, Aberystwyth, 2007",
            "The poems of Taliesin’s wisdom and wonders, edited and translated today.", "Cerddi doethineb a rhyfeddodau Taliesin, wedi’u golygu a’u cyfieithu heddiw.")
_HAYCOCK2 = (B, "Marged Haycock (ed. and trans.)", "Prophecies from the Book of Taliesin", "CMCS Publications, Aberystwyth, 2013",
             "The poems of prophecy, edited and translated today.", "Y cerddi darogan, wedi’u golygu a’u cyfieithu heddiw.")
_IFOR = (B, "Ifor Williams (ed.)", "Canu Taliesin", "University of Wales Press, 1960",
         "The poems to Urien, Owain and Gwallawg, edited.", "Y cerddi i Urien, Owain a Gwallawg, wedi’u golygu.")

_PROPHECY = {"glaswawd-taliesin", "cein-gyfeddwch", "rhydyrchafwy-duw", "romani-kar"}
_KINGS = {"cadau-gwallawg", "rhagoriaeth-gwallawg", "calchfynydd"}
REFS = {f"text-{_id}": dict(dwb=["taliesin"], items=[_SKENE, _EVANS10, _EVANS15,
                                                     _HAYCOCK2 if _id in _PROPHECY else (_IFOR if _id in _KINGS else _HAYCOCK)])
        for _id in _P}
