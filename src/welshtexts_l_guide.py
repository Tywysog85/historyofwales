"""Long guides for the 21 Black Book of Carmarthen pages (src/welshtexts_l.py).

Ifan (17 November 2026): every poem page gets a long guide in English and Welsh: who the poem was for, and what it says.
Each entry is (who it was for EN, CY, more on what it says EN, CY). English quotes are from D. Silvan Evans's
translation printed by Skene in 1868 (or, for the three poems Skene left untranslated, the Welsh with my own gloss);
Welsh quotes are from Skene's Welsh text. Both are on the page below the guide.
"""
_C = "[[cite:bb-skene1,bb-skene2]]"
_W = "[[cite:bb-skene2]]"

G = {
    "meigant": (
        "The poem was made for a court that enjoyed wisdom as much as praise. Each line pairs a dream with a proverb, so its "
        "listeners were the lord and his household who liked to test their wits on old sayings. The Welsh title names "
        "Meigant as its poet." + _C,
        "Fe’i gwnaed i lys a fwynhâi ddoethineb gymaint â mawl. Mae pob llinell yn paru breuddwyd â dihareb, felly ei "
        "gwrandawyr oedd yr arglwydd a’i deulu a hoffai brofi eu ffraethineb ar hen ddywediadau. Mae’r teitl yn enwi "
        "Meigant fel ei bardd." + _C,
        "It opens with the dream: ‘A dream I happen to see last night; clever is he that can interpret it.’ Then the sayings "
        "follow one after another: ‘It is an act of the gentle to govern the multitude’, ‘Labour bestowed on anything good is "
        "no pain’, ‘He that frequently commits crime will at last be caught’, and ‘Riches will not flourish with the "
        "wicked.’ The last full line is a rule for every lord: ‘He that is not liberal does not deserve the name.’" + _C,
        "Mae’n agor â’r breuddwyd: ‘Breudid a uelun neithwir. ysceluit ae dehoglho.’ Yna daw’r dywediadau y naill ar ôl y "
        "llall: ‘Gueithred llara llyuiau niuer’, ‘Awna mynich enuuyret. ordivet. aserlinho’, a ‘Ny lluit renuet y "
        "direid.’ Rheol i bob arglwydd yw’r llinell lawn olaf: ‘Ny derllit haelar nuybo.’" + _C),
    "deus-ren": (
        "It was made for a lord and his war band by the bard Cuhelyn, who names himself in the poem. Skene’s translation reads one "
        "line as naming Eidoel, ‘a man extremely brave’, and the poem praises a leader of the Brython who sat ‘in the banquet of "
        "mead’. The poet ends by asking that ‘the gift of Cuhelyn’ please his patron, so it was sung for reward at a lord’s "
        "feast." + _C,
        "Fe’i gwnaed i arglwydd a’i osgordd gan y bardd Cuhelyn, sy’n enwi ei hun yn y gerdd: ‘Cuhelin bart. kymraec hart’. "
        "Mae cyfieithiad Skene yn darllen un llinell fel enw Eidoel, ‘Gur oet eitoel’, ac mae’r gerdd yn moli arweinydd y Brythoniaid a "
        "eisteddai yng ngwledd y medd. Mae’r bardd yn gorffen drwy ofyn i ‘rot cuhelin’ blesio’i noddwr, felly fe’i canwyd "
        "am wobr yng ngwledd arglwydd." + _C,
        "It begins with a prayer for inspiration: ‘God supreme, be mine the Awen! Amen; fiat!’ The song comes ‘according "
        "to the sacred ode of Cyridwen’. Then praise pours out in long chains: the lord is ‘a fierce frowning wolf’, ‘a "
        "leader as regards the Brython’, ‘a knight of stout conduct’, ‘a talented hero, like a furious wave over the "
        "strand’, with ‘music which has melody like that of a golden organ’." + _C,
        "Mae’n dechrau â gweddi am yr Awen: ‘Devs ren rimawy awen. Amen fiat.’ Daw’r gân ‘Hervit urten autyl kyrridven’. "
        "Yna llifa’r mawl mewn cadwyni hir: ‘Gvytbuil dragon. gosparth brython’, ‘Moes vreisc vreyr’, ‘Mynvinad vron. metv "
        "ton dros traeth’, a ‘Music a gan mal eur orian’." + _C),
    "kervit-vrten": (
        "It was made for Aeddan, a lord praised in the poem as ‘the lion’, and its singer is again Cuhelyn, ‘Cuhelyn the "
        "wise, of elegant Cymraec’. It was a song for a chair and a reward, sung in Aeddan’s hall before his suitors and "
        "his household." + _C,
        "Fe’i gwnaed i Aeddan, arglwydd a folir yn y gerdd, a’i chanwr eto yw Cuhelyn, ‘Cvhelin doeth. kymraec coeth’. Cân "
        "am gadair ac am wobr oedd hi, wedi’i chanu yn neuadd Aeddan gerbron ei geiswyr a’i deulu." + _C,
        "Cuhelyn will ‘skilfully sing; the right of Aedan, the lion, shall be heard’. It is ‘a song of fulness, worthy of a "
        "chair’. Aeddan’s horses are splendid, ‘hundreds respect him’, he is ‘like a ship to the suppliant, and a port to "
        "the minstrel’, and ‘a luminary of sense, much he knows’. The poem ends with a blessing: ‘May the hero of the "
        "banquet, through peace, enforce tranquillity from this day.’" + _C,
        "Bydd Cuhelyn yn canu’n gelfydd, ‘cluir vir aedan’. Mae’n ‘Kert kywlaunder. kadeir dirper’. Mae meirch Aeddan yn "
        "‘Campus’, ‘canhyn ae peirch’, ac mae’n ‘llog porth anav’, yn ‘Lleuver synhuir. llauer a vyr’. Mae’r gerdd yn "
        "gorffen â bendith: ‘Gorpo gvr gulet druy tagnevet het o hetiv.’" + _C),
    "kynaenad-keluit": (
        "It was made for every Christian who would listen, as a warning to mend their lives before death. The soul speaks "
        "to the body it is leaving, and through it the poet speaks to the rich and proud in his own audience, who did not "
        "keep Friday or say their prayers." + _C,
        "Fe’i gwnaed i bob Cristion a wrandawai, fel rhybudd i ddiwygio’u bywyd cyn marw. Mae’r enaid yn siarad â’r corff y "
        "mae’n ei adael, a thrwyddo mae’r bardd yn siarad â’r cyfoethog a’r balch yn ei gynulleidfa ei hun, nad oeddent yn "
        "cadw dydd Gwener nac yn dweud eu gweddïau." + _C,
        "It opens in wonder at God: if every creature had ‘thrice three hundred tongues, / They could not relate the power "
        "of the Trinity.’ Then the soul turns on the body: ‘Faithless and useless body, think of thy soul!’ ‘What gavest "
        "thou of thy riches before the close and silent pit?’ ‘Thou respectedst not Friday’, ‘Thou chantedst not a "
        "paternoster at matins or vespers’, and ‘Thou respectedst neither relics, nor altars, nor churches.’ It ends: ‘Woe "
        "is me that I went with thee to our joint work!’" + _C,
        "Mae’n agor mewn rhyfeddod at Dduw: pe bai gan bob creadur ‘tri trychant tauaud. / Ny ellynt vetraethaud. kywoethev y "
        "triudaud.’ Yna mae’r enaid yn troi ar y corff: ‘Corph diffid direid. gobuill. o. theneid.’ ‘Pa roteiste otholud kin "
        "muill moll mud.’ ‘Ny phercheiste guener’, ‘Ni cheuntoste pader na philgeint na gosper’, a ‘Ni phercheiste creirev na "
        "lloc na llanev.’ Mae’n gorffen: ‘Gvae vi pir imteith genhide in kyueith.’" + _C),
    "eneid-kid-im-guneit": (
        "It is a short meditation made for listeners who knew the learned poems of Taliesin, in which a speaker tells of "
        "the many shapes he has been. Here the speaker talks to his own soul, so it was sung as a lesson in humility for a "
        "Christian hall." + _C,
        "Myfyrdod byr yw hi, wedi’i gwneud i wrandawyr a adwaenai gerddi dysgedig Taliesin, lle mae llefarydd yn adrodd y "
        "llawer ffurf a fu arno. Yma mae’r llefarydd yn siarad â’i enaid ei hun, felly fe’i canwyd fel gwers mewn "
        "gostyngeiddrwydd i neuadd Gristnogol." + _C,
        "‘It was with seven faculties that I was thus blessed’, the speaker says, and then he remembers the things he has "
        "been: ‘I was gleaming fire’, ‘I was dust of the earth, and grief could not reach me’, ‘I was a high wind’, ‘I was "
        "a mist on a mountain seeking supplies of stags’, and ‘I was blossoms of trees on the face of the earth.’ The poem "
        "ends where it began: ‘Soul, since I was made’." + _C,
        "‘O seith lauanad. ban im se suinad’, medd y llefarydd, ac yna mae’n cofio’r pethau a fu: ‘Oet un. tan. llachar’, "
        "‘Oetun prit daear. nym dyhaetei alar’, ‘Oetun guint gouchaf’, ‘Oetun nyul ar mynit yn keissau keton hit’, ac ‘Oetun "
        "blodev guit ar vinep eluit.’ Mae’r gerdd yn gorffen lle y dechreuodd: ‘Eneid kid im guneit.’" + _C),
    "nac-im-adneirun": (
        "It was made for a Christian people as a sermon on the Last Judgement. The poet speaks as one of his listeners, "
        "‘let us not reproach one another’, and asks that all of them may be among the blessed when they are gathered "
        "together on the last day." + _C,
        "Fe’i gwnaed i bobl Gristnogol fel pregeth ar y Farn Olaf. Mae’r bardd yn siarad fel un o’i wrandawyr, ‘Nac im "
        "adneirun’, ac yn gofyn i bob un ohonynt gael bod ymhlith y bendigedig pan gasglant ynghyd ar y dydd olaf." + _C,
        "The dead rise ‘from the grave after a long repose’, and ‘The three hosts shall be brought to the overpowering "
        "presence of Jesus: / A pure and blessed host like the angels; / Another host, mixed, like the people of a "
        "country’, and a third, unbaptised, that goes ‘to the side of devils’. Heaven is the place ‘where there are flowers "
        "and dew on the pleasant land, / Where there are singers tuning their harmonious lays’." + _C,
        "Mae’r meirw’n codi ‘obet guydi hir gorwet’, a ‘Dygettaur. y. tri. llv. rac drech. drem iessu. / Llu guirin guinion "
        "eiliv egilion. / Llv arall brithion. eiliv brodorion’, a’r trydydd, heb fedydd, yn mynd ‘un parthred dievil’. Y nef "
        "yw’r lle ‘mae meillon agulith ar tirion’, lle ‘mae kertorion in kyveir kysson’." + _C),
    "moli-duw": (
        "It was made for a Christian court, and its speaker is a man who has lived the life of the hall, ‘after my horse, "
        "and indulgence in fresh mead, / And social feasting’, and now thinks of his end. It speaks to the old and the "
        "proud among its listeners, and asks Mary and Michael to pray for them all." + _C,
        "Fe’i gwnaed i lys Cristnogol, a’i llefarydd yw gŵr a fu’n byw bywyd y neuadd, ‘Guydi merch ac imtuin glassuet. / A "
        "chyuet’, ac sydd yn awr yn meddwl am ei ddiwedd. Mae’n siarad â’r hen a’r balch ymhlith ei gwrandawyr, ac yn gofyn i "
        "Fair ac i Fihangel weddïo drostynt i gyd." + _C,
        "The speaker fears the grave, ‘in the dark without a candle to my tribunal’. Old age comes: ‘Thy ear, thy sight, "
        "thy teeth, they will not return; / The skin of thy fingers will wrinkle’. Then, all at once, comes a verse of joy "
        "in the spring: ‘The beginning of summer is a most pleasant season, tuneful the birds’, ‘Ploughs are in the furrow, "
        "oxen in the yoke, / Green is the sea, variegated the land.’ It ends: ‘Christ, may I not be sad before thy "
        "throne!’" + _C,
        "Mae’r llefarydd yn ofni’r bedd, ‘In tywill heb canvill im gorsset’. Daw henaint: ‘Dy clust. di trein. di teint neud "
        "adwet. / Dy chricha croen diuisset.’ Yna, yn sydyn, daw pennill o lawenydd y gwanwyn: ‘Kintevin keinhaw amsser. Dyar "
        "adar glas callet. / Ereidir in rich. ich iguet. / Guirt mor brithottor tiret.’ Mae’n gorffen: ‘Crist ny buve trist "
        "ythorsset.’" + _C),
    "gogoneddog-arglwydd": (
        "It is a hymn for the church, made to be sung or said in praise of God. Its pattern follows the old canticle of "
        "the church in which all creation blesses the Lord, so its listeners were a congregation who knew that song in "
        "Latin and now heard it in Welsh." + _C,
        "Emyn i’r eglwys yw hi, wedi’i wneud i’w ganu neu’i ddweud mewn mawl i Dduw. Mae ei batrwm yn dilyn hen gantigl yr "
        "eglwys lle mae’r greadigaeth gyfan yn bendithio’r Arglwydd, felly ei gwrandawyr oedd cynulleidfa a adwaenai’r gân "
        "honno yn Lladin ac a’i clywai yn awr yn Gymraeg." + _C,
        "‘Hail, glorious Lord! / May church and chancel bless Thee! / And chancel and church! / And plain and precipice!’ "
        "Line after line, the whole world joins in: ‘three fountains’, ‘birds and bees’, ‘old and young’, Abraham, Aaron "
        "and Moses, ‘the seven days and the stars’, ‘books and letters’ and ‘fish in the flowing water’. It ends as it "
        "began: ‘I will bless Thee, glorious Lord! / Hail, glorious Lord!’" + _C,
        "‘Gogonedauc argluit hanpich guell. / Athuendicco de egluis. achagell.’ Llinell ar ôl llinell, mae’r byd i gyd yn "
        "ymuno: ‘Teir finhaun yssit’, ‘adar a guenen’, Abraham, Aaron a Moses, ‘seithnieu a ser’, ‘llevren a llyther’ a "
        "‘piscaud yn hydiruer’. Mae’n gorffen fel y dechreuodd: ‘Athuendigaf de argluit gogned.’" + _C),
    "ardwyreaf": (
        "It is a hymn to the Trinity, made for a Christian people and for the bards who sang to God as well as to their "
        "lords. The poet says plainly whom his art serves: ‘The produce of poetry is the right of Eloi’, of God." + _C,
        "Emyn i’r Drindod yw hi, wedi’i wneud i bobl Gristnogol ac i’r beirdd a ganai i Dduw yn ogystal ag i’w "
        "harglwyddi. Mae’r bardd yn dweud yn blaen pwy a wasanaetha’i gelfyddyd: ‘Ys bud bartoni arhelv eloy.’" + _C,
        "God is ‘One and Three, a Unity of one energy’, and the poet works the mystery over and over: ‘God is his name, "
        "being three Divine Ones in his energy; / God is his name, being One’. He is the maker of all things: he ‘made "
        "heat and cold, and sun and moon. / And letters in the wax, and flame in the candle.’" + _C,
        "Mae Duw’n ‘un athri. vned un yuni’, ac mae’r bardd yn troi’r dirgelwch drosodd a throsodd: ‘Duu y env. in tri "
        "duyuuaul. y inni. / Duu y env in vn.’ Ef yw gwneuthurwr popeth: ‘Auneth tuim ac oer. a. heul alloer. / Allythir. "
        "ig. cuir afflam im pabuir.’" + _C),
    "yn-enw-domni": (
        "It is a short hymn of praise and prayer for a Christian people, perhaps for Holy Week or Easter. Its listeners "
        "were asked to join the poet in asking God for salvation on the day of judgement." + _C,
        "Emyn byr o fawl a gweddi i bobl Gristnogol yw hwn, efallai ar gyfer yr Wythnos Fawr neu’r Pasg. Gofynnwyd i’w "
        "wrandawyr ymuno â’r bardd i ofyn i Dduw am iachawdwriaeth ar ddydd y farn." + _C,
        "‘The God that defends us, the God that made us, the God that will deliver us.’ The poet prays that God will ‘make "
        "us free against the day of doom’ and ‘give us salvation, for the sake of his agony and five wounds’. ‘Man would "
        "have been lost, had He not ransomed him’, and ‘From the bloody Cross came redemption to the whole world.’" + _C,
        "‘Duu anamuc. Duu angoruc. Duu anguaraud.’ Mae’r bardd yn gweddïo y bydd Duw’n ein gwneud ‘inrit erbin dit braud’ ac "
        "yn rhoi ‘iechid iry penid ae pimp dirnaud’. ‘Din a collei bei nasprinhei’, ac ‘Or croc crevled y deuth guared ir "
        "vedissyaud.’" + _C),
    "brenhin-guirthvin": (
        "It was made by a bard for God, and for a Christian audience who knew the old stories told around the Bible. The "
        "poet asks leave to make his song ‘before my tongue becomes mute’, and he tells the stories of Job, of Eve, and of "
        "the mother and son saved by a ploughman, as lessons for his listeners." + _C,
        "Fe’i gwnaed gan fardd i Dduw, ac i gynulleidfa Gristnogol a adwaenai’r hen straeon a adroddid o gwmpas y Beibl. Mae’r "
        "bardd yn gofyn caniatâd i wneud ei gân ‘kin tewi tawaud’, ac mae’n adrodd straeon Job, Efa, a’r fam a’r mab a "
        "achubwyd gan aradwr, fel gwersi i’w wrandawyr." + _C,
        "The day of judgement comes, when all rise ‘from their graves in their strength’ to ‘the top of one hill’. Then "
        "Job, plagued, ‘sits, and there praises God’. Eve ‘did not preserve the sweet apple-tree’. Last comes the flight: "
        "a ploughman sees ‘a woman and a son with her’ and tells the pursuers he saw them ‘when I harrowed the fair land, / "
        "Where you see the reaping’, and so they turn back. They were saved ‘through the intercession of Mary’." + _C,
        "Daw dydd y farn, pan gyfyd pawb ‘oe / Bet iny devret’ i ‘impen vn brin’. Yna mae Job, dan bla, yn eistedd ac yno’n "
        "moli Duw. ‘Ny chedwis eva irawllen per barauys duv.’ Yn olaf daw’r ffoi: mae aradwr yn gweld ‘gueric a mab genti’ "
        "ac yn dweud wrth yr erlidwyr iddo’u gweld ‘banllyuneis yllentir’, a hwythau’n troi’n ôl. Fe’u hachubwyd ‘Druy "
        "eiroled meir mari’." + _C),
    "dinas-maon": (
        "It was made in praise of a fortress and of the heroes who held it. Its listeners were the war band of the "
        "fortress, and each verse ends with a hero’s name: Edar, Mervin, Nynaw and, last of all, Maelgwn, the great king of "
        "Gwynedd in the sixth century." + _C,
        "Fe’i gwnaed i foli caer a’r arwyr a’i daliodd. Ei gwrandawyr oedd gosgordd y gaer, ac mae pob pennill yn gorffen ag "
        "enw arwr: Edar, Mervin, Nynaw ac, yn olaf oll, Maelgwn, brenin mawr Gwynedd yn y chweched ganrif." + _C,
        "Dinas Maon is ‘the dislike of Sovereigns, where kings were hewed down in the obstinate conflict’, and ‘the "
        "security of the country, may the protection of God surround it!’ The refrain is a picture of the heroes: ‘What "
        "the sun will dry, Edar will moisten’, as if the hero’s blows wet the ground the sun has dried. The last verse "
        "tells of a grey steed and ends: ‘What the sun will dry, Maelgwn will moisten.’" + _C,
        "Dinas Maon yw ‘cas vnbin teernet. kymynad kad degin’, a ‘gulad adav. amdiffin duv amdanav.’ Llun o’r arwyr yw’r "
        "gytgan: ‘Asich heul. agulich edar’, fel pe bai ergydion yr arwr yn gwlychu’r tir a sychodd yr haul. Mae’r pennill "
        "olaf yn sôn am farch llwyd ac yn gorffen: ‘asich heul agulich maelgun.’" + _C),
    "duw-yn-cymorth": (
        "It was made for Hywel ap Goronwy, a lord of the Welsh in the early 1100s. The Brut y Tywysogion says that King "
        "Henry gave him the Vale of Tywi, Cydweli and Gŵyr, that he fought to win his lands back when the French drove "
        "him out, and that in 1106 he was betrayed by a man he trusted and killed by the French of Rhyd Gors. The poem "
        "praises him at the height of his power, as a lord whose name was known in every part of Wales." + _W,
        "Fe’i gwnaed i Hywel ap Goronwy, arglwydd y Cymry ar ddechrau’r 1100au. Dywed Brut y Tywysogion i’r Brenin Harri roi "
        "iddo Ystrad Tywi, Cydweli a Gŵyr, iddo ymladd i ennill ei diroedd yn ôl pan yrrodd y Ffrancod ef allan, ac yn 1106 "
        "iddo gael ei fradychu gan ŵr yr ymddiriedai ynddo a’i ladd gan Ffrancod Rhyd Gors. Mae’r gerdd yn ei foli ar anterth "
        "ei rym, fel arglwydd yr oedd ei enw’n hysbys ym mhob rhan o Gymru." + _W,
        "The poem begins ‘Duv in kymhorth in nerth in porth’, God our help, our strength, our gate, and names Hywel as "
        "‘vab goronvy’. He is ‘Hyuel guledic’, a ‘Dreic angerdaul’, a dragon of fierce might, ‘Gorev breenhin ar gollewin "
        "hid in llundein’, the best king in the west as far as London. He is likened to Urien, ‘vrien haval’, and the poem "
        "ends by praising him as ‘o hil morgan’, of the line of Morgan." + _W,
        "Mae’r gerdd yn dechrau ‘Duv in kymhorth in nerth in porth’ ac yn enwi Hywel yn ‘vab goronvy’. Ef yw ‘Hyuel "
        "guledic’, ‘Dreic angerdaul’, ‘Gorev breenhin ar gollewin. hid in llundein’. Fe’i cymherir ag Urien, ‘vrien haval’, "
        "ac mae’r gerdd yn gorffen drwy ei foli fel un ‘o hil morgan’." + _W),
    "asswynaf": (
        "It was made by Cynddelw Brydydd Mawr, the greatest court poet of the twelfth century, for a lord of Deheubarth "
        "whose court he hoped to enter. The poet asks for protection, nawdd, as a bard who has come to a new court, and "
        "calls on the lord’s household, his war band and his bards to hear him." + _W,
        "Fe’i gwnaed gan Gynddelw Brydydd Mawr, prif fardd llys y ddeuddegfed ganrif, i arglwydd yn Neheubarth yr oedd yn "
        "gobeithio cael mynediad i’w lys. Mae’r bardd yn gofyn am nawdd, fel bardd a ddaeth i lys newydd, ac yn galw ar "
        "deulu’r arglwydd, ei osgordd a’i feirdd i’w glywed." + _W,
        "He calls on ‘naut duv diamehv’, the sure protection of God, and then on the lord of ‘Deheuparth diheuporth "
        "kertorion’, Deheubarth, the sure gate of the singers. He asks the court to be still: ‘Gostecwir llis gosteguch’, "
        "let the court be silent, so that the bard may be heard. He praises mead drunk from golden horns, ‘met kirn’, and "
        "the ‘Teern weilch pridein’, the hawks of the kings of Britain." + _W,
        "Mae’n galw ar ‘naut duv diamehv’, ac yna ar arglwydd ‘Deheuparth diheuporth kertorion’. Mae’n gofyn i’r llys fod yn "
        "dawel: ‘Gostecwir llis gosteguch’, er mwyn clywed y bardd. Mae’n moli medd o gyrn aur, ‘met kirn’, a’r ‘Teern weilch "
        "pridein’." + _W),
    "tra-vom-kyd-keredd": (
        "It is a short prayer for any Christian, made to be learned and said. It speaks for ‘us’, poet and listeners "
        "together, and was meant to be remembered as a lesson in faith and penance." + _C,
        "Gweddi fer i unrhyw Gristion yw hi, wedi’i gwneud i’w dysgu a’i dweud. Mae’n siarad dros y bardd a’r "
        "gwrandawyr gyda’i gilydd, ac roedd i’w chofio fel gwers mewn ffydd a phenyd." + _C,
        "‘As long as we sojourn among excess and pride, / Let our work be perfect; / Let us seek deliverance through "
        "faith.’ Faith is kept ‘by doing great penance daily’. Then, at the end, the soul asks the plain question every "
        "listener asks: ‘What my end, and will the grave be my portion?’" + _C,
        "‘Tra vom kyd keredd. goned kydimyteith. / Bid pyrfeyth in gueithred.’ Cedwir y ffydd drwy ‘Maur penyd meith "
        "peunyt’. Yna, ar y diwedd, mae’r enaid yn gofyn y cwestiwn plaen y mae pob gwrandäwr yn ei ofyn: ‘Pa divet ae bet "
        "ambit.’" + _C),
    "du-dy-farch": (
        "It was made for a Christian audience as a story of sin and penance. A questioner meets Ysgolan, all in black, and "
        "Ysgolan tells his crime and his punishment, so the listeners hear a warning against harming the church and its "
        "books." + _C,
        "Fe’i gwnaed i gynulleidfa Gristnogol fel stori am bechod a phenyd. Mae holwr yn cyfarfod ag Ysgolan, mewn du i gyd, "
        "ac mae Ysgolan yn adrodd ei drosedd a’i gosb, felly mae’r gwrandawyr yn clywed rhybudd rhag niweidio’r eglwys a’i "
        "llyfrau." + _C,
        "‘Black thy horse, black thy cope, / Black thy head, black thyself, / Yes, black! art thou Yscolan?’ He answers, "
        "‘I am Yscolan the scholar’. His sins were great: ‘For having burnt a church, and destroyed the cattle of a "
        "school. / And caused a book to be submerged’. His penance was hard: ‘A full year was given me / At Bangor on the "
        "pole of a weir’. He ends: ‘What I did I should never have done.’" + _C,
        "‘Dv dy uarch du dy capan. / Du dy penddu duhunan. / Ia du ae ti yscolan.’ Mae’n ateb, ‘Mi iscolan yscolheic’. Roedd "
        "ei bechodau’n fawr: ‘O losci ecluis. allat buch iscol. / Allyvir rod y voti.’ Roedd ei benyd yn galed: ‘Bluytin "
        "llaun im rydoded. / Ym. bangor ar paul cored.’ Mae’n gorffen: ‘Arav vneuthume bith nys gunaun.’" + _C),
    "cyntaf-gair": (
        "It was made for a traveller setting out, and for every Christian who wanted to start the day well. It is a "
        "morning prayer that could be said by anyone leaving home, and it ends with advice for the whole congregation on "
        "how to win forgiveness." + _C,
        "Fe’i gwnaed i deithiwr yn cychwyn, ac i bob Cristion a fynnai ddechrau’r dydd yn dda. Gweddi fore yw hi y gallai "
        "unrhyw un a adawai ei gartref ei dweud, ac mae’n gorffen â chyngor i’r gynulleidfa gyfan ar sut i ennill maddeuant." + _C,
        "‘The first word that I will utter / In the morning when I get up, / May the Cross of Christ be as a vesture "
        "around me.’ The traveller has ‘a mind to see sights, / Intending to go to sea’, and even to Rome. ‘Saddle thou the "
        "bayard with the white bridle’, he says, and prays, ‘Saint Ffraid, bless us on our journey!’ The end lists ‘six "
        "bitter things against the judgment’, and the cure: ‘Give food to the hungry and clothes to the naked’." + _C,
        "‘Kyntaw geir adywedaw. / Y bore ban kyuodaw. / Croes crist in wissc ymdanaw.’ Mae gan y teithiwr fryd ar weld "
        "golygfeydd, ‘Arowun myned. ar mor’, a hyd yn oed ‘Arowun myned ruvein’. ‘Ystarnde wineu fruin guin’, medd, ac mae’n "
        "gweddïo, ‘Sanffreid suynade in imdeith.’ Mae’r diwedd yn rhestru ‘chuech chuerv erbin. braud’, a’r feddyginiaeth: "
        "‘Ro vyd. y. newynauc. a dillad y noeth.’" + _C),
    "gwledig-ar-bennic": (
        "It was made by Cynddelw Brydydd Mawr for God himself. Skene’s note says that in the Myvyrian Archaiology it forms "
        "the end of Cynddelw’s Marwysgafn, his deathbed song, so it is the prayer of an old poet who had sung to princes "
        "all his life and now sang to the Lord of all." + _W,
        "Fe’i gwnaed gan Gynddelw Brydydd Mawr i Dduw ei hun. Dywed nodyn Skene ei bod yn y Myvyrian Archaiology yn ffurfio "
        "diwedd Marwysgafn Cynddelw, felly gweddi hen fardd ydyw a ganodd i dywysogion ar hyd ei oes ac a ganai’n awr i "
        "Arglwydd pawb." + _W,
        "He calls God by the titles he once gave to princes: ‘Can vid priodaur. / Canuid meidrad maur’, since you are owner "
        "and great ruler, ‘Canuid riev hael’, since you are the generous king. He asks, ‘Nam gollug oth lav’, do not let me "
        "go from your hand. He says he did not sing for gain: ‘Nid rvy o obruy a obryneis’, I did not earn too much by "
        "reward. His last line asks ‘Rydid imeneid’, freedom for my soul." + _W,
        "Mae’n galw Duw wrth y teitlau a roddodd unwaith i dywysogion: ‘Can vid priodaur. / Canuid meidrad maur’, ‘Canuid "
        "riev hael’. Mae’n gofyn, ‘Nam gollug oth lav’. Mae’n dweud na chanodd er elw: ‘Nid rvy o obruy a obryneis.’ Mae ei "
        "linell olaf yn gofyn ‘Rydid imeneid’." + _W),
    "bendith-y-wenwas": (
        "It is a hymn for Easter, made for a Christian congregation. It speaks to Christ, ‘the happy youth’, and ends with "
        "his coming back from Uffern on Easter eve, so it was sung when the church remembered the Resurrection." + _C,
        "Emyn i’r Pasg yw hi, wedi’i wneud i gynulleidfa Gristnogol. Mae’n siarad â Christ, ‘y wenwas’, ac yn gorffen â’i "
        "ddyfodiad yn ôl o Uffern ar noswyl y Pasg, felly fe’i canwyd pan gofiai’r eglwys yr Atgyfodiad." + _C,
        "The poem tells of Christ’s birth, ‘Thou with energy didst overshadow the pure Mary’, and of Judas, ‘Cunning was "
        "he, but he was not wise’. Then it marvels at God’s works: the sun ‘like the Christian's lamp, it shines above the "
        "deep’, and the sea: ‘How it ebbs, how it swells, / How it goes, how it comes, how it rolls, how it settles’. It "
        "ends: ‘When thou camest on Easter eve / From Uffern’." + _C,
        "Mae’r gerdd yn adrodd am eni Crist, ‘Dyllit enweir meir rymaeth’, ac am Jwdas, ‘Bu hywit. ac. ny bu doeth.’ Yna mae’n "
        "rhyfeddu at weithredoedd Duw: yr haul, ‘Eil kanuill cristaun. a leuich uch eigaun’, a’r môr: ‘Mor. cv threia. cud "
        "echwit / Cv da. cvd ymda. cv. treigil. cv threwna.’ Mae’n gorffen: ‘Pan deuthoste y passc diwedit. / O vffern.’" + _C),
    "canu-gwallawg": (
        "It mourns the wound of Gwallawg son of Lleenawg, the king of the Old North praised in two poems of the Book of "
        "Taliesin and named in the Historia Brittonum among the kings who fought the English of Bernicia. The poem was "
        "given to Llywarch Hen, and its listeners knew Gwallawg as one of the great heroes of the North." + _C,
        "Mae’n galaru am glwyf Gwallawg fab Lleenawg, brenin yr Hen Ogledd a folir mewn dwy gerdd yn Llyfr Taliesin ac a "
        "enwir yn yr Historia Brittonum ymhlith y brenhinoedd a ymladdodd yn erbyn Saeson Bernicia. Rhoddwyd y gerdd i "
        "Lywarch Hen, ac roedd ei gwrandawyr yn adnabod Gwallawg fel un o arwyr mawr y Gogledd." + _C,
        "It begins at night: ‘On a fine night Pen Gethin heard the shout of a host’. Then the curse comes four times, each "
        "verse with a different tree: ‘Accursed be the tree / Which pulled out his eye in his presence’, ‘Accursed be the "
        "black tree’, ‘the white tree’ and ‘the green tree’. Each ends with Gwallawg’s name and a title: ‘the ruler’, ‘the "
        "chief of armies’, ‘the sovereign’, ‘the honourable’." + _C,
        "Mae’n dechrau yn y nos: ‘Meinoeth kiclev lew heid.’ Yna daw’r felltith bedair gwaith, pob pennill â phren gwahanol: "
        "‘Boed emendiceid ir guit. / Attinvis y ligad. in y wit’, ‘ir guit dv’, ‘ir guit guenn’ ac ‘ir guit glas’. Mae pob "
        "un yn gorffen ag enw Gwallawg a theitl: ‘argluit’, ‘pen llv’, ‘unben’, ‘vrtas’." + _C),
    "kyd-karhwine-morva": (
        "It mourns men lost to the sea, and was made for their kin and for the bards who had found shelter with them. The "
        "brave and generous dead were ‘as stepping-stones to the bards of the world’, and the poem names Heilyn, Cyhaig, "
        "Pebrwr and Mechydd. Skene linked Mechydd with a son of Llywarch Hen." + _C,
        "Mae’n galaru am wŷr a gollwyd i’r môr, ac fe’i gwnaed i’w perthnasau ac i’r beirdd a gafodd loches gyda hwy. Roedd y "
        "meirw dewr a hael yn ‘Yscinvaen beirt bit’, ac mae’r gerdd yn enwi Heilyn, Cyhaig, Pebrwr a Mechydd. Cysylltodd "
        "Skene Fechydd â mab i Lywarch Hen." + _C,
        "‘Though I love the strand, I hate the sea. / How the wave covered the stone of Camwr!’ Then: ‘Though I love the "  # feelings-ok (quotation)
        "strand, I hate the wave. / The wave has done violence, dismal the blow to the breast.’ The fame of Heilyn ‘proved a "
        "benefit to the solicitous’, and the mourner remembers how Pebrwr ‘from afar hastened to his death’." + _C,
        "‘Kyd karhwine morva. cassaue mor / Pyr toei wanec carrec camhur.’ Yna: ‘Kyd carhiuwe morua cassaaue ton. / Digones ton "
        "treis oer cleis y ron.’ Roedd clod Heilyn yn ‘benffic awirtul’, ac mae’r galarwr yn cofio sut y brysiodd Pebrwr, "
        "‘Ban wrissuis pebrur pell y aghev.’" + _C),
}
