"""The Carol at Caerwys and the Woman Who Wrote It, a ten-minute long read (story-the-carol-at-caerwys.html,
/en/long-reads/the-carol-at-caerwys, /cy/erthyglau/carol-caerwys). 14 December 2026, from Ifan's own draft of 12 December
(/mnt/project-files/review-fixes/carol-caerwys-draft.md) with the changes agreed that day.

Read for this page (no Wikipedia): Journal of the Welsh Folk-Song Society, vol. II, part 2 (1919), Editor's Notes p. 65 and
items 77-78, pp. 127-129 (opened and read from the scan on canugwerin.com); Cathryn A. Charnell-White, 'Wales 1660-1800',
in Women's Poetry from Ireland, Scotland, and Wales 1400-1800 (Cambridge, 2026), p. 640, Jane Ellis and poem 25 (open
access, read); Trefor M. Owen, Welsh Folk Customs (1959), pp. 28-33, as given by Amgueddfa Cymru on People's Collection
Wales (read: William Payne's words, the hour, Mrs Thrale, the plygain today); Nation.Cymru, 'Letter from
Llanrhaeadr-ym-Mochnant', 3 February 2024 (read: Penybontfawr plygain, the 1986 stamp); Sain record SAIN 29 (read); Union
of Welsh Independents (read); Jane Ellis's 1840 book for the words of the carol (checked against a transcription).
From Ifan's own source key, not opened here (the sites turned away this session's requests): E. Wyn James on Ruth Herbert
Lewis (Cardiff University), RCAHMW 'At the Cock's Crow', the Owen and Saer record notes (plygain.org), the Library of
Congress on acoustic recording, UK Parliament on the Poor Law, Cusworth's thesis.
House rules (EDITORIAL.md): voice "I" with no feelings and no visits; the two Janes kept apart (Jane Williams of the
Holywell workhouse, Jane Ellis of Mold); Mostyn's memory in indirect speech; 1840 is the date of the edition that
survives, not of the carol.
"""
_B, _W = "b", "w"  # same as refs.B, W (no import: refs imports this module)

_JOURNAL = "https://canugwerin.com/wp-content/uploads/2022/09/Cylchgrawn-Cymdeithas-Alawon-Gwerin-Cymru-2.pdf"
_JAMES = "https://www.cardiff.ac.uk/special-collections/subject-guides/welsh-ballads/ruth-herbert-lewis"
_CAMB = "https://www.cambridge.org/core/books/womens-poetry-from-ireland-scotland-and-wales-14001800-an-anthology/wales-16601800/8B3E8CA11FEFF0BDF3117FF811C7AF74"
_PC = "https://www.peoplescollection.wales/content/plygain-singing-christmas-custom"
_RCAHMW = "https://rcahmw.gov.uk/at-the-cocks-crow-y-plygain-an-early-morning-christmas-service-in-wales/"
_SAER = "https://plygain.org/index_htm_files/Trefor%20Owen%20Roy%20Saer.pdf#page=2"
_NATION = "https://nation.cymru/feature/letter-from-llanrhaeadr-ym-mochnant"
_SAIN = "https://sainwales.com/products/ar-fore-dydd-nadolig"

_K = "lr-carol-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("journal", "Journal of the Welsh Folk-Song Society, 1919, pp. 127–129", "Cylchgrawn Cymdeithas Alawon Gwerin Cymru, 1919, tt. 127–129",
         "Journal of the Welsh Folk-Song Society, vol. II, part 2 (1919), nos. 77 and 78, pp. 127–129 (large file, about 55 MB)",
         "Welsh Folk-Song Society, 1919", "Cymdeithas Alawon Gwerin Cymru, 1919",
         "No. 77, ‘O deued pob Cristion’, a variant of no. 76: recorded by Mrs Herbert Lewis, ‘sung into the phonograph by Mr. Jones, Croeswian, Caerwys (Flintshire), September, 1910. Several Caerwys people remember their fathers singing this carol.’ The note shows the old singers’ habit of dividing the lines into short phrases and prolonging the end note of each, giving the effect of syncopation. No. 78, ‘Roedd yn y wlad honno’, the minor variant of the two tunes before it, also collected by Mrs Herbert Lewis, ‘sung into the phonograph by an old weaver, Mr. Henry Williams, The Factory, Rhydyrarian, Llansannan (Denbighshire)’.",
         "Rhif 77, ‘O deued pob Cristion’, amrywiad ar rif 76: recordiwyd gan Mrs Herbert Lewis, wedi’i ‘chanu i’r ffonograff gan Mr. Jones, Croeswian, Caerwys (Sir y Fflint), Medi 1910’, ac roedd sawl un yng Nghaerwys yn cofio’u tadau’n ei chanu. Mae’r nodyn yn dangos arfer yr hen gantorion o rannu’r llinellau’n gymalau byr a dal nodyn olaf pob un, gan roi naws trawsacen. Rhif 78, ‘Roedd yn y wlad honno’, amrywiad lleddf ar y ddwy dôn o’i blaen, a gasglwyd hefyd gan Mrs Herbert Lewis, wedi’i chanu i’r ffonograff gan hen wehydd, Mr Henry Williams, The Factory, Rhydyrarian, Llansannan (Sir Ddinbych).",
         _JOURNAL + "#page=141"),
    _src("editor", "Journal of the Welsh Folk-Song Society, 1919, p. 65", "Cylchgrawn Cymdeithas Alawon Gwerin Cymru, 1919, t. 65",
         "Editor’s Notes, Journal of the Welsh Folk-Song Society, vol. II, part 2 (1919), p. 65 (large file, about 55 MB)",
         "Welsh Folk-Song Society, 1919", "Cymdeithas Alawon Gwerin Cymru, 1919",
         "Difficulties connected with the War had delayed the next instalment of tunes, so this was a double number; it held 60 new Welsh tunes and 7 non-Welsh melodies for comparison; Flint was represented by one. The Society held back new finds until other forms were obtained for comparison, hoping that such study would lead to a better understanding of how Welsh folk song had grown.",
         "Roedd anawsterau’r Rhyfel wedi oedi’r rhan nesaf o alawon, felly rhifyn dwbl oedd hwn; roedd ynddo 60 o alawon Cymreig newydd a 7 alaw o’r tu allan i Gymru i’w cymharu; un oedd o Sir y Fflint. Daliai’r Gymdeithas ddarganfyddiadau newydd yn ôl nes cael ffurfiau eraill i’w cymharu, gan obeithio y byddai astudiaeth o’r fath yn dangos sut y tyfodd canu gwerin Cymru.",
         _JOURNAL + "#page=79"),
    _src("james", "E. Wyn James, Ruth Herbert Lewis", "E. Wyn James, Ruth Herbert Lewis",
         "An ‘English’ Lady among the Welsh Folk: Ruth Herbert Lewis and the Welsh Folk-Song Society (2004; expanded web text)",
         "E. Wyn James, Cardiff University Special Collections (in my own words)", "E. Wyn James, Casgliadau Arbennig Prifysgol Caerdydd (yn fy ngeiriau fy hun)",
         "The recording at Croeswïan in September 1910 and Mostyn’s memory of it; Ruth Caine’s marriage to John Herbert Lewis of Penucha in 1897; Mary Davies and the Society’s phonograph; the pony Seren; Jane Williams of the Holywell workhouse and her five songs in the book of 1914; Morfydd Owen’s accompaniments and ‘Angau’; the 1921 hymn book, the 1928 Oxford Book of Carols, and the finding of Jane Ellis’s book of 1840, in which Robert Jones’s verse joins lines from her first two verses.",
         "Y recordio yng Nghroeswïan ym Medi 1910 ac atgof Mostyn ohono; priodas Ruth Caine â John Herbert Lewis o Benucha yn 1897; Mary Davies a ffonograff y Gymdeithas; y ferlen Seren; Jane Williams o dloty Treffynnon a’i phum cân yn llyfr 1914; cyfeiliannau Morfydd Owen ac ‘Angau’; llyfr emynau 1921, yr Oxford Book of Carols yn 1928, a darganfod llyfr Jane Ellis o 1840, lle mae pennill Robert Jones yn uno llinellau o’i dau bennill cyntaf hi.",
         _JAMES),
    _src("payne", "RCAHMW, At the Cock’s Crow: Y Plygain", "CBHC, At the Cock’s Crow: Y Plygain",
         "At the Cock’s Crow: Y Plygain – an Early Morning Christmas Service in Wales (17 December 2021)",
         "Ywain Tomos, Royal Commission on the Ancient and Historical Monuments of Wales", "Ywain Tomos, Comisiwn Brenhinol Henebion Cymru",
         "William Payne’s memories, written down in 1895, of the plygain at St Mary’s, Dolgellau, in the 1830s: the clogs in the streets, the tin chandeliers and the holly, Siôn Robert and his wife, and breakfast at the Skinner’s Arms or the Swan.",
         "Atgofion William Payne, a gofnodwyd yn 1895, am y plygain yn eglwys y Santes Fair, Dolgellau, yn y 1830au: y clocsiau yn y strydoedd, y canwyllbrennau tun a’r celyn, Siôn Robert a’i wraig, a brecwast yn y Skinner’s Arms neu’r Swan.",
         _RCAHMW),
    _src("owen", "Trefor M. Owen, Welsh Folk Customs, pp. 28–33", "Trefor M. Owen, Welsh Folk Customs, tt. 28–33",
         "‘Plygain’ Singing – A Christmas Custom, adapted from Trefor M. Owen, Welsh Folk Customs (Cardiff, 1959), pp. 28–33",
         "Amgueddfa Cymru – Museum Wales, on People’s Collection Wales", "Amgueddfa Cymru, ar Gasgliad y Werin Cymru",
         "The hour of the plygain varied between 3 a.m. and 6 a.m., the latter becoming more common; Mrs Thrale’s journal of 1774 on the people of Dyffryn Clwyd, who kindled their lights at two in the morning and sang and danced to the harp until the plygain; William Payne’s words on Dolgellau (the church crammed, Shon Robert and his wife singing alternately without a pitch pipe, the crowds silent, then solos, duets, trios and choruses, the hum of delight, and the end between eight and nine); the tradition strongest between Mallwyd, Llanerfyl, Cefn-y-blodwel and Llangynog, where eight to fourteen parties sing twenty to thirty carols, all different, since it is a point of honour not to offer a carol already heard that evening.",
         "Amrywiai awr y plygain rhwng 3 a 6 y bore, a’r olaf yn fwy cyffredin gydag amser; dyddlyfr Mrs Thrale yn 1774 am bobl Dyffryn Clwyd, a gyneuai eu goleuadau am ddau o’r gloch y bore a chanu a dawnsio i’r delyn hyd y plygain; geiriau William Payne am Ddolgellau (yr eglwys dan ei sang, Siôn Robert a’i wraig yn canu bob yn ail heb bibell draw, y dorf yn ddistaw, yna unawdau, deuawdau, triawdau a chorawdau, y su o foddhad, a’r diwedd rhwng wyth a naw); y traddodiad ar ei gryfaf rhwng Mallwyd, Llanerfyl, Cefn-y-blodwel a Llangynog, lle mae wyth i bedwar ar ddeg o bartïon yn canu ugain i ddeg ar hugain o garolau, i gyd yn wahanol, gan ei bod yn bwynt anrhydedd beidio â chynnig carol a glywyd eisoes y noson honno.",
         _PC),
    _src("saer", "Owen and Saer, The Plygain Service (record notes)", "Owen a Saer, Gwasanaeth y Plygain (nodiadau record)",
         "Trefor M. Owen, ‘The Plygain Service’, and D. Roy Saer, ‘The Christmas Carol Singing Tradition in the Tanat Valley’ (1977 record notes)",
         "Welsh Folk Museum, 1977", "Amgueddfa Werin Cymru, 1977",
         "The plygain service and its carols, some running from the Creation to the Day of Judgement; the Welsh Folk Museum’s recordings in the Tanat Valley from Christmas 1964, where it was a point of honour never to sing a carol twice in an evening and some singers followed a party from one plygain to the next to learn a carol.",
         "Gwasanaeth y plygain a’i garolau, rhai’n rhedeg o’r Creu hyd Ddydd y Farn; recordiadau Amgueddfa Werin Cymru yn Nyffryn Tanad o Nadolig 1964, lle’r oedd yn bwynt anrhydedd peidio byth â chanu carol ddwywaith mewn noson ac y dilynai rhai cantorion barti o un plygain i’r llall i ddysgu carol.",
         _SAER),
    _src("nation", "Nation.Cymru, Letter from Llanrhaeadr-ym-Mochnant", "Nation.Cymru, Letter from Llanrhaeadr-ym-Mochnant",
         "Letter from Llanrhaeadr-ym-Mochnant (3 February 2024)", "Nation.Cymru, online", "Nation.Cymru, ar-lein",
         "A plygain at St Thomas’s, Penybontfawr: a short prayer, a reading and a congregational carol, then half a dozen parties singing in turn, almost all unaccompanied, many of the carols written for the plygain and unique to the area; the custom has spread beyond the Tanat Valley, even to Coventry; the 1986 Royal Mail stamp of the Tanat Valley plygain.",
         "Plygain yn eglwys Sant Tomos, Pen-y-bont-fawr: gweddi fer, darlleniad a charol i’r gynulleidfa, yna hanner dwsin o bartïon yn canu yn eu tro, bron y cyfan yn ddigyfeiliant, llawer o’r carolau wedi’u llunio i’r plygain ac yn perthyn i’r ardal yn unig; mae’r arfer wedi lledu y tu hwnt i Ddyffryn Tanad, hyd yn oed i Coventry; stamp y Post Brenhinol yn 1986 o blygain Dyffryn Tanad.",
         _NATION),
    _src("loc", "Library of Congress, Making Records in the Acoustical Era", "Llyfrgell y Gyngres, Making Records in the Acoustical Era",
         "Making Records in the Acoustical Era (June 2011)", "Mark Hartsell, Library of Congress", "Mark Hartsell, Llyfrgell y Gyngres",
         "How the acoustic recording machine worked: the sound gathered by a horn set a thin diaphragm vibrating, and a stylus fixed to it cut a groove in the soft wax of a turning cylinder; on playback a stylus followed the groove and set a diaphragm vibrating again.",
         "Sut y gweithiai’r peiriant recordio acwstig: gyrrai’r sain a gasglai’r corn ddisg denau i grynu, a thorrai nodwydd arni rych yng nghŵyr meddal silindr a droai; wrth chwarae’n ôl dilynai nodwydd y rhych a gyrru disg i grynu eto.",
         "https://www.loc.gov/loc/lcib/1106/records.html"),
    _src("society", "Welsh Folk-Song Society, History", "Cymdeithas Alawon Gwerin Cymru, Hanes",
         "History of the Society", "Welsh Folk-Song Society, online", "Cymdeithas Alawon Gwerin Cymru, ar-lein",
         "The Society was founded in 1906, one of the national movements of its time; its Journal was first published in 1909; it has published nearly 600 traditional songs, almost all in Cymraeg, and keeps a close link with the National Eisteddfod.",
         "Sefydlwyd y Gymdeithas yn 1906, un o fudiadau cenedlaethol ei chyfnod; cyhoeddwyd ei Chylchgrawn gyntaf yn 1909; mae wedi cyhoeddi bron 600 o ganeuon traddodiadol, bron y cyfan yn Gymraeg, ac mae ganddi gysylltiad agos â’r Eisteddfod Genedlaethol.",
         "https://canugwerin.com/en/history/"),
    _src("poorlaw", "UK Parliament, Poor Law reform", "Senedd y DU, Diwygio Deddf y Tlodion",
         "Poor Law reform", "UK Parliament, Living Heritage", "Senedd y DU, Living Heritage",
         "Under the Poor Law Amendment Act of 1834, relief for people who could not keep themselves was given in the workhouse.",
         "Dan Ddeddf Diwygio Deddf y Tlodion 1834 rhoddid cymorth i bobl na allent eu cynnal eu hunain yn y tloty.",
         "https://www.parliament.uk/about/living-heritage/transformingsociety/livinglearning/19thcentury/overview/poorlaw/"),
    _src("cusworth", "Cusworth, Towards a Digital Land of Song, pp. 105–106, 121–122", "Cusworth, Towards a Digital Land of Song, tt. 105–106, 121–122",
         "Towards a Digital Land of Song (PhD thesis, 2015), pp. 105–106 and 121–122", "A. D. J. Cusworth, The Open University", "A. D. J. Cusworth, Y Brifysgol Agored",
         "Ruth Herbert Lewis’s Folk-Songs Collected in Flintshire and the Vale of Clwyd (1914): twelve songs, the accompaniments by Morfydd Owen, and the singers who gave them, Jane Williams of Holywell among them.",
         "Folk-Songs Collected in Flintshire and the Vale of Clwyd (1914) gan Ruth Herbert Lewis: deuddeg cân, y cyfeiliannau gan Morfydd Owen, a’r cantorion a’u rhoddodd, Jane Williams o Dreffynnon yn eu plith.",
         "https://oro.open.ac.uk/61278/1/13834681.pdf#page=105"),
    _src("uwi", "Union of Welsh Independents, About Us", "Undeb yr Annibynwyr Cymraeg, Amdanom",
         "About Us", "Union of Welsh Independents, online", "Undeb yr Annibynwyr Cymraeg, ar-lein",
         "The Union of Welsh Independents is a union of churches in a voluntary relationship with each other, about 370 of them, most working through Cymraeg.",
         "Undeb o eglwysi mewn perthynas wirfoddol â’i gilydd yw Undeb yr Annibynwyr Cymraeg, tua 370 ohonynt, y rhan fwyaf yn gweithio drwy’r Gymraeg.",
         "https://www.annibynwyr.org/en/page/about-us"),
    _src("camb", "Charnell-White, Wales 1660–1800, p. 640", "Charnell-White, Wales 1660–1800, t. 640",
         "‘Wales 1660–1800’, in Women’s Poetry from Ireland, Scotland, and Wales 1400–1800: An Anthology, pp. 561–682 (Jane Ellis, p. 640, poem 25)",
         "Cathryn A. Charnell-White, Cambridge University Press, 2026 (open access)", "Cathryn A. Charnell-White, Gwasg Prifysgol Caergrawnt, 2026 (mynediad agored)",
         "Jane Ellis (1779–c. 1841) spent her youth in Bala and her mature years in Mold, closely connected with the Methodists there; her collection of hymns, carols and elegies, the first single-authored collection of poetry published by a Welsh woman, first came out in 1827 and went through three editions; only the third, of 1840, survives, with fifty-one poems; her editor Rhiannon Ifans has shown that she wrote the ‘anonymous’ carol ‘O deued pob Cristion’; her elegies include the victims of a mining disaster in Mold in 1837; poem 25 is a mother’s prayer after losing a child.",
         "Treuliodd Jane Ellis (1779–tua 1841) ei hieuenctid yn y Bala a’i blynyddoedd aeddfed yn yr Wyddgrug, yn agos at y Methodistiaid yno; ei chasgliad o hymnau, carolau a marwnadau, y casgliad cyntaf o farddoniaeth gan un awdur i’w gyhoeddi gan Gymraes, a ddaeth allan gyntaf yn 1827 ac aeth drwy dri argraffiad; dim ond y trydydd, o 1840, sydd wedi goroesi, ag un gerdd ar ddeg a deugain; dangosodd ei golygydd Rhiannon Ifans mai hi a ysgrifennodd y garol ‘ddienw’ ‘O deued pob Cristion’; mae ei marwnadau’n cynnwys rhai a gollwyd mewn trychineb pwll glo yn yr Wyddgrug yn 1837; gweddi mam wedi colli plentyn yw cerdd 25.",
         _CAMB),
    _src("ellis", "Jane Ellis, Casgliad o Hymnau, Carolau, a Marwnadau (1840)", "Jane Ellis, Casgliad o Hymnau, Carolau, a Marwnadau (1840)",
         "Casgliad o Hymnau, Carolau, a Marwnadau, third edition (Mold, 1840): the carol ‘O deued pob Cristion’",
         "Jane Ellis, Mold, 1840", "Jane Ellis, yr Wyddgrug, 1840",
         "The carol in six verses: every Christian called to Bethlehem to sing from the heart, the little Son on Mary’s knee; Herod and the mothers of the babes; the widow’s son raised from his bier and given back to his mother; and, in the fifth verse, the cry ‘It is finished’, the debt paid and ‘our bills crossed through by Christ’.",
         "Y garol mewn chwe phennill: galw pob Cristion i Fethlem i gydganu o galon, y Mab bychan ar liniau Mair; Herod a mamau’r babanod; mab y wraig weddw wedi’i godi o’r elor a’i roi’n ôl i’w fam; ac, yn y pumed pennill, y waedd ‘Gorffennwyd!’, y ddyled wedi’i thalu ‘a’n biliau ni a groeswyd gan Grist’.",
         None, "cy"),
    _src("sain", "Sain, Ar Fore Dydd Nadolig (SAIN 29, 1972)", "Sain, Ar Fore Dydd Nadolig (SAIN 29, 1972)",
         "Cantorion Cynwrig, Ar Fore Dydd Nadolig, 7-inch EP, SAIN 29 (1972)", "Sain", "Sain",
         "Side A opens with ‘Roedd yn y wlad honno’ and side B closes with ‘O deued pob Cristion’, both arranged by Caradog Roberts.",
         "Mae ochr A yn agor ag ‘Roedd yn y wlad honno’ ac ochr B yn cloi ag ‘O deued pob Cristion’, y ddwy wedi’u trefnu gan Caradog Roberts.",
         _SAIN),
])

TITLE = "The Carol at Caerwys and the Woman Who Wrote It"
TITLE_CY = "Carol Caerwys a’r Wraig a Ysgrifennodd y Geiriau"

_DWB_MO = "[[cite:pm-mowe-dwb]]"   # Dictionary of Welsh Biography, Morfydd Llwyn Owen (src/person_long_modern_c.py)


def c(*k):
    return "[[cite:" + ",".join(_K + x for x in k) + "]]"


P_EN = [
    "In September 1910, Robert Jones sang a Christmas carol at his cottage at Croeswïan, near Caerwys in Flintshire. On the table in front of him stood a little machine with a cylinder of wax and an aluminium horn. Ruth Herbert Lewis had brought it from her home at Penucha. She asked him to keep his nose clear of the horn." + c("journal", "james"),
    "Her son Mostyn later recalled the great moment when they were to hear Robert Jones sing his carol back to them. The machine, he remembered, spoke first: there, as clear as could be, was Robert Jones promising to keep his nose out of it." + c("james"),
    "Then came the carol, ‘O deued pob Cristion’. Let every Christian come." + c("journal", "ellis"),
    "There were people in Caerwys who could remember their fathers singing it. Robert sang a single verse. When the music went into print nine years later, there was room beneath it for the singer’s surname, the name of the woman who had recorded him, the place, the month and the year. One name was missing. Who had written the words?" + c("journal", "james"),
    "This page follows that verse from Caerwys. It leads into a church before daylight on Christmas morning, up into the hills of Denbighshire and back to a little book printed in Mold." + c("james", "payne"),
    "## Christmas Before Daylight",
    "William Payne could tell you how the plygain began at Dolgellau in the 1830s. You heard the clatter of clogs in the streets as the people hurried to the parish church. Everyone wanted a good seat. Inside St Mary’s, great tin chandeliers hung from the roof, the candles set about with holly." + c("payne"),
    "The plygain was the early service on Christmas morning. Its hour varied from place to place, anywhere from three to six in the morning, and six became the usual hour as time went on. In Dolgellau, by the time the singing began, the body of the church, the aisles and the gallery were full." + c("owen", "payne"),
    "Down to the front of the gallery came Siôn Robert, the shoemaker, and his wife. Neither of them needed a pitch pipe to give them the note. They took it in turns to sing, carrying the congregation with them through the long carol of the visit of the wise men, the flight into Egypt and the cruelty of Herod. Payne, setting it all down in 1895, remembered how still the church was while the two of them sang." + c("owen", "payne"),
    "Once the prayers were over, the singing began again: one voice, then two together, then three, then whole parties. There was a sound Payne remembered in the pauses, a hum of delight running through the congregation when something had been particularly well sung." + c("owen"),
    "Between eight and nine o’clock, with hunger telling on the singers, the plygain came to an end and the bells rang out. Then there was the question of breakfast. In Dolgellau the rival claims of the Skinner’s Arms and the Swan had to be considered. Robert Williams kept the first and Evan Jones the second." + c("owen", "payne"),
    "The old carols of the Cymry gave a singer plenty to do between the lighting of the candles and breakfast. A man or woman setting out with the shepherds for Bethlehem might take the company all the way to the Crucifixion and the Resurrection. There were carols which began at the Creation and went on to the Day of Judgement." + c("saer"),
    "There was good reason to know more than one. In the Tanat Valley, where the plygain was still going strong when the Welsh Folk Museum began recording there at Christmas 1964, it was a point of honour never to sing a carol twice in an evening. If another family got in first with yours, you had to have one in reserve. Some singers would follow a party from one plygain to the next to learn a carol they particularly fancied." + c("saer", "owen"),
    "The plygain is still sung. Trefor M. Owen of the Welsh Folk Museum found it at its strongest in the Cymraeg-speaking hills between Mallwyd, Llanerfyl, Llangynog and Cefn-y-blodwel. There the service is in the hands of the carol singers for almost two hours. No programme is drawn up and no one announces the singers: eight to fourteen parties come forward quietly, each in its turn, and twenty or thirty carols are heard, every one of them in Cymraeg and every one different." + c("owen") + " In 1986 the Royal Mail put the Tanat Valley plygain on one of its Christmas stamps. Early in 2024 a writer from Llanrhaeadr-ym-Mochnant described a plygain at St Thomas’s Church, Penybontfawr, in the same valley: a short prayer, a reading and a carol for everyone, and then half a dozen parties singing one after another, almost all without accompaniment, many of them carols made for the plygain and found nowhere else. The custom has spread beyond the valley, as far as Coventry." + c("nation"),
    "!! holy-pennant-melangell",
    "In the Vale of Clwyd the night before Christmas had long had its own music. Hester Thrale, touring Wales in 1774, wrote in her journal that the people of the Vale lit their lights at two in the morning and sang and danced to the harp until the plygain." + c("owen"),
    "By the time Robert Jones sang into the little horn at Caerwys, there was a way of sending the sound of one of those voices a good deal further than the church door." + c("journal", "loc"),
    "## A Pony Called Seren",
    "Ruth Caine grew up in Liverpool and London. In 1897 she married John Herbert Lewis of Penucha, the son of a Mostyn family, and learnt Cymraeg. Among the visitors to Penucha was the singer Mary Davies. On one of her visits she brought a machine that solved a problem for Ruth." + c("james"),
    "The work of gathering the old songs had a long history in Wales. Down in the Vale of Neath, Maria Jane Williams of Aberpergwm had gathered the airs of Gwent and Glamorgan and brought them out in a book in 1844. What Mary Davies and her friends wanted was to have people at work on the songs all over Wales." + c("james", "society"),
    "At the National Eisteddfod at Caernarfon in 1906 a meeting resolved to form Cymdeithas Alawon Gwerin Cymru, the Welsh Folk-Song Society. The first general meeting followed at the Llangollen Eisteddfod in September 1908. That same year Sir William Preece, the Society’s first president, gave it an Edison phonograph. Mary brought it to Penucha." + c("james", "society"),
    "Ruth wanted to collect the songs herself. How was she to take down an air if she could neither write the notes on the five lines of a musical stave nor set them down in the doh, ray, me of the tonic sol-fa?" + c("james"),
    "The singer could do it for her. As the voice travelled down the horn it set a thin disc vibrating. A fine point fixed to the disc cut a groove in the soft wax as the cylinder turned. To play the song back, a point followed the groove and set a disc vibrating again. Out of the horn came the voice." + c("loc"),
    "By the end of the summer of 1910 Ruth had bought a machine of her own. She tried it out on her children. Then she heard that Robert Jones, husband of Lucy, who did the washing for the family, knew an old carol. That was how the phonograph came to be on the table at Croeswïan." + c("journal", "james"),
    "Soon Ruth was out on the roads of north Wales in a little cart drawn by her pony, Seren, the Welsh word for a star. The children often went too. At Trefnant one day the singer was late, the snow came down thick and the question was how long a mother could keep the children waiting for a song. On that occasion the children won." + c("james"),
    "## The Songs Jane Williams Knew",
    "One of the richest stores of music in Flintshire was in the workhouse at Holywell. It was the home of Jane Williams, a woman of nearly ninety. The workhouse gave shelter under the Poor Law to people who could no longer keep themselves. Jane had brought a good part of the music of her family with her." + c("james", "poorlaw"),
    "Her mother and grandmother had taught her songs. Others she had picked up at fairs and markets, from sailors, from travellers and from the men and women who sang ballads. Ruth’s daughter Kitty remembered how quickly Jane got used to the phonograph." + c("james"),
    "There was tea on these visits, and snuff, the powdered tobacco Jane took through her nose. She recommended it to Ruth. If Ruth would only take to snuff, Jane told her, she too could have a voice and eyesight as good as hers." + c("james"),
    "Jane sang in Cymraeg and in English. She gave Ruth both the English songs that went into her first book, among them ‘Lovely Nancy’, which opens with a storm coming on. Of the twelve songs in the book, five came from Jane." + c("james", "cusworth"),
    "At the other end of the work was a young composer from south Wales, Morfydd Llwyn Owen, born at Treforest in 1891. She helped to turn the sounds on the cylinders into notes on the page and wrote the music for the piano to go with the voices. Ruth had strong views about how much the pianist ought to be allowed to do. She liked to hear the singer alone." + _DWB_MO + c("james", "cusworth"),
    "One song in particular, ‘Angau’, Death, gives us the measure of the two women. Morfydd had written the accompaniment as she wanted it. Ruth wanted something easier to play. Both went into the book, one after the other. In a letter to a friend on 20 December 1915 Morfydd picked out that first setting of ‘Angau’ as the one in which she had been allowed her way." + c("james"),
    "The book came out in September 1914. Its dedication put two women side by side: Mary Davies, who had brought the phonograph to Penucha, and Jane Williams of Holywell, who had shown Ruth how much singing there was to be found within easy reach of her own front door." + c("james", "cusworth"),
    "On 8 January 1915 Ruth wrote to the editor of the Society’s journal, John Lloyd Williams. Nine hundred copies were already in circulation. She had news of Jane too. Jane was delighted to be ‘mewn print’, in print." + c("james"),
    "The carol from Caerwys had yet to appear in print." + c("journal", "cusworth"),
    "## Two Carols on One Page",
    "In 1913 Ruth took her phonograph into the hills to Llansannan. At a place called The Factory, in Rhydyrarian, an old weaver named Henry Williams sang her a carol about the shepherds keeping watch over their flocks by night. The carol takes its name from its opening words, ‘Roedd yn y wlad honno’. In English we would begin, ‘In that country there were shepherds’." + c("journal", "james"),
    "When the Society brought out its double number in 1919 the editor explained how the war had held up the work. There were sixty new Welsh tunes in the number. Flintshire was down for just one." + c("editor"),
    "The editor had a reason of his own for keeping a new find by him for a while. He liked to wait until other versions of the same air came in, so that they could be printed together and compared. He hoped that, set side by side, they would one day show how the folk songs of Wales had grown." + c("editor"),
    "Open the book and the two men are scarcely a hand’s breadth apart. The last notes of the carol from Caerwys run across the top of a page. A little way below them the weaver of Llansannan begins. The two men had sung different words to branches of the same tune, and the editor printed them as variants of one another, with the carol that comes just before them. Henry’s was in the minor key." + c("journal"),
    "One little word in Robert’s carol shows how he sang it. He asks us to sing ‘o galon’, from the heart. You could say the ‘o’ in the time it takes to draw breath. Robert fits two quick notes to it, steps down again on ‘ga’ and then gives the last syllable of ‘galon’ twice as long as the first." + c("journal"),
    "The editor knew that way of singing well and wrote about it beside the music. The old singers would divide a line into short phrases, then hold on to the last note of each. The voice pulled against the beat, giving the tune a lift of its own. Here on the page was something of Robert Jones himself." + c("journal"),
    "In 1921 both carols went into the new hymn book of the Welsh Independents, whose congregations had freely joined together in a union. Caradog Roberts had set the tunes in harmony. Robert’s verse had been recast and a second verse supplied." + c("james", "uwi"),
    "In 1928 the two airs crossed over into English together. The carol from Caerwys went under the name ‘Poverty’. If you know the Christmas carol that begins ‘All poor men and humble’, you know the air that Robert Jones sang into the horn. The English words were the work of Katherine Emily Roberts." + c("james"),
    "## The Woman Who Wrote the Carol",
    "In the mid-1990s a Welsh scholar, E. Wyn James, came across a book of seventy-two pages printed in Mold in 1840. It was a collection of hymns, carols and elegies, verses in memory of the dead. In it, seventy years before Ruth set out with her phonograph, were the words Robert Jones had sung. There were six verses." + c("james", "camb"),
    "The woman who wrote them was Jane Ellis. Born in 1779, she spent her early years in Bala and made her home in Mold, where she was closely bound up with the Methodists. The first edition of her book came out in 1827. It was the first collection of poetry by a single author to be published by a Welsh woman. It went to three editions, and the third, the one printed in Mold in 1840 and the only one that survives, contains fifty-one poems. Her modern editor, Rhiannon Ifans, has shown that the much-loved carol, long sung with no author’s name to it, was her work." + c("camb"),
    "She wrote about the people of her own town. When men lost their lives in a mining disaster at Mold in 1837, she made a poem in their memory. In another poem a mother who has lost a child asks for the strength to go on bringing up the children who are still with her." + c("camb"),
    "There are mothers all through her Christmas carol. First there is Mary with the little boy on her knee. Then come the mothers of Bethlehem, their hearts broken by Herod. In the third verse a widow’s son is being carried out for burial. Christ raises the young man and gives him back to his mother." + c("ellis"),
    "By the fifth verse Jane has come to a reckoning of the debt Christ has paid. She puts it in words familiar to anyone who has ever owed money. The bills have been crossed through." + c("ellis"),
    "It is worth going back now to that one verse at Caerwys. Robert begins with Jane’s invitation to every Christian to come and sing. He takes the lines about the child on Mary’s knee a little later than Jane does. Then, into the space of a single verse, he brings Herod out of her second. Jane’s book gives us the whole carol. Robert gives us the way it was sung in Caerwys." + c("journal", "james", "ellis"),
    "-> story-welsh-christmas-customs.html | Torches, toffee and carols: the old Welsh Christmas Eve",
    "-> story-eisteddfod.html | The Eisteddfod",
    "-> story-male-voice-choirs.html#the-tonic-sol-fa | The Tonic Sol-fa",
    "-> person-maria-jane-williams.html | Maria Jane Williams",
    "-> person-morfydd-owen.html | Morfydd Llwyn Owen",
    "In 1972, Cantorion Cynwrig sang both carols on a seven-inch record for Sain. Henry’s tune opens the first side. Turn it over and the last carol is ‘O deued pob Cristion’. The two tunes that shared a page shared a record too, and there at the close is Jane Ellis of Mold, inviting us all to sing from the heart." + c("sain", "journal", "camb"),
]

P_CY = [
    "Ym mis Medi 1910 canodd Robert Jones garol Nadolig yn ei fwthyn yng Nghroeswïan, ger Caerwys yn Sir y Fflint. Ar y bwrdd o’i flaen safai peiriant bach â silindr o gŵyr a chorn alwminiwm. Ruth Herbert Lewis a’i dygodd yno o’i chartref ym Mhenucha. Gofynnodd iddo gadw’i drwyn yn glir o’r corn." + c("journal", "james"),
    "Cofiai ei mab Mostyn yn ddiweddarach am yr eiliad fawr pan oeddent i glywed Robert Jones yn canu ei garol yn ôl iddynt. Y peiriant a siaradodd gyntaf, meddai: dyna lle’r oedd Robert Jones, mor glir â chloch, yn addo cadw’i drwyn allan ohono." + c("james"),
    "Yna daeth y garol, ‘O deued pob Cristion’." + c("journal", "ellis"),
    "Roedd pobl yng Nghaerwys a gofiai eu tadau’n ei chanu. Un pennill a ganodd Robert. Pan aeth y gerddoriaeth i brint naw mlynedd yn ddiweddarach, roedd lle oddi tani i gyfenw’r canwr, enw’r wraig a’i recordiodd, y lle, y mis a’r flwyddyn. Roedd un enw ar goll. Pwy a ysgrifennodd y geiriau?" + c("journal", "james"),
    "Mae’r dudalen hon yn dilyn y pennill hwnnw o Gaerwys. Mae’n arwain i eglwys cyn toriad gwawr ar fore Nadolig, i fyny i fryniau Sir Ddinbych ac yn ôl at lyfr bach a argraffwyd yn yr Wyddgrug." + c("james", "payne"),
    "## Nadolig Cyn Toriad Gwawr",
    "Gallai William Payne adrodd sut y dechreuai’r plygain yn Nolgellau yn y 1830au. Clywid clindarddach clocsiau yn y strydoedd wrth i’r bobl frysio i eglwys y plwyf. Roedd pawb am gael sedd dda. Yn eglwys y Santes Fair crogai canwyllbrennau tun mawr o’r to, a’r canhwyllau wedi’u hamgylchynu â chelyn." + c("payne"),
    "Y plygain oedd y gwasanaeth cynnar ar fore Nadolig. Amrywiai’r awr o le i le, rywbryd rhwng tri a chwech y bore, a chwech a ddaeth yn arferol gydag amser. Yn Nolgellau, erbyn i’r canu ddechrau, roedd corff yr eglwys, yr eiliau a’r oriel yn llawn." + c("owen", "payne"),
    "I lawr i flaen yr oriel daeth Siôn Robert, y crydd, a’i wraig. Nid oedd angen pibell draw ar yr un o’r ddau i roi’r nodyn iddynt. Canent bob yn ail, gan gario’r gynulleidfa gyda hwy drwy’r garol hir am ymweliad y doethion, y ffoi i’r Aifft a chreulondeb Herod. Cofiai Payne, wrth gofnodi’r cyfan yn 1895, mor ddistaw oedd yr eglwys tra canai’r ddau." + c("owen", "payne"),
    "Wedi’r gweddïau dechreuodd y canu eto: un llais, yna dau gyda’i gilydd, yna tri, yna partïon cyfan. Cofiai Payne sŵn arbennig yn y seibiau, su o foddhad yn rhedeg drwy’r gynulleidfa pan genid rhywbeth yn arbennig o dda." + c("owen"),
    "Rhwng wyth a naw o’r gloch, a newyn yn dechrau gafael yn y cantorion, daeth y plygain i ben a chanodd y clychau. Yna roedd cwestiwn brecwast. Yn Nolgellau roedd rhaid pwyso a mesur rhwng y Skinner’s Arms a’r Swan. Robert Williams a gadwai’r cyntaf ac Evan Jones yr ail." + c("owen", "payne"),
    "Rhoddai hen garolau’r Cymry ddigon o waith i ganwr rhwng cynnau’r canhwyllau a brecwast. Gallai gŵr neu wraig a gychwynnai gyda’r bugeiliaid am Fethlem fynd â’r cwmni bob cam hyd y Croeshoeliad a’r Atgyfodiad. Roedd carolau a ddechreuai yn y Creu ac a âi ymlaen hyd Ddydd y Farn." + c("saer"),
    "Roedd rheswm da dros wybod mwy nag un. Yn Nyffryn Tanad, lle’r oedd y plygain yn dal yn gryf pan ddechreuodd Amgueddfa Werin Cymru recordio yno adeg Nadolig 1964, roedd yn bwynt anrhydedd peidio byth â chanu carol ddwywaith mewn noson. Os âi teulu arall o’ch blaen â’ch carol chi, roedd rhaid cael un wrth gefn. Dilynai rhai cantorion barti o un plygain i’r llall i ddysgu carol a oedd wedi mynd â’u bryd." + c("saer", "owen"),
    "Mae’r plygain yn cael ei ganu o hyd. Cafodd Trefor M. Owen o Amgueddfa Werin Cymru ef ar ei gryfaf yn y bryniau Cymraeg rhwng Mallwyd, Llanerfyl, Llangynog a Chefn-y-blodwel. Yno mae’r gwasanaeth yn nwylo’r cantorion carolau am bron i ddwy awr. Nid oes rhaglen na neb yn cyhoeddi’r cantorion: daw wyth i bedwar ar ddeg o bartïon ymlaen yn dawel, bob un yn ei dro, a chlywir ugain neu ddeg ar hugain o garolau, pob un yn Gymraeg a phob un yn wahanol." + c("owen") + " Yn 1986 rhoddodd y Post Brenhinol blygain Dyffryn Tanad ar un o’i stampiau Nadolig. Yn gynnar yn 2024 disgrifiodd awdur o Lanrhaeadr-ym-Mochnant blygain yn eglwys Sant Tomos, Pen-y-bont-fawr, yn yr un dyffryn: gweddi fer, darlleniad a charol i bawb, ac yna hanner dwsin o bartïon yn canu un ar ôl y llall, bron y cyfan yn ddigyfeiliant, llawer ohonynt yn garolau a luniwyd i’r plygain ac nas ceir yn unman arall. Mae’r arfer wedi lledu y tu hwnt i’r dyffryn, cyn belled â Coventry." + c("nation"),
    "!! holy-pennant-melangell",
    "Yn Nyffryn Clwyd roedd i’r noson cyn y Nadolig ei cherddoriaeth ei hun ers tro byd. Ysgrifennodd Hester Thrale, ar daith yng Nghymru yn 1774, yn ei dyddlyfr fod pobl y Dyffryn yn cynnau eu goleuadau am ddau o’r gloch y bore ac yn canu a dawnsio i’r delyn hyd y plygain." + c("owen"),
    "Erbyn i Robert Jones ganu i’r corn bach yng Nghaerwys, roedd ffordd o anfon sain un o’r lleisiau hynny ymhell y tu hwnt i ddrws yr eglwys." + c("journal", "loc"),
    "## Merlen o’r Enw Seren",
    "Magwyd Ruth Caine yn Lerpwl a Llundain. Yn 1897 priododd â John Herbert Lewis o Benucha, mab i deulu o Fostyn, a dysgodd Gymraeg. Ymhlith yr ymwelwyr â Phenucha roedd y gantores Mary Davies. Ar un o’i hymweliadau daeth â pheiriant a ddatrysodd broblem i Ruth." + c("james"),
    "Roedd hanes hir i’r gwaith o gasglu’r hen ganeuon yng Nghymru. I lawr yng Nglyn-nedd roedd Maria Jane Williams o Aberpergwm wedi casglu alawon Gwent a Morgannwg a’u cyhoeddi mewn llyfr yn 1844. Yr hyn a fynnai Mary Davies a’i chyfeillion oedd cael pobl wrth y gwaith ar y caneuon drwy Gymru gyfan." + c("james", "society"),
    "Yn yr Eisteddfod Genedlaethol yng Nghaernarfon yn 1906 penderfynodd cyfarfod ffurfio Cymdeithas Alawon Gwerin Cymru. Dilynodd y cyfarfod cyffredinol cyntaf yn Eisteddfod Llangollen ym Medi 1908. Yr un flwyddyn rhoddodd Syr William Preece, llywydd cyntaf y Gymdeithas, ffonograff Edison iddi. Daeth Mary ag ef i Benucha." + c("james", "society"),
    "Roedd Ruth am gasglu’r caneuon ei hun. Sut y gallai godi alaw os na allai ysgrifennu’r nodau ar bum llinell yr hen nodiant na’u gosod i lawr yn nho, re, mi y tonic sol-ffa?" + c("james"),
    "Gallai’r canwr wneud hynny drosti. Wrth i’r llais deithio i lawr y corn gyrrai ddisg denau i grynu. Torrai pwynt main ar y ddisg rych yn y cŵyr meddal wrth i’r silindr droi. I chwarae’r gân yn ôl, dilynai pwynt y rhych a gyrru disg i grynu eto. Allan o’r corn deuai’r llais." + c("loc"),
    "Erbyn diwedd haf 1910 roedd Ruth wedi prynu peiriant ei hun. Rhoddodd brawf arno ar ei phlant. Yna clywodd fod Robert Jones, gŵr Lucy a olchai i’r teulu, yn gwybod hen garol. Dyna sut y daeth y ffonograff i fod ar y bwrdd yng Nghroeswïan." + c("journal", "james"),
    "Cyn hir roedd Ruth allan ar ffyrdd gogledd Cymru mewn trol fach a dynnid gan ei merlen, Seren. Âi’r plant gyda hi’n aml. Yn Nhrefnant un diwrnod roedd y canwr yn hwyr, daeth yr eira i lawr yn drwch a’r cwestiwn oedd am ba hyd y gallai mam gadw’r plant i aros am gân. Y tro hwnnw y plant a orfu." + c("james"),
    "## Y Caneuon a Wyddai Jane Williams",
    "Roedd un o stordai cyfoethocaf cerddoriaeth Sir y Fflint yn nhloty Treffynnon. Yno roedd cartref Jane Williams, gwraig bron yn naw deg oed. Rhoddai’r tloty gysgod dan Ddeddf y Tlodion i bobl na allent mwyach eu cynnal eu hunain. Roedd Jane wedi dod â rhan dda o gerddoriaeth ei theulu gyda hi." + c("james", "poorlaw"),
    "Ei mam a’i nain a ddysgodd ganeuon iddi. Codasai eraill mewn ffeiriau a marchnadoedd, gan forwyr, gan deithwyr a chan y gwŷr a’r gwragedd a ganai faledi. Cofiai Kitty, merch Ruth, mor gyflym y daeth Jane yn gyfarwydd â’r ffonograff." + c("james"),
    "Roedd te ar yr ymweliadau hyn, a snisin, y baco mân a gymerai Jane drwy ei thrwyn. Fe’i cymeradwyodd i Ruth. Pe bai Ruth ond yn dechrau cymryd snisin, meddai Jane wrthi, gallai hithau gael llais a golwg cystal â’i rhai hi." + c("james"),
    "Canai Jane yn Gymraeg ac yn Saesneg. Rhoddodd i Ruth y ddwy gân Saesneg a aeth i’w llyfr cyntaf, yn eu plith ‘Lovely Nancy’, sy’n agor â storm yn codi. O’r deuddeg cân yn y llyfr, daeth pump gan Jane." + c("james", "cusworth"),
    "Ym mhen arall y gwaith roedd cyfansoddwraig ifanc o dde Cymru, Morfydd Llwyn Owen, a aned yn Nhrefforest yn 1891. Helpodd i droi’r seiniau ar y silindrau yn nodau ar y dudalen ac ysgrifennodd y gerddoriaeth i’r piano i fynd gyda’r lleisiau. Roedd gan Ruth farn gref ynghylch faint y dylid caniatáu i’r pianydd ei wneud. Hoffai glywed y canwr ar ei ben ei hun." + _DWB_MO + c("james", "cusworth"),
    "Mae un gân yn arbennig, ‘Angau’, yn dangos maint y ddwy wraig. Roedd Morfydd wedi ysgrifennu’r cyfeiliant fel y mynnai hi. Roedd Ruth am rywbeth haws i’w ganu ar y piano. Aeth y ddau i’r llyfr, y naill ar ôl y llall. Mewn llythyr at gyfaill ar 20 Rhagfyr 1915 dewisodd Morfydd y trefniant cyntaf hwnnw o ‘Angau’ fel yr un lle cawsai ei ffordd ei hun." + c("james"),
    "Daeth y llyfr allan ym Medi 1914. Rhoddodd ei gyflwyniad ddwy wraig ochr yn ochr: Mary Davies, a ddaeth â’r ffonograff i Benucha, a Jane Williams o Dreffynnon, a ddangosodd i Ruth faint o ganu oedd i’w gael o fewn cyrraedd hawdd i’w drws ffrynt ei hun." + c("james", "cusworth"),
    "Ar 8 Ionawr 1915 ysgrifennodd Ruth at olygydd cylchgrawn y Gymdeithas, John Lloyd Williams. Roedd naw cant o gopïau eisoes mewn cylchrediad. Roedd ganddi newydd am Jane hefyd. Roedd Jane wrth ei bodd o fod ‘mewn print’." + c("james"),
    "Roedd carol Caerwys eto i ymddangos mewn print." + c("journal", "cusworth"),
    "## Dwy Garol ar Un Dudalen",
    "Yn 1913 aeth Ruth â’i ffonograff i’r bryniau i Lansannan. Mewn lle o’r enw The Factory, yn Rhydyrarian, canodd hen wehydd o’r enw Henry Williams garol iddi am y bugeiliaid yn gwylio’u praidd liw nos. Mae’r garol yn cael ei henw o’i geiriau cyntaf, ‘Roedd yn y wlad honno’." + c("journal", "james"),
    "Pan gyhoeddodd y Gymdeithas ei rhifyn dwbl yn 1919 esboniodd y golygydd sut y bu i’r rhyfel ddal y gwaith yn ôl. Roedd trigain o alawon Cymreig newydd yn y rhifyn. Un yn unig oedd o Sir y Fflint." + c("editor"),
    "Roedd gan y golygydd reswm ei hun dros gadw darganfyddiad newydd wrtho am ychydig. Hoffai aros nes i fersiynau eraill o’r un alaw gyrraedd, er mwyn eu hargraffu gyda’i gilydd a’u cymharu. Gobeithiai y byddent, o’u gosod ochr yn ochr, yn dangos ryw ddydd sut y tyfodd caneuon gwerin Cymru." + c("editor"),
    "Agorwch y llyfr ac nid oes ond lled llaw rhwng y ddau ŵr. Mae nodau olaf carol Caerwys yn rhedeg ar draws pen tudalen. Ychydig islaw iddynt mae gwehydd Llansannan yn dechrau. Roedd y ddau wedi canu geiriau gwahanol i ganghennau o’r un dôn, ac argraffodd y golygydd hwy’n amrywiadau ar ei gilydd, gyda’r garol sy’n dod yn union o’u blaen. Yn y cywair lleddf yr oedd un Henry." + c("journal"),
    "Mae un gair bach yng ngharol Robert yn dangos sut y canai. Mae’n gofyn i ni ganu ‘o galon’. Gellid dweud yr ‘o’ yn yr amser a gymer i dynnu anadl. Mae Robert yn gosod dau nodyn cyflym arno, yn camu i lawr eto ar ‘ga’ ac yna’n rhoi i sillaf olaf ‘galon’ ddwywaith hyd y gyntaf." + c("journal"),
    "Roedd y golygydd yn adnabod y ffordd honno o ganu’n dda ac ysgrifennodd amdani wrth ymyl y gerddoriaeth. Rhannai’r hen gantorion linell yn gymalau byr, gan ddal nodyn olaf pob un. Tynnai’r llais yn erbyn y curiad, gan roi ei hwyl ei hun i’r dôn. Dyma ar y dudalen rywbeth o Robert Jones ei hun." + c("journal"),
    "Yn 1921 aeth y ddwy garol i lyfr emynau newydd yr Annibynwyr Cymraeg, y daeth eu cynulleidfaoedd ynghyd o’u gwirfodd mewn undeb. Roedd Caradog Roberts wedi cynganeddu’r tonau. Roedd pennill Robert wedi’i ail-lunio ac ail bennill wedi’i ychwanegu." + c("james", "uwi"),
    "Yn 1928 croesodd y ddwy alaw i’r Saesneg gyda’i gilydd. Aeth carol Caerwys dan yr enw ‘Poverty’. Os ydych yn adnabod y garol Nadolig Saesneg sy’n dechrau ‘All poor men and humble’, rydych yn adnabod yr alaw a ganodd Robert Jones i’r corn. Katherine Emily Roberts a luniodd y geiriau Saesneg." + c("james"),
    "## Y Wraig a Ysgrifennodd y Garol",
    "Yng nghanol y 1990au daeth ysgolhaig o Gymro, E. Wyn James, ar draws llyfr o ddwy dudalen a thrigain a argraffwyd yn yr Wyddgrug yn 1840. Casgliad o hymnau, carolau a marwnadau ydoedd. Ynddo, ddeng mlynedd a thrigain cyn i Ruth gychwyn gyda’i ffonograff, roedd y geiriau a ganodd Robert Jones. Roedd chwe phennill." + c("james", "camb"),
    "Jane Ellis oedd y wraig a’u hysgrifennodd. Fe’i ganed yn 1779, treuliodd ei blynyddoedd cynnar yn y Bala a gwnaeth ei chartref yn yr Wyddgrug, lle’r oedd ganddi gysylltiad agos â’r Methodistiaid. Daeth argraffiad cyntaf ei llyfr allan yn 1827. Hwn oedd y casgliad cyntaf o farddoniaeth gan un awdur i’w gyhoeddi gan Gymraes. Aeth i dri argraffiad, ac mae’r trydydd, a argraffwyd yn yr Wyddgrug yn 1840 a’r unig un sydd wedi goroesi, yn cynnwys un gerdd ar ddeg a deugain. Mae ei golygydd heddiw, Rhiannon Ifans, wedi dangos mai ei gwaith hi oedd y garol annwyl, a genid ers tro heb enw awdur wrthi." + c("camb"),
    "Ysgrifennai am bobl ei thref ei hun. Pan gollodd dynion eu bywydau mewn trychineb pwll glo yn yr Wyddgrug yn 1837, lluniodd gerdd er cof amdanynt. Mewn cerdd arall mae mam a gollodd blentyn yn gofyn am nerth i barhau i fagu’r plant sydd gyda hi o hyd." + c("camb"),
    "Mae mamau drwy ei charol Nadolig i gyd. Yn gyntaf mae Mair, a’r bachgen bach ar ei gliniau. Yna daw mamau Bethlehem, a’u calonnau wedi’u dryllio gan Herod. Yn y trydydd pennill mae mab y wraig weddw’n cael ei gario allan i’w gladdu. Mae Crist yn codi’r llanc ac yn ei roi’n ôl i’w fam." + c("ellis"),
    "Erbyn y pumed pennill mae Jane wedi dod at gyfrif y ddyled a dalodd Crist. Mae’n ei osod mewn geiriau sy’n gyfarwydd i unrhyw un a fu erioed mewn dyled: mae’r biliau wedi’u croesi." + c("ellis"),
    "Mae’n werth mynd yn ôl yn awr at yr un pennill hwnnw yng Nghaerwys. Mae Robert yn dechrau â gwahoddiad Jane i bob Cristion ddod i ganu. Mae’n cymryd y llinellau am y plentyn ar liniau Mair ychydig yn ddiweddarach nag y mae Jane. Yna, o fewn un pennill, mae’n dod â Herod o’i hail bennill hi. Mae llyfr Jane yn rhoi’r garol gyfan i ni. Mae Robert yn rhoi i ni’r ffordd y’i cenid yng Nghaerwys." + c("journal", "james", "ellis"),
    "-> story-welsh-christmas-customs.html | Ffaglau, cyflaith a charolau: yr hen Noswyl Nadolig Gymreig",
    "-> story-eisteddfod.html | Yr Eisteddfod",
    "-> story-male-voice-choirs.html#the-tonic-sol-fa | Y Tonic Sol-ffa",
    "-> person-maria-jane-williams.html | Maria Jane Williams",
    "-> person-morfydd-owen.html | Morfydd Llwyn Owen",
    "Yn 1972 canodd Cantorion Cynwrig y ddwy garol ar record saith modfedd i Sain. Tôn Henry sy’n agor yr ochr gyntaf. Trowch hi drosodd a’r garol olaf yw ‘O deued pob Cristion’. Rhannodd y ddwy dôn a rannodd dudalen record hefyd, ac yno ar y diwedd mae Jane Ellis o’r Wyddgrug yn ein gwahodd ni oll i ganu o galon." + c("sain", "journal", "camb"),
]

STORY = dict(id="the-carol-at-caerwys", era="industrial", art="book", mins=11, figs={},
  people=["maria-jane-williams", "morfydd-owen"], places=[],
  links=[("story-eisteddfod.html", "The Eisteddfod", "Yr Eisteddfod"),
         ("story-male-voice-choirs.html", "The Welsh Male Voice Choirs", "Corau Meibion Cymru"),
         ("person-maria-jane-williams.html", "Maria Jane Williams", "Maria Jane Williams"),
         ("person-morfydd-owen.html", "Morfydd Llwyn Owen", "Morfydd Llwyn Owen"),
         ("topic-music.html", "Music and Poetry", "Cerdd a Barddoniaeth")],
  en=TITLE, cy=TITLE_CY,
  sumEn="In September 1910 Robert Jones sang a Christmas carol into a little horn at Caerwys. A weaver at Llansannan sang a kindred tune. A book printed in Mold held the name of the woman who wrote the words.",
  sumCy="Ym Medi 1910 canodd Robert Jones garol Nadolig i gorn bach yng Nghaerwys. Canodd gwehydd yn Llansannan dôn o’r un teulu. Roedd llyfr a argraffwyd yn yr Wyddgrug yn dal enw’r wraig a ysgrifennodd y geiriau.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "the-carol-at-caerwys": dict(cy_slug="carol-caerwys", picture="c:Caerwys Town Square.jpg",
        related=["eisteddfod", "male-voice-choirs", "mari-lwyd"],
        subjects=["language", "faith"], dwb=[],
        refs=[(_W, "Welsh Folk-Song Society", "Journal of the Welsh Folk-Song Society, vol. II, part 2", "1919 (large file, about 55 MB)",
               "The carol from Caerwys and the carol from Llansannan printed together, with the singers’ names and the editor’s notes.",
               "Carol Caerwys a charol Llansannan wedi’u hargraffu gyda’i gilydd, gydag enwau’r cantorion a nodiadau’r golygydd.", _JOURNAL + "#page=141"),
              (_W, "E. Wyn James", "An ‘English’ Lady among the Welsh Folk: Ruth Herbert Lewis and the Welsh Folk-Song Society", "Cardiff University Special Collections, 2004",
               "Ruth Herbert Lewis, her phonograph, her singers and the finding of Jane Ellis’s carol.",
               "Ruth Herbert Lewis, ei ffonograff, ei chantorion a darganfod carol Jane Ellis.", _JAMES),
              (_B, "Cathryn A. Charnell-White", "Wales 1660–1800, in Women’s Poetry from Ireland, Scotland, and Wales 1400–1800: An Anthology", "Cambridge University Press, 2026 (open access)",
               "Jane Ellis of Mold and her book, the first collection of poetry by a single Welsh woman author.",
               "Jane Ellis o’r Wyddgrug a’i llyfr, y casgliad cyntaf o farddoniaeth gan un awdur o Gymraes.", _CAMB),
              (_B, "Trefor M. Owen", "Welsh Folk Customs", "National Museum of Wales, Cardiff, 1959",
               "The plygain and the Christmas customs of Wales, from the night before Christmas to the carol parties of today.",
               "Y plygain ac arferion Nadolig Cymru, o’r noson cyn y Nadolig hyd bartïon carolau heddiw.", _PC),
              (_W, "Ywain Tomos", "At the Cock’s Crow: Y Plygain – an Early Morning Christmas Service in Wales", "Royal Commission on the Ancient and Historical Monuments of Wales, 2021",
               "William Payne’s plygain at Dolgellau and the churches of the plygain.",
               "Plygain William Payne yn Nolgellau ac eglwysi’r plygain.", _RCAHMW)]),
}
