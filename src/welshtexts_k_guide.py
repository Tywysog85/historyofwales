"""Long guides for the 31 Book of Taliesin pages (src/welshtexts_k.py).

Ifan (17 November 2026): every poem page gets a long guide in English and Welsh: who the poem was for, and what it says.
Each entry is (who it was for EN, CY, more on what it says EN, CY). Quotes in English are from Robert Williams's
translation printed by Skene in 1868; quotes in Welsh are from Skene's Welsh text. Both are on the page below the guide.
"""
_C = "[[cite:tl-skene1,tl-skene2]]"

POET_EN = ("Taliesin sang in the second half of the sixth century for Urien, king of Rheged, for his son Owain, and for "
           "Gwallawg son of Lleenawg. The Historia Brittonum, written in Gwynedd in 829 or 830, names him with Talhaearn Tad "
           "Awen, Aneirin, Blwchfardd and Cian as the poets who were famous in the British tongue in that age. The Book of "
           "Taliesin, copied about 1350, gathers under his name the songs to the kings of the Old North together with many "
           "other poems of faith, learning, wonder and prophecy, which the bards of Wales went on singing in his voice for "
           "hundreds of years after him. In several of them he speaks as the bard of Elffin and the master of the bards at "
           "the court of Maelgwn Gwynedd.[[cite:tl-skene1]]")
POET_CY = ("Canodd Taliesin yn ail hanner y chweched ganrif i Urien, brenin Rheged, i’w fab Owain, ac i Wallawg fab Lleenawg. "
           "Mae’r Historia Brittonum, a ysgrifennwyd yng Ngwynedd yn 829 neu 830, yn ei enwi gyda Thalhaearn Tad Awen, Aneirin, "
           "Blwchfardd a Chian fel y beirdd a oedd yn enwog yn yr iaith Frythoneg yn yr oes honno. Mae Llyfr Taliesin, a "
           "gopïwyd tua 1350, yn casglu dan ei enw y caneuon i frenhinoedd yr Hen Ogledd ynghyd â llawer o gerddi eraill am "
           "ffydd, dysg, rhyfeddodau a darogan, a barhaodd beirdd Cymru i’w canu yn ei lais am gannoedd o flynyddoedd ar ei ôl. "
           "Mewn sawl un ohonynt mae’n siarad fel bardd Elffin a phennaeth y beirdd yn llys Maelgwn Gwynedd.[[cite:tl-skene1]]")

G = {
    "marwnad-y-milfeib": (
        "This is a prayer, and its first listener is God. The poet asks the Trinity for mercy ‘before the separation of my "
        "soul from my flesh’, and every verse that calls up the saints asks them to stand by him. The Latin lines, sung by "
        "the angels on the night Christ was born, show that it was made by a bard who knew the services of the church, and "
        "it was meant to be heard by a Christian people who knew those hymns too." + _C,
        "Gweddi yw hon, a Duw yw ei gwrandawr cyntaf. Mae’r bardd yn gofyn i’r Drindod am drugaredd ‘Kyn yscar vy eneit am "
        "knavt’, ac mae pob pennill sy’n galw ar y saint yn gofyn iddynt sefyll gydag ef. Mae’r llinellau Lladin, a ganwyd "
        "gan yr angylion ar y noson y ganwyd Crist, yn dangos mai bardd a adwaenai wasanaethau’r eglwys a’i gwnaeth, a’i "
        "bod i’w chlywed gan bobl Gristnogol a adwaenai’r emynau hynny hefyd." + _C,
        "The poem counts the saints like an army. ‘Seven scores, seven scores, seven hundreds of saints’, the poet sings, "
        "and then thousands more, from the twelve thousand who ‘believed through the voice of John’ to the nine thousand "
        "who received ‘baptism, and religion, and confession’. The saints of Prydain and Iwerdon have their own verse, "
        "‘multitudes, of beautiful works’. At the end the poet thinks of his own grave, ‘when I am in the gravel’, and asks "
        "to be counted among them." + _C,
        "Mae’r gerdd yn cyfrif y saint fel byddin. ‘Seith vgeint seith vgeint seith cant o seint’, medd y bardd, ac yna "
        "filoedd eraill, o’r deuddeng mil ‘A gredwys trwy lef ieuan’ i’r naw mil a dderbyniodd ‘Bedyd a chrefyd achyffes’. "
        "Mae gan saint Prydain ac Iwerddon eu pennill eu hunain: ‘Nifer seint ynys prydein. / Ac iwerdon adwyn ran’. Ar y "
        "diwedd mae’r bardd yn meddwl am ei fedd ei hun, ‘pan vydaf yggro’, ac yn gofyn am gael ei gyfrif yn eu plith." + _C),
    "buarth-beirdd": (
        "It was made for the bards themselves: for the court poets who sang ‘by memory’, and for the hall that heard them "
        "compete. Taliesin speaks as the chief bard of the hall, ‘a bard of the hall’ and ‘a chick of the chair’, who "
        "can silence the loud bards who will not learn. Poems like this were sung where the bards met to test each other, "
        "and the chair of the chief poet was the prize." + _C,
        "Fe’i gwnaed i’r beirdd eu hunain: i feirdd y llys a ganai ar eu cof, ac i’r neuadd a’u clywai’n cystadlu. Mae "
        "Taliesin yn siarad fel pencerdd y neuadd, ‘Wyf bard neuad. wyf kyw kadeir’, sy’n gallu tewi’r beirdd uchel na "
        "fynnant ddysgu. Canwyd cerddi fel hon lle y cyfarfyddai’r beirdd i brofi ei gilydd, a chadair y pencerdd oedd y "
        "wobr." + _C,
        "The middle of the poem is a string of pictures of wasted work, each beginning ‘Like’. A bad bard is ‘like going "
        "without a foot to battle’, ‘like the retinue of an army without a head’, ‘like making light for the blind’, ‘like "
        "feeding fish upon milk’ and ‘like roofing a hall with leaves’. Against them Taliesin sets himself: ‘I am the "
        "depository of song’, and he loves ‘a bard that composes, without earning anger’." + _C,
        "Mae canol y gerdd yn rhes o luniau o waith ofer, pob un yn dechrau â ‘Mal’. Mae bardd gwael ‘Mal gosgord lluyd heb "
        "pen’, ‘Mal gwneuthur goleu y dall’, ‘Mal prothi pyscawt ar laeth’ a ‘Mal toineuad a deil’. Yn eu herbyn mae "
        "Taliesin yn gosod ei hun: ‘Wyf logell kerd’, ac mae’n caru ‘bard a bryt ny pryn yret’." + _C),
    "addfwynau-taliesin": (
        "The poem was made for a court at feast. It praises the things a lord and his household loved: mead in the hall, "
        "horses with golden trappings, a generous singer, a wedding, a present that is loved, and ‘alliance with a king’. "
        "It praises the Welsh tongue itself, and it ends with God, so it fits a Christian court that liked to hear its own "
        "good life sung back to it." + _C,
        "Fe’i gwnaed i lys mewn gwledd. Mae’n canmol y pethau yr oedd arglwydd a’i deulu’n eu caru: medd yn y neuadd, meirch "
        "â harnais aur, cerddor hael, neithior, rhodd a garir, a ‘kyweithas a brenhin’. Mae’n canmol yr iaith Gymraeg ei "
        "hun, ac mae’n gorffen gyda Duw, felly mae’n gweddu i lys Cristnogol a hoffai glywed ei fywyd da’n cael ei ganu’n ôl "
        "iddo." + _C,
        "Every line pairs two good things. ‘Pleasant, berries in the time of harvest; / Also pleasant, wheat upon the "
        "stalk.’ The eagle on the shore and the sea-gulls playing, the cuckoo and the nightingale in May, the blossoms on "
        "the tops of the pear-trees, the doe and the fawn, and the heath when it is green all have their place. One line "
        "stands out for every reader today: ‘Also pleasant, the splendid Cymraec language.’ The best of all comes last: "
        "‘Communion with the Lord, in the day of judgment.’" + _C,
        "Mae pob llinell yn paru dau beth da. ‘Atwyn aeron yn amser kynhayaf; / Arall atwyn gwenith ar galaf.’ Mae lle i’r "
        "eryr ar lan y môr a’r gwylanod yn chwarae, i’r gog a’r eos ym mis Mai, i’r blodau ‘ar warthaf perwyd’, i’r ewig a’r "
        "elain, ac i’r grug pan fo’n wyrdd. Mae un llinell yn sefyll allan i bob darllenydd heddiw: ‘Arall atwyn ellëin "
        "Gymräec.’ Daw’r gorau oll ar y diwedd: ‘Kerenhyd a Dofyd Dyd Brawt.’" + _C),
    "deus-duw": (
        "It is a poem for the church and for all who would hear of the Day of Judgement. The poet speaks first to God, and "
        "then, in the long second half, Christ himself speaks from the cross to the people who crucified him. It is a "
        "sermon in verse, made to stir the listener to fear and to faith." + _C,
        "Cerdd i’r eglwys yw hi ac i bawb a fynnai glywed am Ddydd y Farn. Mae’r bardd yn siarad yn gyntaf â Duw, ac yna, yn "
        "yr ail hanner hir, mae Crist ei hun yn siarad o’r groes â’r bobl a’i croeshoeliodd. Pregeth ar gân yw hi, wedi’i "
        "gwneud i gyffroi’r gwrandäwr i ofn ac i ffydd." + _C,
        "The poem begins in praise: ‘Above heaven, below heaven, / There is no Ruler but he.’ Then the Judgement comes, "
        "with ‘wind, and sea, and fire’, the sea set alight and the mountains burnt, until the world is as desolate ‘as "
        "when created’. In the second part Christ tells of his passion: ‘Stretched were my two arms’, ‘the crown of thorns "
        "in my head’, ‘my side was pierced’. The people answer, ‘We knew not, O Christ! that it was thou.’" + _C,
        "Mae’r gerdd yn dechrau mewn mawl: ‘Vch nef is nef. / Nyt gwledic namyn ef.’ Yna daw’r Farn, gyda ‘Gwynt. a mor. a "
        "than’, y môr ar dân a’r mynyddoedd yn llosgi, nes bod y byd mor wag ‘Mal pan great’. Yn yr ail ran mae Crist yn "
        "adrodd ei ddioddefaint: ‘Tauaw dy vyn dwy vreich’, ‘Coron drein ym iat’. Mae’r bobl yn ateb, ‘Ny wydein ni grist tut "
        "vyhut.’" + _C),
    "angar-cyfyndawd": (
        "This is a poem for the contest of the bards. Taliesin stands before the other poets of the court and asks them "
        "question after question that they cannot answer, to show that he alone knows the deep things of the Awen, the "
        "gift of poetry. Its listeners were the bards and the lord whose generosity they all sought, and Taliesin names "
        "himself as the bard of Elffin." + _C,
        "Cerdd i ymryson y beirdd yw hon. Mae Taliesin yn sefyll o flaen beirdd eraill y llys ac yn gofyn iddynt gwestiwn ar "
        "ôl cwestiwn na allant ei ateb, i ddangos mai ef yn unig sy’n gwybod pethau dwfn yr Awen. Ei gwrandawyr oedd y beirdd "
        "a’r arglwydd yr oedd pob un ohonynt yn ceisio’i haelioni, ac mae Taliesin yn enwi ei hun yn fardd Elffin." + _C,
        "The questions cover the whole world: ‘How many winds, how many streams’, ‘the earth, what its breadth’, why the "
        "cuckoo complains, where the cuckoos of summer go in winter. Talhaearn is praised as ‘the greatest astronomer’. "
        "Then Taliesin tells his many lives: ‘I have been a blue salmon. / I have been a dog; I have been a stag’, a grain "
        "on a hill, and a child for nine nights in the womb of a hen. Twice he sings his own name: ‘I am Taliessin, / I "
        "will delineate the true lineage’." + _C,
        "Mae’r cwestiynau’n cwmpasu’r byd i gyd: ‘Pet wynt pet ffreu’, ‘Dayar pwy y llet’, pam y mae’r gog yn cwyno, i ble’r "
        "aiff cogau’r haf yn y gaeaf. Canmolir Talhaearn fel ‘Mwyhaf y sywedyd’. Yna mae Taliesin yn adrodd ei fywydau lawer: "
        "‘Bum glas gleissat. / Bum ki bum hyd’, gronyn ar fryn, a phlentyn am naw nos yng nghroth iâr. Ddwywaith mae’n canu "
        "ei enw ei hun: ‘Mitwyf taliessin. / Ry phrydaf y iawn llin’." + _C),
    "daronwy": (
        "It is a poem for listeners who knew the old stories of Gwynedd. The magic wand of Math son of Mathonwy and the "
        "men of Goronwy belong to the Fourth Branch of the Mabinogi, and Cynan, who will win the wand, was the hero "
        "the Welsh looked for to lead them. It was sung to a people waiting for good news of their own land." + _C,
        "Cerdd yw hi i wrandawyr a adwaenai hen straeon Gwynedd. Mae hudlath Math fab Mathonwy a gwŷr Goronwy yn perthyn i "
        "Bedwaredd Gainc y Mabinogi, a Chynan, a fydd yn ennill yr hudlath, oedd yr arwr yr edrychai’r Cymry ato i’w harwain. "
        "Fe’i canwyd i bobl a ddisgwyliai newyddion da am eu gwlad eu hunain." + _C,
        "It opens with a flood: ‘God preserve the heavens / From a flood wide spreading.’ Then come riddles about the "
        "greatest tree and the wand of Mathonwy, which ‘Cynan shall obtain’ at ‘the time when he governs’. Four great "
        "rulers will come ‘over the ebb and over the strand’, and ‘women shall be eloquent’. The poem ends among the "
        "strongholds of the North, ‘between Caer Rian and Caer Rywg, / Between Dineiddyn and Dineiddwg’, with a prayer that "
        "God will defend his people." + _C,
        "Mae’n agor â llifogydd: ‘Dvw differth nefwy / Rac llanw llet ofrwy.’ Yna daw posau am y pren mwyaf ac am ‘Hutlath "
        "vathonwy’, a ‘Kynan ae kaffwy / Pryt pan wledychwy’. Daw pedwar pennaeth ‘Tros trei athros traeth’, a ‘Gwraged a ui "
        "ffraeth’. Mae’r gerdd yn gorffen ymhlith caerau’r Gogledd, ‘Rwg kaer rian a chaer rywc / Rwg dineidyn. a dineidwc’, "
        "â gweddi y bydd Duw’n amddiffyn ei bobl." + _C),
    "cadau-gwallawg": (
        "It was made for Gwallawg son of Lleenawg, a king of the Old North in the sixth century. The Historia Brittonum "
        "names Guallauc with Urien, Rhydderch Hael and Morgan as the four kings who fought the sons of Ida, king of "
        "Bernicia. Taliesin praises him as the defender of ‘the pleasant plain of Lleenawg’, his father’s land, and ends "
        "with the boast that no man has seen a hero who has not seen Gwallawg." + _C,
        "Fe’i gwnaed i Wallawg fab Lleenawg, brenin yn yr Hen Ogledd yn y chweched ganrif. Mae’r Historia Brittonum yn enwi "
        "Guallauc gydag Urien, Rhydderch Hael a Morgan fel y pedwar brenin a ymladdodd yn erbyn meibion Ida, brenin "
        "Bernicia. Mae Taliesin yn ei foli fel amddiffynnwr ‘aduwyn llan lleenawc’, tir ei dad, ac yn gorffen â’r ymffrost "
        "na welodd neb arwr os na welodd Wallawg." + _C,
        "The heart of the poem is a roll of battles, each line beginning ‘A battle’: ‘A battle, a battle of trembling in "
        "Aeron’, ‘A battle in the wood of Beit at the close of the day’, ‘A battle in Gwensteri, and thou subduest "
        "Lloegyr’. Gwallawg fights beside ‘Haearddur and Hyveidd’ and ‘Owen of Mona’, and they ‘will lay the Peithwyr "
        "prostrate’, with ‘the ravens wandering about’. The last line is the proudest: ‘He sees not a hero, who saw not "
        "Gwallawg.’" + _C,
        "Calon y gerdd yw rhestr o frwydrau, pob llinell yn dechrau â ‘Kat’: ‘Kat kat crynei yn aeron’, ‘Kat ygcoet beit boet "
        "ron dyd’, ‘Kat y gwensteri ac estygi lloygyr’. Mae Gwallawg yn ymladd ochr yn ochr â ‘Haeardur a hyfeid’ ac ‘owein "
        "mon’, a byddant yn gwneud ‘peithwyr gorweidawc’, ‘A brein ar disperawt’. Y llinell olaf yw’r falchaf: ‘Ny wyl gwr ny "
        "welas gwallawc.’" + _C),
    "glaswawd-taliesin": (
        "This is a poem of prophecy, sung to the Cymry of Gwynedd. It names Cynan and Cadwaladr, the two heroes the "
        "prophecy poets promised would come back to free the Britons, and it speaks of the line of Anarawd, the king of "
        "Gwynedd who died in 916. It was made for listeners who wanted to hear that their own land would win in the end." + _C,
        "Cerdd ddarogan yw hon, wedi’i chanu i Gymry Gwynedd. Mae’n enwi Cynan a Chadwaladr, y ddau arwr yr addawai’r beirdd "
        "darogan y deuent yn ôl i ryddhau’r Brythoniaid, ac mae’n sôn am ‘Olin anarawt’, llinach Anarawd, brenin Gwynedd a fu "
        "farw yn 916. Fe’i gwnaed i wrandawyr a fynnai glywed y byddai eu gwlad eu hunain yn ennill yn y diwedd." + _C,
        "The poem sees war on the rivers of Gwynedd: ‘There will be a battle on Menei’, ‘There will be more on Conwy’, and "
        "Eryri becomes ‘a hill of judgment’. A host of Saxons brings sorrow, and ‘In Cymry widowhood awaits women’. But "
        "‘Before the presence of Cynan fire broke out’, and the poem ends with the warrior’s horn and nine hundred men "
        "ready." + _C,
        "Mae’r gerdd yn gweld rhyfel ar afonydd Gwynedd: ‘Atvyd mei ar benei’, ‘Atvyd mwy ar gonwy’, ac mae ‘eryri vre "
        "varnhawt’. Daw llu o Saeson â galar, ac ‘Ygkymry yd erhy gwraged gweddawt’. Ond ‘Rac baran kynan tan tardawt’, ac "
        "mae’r gerdd yn gorffen â ‘lef corn kadwr’ a naw cant o wŷr yn barod." + _C),
    "cadair-taliesin": (
        "It was made for a court and its lord, to win the bard’s chair. Taliesin speaks to the other bards, ‘bards "
        "loquacious’, and claims that he is ‘the enlightener of bold kings’. Its listeners were a lord and his household "
        "at the evening feast, when the Awen came, and the poem ends with the mead-horns ‘pleasing to a sovereign’." + _C,
        "Fe’i gwnaed i lys a’i arglwydd, i ennill cadair y bardd. Mae Taliesin yn siarad â’r beirdd eraill, ‘Beird llafar’, "
        "ac yn honni mai ef yw ‘Teyrn terwyn volut’. Ei gwrandawyr oedd arglwydd a’i deulu yn y wledd gyda’r nos, pan ddeuai’r "
        "Awen, ac mae’r gerdd yn gorffen gyda’r medgyrn ‘Adwyn y dragon’." + _C,
        "Taliesin lists what goes into the cauldron of song, like a recipe: ‘myrrh and frankincense’, the golden pipes of "
        "Lleu, ‘a ruddy gem, and berries’, ‘the foam of the sea’, ‘the coracle of glass / In the hand of the pilgrim’, "
        "‘primroses and small herbs’, and ‘wine overflowing the brim’, from Rome to Rossed. The brewer heats it ‘over a "
        "cauldron of five trees’, with ‘honey and trefoil’, and the last line names its makers: ‘The gift of the "
        "Druids.’" + _C,
        "Mae Taliesin yn rhestru’r hyn sy’n mynd i bair y gân, fel rysáit: ‘Ac eur biben llew’, ‘A rud em a grawn’, ‘Ac ewyn "
        "eigyawn’, ‘A chorwc gwytrin. / Ar llaw pererin’, ‘A briallu a briwdeil’, ac ‘A gwin tal kibed. / O rufein hyt rossed’. "
        "Mae’n cael ei berwi ‘Oduch peir pumwyd’, gyda ‘A mel a meillon’, ac mae’r llinell olaf yn enwi ei wneuthurwyr: ‘Dawn "
        "y derwydon.’" + _C),
    "canu-y-gwynt": (
        "It was made for a court that loved riddles. The bard asks his listeners to ‘guess who it is’, and they must "
        "listen to line after line before they understand that he means the wind. It was a test of wit for the hall, and "
        "it ends as a hymn, so the same listeners are taught that the wind, like everything, was made by God." + _C,
        "Fe’i gwnaed i lys a garai bosau. Mae’r bardd yn gofyn i’w wrandawyr ‘Dechymic pwy yw’, a rhaid iddynt wrando ar "
        "linell ar ôl llinell cyn deall mai’r gwynt a olyga. Prawf ar ffraethineb y neuadd oedd hi, ac mae’n gorffen fel emyn, "
        "felly dysgir yr un gwrandawyr mai Duw a wnaeth y gwynt, fel popeth." + _C,
        "The clues come thick: the creature is ‘without flesh, without bone, / Without veins, without blood, / Without "
        "head, and without feet’. It is ‘as wide / As the face of the earth’, ‘he was not born. / And he has not been "
        "seen.’ ‘He is good, he is bad’, ‘He is yonder, he is here’. Then the poem turns to praise God, who made the seven "
        "stars and the moon’s light, and ends: ‘Our Father! Our Father!’" + _C,
        "Daw’r cliwiau’n drwchus: mae’r creadur ‘Heb gic heb ascwrn. / Heb wytheu heb waet. / Heb pen aheb traet’. Mae ‘yn "
        "gyflet. / Ac wyneb tytwet’, ‘Ac ef ny anet. / Ac ef ny welet.’ ‘Ef yn da ef yn drwc’, ‘Ef hwnt ef yma’. Yna mae’r "
        "gerdd yn troi i foli Duw, a wnaeth y saith seren a goleuni’r lleuad, ac yn gorffen: ‘An tat an pater.’" + _C),
    "calchfynydd": (
        "It is a poem of praise for Owain son of Urien and the war band of Rheged. It tells of a raid for cattle and the "
        "battles that followed, and it names Owain three times as the man who ‘descends for the kine of his father’. Its "
        "listeners were the warriors of Rheged at the feast after the fighting, hearing their own deeds sung." + _C,
        "Cerdd o fawl i Owain fab Urien a gosgordd Rheged yw hi. Mae’n adrodd am gyrch am wartheg a’r brwydrau a’i dilynodd, "
        "ac mae’n enwi Owain fel y gŵr a ddisgynnodd ‘rac biw y tat’. Ei gwrandawyr oedd rhyfelwyr Rheged yn y wledd ar ôl "
        "yr ymladd, yn clywed eu gweithredoedd eu hunain yn cael eu canu." + _C,
        "It begins with news: ‘A rumour has come to me from Calchvynyd’. The cattle of Rheged are driven off, and Owain "
        "rides to win them back. There is ‘a battle in the ford of Alclud’, a battle against Mabon, and so much blood that "
        "‘Cattle would not run about without crimson faces’. ‘The golden saddle (was) drenched in gore’, and the poem ends "
        "with ‘A battle in front of Owain, great, great his rage.’" + _C,
        "Mae’n dechrau â newydd: ‘Kychwedyl am dodyw o galchuynyd.’ Mae gwartheg Rheged yn cael eu dwyn, ac mae Owain yn "
        "marchogaeth i’w hennill yn ôl. Mae ‘Kat yn ryt alclut’, brwydr yn erbyn Mabon, a chymaint o waed fel na redai’r "
        "gwartheg ‘heb wyneb rud’. Mae’r gerdd yn gorffen â ‘Kat y rac owein mawr. mawr o irat.’" + _C),
    "canu-y-medd": (
        "The poem was made at the court of Maelgwn of Môn, king of Gwynedd, who died, the Annales Cambriae say, in the "
        "great plague of 547. Taliesin asks for mead from Maelgwn’s horns and prays for the freeing of Elffin, his own "
        "lord, ‘the man who gave me wine and ale and mead’. So it was sung for two patrons at once: the king in whose "
        "hall it was heard, and the lord the bard wanted set free." + _C,
        "Gwnaed y gerdd yn llys Maelgwn o Fôn, brenin Gwynedd, a fu farw, medd yr Annales Cambriae, yn y pla mawr yn 547. Mae "
        "Taliesin yn gofyn am fedd o gyrn Maelgwn ac yn gweddïo am ryddhau Elffin, ei arglwydd ei hun, ‘Y gwr am rodes y gwin "
        "ar cwrwf ar med’. Felly fe’i canwyd i ddau noddwr ar unwaith: y brenin y clywyd hi yn ei neuadd, a’r arglwydd yr "
        "oedd y bardd am ei weld yn rhydd." + _C,
        "It praises God first, ‘Him, that made the water for every one good’, then the mead ‘Which the bees collect, and do "
        "not enjoy’. All the creatures of the earth, ‘some wild, some tame’, were made by God for man. Then comes the "
        "prayer: ‘To liberate Elphin from banishment’, and the last line greets him as an ‘Elphinian knight of mead’." + _C,
        "Mae’n moli Duw yn gyntaf, ‘Gwr a wnaeth y dwfyr y bawb yn da’, yna’r medd, ‘As kynnull gwenyn ac nys mwynha’. Gwnaeth "
        "Duw holl greaduriaid y ddaear, ‘rei gwyllt rei dof’, i ddyn. Yna daw’r weddi, ‘Y dillwg elphin o alltuted’, ac mae’r "
        "llinell olaf yn ei gyfarch fel ‘Elffinawc varchawc’." + _C),
    "canu-y-cwrw": (
        "It is a song for the hall and its drinkers, but its last part praises Urien and the warrior Ynyr. The bard asks "
        "who will reward him: ‘Is it Maelgwn from Mona?’ or Coel, or the men of Aeron? Then he names his own lord: ‘Mine, "
        "the praising of Urien’. So it was sung at a feast for a lord who gave the ale and the gifts." + _C,
        "Cân i’r neuadd a’i hyfwyr yw hi, ond mae ei rhan olaf yn moli Urien a’r rhyfelwr Ynyr. Mae’r bardd yn gofyn pwy a’i "
        "gwobrwya: ‘Ae maelgwn o von’, neu Goel, neu wŷr Aeron? Yna mae’n enwi ei arglwydd ei hun: ‘Meu molawt vryen’. Felly "
        "fe’i canwyd mewn gwledd i arglwydd a roddai’r cwrw a’r rhoddion." + _C,
        "The first part tells how ale is made, as a gift of God: the barley is steeped ‘in the Llyn, / Until it shall "
        "sprout’, then steeped again, and ‘Let his vessels be washed. / Let his wort be clear.’ Then the ale is ‘brought "
        "before kings / In splendid festivals’. The last lines turn to battle: ‘I saw blood on the ground / From the "
        "assault of swords’, and Ynyr’s ‘three hundred festivals complete’." + _C,
        "Mae’r rhan gyntaf yn adrodd sut y gwneir cwrw, yn rhodd gan Dduw: mae’r haidd yn cael ei drochi ‘yn llyn / Hyny vo "
        "eginyn’, yna eto, a ‘Golchettawr y lestri. / Bit goryw y vrecci.’ Yna ‘Dydyccawr rac rieu’. Mae’r llinellau olaf yn "
        "troi at frwydr: ‘Gweleis waet ar llawr. / Rac ruthyr cledyfawr’, a ‘Trychant kalan’ Ynyr." + _C),
    "plaau-yr-aifft": (
        "It was made for Christian listeners as a lesson from the Bible, told in Welsh verse so that it could be learned "
        "and remembered. The poem follows the Book of Exodus closely, and it ends by turning the story to Christ and to "
        "the Christians, who will be safe ‘until they are in shelter’ as the Hebrews were." + _C,
        "Fe’i gwnaed i wrandawyr Cristnogol fel gwers o’r Beibl, wedi’i hadrodd ar gân yn Gymraeg er mwyn ei dysgu a’i "
        "chofio. Mae’r gerdd yn dilyn Llyfr Exodus yn agos, ac mae’n gorffen drwy droi’r stori at Grist ac at y Cristnogion, "
        "a fydd yn ddiogel fel yr Hebreaid." + _C,
        "God keeps vengeance ‘on the people of Pharaonus’ with ‘ten plagues paining’. The poet counts them: ‘The second "
        "plague, frogs abundant, / They filled the rivers’; ‘The fifth, murrain’; ‘The seventh, thunder. / Hail and fire’; "
        "‘The eighth, locusts, / Broad their ears’; and the ninth, ‘Black darkness’. The tenth, ‘in the night’, is ‘the "
        "greatest affliction’." + _C,
        "Mae Duw’n dial ‘Ar plwyf pharaonus’ â ‘Dec pla poeni’. Mae’r bardd yn eu cyfrif: ‘Eilpla llyffeint lluossawc. / "
        "Llewssynt ffronoed’; ‘Pymhet bwystnon’; ‘Seithuet taryan’ gyda ‘Kynllysc athan’; ‘Wythuet lloscus. / Llydan eu "
        "clust’; a’r nawfed, ‘Du tywyllwc’. Y degfed yw’r ‘Mwyhaf gwynyeith’." + _C),
    "llath-moesen": (
        "It is a hymn of the birth of Christ, made for the church year and its feasts. The poet speaks to Christ and to "
        "Mary, and asks for ‘the grace of Jesus’, and the poem is full of the names of the Bible that a Christian "
        "congregation would know: Jesse, Judah, Solomon, Herod, Nazareth and the Nile." + _C,
        "Emyn geni Crist yw hi, wedi’i gwneud ar gyfer blwyddyn yr eglwys a’i gwyliau. Mae’r bardd yn siarad â Christ ac â "
        "Mair, ac yn gofyn am ras Iesu, ac mae’r gerdd yn llawn o enwau’r Beibl y byddai cynulleidfa Gristnogol yn eu "
        "hadnabod: Jesse, Jwda, Solomon, Herod, Nasareth a’r Nîl." + _C,
        "Christ is born of the line of Jesse, ‘Rods of Jesse, thy people Judah reencountered’, and ‘the birth of Jesus had "
        "taken place’ as the learned prophets said. The wise men come: ‘They brought frankincense and hard gold from "
        "Ethiopia.’ Herod dies in the cold, ‘a wintry blast brought Herod to the grave’, and the poem ends with the "
        "angels: ‘The birth of the Lord was brought by the possessor of a legion of angels.’" + _C,
        "Genir Crist o linach Jesse, ‘Gwyeil iesse dy pobyl ïude’, a ‘Geni iessu a rydarfu’ fel y dywedodd y proffwydi. Daw’r "
        "doethion: ‘Dydugant thus ac eur delus o ethiopia.’ Mae Herod yn marw yn yr oerfel, ‘ryduc herot. annwyt gayafawl’, ac "
        "mae’r gerdd yn gorffen gyda’r angylion: ‘Geni douyd dyduc perchen lleg egylyon.’" + _C),
    "canu-y-meirch": (
        "It was made for a hall that loved its heroes and their horses. The bard praises God as the fire of the dawn, then "
        "names the famous steeds of the Britons, among them Arthur’s and his own. Its listeners would have known each "
        "horse and rider, as they knew the Triads of the Horses, and enjoyed hearing them in one great list." + _C,
        "Fe’i gwnaed i neuadd a garai ei harwyr a’u meirch. Mae’r bardd yn moli Duw fel tân y wawr, yna’n enwi meirch enwog y "
        "Brythoniaid, yn eu plith farch Arthur a’i farch ef ei hun. Byddai ei gwrandawyr yn adnabod pob march a marchog, fel "
        "yr adwaenent Drioedd y Meirch, ac yn mwynhau eu clywed mewn un rhestr fawr." + _C,
        "The list runs: ‘And the steed of Gwythur, / And the steed of Gwarddur, / And the steed of Arthur. / Dauntless to "
        "cause an ache, / And the steed of Taliessin’. Then ‘Grei, the steed of Cunin’, ‘the horse of Rhydderch "
        "Rhyddig’, Llamre, and the steeds of Sadyrnin and Constantine. At the end the bard tells his own changes of shape: "
        "‘I have been a sow, I have been a buck’, ‘a wave on the extended shore’, ‘a cat with a speckled head on three "
        "trees’." + _C,
        "Mae’r rhestr yn rhedeg: ‘A march gwythur. / A march gwardur. / A march arthur. / Ehofyn rodi cur. / A march "
        "taliessin.’ Yna ‘grei march cunin’, ‘March ryderc rydic’, ‘llamrei llawn elwic’, a meirch Sadyrnin a Chustennin. Ar "
        "y diwedd mae’r bardd yn adrodd ei newidiadau ei hun: ‘Bum hwch bum bwch’, ‘Bum ton yn egheirth’, ‘Bum kath pennrith "
        "ar tri phreu’." + _C),
    "y-gofeisws-byd": (
        "It was made for listeners who loved the great stories of the ancient world, which came to Wales in Latin books. "
        "Alexander the Great was one of the Nine Worthies of the Middle Ages, and Welsh bards set him beside their own "
        "heroes. The poem ends with a prayer for the poet’s lord, ‘my lord land-prospering’, and for all who hear it." + _C,
        "Fe’i gwnaed i wrandawyr a garai straeon mawr yr hen fyd, a ddaeth i Gymru mewn llyfrau Lladin. Roedd Alecsander "
        "Fawr yn un o Naw Gwrol yr Oesoedd Canol, ac fe’i gosodai’r beirdd Cymraeg ochr yn ochr â’u harwyr eu hunain. Mae’r "
        "gerdd yn gorffen â gweddi dros arglwydd y bardd, ‘Ym harglwyd gwlatlwyd’, a thros bawb sy’n ei chlywed." + _C,
        "Alexander was ‘most generous, with most beautiful queens’, and ‘He broke upon Darius three times in battle’. The "
        "poet lists the lands he won, ‘the land of Persia and Mersia’, ‘the state of Babilon’. But the conqueror was taken "
        "‘in the golden fetters of woe’, ‘A hundred thousand of the army died from thirst’, and he was poisoned before he "
        "came home. The lesson is plain: better to ‘satisfy the will of God before the clothing of the sod’." + _C,
        "Roedd Alecsander yn ‘haelhaf berthaf’, ac ‘Ef torres ar dar teir gweith ygkat’. Mae’r bardd yn rhestru’r gwledydd a "
        "enillodd, ‘Gwlat pers a mers’, ‘chiwdawt babilon’. Ond daliwyd y gorchfygwr ‘yn hual eurin gwae’, ‘Milcant riallu a "
        "uu varw rac sychet’, ac fe’i gwenwynwyd cyn iddo ddod adref. Mae’r wers yn amlwg: gwell yw bodloni ewyllys Duw ‘kyn "
        "gwisc tytwet’." + _C),
    "ar-clawr-elfydd": (
        "It is a short creed in verse, made for Christians to say or sing. It speaks of Christ to the listeners rather than "
        "to a lord, and its last lines are a prayer that the Cross will guard them all. A poem this short could be learned "
        "by heart and used as a protection against harm." + _C,
        "Credo fer ar gân yw hi, wedi’i gwneud i Gristnogion ei dweud neu ei chanu. Mae’n sôn am Grist wrth y gwrandawyr yn "
        "hytrach nag wrth arglwydd, a’i llinellau olaf yn weddi y bydd y Groes yn eu gwarchod i gyd. Gallai cerdd mor fer "
        "gael ei dysgu ar y cof a’i defnyddio fel amddiffyn rhag niwed." + _C,
        "Christ has no equal: ‘On the face of the earth his equal was not born’. He is ‘Son of the Godhead, Son of the "
        "Manhood’, ‘Son of the blessed Mary’, born ‘of the race of Adam, and Abraham’, and he healed ‘the blind and deaf "
        "from every ailment’. The poem ends with its shield: ‘The Cross of Christ clearly, a breastplate gleaming against "
        "every ailment.’" + _C,
        "Nid oes gan Grist ei gyfartal: ‘Ar clawr eluyd y gystedlyd ny ryanet.’ Ef yw ‘Mab yr dwydit. mab yr dyndit’, ‘mab gwen "
        "meirgwas’, wedi’i eni ‘O hil ade ac abrahae’, ac iachaodd ‘deill abydeir o pop aelet’. Mae’r gerdd yn gorffen â’i "
        "tharian: ‘Croes cristyn glaer. lluryc llachar rac pop aelat.’" + _C),
    "rhyfeddaf-na-chiawr": (
        "Like the other Alexander poem, it was made for a court that wanted to hear of the wonders of the wide world. It "
        "praises the search for knowledge, so it speaks to the bards and learned men of the hall, and it ends by praying "
        "that the conqueror found mercy with God." + _C,
        "Fel y gerdd arall am Alecsander, fe’i gwnaed i lys a fynnai glywed am ryfeddodau’r byd mawr. Mae’n canmol chwilio am "
        "wybodaeth, felly mae’n siarad â beirdd a dysgedigion y neuadd, ac mae’n gorffen drwy weddïo y cafodd y gorchfygwr "
        "drugaredd gan Dduw." + _C,
        "Alexander is ‘possessor of multitudes’, ‘eminent for sword-strokes’. ‘He went under the sea, / Under the sea he "
        "went, / To seek for science’, and ‘He went above the wind, / Between two griffins on a journey’. The poem draws a "
        "lesson from it: ‘Whoever seeks science, / Let him be clamorous in mind.’ At the end he had all he wished from the "
        "world, ‘And also at his end / With God, mercy.’" + _C,
        "Mae Alecsander yn ‘Hewys hayarndawn / Cledyfal anwogawn’. ‘Aeth dan eigyawn’, ‘Y geisiaw keluydyt’, ac ‘Eithyd oduch "
        "gwynt. / Rwg deu grifft ar hynt’. Mae’r gerdd yn tynnu gwers ohono: ‘A geisso keluydyt / Bit o iewin y vryt.’ Ar y "
        "diwedd cafodd y cyfan a fynnai o’r byd, ‘A heuyt oe diwed / Gan duw trugared.’" + _C),
    "ad-duw-meiddad": (
        "It is a prayer for the poet and for all his listeners: its last line asks for ‘admission to thee’ in ‘the cities "
        "of heaven’ for all of them. It was made for a Christian people who knew the Bible stories well enough to hear them "
        "named in one line each." + _C,
        "Gweddi dros y bardd a’i holl wrandawyr yw hi: mae ei llinell olaf yn gofyn am gael mynediad i ‘ynef kaereu’ i bob "
        "un ohonynt. Fe’i gwnaed i bobl Gristnogol a adwaenai straeon y Beibl yn ddigon da i’w clywed wedi’u henwi mewn un "
        "llinell yr un." + _C,
        "God is ‘merciful diviner’, who saved ‘the hosts of Moses’ while Pharaoh drowned. Heaven is a land without "
        "weariness: ‘There is not weariness, nor want in thy country, Lord.’ Then the great men of the past are named: "
        "Israel ‘in the hand of David’, Alexander, who ‘would not have been strong, had he not thy friendship’, Solomon "
        "the judge, Abel and Cain, Jonah who preached to Nineveh, and ‘Mary, daughter of Anna, great her penitence’." + _C,
        "Duw yw’r ‘dewin trugar’, a achubodd ‘Toruoed mossen’ tra boddodd Pharo. Gwlad heb flinder yw’r nef: ‘Nyt oes ludet "
        "nac eissywet yth wlat dofyd.’ Yna enwir gwŷr mawr y gorffennol: Israel ‘yn llaw dauyd’, Alecsander, ‘Selyf ygnat’, "
        "Abel a Chain, Jona a bregethodd i Ninefe, ac ‘auaria meir merch anna mawr y phenyt’." + _C),
    "rhagoriaeth-gwallawg": (
        "It was made for Gwallawg son of Lleenawg, the king of the Old North praised in the poem of his battles, and it "
        "is the bard’s own claim on his generosity. Taliesin calls him ‘the Guledig that does not refuse’ and sets out "
        "the custom of the bards of the Britons, which he will keep. Its first listeners were Gwallawg and his court." + _C,
        "Fe’i gwnaed i Wallawg fab Lleenawg, brenin yr Hen Ogledd a folir yng ngherdd ei frwydrau, a hi yw hawl y bardd ei hun "
        "ar ei haelioni. Mae Taliesin yn ei alw’n ‘wledic ny omed’ ac yn sôn am arfer beirdd y Brythoniaid, y bydd yn ei "
        "chadw. Ei gwrandawyr cyntaf oedd Gwallawg a’i lys." + _C,
        "‘I will not praise contrary to the custom of the Bards of the Brython’, the poet says, ‘I will sing to the "
        "Guledig.’ Gwallawg is a just judge: ‘Of a forbearing aspect is the countenance of Gwallawg. / He inquires of no "
        "one what he has done.’ He is like ‘the sun, the warm animator of summer’, and his men ‘will perforate the fronts "
        "of shields’. His rule runs ‘From Caer Clud to Caer Caradawg’." + _C,
        "‘ny golychaf an gnawt beird o vrython’, medd y bardd, ‘rychanaf y wledic’. Barnwr cyfiawn yw Gwallawg: ‘hwyrwedawc "
        "gwallawc artebet. / Ny ofyn yneb awnech ud’. Mae’n ‘tebic heul haf huenyd’, ac mae ei wŷr yn tyllu ‘tal yscwydawr’. "
        "Mae ei rym yn ymestyn ‘o gaer glut hyt gaer garadawc’." + _C),
    "marwnad-ercwlf": (
        "It was made for listeners who knew the heroes of the Greeks and Romans from Latin learning. A Welsh bard mourns "
        "Hercules as he would mourn a lord of his own, and then turns the elegy into a prayer for himself on the Day of "
        "Judgement." + _C,
        "Fe’i gwnaed i wrandawyr a adwaenai arwyr y Groegiaid a’r Rhufeiniaid o ddysg Ladin. Mae bardd Cymraeg yn galaru am "
        "Herciwlff fel y galarai am arglwydd o’i eiddo’i hun, ac yna’n troi’r farwnad yn weddi drosto’i hun ar Ddydd y Farn." + _C,
        "When Hercules came, the world was ‘like night into day’. He ‘valued not death’, and the poet remembers his famous "
        "pillars: ‘Four columns of equal length; / Ruddy gold along them. / The columns of Ercwlf’. No one went to heaven "
        "‘until went he’. The poem ends: ‘May the Trinity grant me / Mercy on the day of judgment.’" + _C,
        "Pan ddaeth Herciwlff, trodd y byd ‘val nos yn dyd’. ‘agheu nas riuei’, ac mae’r bardd yn cofio’i golofnau enwog: "
        "‘Pedeir colofneu kyhyt / rudeur areu hyt. / Colofneu ercwlf’. Ni aeth neb i’r nef ‘hyt yd aeth ef’. Mae’r gerdd yn "
        "gorffen: ‘As rodwy trindaw / trugared dydbrawt’." + _C),
    "marwnad-madawg": (
        "It mourns Madog son of Uthr, a brother of Arthur, and was made for listeners who knew the house of Uthr. The poem "
        "praises Madog’s hall and then turns to Erof the cruel, who betrayed Jesus, so it is both an elegy for a hero of "
        "the Britons and a lesson for Christians." + _C,
        "Mae’n galaru am Fadog fab Uthr, brawd i Arthur, ac fe’i gwnaed i wrandawyr a adwaenai dŷ Uthr. Mae’r gerdd yn moli "
        "neuadd Madog ac yna’n troi at Erof greulon, a fradychodd Iesu, felly mae’n farwnad i arwr y Brythoniaid ac yn wers i "
        "Gristnogion." + _C,
        "Madog was ‘the joy of the wall’ and ‘a fortress of abundance / Of games, and society’, ‘the son of Uthyr before he "
        "was slain’. Then the poem tells of Erof the cruel, who caused ‘treacheries to Jesus’, when ‘the earth quaking, / "
        "And the elements darkening’. Erof’s end is ‘among the hideous fiends / Even to the bottom of Uffern’." + _C,
        "Roedd Madog yn ‘mur menwyt’ ac yn ‘dinas edryssed. / O gamp a chymwed’, ‘Mab vythyr kyn lleas’. Yna mae’r gerdd yn "
        "adrodd am Erof greulon, a wnaeth ‘Brattau iessu’, pan oedd ‘Dayar yn crynu / ac eluyd yn gardu’. Diwedd Erof yw ‘Ym "
        "plith oer gethern / Hyt yg waelawt vffern’." + _C),
    "marwnad-corroi": (
        "It mourns Cú Roí son of Dáire, a hero of the Irish stories, and shows that Welsh bards knew those stories well. "
        "It was made for a Welsh hall that enjoyed hearing of the heroes over the sea, and it ends with a blessing on the "
        "soul that is rewarded." + _C,
        "Mae’n galaru am Cú Roí fab Dáire, arwr o straeon Iwerddon, ac yn dangos bod beirdd Cymru’n adnabod y straeon hynny’n "
        "dda. Fe’i gwnaed i neuadd Gymreig a fwynhâi glywed am arwyr dros y môr, ac mae’n gorffen â bendith ar yr enaid a "
        "wobrwyir." + _C,
        "Each verse begins ‘Thy large fountain fills’ the river, the stream or the deep, and the poet says, ‘The "
        "death-song of Corroy agitates me.’ Cú Roí was ‘lord of the southern sea’, and the poem remembers ‘the contention of "
        "Corroi and Cocholyn’, Cú Chulainn, ‘numerous their tumults about their borders’. It ends: ‘Happy is he whose soul "
        "is rewarded.’" + _C,
        "Mae pob pennill yn dechrau ‘Dy ffynhawn lydan’, sy’n llenwi’r afon, y nant neu’r dyfnder, ac mae’r bardd yn dweud, "
        "‘Marwnat corroy am kyffroes.’ Roedd Cú Roí yn dal ‘lyw ar vor deheu’, ac mae’r gerdd yn cofio ‘Kyfranc corroi a "
        "chocholyn’, Cú Chulainn, ‘Lliaws eu teruysc am eu teruyn’. Mae’n gorffen: ‘Gwyn y vyt yr eneit ae harobryn.’" + _C),
    "marwnad-aeddon": (
        "It mourns Aeddon, a lord of Môn, and was made for the people of the island and its church. The poem calls him "
        "‘the generous Archdeacon’ and says ‘Sorrowful (is) the Dean’, so its first listeners may have been the clergy as "
        "well as the warriors of Môn. It asks who will now uphold the gentle rule of the island." + _C,
        "Mae’n galaru am Aeddon, arglwydd ym Môn, ac fe’i gwnaed i bobl yr ynys a’i heglwys. Mae’r gerdd yn ei alw’n ‘Hael "
        "archaedon’ ac yn dweud ‘Tristlawn deon’, felly efallai mai’r clerigwyr yn ogystal â rhyfelwyr Môn oedd ei "
        "gwrandawyr cyntaf. Mae’n gofyn pwy a gynhalia reolaeth fwyn yr ynys yn awr." + _C,
        "Môn is ‘the isle of the praise of Hu’, ‘Mona of the good bowls, of active manliness. The Menei its door.’ Aeddon "
        "came ‘from the country of Gwydyon’, and the poem calls up Math and Gwydion of the Mabinogi. He was ‘the dragon "
        "chief, a rightful proprietor in Prydein’, and ‘Four damsels, after their lamentation, performed their office.’ The "
        "last question is the hardest: ‘In the place of Aeddon, who shall support Mona's gentle authorities?’" + _C,
        "Môn yw ‘ynys gwawt hu’, ‘Mon mat goge gwrhyt eruei. menei y dor.’ Daeth Aeddon ‘o wlat wytyon’, ac mae’r gerdd yn "
        "galw Math a Gwydion o’r Mabinogi. Roedd yn ‘Draganawl ben priodawr perchen ymretonia’, a ‘Pedeir morwyn wedy eu "
        "cwyn’. Y cwestiwn olaf yw’r anoddaf: ‘Y wrw aedon pwy gynheil mon mwyn gowala.’" + _C),
    "cein-gyfeddwch": (
        "It was made for a feast, and it calls on Beli son of Manogan, the ancestor of the kings of the Britons, to guard "
        "‘the honey isle of Beli’, Britain. Its listeners were a lord and his men at the drinking, and the poem gives them "
        "a prophecy of the kings to come before it ends with a prayer for heaven." + _C,
        "Fe’i gwnaed i wledd, ac mae’n galw ar Feli fab Manogan, hynafiad brenhinoedd y Brythoniaid, i warchod ‘Ynys vel "
        "veli’, Prydain. Ei gwrandawyr oedd arglwydd a’i wŷr wrth y medd, ac mae’r gerdd yn rhoi iddynt ddarogan am y "
        "brenhinoedd sydd i ddod cyn gorffen â gweddi am y nef." + _C,
        "The poem runs like a chain, each line taking up the last word of the one before: ‘Liquor in golden horns, / Golden "
        "horns in hand, / Hand on the knife’. Then the prophecy: ‘Five chiefs there will be / Of the Gwyddyl Ffichti’, five "
        "more ‘of the Norddmyn’s place’, and ‘the sixth a wonderful king’. It ends: ‘A dwelling of heaven will be to me.’" + _C,
        "Mae’r gerdd yn rhedeg fel cadwyn, pob llinell yn codi gair olaf yr un o’i blaen: ‘Llat yn eurgyrn. / Eurgyrn yn "
        "llaw. / Llaw yn ysci.’ Yna’r ddarogan: ‘Pymp pennaeth dimbi / O wydyl ffichti’, pump arall ‘O nordmyn mandi’, a’r "
        "‘Whechet ryfedri’. Mae’n gorffen: ‘Adef nef dimbi.’" + _C),
    "rhydyrchafwy-duw": (
        "It is a prophecy for all the Britons, sung to rouse them to stand together. It names the men of Môn and Gwynedd, "
        "Powys and Ceredigion, and it remembers Cadwallon, the king of Gwynedd who fought the English in the seventh "
        "century, coming back to his people over the sea from Ireland. Its listeners were the warriors of Wales, who were promised "
        "victory." + _C,
        "Darogan i’r holl Frythoniaid yw hi, wedi’i chanu i’w cyffroi i sefyll gyda’i gilydd. Mae’n enwi gwŷr Môn a Gwynedd, "
        "Powys a Cheredigion, ac mae’n cofio Cadwallon, brenin Gwynedd a ddaeth yn ôl dros y môr o Iwerddon ac a ymladdodd "
        "yn erbyn y Saeson yn y seithfed ganrif. Ei gwrandawyr oedd rhyfelwyr Cymru, a addawyd buddugoliaeth iddynt." + _C,
        "‘May God exalt over the community of Brython / The sign of gladness of a host from Mona’, the poem begins and "
        "ends. ‘Two hosts will go, they will be consonant. / Of one disposition, of one word’. It names ‘Llyn Aeron’, Tywi "
        "and Teifi, and Caerleon, and ‘the revenge of Idwal’. ‘When Cadwallawn came / Over the ocean of Iwerdon’, the "
        "Britons rose again, ‘From the ford at Taradyr, as far as Forth Wygyr in Mona’." + _C,
        "‘Rydyrchafwy duw ar plwyf brython / Arwyd llewenyd lluyd o von’, mae’r gerdd yn dechrau ac yn gorffen. ‘Deulu yd ant "
        "bydant gysson. / Yn vn redyf vn eir’. Mae’n enwi ‘lyn aeron’, Tywi a Theifi, Caerllion, a ‘dial idwal’. ‘Pan dyfu "
        "gatwallawn / Dros eigyawn iwerdon’, cododd y Brythoniaid eto, ‘O ryt ar taradyr hyt ym porth wygyr y mon’." + _C),
    "y-drindod-dragwyddol": (
        "It is a short hymn for a Christian people, made to teach as it praises. It tells the story of creation and of "
        "Israel in a few lines, so that listeners could keep it in memory, and it ends with the poet’s own wish for "
        "friendship with Christ." + _C,
        "Emyn byr i bobl Gristnogol yw hi, wedi’i wneud i ddysgu wrth foli. Mae’n adrodd stori’r creu a stori Israel mewn "
        "ychydig linellau, er mwyn i’r gwrandawyr eu cadw ar eu cof, ac mae’n gorffen â dymuniad y bardd ei hun am "
        "gyfeillgarwch Crist." + _C,
        "‘The eternal Trinity / Made the element, / And after the element, / Adam wonderfully. / And after Adam, / Well he "
        "made Eva.’ Then the poem repeats its refrain: ‘Twelve sons of Israel, the generous God made’, ‘As he will do as "
        "he pleases, who is supreme.’ From Israel came ‘Mary, good’ and ‘Christ, my strengthener’, and the poet ends: ‘For "
        "has been my desire / Friendship with thee.’" + _C,
        "‘Trindawt tragywyd / A oreu eluyd. / A gwedy eluyd / Adaf yn geluyd.’ Yna mae’r gerdd yn ailadrodd ei chytgan: "
        "‘Deudec meib yr israel. a oreu duw hael’, ‘Mal y gwna a vynho a uo pennaeth.’ O Israel daeth ‘meir mat great. / A "
        "christ vy nerthat’, ac mae’r bardd yn gorffen: ‘Hu bo vyg hynnyd. / Genhyt gerenhyd.’" + _C),
    "romani-kar": (
        "It is a great prophecy for the Cymry, sung to promise them that Cadwaladr would rise again and lead every land of "
        "the Britons to victory. Cadwaladr, son of Cadwallon, was king of Gwynedd and died, the Annales Cambriae say, in "
        "the plague of 682; the bards made him the deliverer who would come back. Its listeners were the men of Gwynedd, "
        "Dyfed and every Welsh land." + _C,
        "Darogan fawr i’r Cymry yw hi, wedi’i chanu i addo iddynt y cyfodai Cadwaladr eto ac yr arweiniai bob gwlad y "
        "Brythoniaid i fuddugoliaeth. Roedd Cadwaladr, mab Cadwallon, yn frenin Gwynedd a bu farw, medd yr Annales Cambriae, "
        "yn y pla yn 682; gwnaeth y beirdd ef yn waredwr a ddeuai’n ôl. Ei gwrandawyr oedd gwŷr Gwynedd, Dyfed a phob gwlad "
        "Gymreig." + _C,
        "Each verse opens ‘Truly there will be to me’. ‘Let Cadwaladyr rise ardent and gleaming / On the face of the "
        "embattled hosts’, and ‘There arose a dragon from the south’. ‘Glorious the protection of the dragon to the people "
        "of the Brython.’ ‘All Lloegyr will lose their possessions by us’, and ‘Let the Cymry be collected splendidly / To "
        "the combat of Cadwaladyr’. At the end, ‘The dragon will not hide himself.’" + _C,
        "Mae pob pennill yn agor ‘Yn wir dymbi’. ‘Ardyrched katwaladyr lluch allachar / Ar wyneb bydinawr’, a ‘Dydyrchafwy "
        "dreic o parth deheu’. ‘Ffaw dreic diffredyat y popyl brython.’ ‘Lloegyr oll ymellun eu meuoed genhyn’, a ‘Bydhawt "
        "kymry kynnull yn discowen. / Y kynnif katwaladyr’. Ar y diwedd, ‘Dreic nyt ymgelho’." + _C),
    "canu-y-byd-mawr": (
        "It was made for listeners who wanted to hear the learning of the schools in Welsh verse: the senses, the planets, "
        "the zones of the earth and its three parts. The poet speaks first to God, ‘my Father’, and at the end names "
        "himself as Taliesin, the bard of Elffin, so it was sung as the wisdom of the master bard." + _C,
        "Fe’i gwnaed i wrandawyr a fynnai glywed dysg yr ysgolion ar gân yn Gymraeg: y synhwyrau, y planedau, cylchfeydd y "
        "ddaear a’i thair rhan. Mae’r bardd yn siarad yn gyntaf â Duw, ‘vyn tat’, ac ar y diwedd yn enwi ei hun yn Daliesin, "
        "bardd Elffin, felly fe’i canwyd fel doethineb y prifardd." + _C,
        "God gave man ‘seven faculties’ made ‘of fire and earth. / And water and air’. The poet counts his senses: ‘With "
        "the fifth I see, / With the sixth I hear. / With the seventh I smell.’ God made the planets, ‘Sola’ and ‘Venus’ "
        "and the seventh, Saturn, and five zones of the earth, of which ‘the fourth, paradise’. The world is in three "
        "parts: ‘One is Asia, / The second is Africa, / The third is Europa.’" + _C,
        "Rhoddodd Duw i ddyn ‘seith llafanat’ wedi’u gwneud ‘O tan a dayar. / A dwfyr ac awyr’. Mae’r bardd yn cyfrif ei "
        "synhwyrau: ‘A phymp a welaf. / A chwech a glywaf. / A seith a arogleuaf.’ Gwnaeth Duw y planedau, ‘sola’ a ‘venus’ a’r "
        "‘seithued saturnus’, a ‘Pymp gwregys terra’, a’r pedwerydd yw ‘paradwys’. Mae’r byd mewn tair rhan: ‘Vn ywyr asia. / "
        "Deu ywyr affrica. / Tri yw europa.’" + _C),
    "canu-y-byd-bychan": (
        "It was made for the bards of the world, whom the poet addresses directly, as a question to test them. It is a "
        "short piece of learning for the hall, and its answer is a Christian one, so it also teaches its listeners." + _C,
        "Fe’i gwnaed i feirdd y byd, y mae’r bardd yn siarad â hwy’n uniongyrchol, fel cwestiwn i’w profi. Darn byr o ddysg "
        "i’r neuadd yw hi, a’i hateb yn un Cristnogol, felly mae hefyd yn dysgu ei gwrandawyr." + _C,
        "‘I will address the bards of the world’, the poet says, and asks ‘What supports the world, / That it falls not "
        "into vacancy’, and ‘if the world should fall, / On what would it fall?’ He marvels: ‘The world, how wonderful it "
        "is, / That it falls not at once.’ The answer is the four gospels: ‘Johannes, Mattheus, / Lucas, and Marcus, / They "
        "sustain the word / Through the grace of the Spirit.’" + _C,
        "‘Kyfarchaf y veird byt’, medd y bardd, ac mae’n gofyn ‘Py gynheil y byt. / Na syrch yn eissywyt’, a ‘Neur byt bei "
        "syrchei. / Py ar yt gwydei.’ Mae’n rhyfeddu: ‘Byt mor yw ryfed. / Na syrch yn vnwed.’ Yr ateb yw’r pedair efengyl: "
        "‘Johannes. Matheus. / Lucas. a Marcus. / Wy a gynheil y byt / Trwy rat yr yspryt.’" + _C),
}
