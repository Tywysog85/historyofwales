"""The old Welsh texts (src/welshtexts.py), part twelve: 21 poems of the Black Book of Carmarthen printed in full, one page each.

Ifan (17 November 2026): "i want every old welsh poem on the site. all of them", from the old printed editions. These are
the 21 poems of the Black Book of Carmarthen (Peniarth 1, written about 1250) that had no page yet. Each page has a long
guide (src/welshtexts_l_guide.py) and the whole poem: the Welsh as W. F. Skene printed it in The Four Ancient Books of Wales (1868, vol. 2)
and the English translation made for him by D. Silvan Evans (vol. 1). Skene gave no English for poems 23, 24 and 28, so
those pages print the Welsh alone. Both are out of copyright. The texts are in src/welshtexts_l_text.py.

Every guide says only what the poem itself says, or what the printed editions and their notes say about it.
"""
from person_long_common import src
from poembox import full
from welshtexts_l_guide import G as _G
from refs import P, B
from welshtexts_l_text import FULL

_SK1 = "https://archive.org/details/fourancientbooks01skenuoft"
_SK2 = "https://archive.org/details/fourancientbooks02skenuoft"
_EV = "https://archive.org/details/blackbookofcarma00evanuoft"

CITES = {
    "bb-skene1": src("Skene 1868", "Skene 1868", "The Four Ancient Books of Wales, vol. 1",
                     "W. F. Skene, The Four Ancient Books of Wales, 1868", "W. F. Skene, The Four Ancient Books of Wales, 1868",
                     "The English translation of the Black Book poems, made by D. Silvan Evans of Llanymawddwy.",
                     "Cyfieithiad Saesneg cerddi’r Llyfr Du, gwaith D. Silvan Evans o Lanymawddwy.", _SK1),
    "bb-skene2": src("Skene 1868", "Skene 1868", "The Four Ancient Books of Wales, vol. 2",
                     "W. F. Skene, The Four Ancient Books of Wales, 1868", "W. F. Skene, The Four Ancient Books of Wales, 1868",
                     "The Welsh text of the Black Book of Carmarthen, printed from the manuscript, with notes on each poem.",
                     "Testun Cymraeg Llyfr Du Caerfyrddin, wedi’i argraffu o’r llawysgrif, gyda nodiadau ar bob cerdd.", _SK2, lang="cy"),
    "bb-evans": src("Evans 1906", "Evans 1906", "The Black Book of Carmarthen",
                    "J. Gwenogvryn Evans, 1906", "J. Gwenogvryn Evans, 1906",
                    "The whole manuscript printed letter by letter, page by page.",
                    "Y llawysgrif gyfan wedi’i hargraffu lythyren wrth lythyren, dudalen wrth dudalen.", _EV, lang="cy"),
}

_WHERE = ("The Four Ancient Books of Wales, W. F. Skene, 1868: Welsh text vol. 2, translation by D. Silvan Evans vol. 1",
          "The Four Ancient Books of Wales, W. F. Skene, 1868: y testun Cymraeg yng nghyfrol 2, cyfieithiad D. Silvan Evans yng nghyfrol 1")
_WHERE_W = ("The Four Ancient Books of Wales, W. F. Skene, 1868: Welsh text vol. 2 (no translation was printed)",
            "The Four Ancient Books of Wales, W. F. Skene, 1868: y testun Cymraeg yng nghyfrol 2 (ni argraffwyd cyfieithiad)")

_K_PRAISE = ("a poem of praise", "cerdd fawl")
_K_REL = ("a religious poem", "cerdd grefyddol")
_K_HYMN = ("a hymn of praise", "emyn mawl")
_K_CYN = ("a poem by Cynddelw", "cerdd gan Gynddelw")

# id: (English title, Welsh title, (kind EN, kind CY), summary EN, summary CY, [paragraph EN, paragraph CY] x2, people)
_P = {
    "meigant": (
        "Meigant", "Meigant", ("a poem of wise sayings", "cerdd o ddywediadau doeth"),
        "A dream poem made of old Welsh proverbs, one after another: “He that frequently commits crime will at last be caught.”",
        "Cerdd breuddwyd wedi’i gwneud o hen ddiarhebion Cymraeg, y naill ar ôl y llall.",
        "The poem begins with a dream the poet saw the night before, and says that only a clever man could read it. He remembers lying under one cover with a fair maid ‘of the hue of the billow of the strand’, and then he turns to wisdom.[[cite:bb-skene1]]",
        "Mae’r gerdd yn dechrau â breuddwyd a welodd y bardd y noson cynt, ac mae’n dweud mai dyn call yn unig a allai ei dehongli. Mae’n cofio gorwedd dan yr un cwrlid â bun deg o liw gwaneg y gro, ac yna mae’n troi at ddoethineb.[[cite:bb-skene1]]",
        "The rest is a string of short sayings, most of them found among the old Welsh proverbs: a sigh is no protection against the vile, riches will not flourish with the wicked, and he that is not generous does not deserve the name. The poem goes under the name of Meigant, a bard of the earliest age of Welsh verse.[[cite:bb-skene1,bb-skene2]]",
        "Mae’r gweddill yn rhes o ddywediadau byrion, y rhan fwyaf ohonynt i’w cael ymhlith yr hen ddiarhebion Cymraeg: nid yw ochenaid yn nawdd rhag y gwael, ni ffynna golud gyda’r drygionus, ac nid yw’r un nad yw’n hael yn haeddu’r enw. Mae’r gerdd yn mynd dan enw Meigant, bardd o oes gynharaf y canu Cymraeg.[[cite:bb-skene1,bb-skene2]]",
        []),
    "deus-ren": (
        "God the Lord", "Deus Rên", _K_PRAISE,
        "A praise poem by the bard Cuhelyn, which calls on God for the Awen and praises a brave, wise and generous leader of the Britons.",
        "Cerdd fawl gan y bardd Cuhelyn, sy’n galw ar Dduw am yr Awen ac yn moli arweinydd dewr, doeth a hael y Brythoniaid.",
        "‘God supreme, be mine the Awen!’ the poem begins. It names the sacred song of Cyridwen as the fountain of poetry and gives the poet’s own name, Cuhelyn, the bard of fine Welsh. Skene took Cuhelyn to be a bard of the ninth century.[[cite:bb-skene1,bb-skene2]]",
        "Mae’r gerdd yn dechrau drwy ofyn i Dduw am yr Awen. Mae’n enwi cerdd sanctaidd Ceridwen fel ffynnon y canu ac yn rhoi enw’r bardd ei hun, Cuhelyn, bardd y Gymraeg hardd. Credai Skene mai bardd o’r nawfed ganrif oedd Cuhelyn.[[cite:bb-skene1,bb-skene2]]",
        "Then line after line praises a hero: a leader of the Brython, full of knowledge and prudence, at home in the high seat of the mead feast, a guardian celebrated in song. Eidoel is named, ‘a man extremely brave, very choice and full of wisdom’. Each line packs three clauses, each with its own rhyme, which makes it one of the hardest poems in the book.[[cite:bb-skene1,bb-skene2]]",
        "Yna mae llinell ar ôl llinell yn moli arwr: arweinydd y Brythoniaid, llawn gwybodaeth a phwyll, yn gartrefol yn sedd uchel y wledd fedd, gwarchodwr a folir mewn cân. Enwir Eidoel, ‘gŵr oedd Eidoel gorfyreol’. Mae pob llinell yn cynnwys tair rhan, pob un â’i hodl ei hun, ac mae hynny’n ei gwneud yn un o gerddi anoddaf y llyfr.[[cite:bb-skene1,bb-skene2]]",
        []),
    "kervit-vrten": (
        "A song for Aeddan", "Kervit vrten", _K_PRAISE,
        "A short praise poem that opens with the song of Cyridwen, like the poem before it, and praises a generous chieftain called Aeddan.",
        "Cerdd fawl fer sy’n agor â chân Ceridwen, fel y gerdd o’i blaen, ac yn moli pennaeth hael o’r enw Aeddan.",
        "Its first lines are almost the same as the opening of God the Lord, and the poet again names Cuhelyn the wise, so it is thought to be by the same hand. D. Silvan Evans took it to be made for a chieftain named Aeddan.[[cite:bb-skene1,bb-skene2]]",
        "Mae ei llinellau cyntaf bron yr un fath â dechrau Deus Rên, ac mae’r bardd eto’n enwi Cuhelyn ddoeth, felly credir mai’r un llaw a’i lluniodd. Credai D. Silvan Evans mai i bennaeth o’r enw Aeddan y canwyd hi.[[cite:bb-skene1,bb-skene2]]",
        "Aeddan is ‘the lion’. His horses are splendid and hundreds respect him; he is the nation’s refuge, a broad defence ‘like a ship to the suppliant, and a port to the minstrel’. The bards, says the note to the poem, vied with one another to sing his praise. It ends with a wish for peace from this day on.[[cite:bb-skene1,bb-skene2]]",
        "Aeddan yw’r ‘llew’. Mae ei feirch yn wych a channoedd yn ei barchu; ef yw nodded y genedl, amddiffyn llydan ‘fel llong i’r ymbiliwr, a phorth i’r cerddor’. Roedd y beirdd, medd y nodyn i’r gerdd, yn cystadlu â’i gilydd i ganu ei glod. Mae’n gorffen â dymuniad am heddwch o heddiw ymlaen.[[cite:bb-skene1,bb-skene2]]",
        []),
    "kynaenad-keluit": (
        "A skilful song", "Kynaenad keluit", ("a poem of the soul and the body", "cerdd am yr enaid a’r corff"),
        "The soul speaks to the body it is leaving: what good were your riches before the close and silent grave?",
        "Mae’r enaid yn siarad â’r corff y mae’n ei adael: pa les oedd dy olud cyn y bedd cyfyng a mud?",
        "It opens in praise of the Trinity: if there were one language all around the sun, and every creature had thrice three hundred tongues, they could not tell the power of the Trinity. Then the soul turns on the body and asks what it gave of its wealth before the close and silent pit.[[cite:bb-skene1]]",
        "Mae’n agor drwy foli’r Drindod: pe bai un iaith o amgylch yr haul i gyd, a phe bai gan bob creadur dri thrichant tafod, ni allent draethu nerth y Drindod. Yna mae’r enaid yn troi at y corff ac yn gofyn beth a roddodd o’i gyfoeth cyn y pwll cyfyng a mud.[[cite:bb-skene1]]",
        "The body did not keep Friday, did not say the paternoster at matins or vespers, did not honour relics, altars or churches, and did not listen to the bards. ‘Woe is me that I went with thee,’ the soul says at the end. Skene’s edition reads this poem and the two after it as one dialogue of the soul and the body.[[cite:bb-skene1,bb-skene2]]",
        "Ni chadwodd y corff y Gwener, ni ddywedodd y pader ar y plygain na’r gosber, ni pharchodd greiriau, allorau nac eglwysi, ac ni wrandawodd ar y beirdd. ‘Gwae fi,’ medd yr enaid ar y diwedd, ‘i mi fynd gyda thi.’ Mae argraffiad Skene yn darllen y gerdd hon a’r ddwy sy’n ei dilyn fel un ymddiddan rhwng yr enaid a’r corff.[[cite:bb-skene1,bb-skene2]]",
        []),
    "eneid-kid-im-guneit": (
        "My soul, since I was made", "Eneid kid im guneit", ("a poem of the soul", "cerdd am yr enaid"),
        "A short, strange poem in which the speaker remembers being fire, dust, wind, mist on a mountain and blossom on the trees.",
        "Cerdd fer, ryfedd lle mae’r llefarydd yn cofio bod yn dân, yn llwch, yn wynt, yn niwl ar fynydd ac yn flodau ar y coed.",
        "The speaker says he was blessed with seven faculties and set among seven created things: ‘I was gleaming fire when I was caused to exist; I was dust of the earth’, then a high wind, a mist on a mountain, and the blossoms of trees on the face of the earth.[[cite:bb-skene1]]",
        "Mae’r llefarydd yn dweud iddo gael ei fendithio â saith cynneddf a’i osod ymhlith saith creadur: bu’n dân llachar pan roddwyd bod iddo, yn bridd y ddaear, yn wynt uchel, yn niwl ar fynydd ac yn flodau coed ar wyneb y ddaear.[[cite:bb-skene1]]",
        "The note in Skene’s edition sets it beside two poems of the Book of Taliesin, Cad Goddeu and The Song of the Great World, where Taliesin too tells of the things he has been. The poem ends by coming back to its first line.[[cite:bb-skene2]]",
        "Mae’r nodyn yn argraffiad Skene yn ei gosod wrth ochr dwy gerdd o Lyfr Taliesin, Cad Goddeu a Chanu y Byd Mawr, lle mae Taliesin yntau’n sôn am y pethau y bu. Mae’r gerdd yn gorffen drwy ddod yn ôl at ei llinell gyntaf.[[cite:bb-skene2]]",
        []),
    "nac-im-adneirun": (
        "Let us not reproach", "Nac im adneirun", ("a poem of Judgement Day", "cerdd am Ddydd y Farn"),
        "A vision of Judgement Day, when the dead rise from their graves and three hosts are brought before Jesus.",
        "Gweledigaeth o Ddydd y Farn, pan gyfyd y meirw o’u beddau a dygir tri llu gerbron Iesu.",
        "‘Let us not reproach one another, but rather save each other,’ it begins, for a meeting after parting is certain, and the rising from the grave after a long rest. God will send fire, lightning and thunder upon the unholy.[[cite:bb-skene1]]",
        "Mae’n dechrau drwy ddweud na ddylem edliw i’n gilydd ond achub ein gilydd, oherwydd mae cyfarfod ar ôl ymwahanu yn sicr, a chodi o’r bedd ar ôl hir orwedd. Bydd Duw yn anfon tân, mellt a tharanau ar yr annuwiol.[[cite:bb-skene1]]",
        "Three hosts come before Jesus: a pure host like the angels, a mixed host like the people of a country, and a third, unbaptized, which goes to the side of the devils. The blessed go to a land of flowers and dew, where singers tune their songs and the apostles dwell.[[cite:bb-skene1]]",
        "Daw tri llu gerbron Iesu: llu gwirion, gwynion fel yr angylion, llu brith fel brodorion gwlad, a’r trydydd llu, heb ei fedyddio, sy’n mynd at ochr y diafoliaid. Â’r gwynfydedig i le mae meillion a gwlith ar dir tirion, lle mae cerddorion yn cyweirio’u caneuon a’r apostolion yn trigo.[[cite:bb-skene1]]",
        []),
    "moli-duw": (
        "Praise God at the beginning and the end", "Moli Duw yn nechrau a diwedd", _K_REL,
        "A poem of old age and the grave, with a verse on the start of summer: ploughs in the furrow, oxen in the yoke, green the sea.",
        "Cerdd am henaint a’r bedd, gyda phennill am ddechrau’r haf: erydr yn y rhych, ychen dan yr iau, glas y môr.",
        "The poet praises God and Mary and asks for mercy before he goes ‘to the earth to my fresh grave, in the dark without a candle’. He thinks of old age: the ear, the sight and the teeth will not come back, and the skin of the fingers will wrinkle.[[cite:bb-skene1]]",
        "Mae’r bardd yn moli Duw a Mair ac yn gofyn am drugaredd cyn mynd i’r ddaear i’w fedd ir, ‘yn tywyll heb gannwyll’. Mae’n meddwl am henaint: ni ddaw’r glust, y golwg na’r dannedd yn ôl, ac fe grycha croen y bysedd.[[cite:bb-skene1]]",
        "Then comes a verse on the beginning of summer, ‘a most pleasant season, tuneful the birds’, with cuckoos singing on the branches. The poem ends with a host of saints and a prayer that the poet may not be sad before the throne of Christ. A later collection gave it to Gruffudd ab yr Ynad Coch, but the Black Book is older than his day.[[cite:bb-skene1,bb-skene2]]",
        "Yna daw pennill am ddechrau’r haf, ‘Kintevin keinhaw amsser’, gyda’r adar yn canu a’r cogau ar frig y coed. Mae’r gerdd yn gorffen â llu o saint a gweddi na fydd y bardd yn drist gerbron gorsedd Crist. Rhoddodd casgliad diweddarach hi i Ruffudd ab yr Ynad Coch, ond mae’r Llyfr Du yn hŷn na’i oes ef.[[cite:bb-skene1,bb-skene2]]",
        []),
    "gogoneddog-arglwydd": (
        "Glorious Lord, hail to you", "Gogoneddog Arglwydd, henffych well", _K_HYMN,
        "All creation blesses God: church and chancel, plain and precipice, darkness and light, birds and bees, fish in the flowing water.",
        "Mae’r greadigaeth i gyd yn bendithio Duw: eglwys a changell, gwastad a diffwys, tywyllwch a goleuni, adar a gwenyn, pysgod yn y dŵr.",
        "‘Hail, glorious Lord! May church and chancel bless Thee!’ Line after line calls on the world to bless God: the three fountains, fine silk and sweet trees, old and young, the seven days and the stars, the air and the ether, books and letters.[[cite:bb-skene1]]",
        "‘Gogonedauc argluit, hanpich guell’, medd y llinell gyntaf. Mae llinell ar ôl llinell yn galw ar y byd i fendithio Duw: y tair ffynnon, sidan a choed pêr, hen ac ifanc, y saith niwrnod a’r sêr, yr awyr a’r ether, llyfrau a llythyrau.[[cite:bb-skene1]]",
        "Abraham, Aaron and Moses bless him too, and so do song and deed, sand and sward. The whole of creation, from the stars to the fish, joins in one hymn, and it ends as it began: ‘Hail, glorious Lord!’[[cite:bb-skene1]]",
        "Mae Abraham, Aaron a Moses yn ei fendithio hefyd, a chân a gweithred, tywod a thywarchen. Mae’r greadigaeth gyfan, o’r sêr i’r pysgod, yn ymuno mewn un emyn, ac mae’n gorffen fel y dechreuodd: ‘Gogoneddog Arglwydd, henffych well!’[[cite:bb-skene1]]",
        []),
    "ardwyreaf": (
        "I praise the Three in the Trinity", "Ardwyreaf Tri Trined", ("a hymn to the Trinity", "emyn i’r Drindod"),
        "A hymn to God who is One and Three, maker of the sun and moon, of heat and cold, and of the flame in the candle.",
        "Emyn i Dduw sy’n Un ac yn Dri, gwneuthurwr yr haul a’r lleuad, y gwres a’r oerni, a’r fflam yn y gannwyll.",
        "‘I will extol Thee, the Trinity,’ the poet begins: one God, of one essence, to be praised. A line of Latin and Hebrew names follows: Father, Son and Spirit, Lord, Adonai.[[cite:bb-skene1]]",
        "‘Arduireaue tri trined’, medd y bardd ar y dechrau: un Duw, o’r un hanfod, i’w foli. Daw llinell o enwau Lladin a Hebraeg: Tad, Mab ac Ysbryd, Arglwydd, Adonai.[[cite:bb-skene1]]",
        "Then he praises God as the maker of all: of fruit and every gushing stream, of Mars and Luna, male and female, the shallow and the deep, heat and cold, sun and moon, letters in the wax and the flame in the candle.[[cite:bb-skene1]]",
        "Yna mae’n moli Duw fel gwneuthurwr y cyfan: ffrwyth a phob ffrwd fyrlymus, Mawrth a Llun, gwryw a benyw, y bas a’r dwfn, gwres ac oerni, haul a lloer, llythyrau yn y cwyr a’r fflam yn y gannwyll.[[cite:bb-skene1]]",
        []),
    "yn-enw-domni": (
        "In the name of the Lord", "Yn enw Domni", _K_HYMN,
        "A hymn to God the defender and maker, which tells of Christ’s five wounds and the redemption that came from the cross.",
        "Emyn i Dduw’r amddiffynnwr a’r gwneuthurwr, sy’n sôn am bum archoll Crist a’r prynedigaeth a ddaeth o’r groes.",
        "‘In the name of the Lord, mine to adore, whose praise is great.’ God defends us, made us and will deliver us; he is the Triune King. The poet asks to be made free against the Day of Doom and received into Paradise.[[cite:bb-skene1]]",
        "‘Yn enw Domni, meu y voli, maur y uolaud’, medd y llinell gyntaf. Duw sy’n ein hamddiffyn, a’n gwnaeth ac a’n gwared; ef yw brenin y Drindod. Mae’r bardd yn gofyn am gael ei ryddhau erbyn Dydd y Farn a’i dderbyn i Baradwys.[[cite:bb-skene1]]",
        "God took flesh to save mankind: ‘Man would have been lost, had He not ransomed him.’ From the bloody cross came redemption to the whole world, and Christ, the mighty shepherd, never fails.[[cite:bb-skene1]]",
        "Cymerodd Duw gnawd i achub dyn: byddai dyn ar goll oni bai iddo’i brynu. O’r groes waedlyd daeth gwaredigaeth i’r byd i gyd, ac ni phalla Crist, y bugail cadarn.[[cite:bb-skene1]]",
        []),
    "brenhin-guirthvin": (
        "There is a gracious king", "Brenhin guirthvin", ("a long religious poem", "cerdd grefyddol hir"),
        "A long poem that runs from the Day of Judgement to Job and Eve, and a mother and son in flight who are saved by a ploughman’s word.",
        "Cerdd hir sy’n mynd o Ddydd y Farn at Job ac Efa, a mam a mab ar ffo a achubir gan air aradwr.",
        "The poet praises the gracious King and thinks of Judgement Day, when all shall rise from their graves in their prime and come in one host to the top of one hill. He prays to make a song of praise before his tongue falls silent, and remembers patient Job.[[cite:bb-skene1]]",
        "Mae’r bardd yn moli’r Brenin grasol ac yn meddwl am Ddydd y Farn, pan gyfyd pawb o’u beddau ar eu gorau a dod yn un llu i ben un bryn. Mae’n gweddïo am gael llunio cân o fawl cyn i’w dafod dewi, ac yn cofio Job amyneddgar.[[cite:bb-skene1]]",
        "Then comes Eve, and a story of a mother and her son in flight, who pass a ploughman at work. When their pursuers, ‘a race of the disposition of Cain’, ask him whether he has seen a woman and a son, he answers that he saw them when he harrowed the land where they now see the reaping, and the pursuers turn away. It ends with Mary’s prayer and the Holy Spirit guarding them.[[cite:bb-skene1]]",
        "Yna daw Efa, a stori am fam a’i mab ar ffo, sy’n mynd heibio i aradwr wrth ei waith. Pan ofyn eu herlidwyr, o ‘blant Cain’, a welodd ef wraig a mab gyda hi, mae’n ateb iddo eu gweld pan oedd yn llyfnu’r tir lle maen nhw’n awr yn gweld y medi, ac mae’r erlidwyr yn troi’n ôl. Mae’n gorffen ag eiriolaeth Mair a’r Ysbryd Glân yn eu gwarchod.[[cite:bb-skene1]]",
        []),
    "dinas-maon": (
        "The fortress of the host", "Dinas Maon", ("a short poem of the old kings", "cerdd fer am yr hen frenhinoedd"),
        "A short poem on the fortress of Maon, with a refrain: ‘What the sun will dry,’ one hero after another ‘will moisten.’",
        "Cerdd fer am Ddinas Maon, gyda chytgan: ‘A sych haul,’ medd y bardd, ac arwr ar ôl arwr a’i gwlych.",
        "Each verse praises Dinas Maon, ‘the security of the country’, where kings were hewn down in the stubborn fight, and ends with the same words: what the sun will dry, Edar will moisten, then Mervin, then Nynaw, and last of all Maelgwn.[[cite:bb-skene1]]",
        "Mae pob pennill yn moli Dinas Maon, ‘gwlad adaf, amddiffyn Duw amdanaf’, lle torrwyd brenhinoedd i lawr yn y frwydr ystyfnig, ac yn gorffen â’r un geiriau: ‘Asich heul, agulich Edar’, yna Mervin, yna Nynaw, ac yn olaf Maelgwn.[[cite:bb-skene1,bb-skene2]]",
        "Maon means ‘people’, so the name is ‘the city of the people’, or of the host. The last verse also tells of a grey steed, and of the fort of the brave that will defend the poet.[[cite:bb-skene1,bb-skene2]]",
        "Ystyr maon yw ‘pobl’, felly ‘dinas y bobl’, neu’r llu, yw’r enw. Mae’r pennill olaf hefyd yn sôn am farch llwyd, ac am gaer y dewr a fydd yn amddiffyn y bardd.[[cite:bb-skene1,bb-skene2]]",
        []),
    "duw-yn-cymorth": (
        "God our help: a song to Hywel", "Duw yn cymorth", _K_PRAISE,
        "A praise poem to Hywel son of Goronwy, a lord of the early 1100s, which names the lands of Wales one after another.",
        "Cerdd fawl i Hywel ap Goronwy, arglwydd ar ddechrau’r 1100au, sy’n enwi tiroedd Cymru y naill ar ôl y llall.",
        "Skene’s note says the poem is addressed to Hywel, son of Goronwy and grandson of Edwin. The poet names him in the fourth line, ‘vab goronvy’, and calls him a dragon of fierce might and the best of lords.[[cite:bb-skene2]]",
        "Mae nodyn Skene yn dweud bod y gerdd wedi’i chyfeirio at Hywel, mab Goronwy ac ŵyr Edwin. Mae’r bardd yn ei enwi yn y bedwaredd linell, ‘vab goronvy’, ac yn ei alw’n ‘dreic angerdaul’, y gorau o arglwyddi.[[cite:bb-skene2]]",
        "Then come the lands of Wales, name after name: Brycheiniog, Erging, Gwent and the land of Morgan, Dyffryn Mynwy, Gŵyr, Ceredigion, Meirionnydd, Eifionydd and Ardudwy, Rhos and Rhufoniog, Tegeingl, Edeirnion and Iâl, Dyffryn Clwyd and Nant Conwy, Powys and Cyfeiliog, Dyffryn Hafren, Ceri, Elfael, Buellt and Maelienydd.[[cite:bb-skene2]]",
        "Yna daw tiroedd Cymru, enw ar ôl enw: Brycheiniog, Erging, Gwent a gwlad Morgan, Dyffryn Mynwy, Gŵyr, Ceredigion, Meirionnydd, Eifionydd ac Ardudwy, Rhos a Rhufoniog, Tegeingl, Edeirnion ac Iâl, Dyffryn Clwyd a Nant Conwy, Powys a Chyfeiliog, Dyffryn Hafren, Ceri, Elfael, Buellt a Maelienydd.[[cite:bb-skene2]]",
        []),
    "asswynaf": (
        "I call on God’s protection", "Asswynaf nawdd Duw", _K_CYN,
        "A poem by Cynddelw Brydydd Mawr in which the poet calls again and again for protection, and bids the court be silent for the bard.",
        "Cerdd gan Gynddelw Brydydd Mawr lle mae’r bardd yn galw dro ar ôl tro am nawdd, ac yn gofyn i’r llys dewi i’r bardd.",
        "Skene’s note names the poet as Cynddelw, who lived when the Black Book was made. Almost every verse begins ‘Assuinaf’, ‘I call upon’, and asks for nawdd, protection: first God’s, then that of a generous lord of Deheubarth, ‘the sure gate of the singers’.[[cite:bb-skene2]]",
        "Mae nodyn Skene yn enwi’r bardd fel Cynddelw, a oedd yn fyw pan wnaed y Llyfr Du. Mae bron pob pennill yn dechrau ag ‘Assuinaf’ ac yn gofyn am nawdd: yn gyntaf nawdd Duw, yna nawdd arglwydd hael o Ddeheubarth, ‘diheuborth cerddorion’.[[cite:bb-skene2]]",
        "The poet calls for silence in the court, ‘Gostec beirt’, so that the bard may be heard, and sings of mead from golden horns at the lord’s feast and of the hawks of the kings of Britain. He ends where he began, with the protection of God.[[cite:bb-skene2]]",
        "Mae’r bardd yn galw am osteg yn y llys, ‘Gostec beirt’, er mwyn i’r bardd gael ei glywed, ac yn canu am fedd o gyrn aur yng ngwledd yr arglwydd ac am weilch teyrnedd Prydain. Mae’n gorffen lle dechreuodd, â nawdd Duw.[[cite:bb-skene2]]",
        ["cynddelw"]),
    "tra-vom-kyd-keredd": (
        "While we go together", "Tra vom kyd keredd", ("a short religious poem", "cerdd grefyddol fer"),
        "A short poem on faith and penance: while we live among excess and pride, let our work be perfect.",
        "Cerdd fer am ffydd a phenyd: tra byddwn yn byw ymhlith gormodedd a balchder, bydded ein gwaith yn berffaith.",
        "‘As long as we sojourn among excess and pride, let our work be perfect,’ it begins. The poet asks for deliverance through faith, religion and belief, and through great penance done every day.[[cite:bb-skene1]]",
        "‘Tra vom kyd keredd’, medd y dechrau: tra byddwn yn rhodio ymhlith gormodedd a balchder, bydded ein gwaith yn berffaith. Mae’r bardd yn gofyn am ymwared drwy ffydd, crefydd a chred, a thrwy benyd mawr bob dydd.[[cite:bb-skene1]]",
        "At the end the poet speaks to his own soul, which asks him what his end will be, and whether the grave will be his portion. The whole poem is eight lines long in the manuscript.[[cite:bb-skene1]]",
        "Ar y diwedd mae’r bardd yn siarad â’i enaid ei hun, sy’n gofyn iddo beth fydd ei ddiwedd, ac ai’r bedd fydd ei ran. Wyth llinell yn unig yw’r gerdd gyfan yn y llawysgrif.[[cite:bb-skene1]]",
        []),
    "du-dy-farch": (
        "Black is your horse: the first song of Ysgolan", "Du dy farch, du dy gapan", ("a dialogue poem", "cerdd ymddiddan"),
        "A strange dialogue: a man all in black, Ysgolan the scholar, tells of his penance, a whole year on the pole of a weir at Bangor.",
        "Ymddiddan rhyfedd: mae gŵr mewn du i gyd, Ysgolan yr ysgolhaig, yn sôn am ei benyd, blwyddyn gron ar bolyn cored ym Mangor.",
        "‘Black thy horse, black thy cope, black thy head, black thyself: yes, black! art thou Yscolan?’ ‘I am Yscolan the scholar,’ he answers, and confesses that he burned a church, killed the cattle of a school and caused a book to be drowned.[[cite:bb-skene1]]",
        "‘Du dy farch, du dy gapan, du dy ben, du dy hunan: ie, du, ai ti Ysgolan?’ ‘Mi Ysgolan ysgolhaig,’ medd yntau, ac mae’n cyfaddef iddo losgi eglwys, lladd gwartheg ysgol a pheri boddi llyfr.[[cite:bb-skene1]]",
        "His penance was a full year at Bangor on the pole of a weir, among the sea-worms. ‘If I knew what I now know,’ he ends, ‘what I did I should never have done.’ The note in Skene’s edition says that the man who questions Ysgolan is never named.[[cite:bb-skene1,bb-skene2]]",
        "Ei benyd oedd blwyddyn gron ym Mangor ar bolyn cored, ymhlith pryfed y môr. ‘Pe gwyddwn yr hyn a wn yn awr,’ medd ar y diwedd, ‘ni wnawn byth yr hyn a wneuthum.’ Mae’r nodyn yn argraffiad Skene yn dweud nad enwir byth y gŵr sy’n holi Ysgolan.[[cite:bb-skene1,bb-skene2]]",
        []),
    "cyntaf-gair": (
        "The first word I say: the second song of Ysgolan", "Cyntaf gair a ddywedaf", ("a morning prayer", "gweddi fore"),
        "A morning prayer before a journey: ‘May the Cross of Christ be as a garment around me.’ The traveller saddles the bay horse for Rome.",
        "Gweddi fore cyn taith: bydded Croes Crist yn wisg amdanaf. Mae’r teithiwr yn cyfrwyo’r march gwinau tua Rhufain.",
        "‘The first word that I will utter in the morning when I get up: may the Cross of Christ be as a vesture around me.’ The speaker means to go to sea, lets the raven lift its wing, and asks God’s help on the road to Rome, with Saint Ffraid’s blessing on the journey.[[cite:bb-skene1]]",
        "Y gair cyntaf a ddywed y llefarydd yn y bore pan gyfyd yw gweddi am i Groes Crist fod yn wisg amdano. Mae’n bwriadu mynd ar y môr, yn gadael i’r gigfran godi ei hadain, ac yn gofyn cymorth Duw ar y ffordd i Rufain, gyda bendith Sant Ffraid ar y daith.[[cite:bb-skene1]]",
        "Halfway through he asks the priests and bishops what is best for the soul, and they answer: the Paternoster, the holy bread and the Creed, food for the hungry and clothes for the naked. It follows Ysgolan’s song in the book, and Skene’s edition thought them by the same hand, as some of their words are alike.[[cite:bb-skene1,bb-skene2]]",
        "Hanner ffordd drwyddi mae’n gofyn i’r offeiriaid a’r esgobion beth sydd orau i’r enaid, a’u hateb yw: y Pader, yr afrlladen sanctaidd a’r Credo, bwyd i’r newynog a dillad i’r noeth. Mae’n dilyn cân Ysgolan yn y llyfr, a chredai argraffiad Skene mai’r un llaw a’u lluniodd, gan fod rhai o’u geiriau’n debyg.[[cite:bb-skene1,bb-skene2]]",
        []),
    "gwledig-ar-bennic": (
        "To the supreme Lord", "Gvledic ar bennic", _K_CYN,
        "A prayer by Cynddelw Brydydd Mawr to God the supreme Lord, which in other copies ends his deathbed song.",
        "Gweddi gan Gynddelw Brydydd Mawr i Dduw’r Gwledig arbennig, sydd mewn copïau eraill yn diweddu ei farwysgafn.",
        "Skene’s note says the poem is by Cynddelw, and that in the Myvyrian Archaiology it forms the end of his Marwysgafn, his deathbed song. It opens ‘Gvledic ar bennic’ and calls on God as owner, great ruler, prophet and judge.[[cite:bb-skene2]]",
        "Mae nodyn Skene yn dweud mai Cynddelw a’i canodd, ac mai hi yw diwedd ei Farwysgafn yn y Myvyrian Archaiology. Mae’n agor â ‘Gvledic ar bennic’ ac yn galw ar Dduw fel perchennog, meidrad mawr, proffwyd a barnwr.[[cite:bb-skene2]]",
        "In the second half the poet speaks of his own life and his song. He asks God not to cast him out of his fair land, and prays for freedom for his soul.[[cite:bb-skene2]]",
        "Yn yr ail hanner mae’r bardd yn sôn am ei fywyd a’i gân ei hun. Mae’n gofyn i Dduw beidio â’i fwrw o’i wlad firain, ac yn gweddïo am ryddid i’w enaid.[[cite:bb-skene2]]",
        ["cynddelw"]),
    "bendith-y-wenwas": (
        "A blessing on the fair young man", "Bendith y Wenwas", _K_REL,
        "A poem on the wonders of God’s making: the sun that shines like a lamp above the deep, and the sea that ebbs and swells.",
        "Cerdd am ryfeddodau gwaith Duw: yr haul sy’n disgleirio fel lamp uwch y dyfnder, a’r môr sy’n treio ac yn llanw.",
        "It opens with a blessing and praises the Son of Mary. If every poet on earth, on the sea and among the stars were a bard, says the poet, they could not tell the power and bounty of the Creator.[[cite:bb-skene1]]",
        "Mae’n agor â bendith ac yn moli Mab Mair. Pe bai pob prydydd ar y ddaear, ar y môr ac ymhlith y sêr yn fardd, medd y bardd, ni allent draethu nerth a haelioni’r Creawdwr.[[cite:bb-skene1]]",
        "God made the light and the sun, a thousand times greater than the moon, and the third wonder is the sea: how it ebbs, how it swells, how it goes and how it comes. The poem ends at Easter, when Christ came from Uffern and set its prisoners free.[[cite:bb-skene1]]",
        "Gwnaeth Duw y goleuni a’r haul, fil o weithiau’n fwy na’r lleuad, a’r trydydd rhyfeddod yw’r môr: sut y mae’n treio, sut y mae’n chwyddo, sut y mae’n mynd a sut y mae’n dod. Mae’r gerdd yn gorffen adeg y Pasg, pan ddaeth Crist o Uffern a rhyddhau ei charcharorion.[[cite:bb-skene1]]",
        []),
    "canu-gwallawg": (
        "The song of Gwallawg", "Canu Gwallawg", ("a poem of the Old North", "cerdd yr Hen Ogledd"),
        "A curse on the tree that put out the eye of Gwallawg son of Lleenawg, a hero of the North.",
        "Melltith ar y pren a dynnodd lygad Gwallawg fab Lleenawg, un o arwyr y Gogledd.",
        "On a fine night the shout of a host is heard. Then four verses curse the tree, the black tree, the white tree and the green tree, that put out the eye of Gwallawg son of Lleenawg, ‘the ruler’, ‘the chief of armies’, ‘the sovereign’.[[cite:bb-skene1]]",
        "Ar noson deg clywir bloedd llu. Yna mae pedwar pennill yn melltithio’r pren, y pren du, y pren gwyn a’r pren gwyrdd a dynnodd lygad Gwallawg fab Lleenawg, y llywiawdwr, pennaeth y lluoedd, yr unben.[[cite:bb-skene1]]",
        "Skene’s note says the poem was given to Llywarch Hen and that Gwallawg was a hero of the North. Two poems in the Book of Taliesin also praise Gwallawg. Two more verses, written in the margin, name Gwallawg again and Meurig.[[cite:bb-skene1,bb-skene2]]",
        "Mae nodyn Skene yn dweud i’r gerdd gael ei rhoi i Lywarch Hen ac mai un o arwyr y Gogledd oedd Gwallawg. Mae dwy gerdd yn Llyfr Taliesin hefyd yn moli Gwallawg. Mae dau bennill arall, a ysgrifennwyd ar ymyl y ddalen, yn enwi Gwallawg eto a Meurig.[[cite:bb-skene1,bb-skene2]]",
        ["llywarch-hen"]),
    "kyd-karhwine-morva": (
        "Though I love the strand", "Kyd karhwine morva", ("a lament", "marwnad"),  # feelings-ok (quotation)
        "A lament by the sea: ‘Though I love the strand, I hate the sea,’ for the wave that covered the stone of Camwr.",
        "Galar wrth y môr: er caru’r morfa, mae’r bardd yn casáu’r môr, am y don a orchuddiodd garreg Camwr.",
        "The verses begin ‘Though I love the strand’, and go on ‘I hate the sea’, then ‘I hate the wave’. The wave has done violence; the brave and generous were a shelter to the bards of the world, and the fame of Heilyn will last to the day of judgement.[[cite:bb-skene1]]",
        "Mae’r penillion yn dechrau ‘Kyd karhwine morva’, ac yn mynd ymlaen ‘cassaue mor’, yna ‘cassaaue ton’. Gwnaeth y don drais; roedd y dewr a’r hael yn gysgod i feirdd y byd, a bydd clod Heilyn yn para hyd ddydd y farn.[[cite:bb-skene1]]",
        "The poem also names Cyhaig, Pebrwr and Mechydd. D. Silvan Evans found it the hardest poem in the book, and Skene linked Mechydd with the son of Llywarch Hen who is named in other poems.[[cite:bb-skene2]]",
        "Mae’r gerdd hefyd yn enwi Cyhaig, Pebrwr a Mechydd. Barnai D. Silvan Evans mai hon oedd cerdd anoddaf y llyfr, a chysylltodd Skene Fechydd â mab Llywarch Hen a enwir mewn cerddi eraill.[[cite:bb-skene2]]",
        ["llywarch-hen"]),
}

FIGS = {}
TEXTS = []
PAGES = {}

_NOTE_EN = ("The Welsh is printed as W. F. Skene printed it from the manuscript in 1868, in the old spelling of the scribe. "
            "The English beside it is the translation made for Skene by D. Silvan Evans of Llanymawddwy. It keeps close to the "
            "words, and in the hardest lines it can only guess, so scholars today read some lines differently. J. Gwenogvryn "
            "Evans printed the whole manuscript again, letter by letter, in 1906.[[cite:bb-skene2,bb-evans]]")
_NOTE_CY = ("Mae’r Gymraeg wedi’i hargraffu fel yr argraffodd W. F. Skene hi o’r llawysgrif yn 1868, yn hen orgraff y copïydd. "
            "Y Saesneg wrth ei hochr yw’r cyfieithiad a wnaed i Skene gan D. Silvan Evans o Lanymawddwy. Mae’n cadw’n agos at y "
            "geiriau, ac yn y llinellau anoddaf ni all ond dyfalu, felly mae ysgolheigion heddiw’n darllen rhai llinellau’n wahanol. "
            "Argraffodd J. Gwenogvryn Evans y llawysgrif gyfan eto, lythyren wrth lythyren, yn 1906.[[cite:bb-skene2,bb-evans]]")
_NOTE_W_EN = ("The Welsh is printed as W. F. Skene printed it from the manuscript in 1868, in the old spelling of the scribe. "
              "Skene printed this poem in Welsh only and gave it no English, because it lay outside the poems his book set out to "
              "study, so on this page the Welsh stands alone, with our short guide above it. J. Gwenogvryn Evans printed the whole "
              "manuscript again, letter by letter, in 1906.[[cite:bb-skene2,bb-evans]]")
_NOTE_W_CY = ("Mae’r Gymraeg wedi’i hargraffu fel yr argraffodd W. F. Skene hi o’r llawysgrif yn 1868, yn hen orgraff y copïydd. "
              "Argraffodd Skene y gerdd hon yn Gymraeg yn unig, heb Saesneg, am ei bod y tu allan i’r cerddi yr oedd ei lyfr yn eu "
              "hastudio, felly ar y dudalen hon mae’r Gymraeg ar ei phen ei hun, gyda’n canllaw byr uwch ei phen. Argraffodd J. "
              "Gwenogvryn Evans y llawysgrif gyfan eto, lythyren wrth lythyren, yn 1906.[[cite:bb-skene2,bb-evans]]")

_LINKS = [("book-black.html", "The Black Book of Carmarthen", "Llyfr Du Caerfyrddin"),
          ("texts.html#poems-black", "Every poem of the Black Book", "Pob cerdd yn y Llyfr Du")]
_MORE_LINKS = {
    "eneid-kid-im-guneit": [("text-canu-y-byd-mawr.html", "The song of the great world", "Canu y Byd Mawr")],
    "kynaenad-keluit": [("text-eneid-kid-im-guneit.html", "My soul, since I was made", "Eneid kid im guneit")],
    "kervit-vrten": [("text-deus-ren.html", "God the Lord", "Deus Rên")],
    "deus-ren": [("text-kervit-vrten.html", "A song for Aeddan", "Kervit vrten")],
    "du-dy-farch": [("text-cyntaf-gair.html", "The first word I say", "Cyntaf gair a ddywedaf")],
    "cyntaf-gair": [("text-du-dy-farch.html", "Black is your horse", "Du dy farch, du dy gapan")],
    "canu-gwallawg": [("text-cadau-gwallawg.html", "The battles of Gwallawg", "Cadau Gwallawg"),
                      ("person-llywarch-hen.html", "Llywarch Hen", "Llywarch Hen")],
    "kyd-karhwine-morva": [("person-llywarch-hen.html", "Llywarch Hen", "Llywarch Hen")],
    "asswynaf": [("person-cynddelw.html", "Cynddelw Brydydd Mawr", "Cynddelw Brydydd Mawr"),
                 ("text-gwledig-ar-bennic.html", "To the supreme Lord", "Gvledic ar bennic")],
    "gwledig-ar-bennic": [("person-cynddelw.html", "Cynddelw Brydydd Mawr", "Cynddelw Brydydd Mawr"),
                          ("text-asswynaf.html", "I call on God’s protection", "Asswynaf nawdd Duw")],
}

for _id, (_en, _cy, (_ken, _kcy), _sen, _scy, _a_en, _a_cy, _b_en, _b_cy, _people) in _P.items():
    _num, _w, _t = FULL[_id]
    _where = _WHERE if _t else _WHERE_W
    FIGS[f"bb-{_id}"] = full((_en, _cy), _w, _t,
                             (f"Black Book of Carmarthen {_num}. " + _where[0], f"Llyfr Du Caerfyrddin {_num}. " + _where[1]), _SK2)
    TEXTS.append(dict(id=_id, en=_en, cy=_cy, date="Written down about 1250", dateCy="Ysgrifennwyd tua 1250", era="medieval",
                      sumEn=_sen, sumCy=_scy,
                      kept=("The Black Book of Carmarthen (Peniarth 1), National Library of Wales",
                            "Llyfr Du Caerfyrddin (Peniarth 1), Llyfrgell Genedlaethol Cymru"),
                      pic="g:trea-black-book"))
    PAGES[_id] = dict(pEn=[
        f"|| Book | the Black Book of Carmarthen, poem {_num}",
        f"|| Kind | {_ken}",
        f"|| Length | {len(_w)} lines in Welsh",
        "## Who it was for", _G[_id][0],
        "## What it says", _a_en, _b_en, _G[_id][2],
        f"!! bb-{_id}",
        "## The text on this page",
        _NOTE_EN if _t else _NOTE_W_EN,
    ], pCy=[
        f"|| Llyfr | Llyfr Du Caerfyrddin, cerdd {_num}",
        f"|| Math | {_kcy}",
        f"|| Hyd | {len(_w)} o linellau yn Gymraeg",
        "## I bwy y canwyd hi", _G[_id][1],
        "## Beth mae’n ei ddweud", _a_cy, _b_cy, _G[_id][3],
        f"!! bb-{_id}",
        "## Y testun ar y dudalen hon",
        _NOTE_CY if _t else _NOTE_W_CY,
    ], people=_people, links=_LINKS + _MORE_LINKS.get(_id, []))

_SKENE = (P, "W. F. Skene (ed.), translations by D. Silvan Evans and Robert Williams", "The Four Ancient Books of Wales",
          "two volumes, Edmonston and Douglas, Edinburgh, 1868",
          "The Welsh text of the Black Book of Carmarthen with an English translation and notes. The text these pages print.",
          "Testun Cymraeg Llyfr Du Caerfyrddin gyda chyfieithiad Saesneg a nodiadau. Y testun a argreffir ar y tudalennau hyn.", _SK1)
_EVANS = (P, "J. Gwenogvryn Evans (ed.)", "The Black Book of Carmarthen", "Pwllheli, 1906",
          "The manuscript printed letter by letter.", "Y llawysgrif wedi’i hargraffu lythyren wrth lythyren.", _EV)
_JARMAN = (B, "A. O. H. Jarman (ed.)", "Llyfr Du Caerfyrddin", "University of Wales Press, Cardiff, 1982",
           "The whole book edited in Welsh, with notes on every poem.", "Y llyfr cyfan wedi’i olygu yn Gymraeg, gyda nodiadau ar bob cerdd.")
_CBT = (B, "Nerys Ann Jones and Ann Parry Owen (eds.)", "Gwaith Cynddelw Brydydd Mawr", "two volumes, University of Wales Press, Cardiff, 1991–95",
        "All of Cynddelw’s poems, edited, in the series Cyfres Beirdd y Tywysogion.", "Holl gerddi Cynddelw wedi’u golygu, yng Nghyfres Beirdd y Tywysogion.")

REFS = {f"text-{_id}": dict(dwb=(["cynddelw"] if _id in ("asswynaf", "gwledig-ar-bennic") else []),
                            items=[_SKENE, _EVANS, _CBT if _id in ("asswynaf", "gwledig-ar-bennic") else _JARMAN])
        for _id in _P}
