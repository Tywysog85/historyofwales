"""The Mari Lwyd: a ten-minute long read (story-mari-lwyd.html, /en/long-reads/mari-lwyd, /cy/erthyglau/mari-lwyd).
One of the new 10-minute long reads, 3 December 2026 (src/kings_before_rome.py reads lr_*.py).

Read for this page: Amgueddfa Cymru, "Winter Folklore and Tradition: The Mari Lwyd" (the skull, ribbons and sheet, the
Leader, Sergeant, Merryman, Punch and Judy, the pwnco, Christmas Day to Twelfth Night and Hen Galan, Glamorgan,
Monmouthshire and Carmarthenshire, the earliest account of 1798, the boom years 1850 to 1920, the resurgence); the
museum's catalogue record of the early 20th-century Mari from Llangynwyd; the Horniman Museum's "The mystery of Mari
Lwyd" (J. Evans's Tour, the name, revival in Llangynwyd and from the 1970s, Aberystwyth's millennium Mari); Marie
Trevelyan, Folk-Lore and Folk-Stories of Wales (1909), pp. 31-33, quoted; the Dictionary of Welsh Biography on William
Roberts (Nefydd) and his 1852 book with the Abergavenny prize essay on the Mari Lwyd; Mari Arts (folkwales.org.uk) on
Llangynwyd, Nefydd's twenty verses, Pentyrch, Pencoed and Llantrisant.
Left out for lack of a firm source: that Llangynwyd's custom never broke at all (sources differ; written as "held on").
House rules (EDITORIAL.md): a joyful Welsh tradition, told proudly; voice "I"; tradition, never myth; nothing unkind
about the chapels or about Nefydd, whose book kept the verses.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_MW = "https://museum.wales/blog/1187/Christmas-Traditions-The-Mari-Lwyd/"
_OBJ = "https://museum.wales/collections/online/object/6b367e94-a597-37d2-be93-8ea001c6d9da"
_HORN = "https://www.horniman.ac.uk/story/the-mystery-of-mari-lwyd/"
_TREV = "https://archive.org/details/afl2317.0001.001.umich.edu"
_NEF = "https://biography.wales/article/s-ROBE-WIL-1813"
_FOLK = "https://www.folkwales.org.uk/mari.html"

_K = "lr-mari-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en", url_cy=None):
    d = dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)
    if url_cy:
        d["url_cy"] = url_cy
    return _K + key, d


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


CITES = dict([
    _src("mw", "Amgueddfa Cymru, The Mari Lwyd", "Amgueddfa Cymru, Y Fari Lwyd",
         "Winter Folklore and Tradition: The Mari Lwyd", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "The Mari Lwyd, the Grey Mare, a horse’s skull decorated with ribbons and rosettes, with glass bottle eyes, a jaw that snaps shut on a spring and a long white sheet hiding the man who carries it; the same skull often buried in lime and dug up again each December; carried from Christmas Day to Twelfth Night and Hen Galan (13 January); the party led by a Leader, joined in some places by Punch and Judy, the Sergeant and the Merryman, who played music; the pwnco, a contest of verse sung through the closed door, which could last an hour; found almost wholly in south Wales, above all Glamorgan, Monmouthshire and Carmarthenshire; the earliest account from 1798; the great years for the horses’ heads about 1850 to 1920; the verses almost always in Cymraeg; a decline in the 20th century as Welsh speakers grew fewer and as rowdiness and drunkenness, frowned on with the rise of the chapels, became tied to the custom; a growing interest in recent years and a resurgence of groups across all Wales; the Mari Lwyd at St Fagans each winter.",
         "Y Fari Lwyd, penglog ceffyl wedi’i haddurno â rhubanau a rhosynnau, â llygaid o wydr potel, gên sy’n cau’n glep ar sbring a llen wen hir yn cuddio’r sawl sy’n ei chario; claddu’r un benglog yn aml mewn calch a’i chodi eto bob Rhagfyr; ei chario o Ddydd Nadolig hyd Nos Ystwyll a’r Hen Galan (13 Ionawr); y parti dan arweiniad Arweinydd, gyda Pwnsh a Siwan, y Sarsiant a’r Cellweiriwr, a ganai gerddoriaeth, mewn rhai mannau; y pwnco, ymryson o benillion a genid drwy’r drws caeedig, a allai bara awr; i’w chael bron yn gyfan gwbl yn ne Cymru, yn anad dim ym Morgannwg, Sir Fynwy a Sir Gaerfyrddin; yr hanes cynharaf o 1798; blynyddoedd mawr pennau’r ceffylau tua 1850 hyd 1920; y penillion bron bob amser yn Gymraeg; diddordeb cynyddol yn y blynyddoedd diwethaf a chynnydd yn y grwpiau drwy Gymru gyfan; y Fari Lwyd yn Sain Ffagan bob gaeaf.",
         _MW),
    _src("obj", "Amgueddfa Cymru, Mari Lwyd from Llangynwyd", "Amgueddfa Cymru, Mari Lwyd o Langynwyd",
         "Mari Lwyd, Collections Online", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "A Mari Lwyd from Llangynwyd, early 20th century: a horse’s skull covered in cream stockinet, white cotton sheeting to hide the bearer, green glass eyes, ribbons, tinsel, sequins, straw and bells on the bridle; carried from house to house in parts of south Wales at Christmas, the bearers singing verses to gain entry.",
         "Mari Lwyd o Langynwyd, dechrau’r 20fed ganrif: penglog ceffyl dan stocinét hufen, llen gotwm wen i guddio’r cludwr, llygaid gwydr gwyrdd, rhubanau, tinsel, secwinau, gwellt a chlychau ar yr awenau; fe’i cariwyd o dŷ i dŷ mewn rhannau o dde Cymru adeg y Nadolig, a’r cludwyr yn canu penillion i gael mynediad.",
         _OBJ),
    _src("horn", "Horniman Museum, The mystery of Mari Lwyd", "Amgueddfa Horniman, The mystery of Mari Lwyd",
         "The mystery of Mari Lwyd", "Horniman Museum and Gardens, London", "Amgueddfa a Gerddi Horniman, Llundain",
         "The first recorded mention is in J. Evans’s A Tour through Part of North Wales (1800); the name means roughly ‘grey mare’, and the folklorist Iorwerth Peate read it as ‘Holy Mary’; the call and answer at the door is the pwnco, an improvised battle of rhyme and verse; the custom was revived in Llangynwyd by the 1960s and spread to more towns and villages from the 1970s; Aberystwyth made the world’s largest Mari Lwyd for the millennium.",
         "Ceir y sôn cyntaf a gofnodwyd yn A Tour through Part of North Wales gan J. Evans (1800); ystyr yr enw yn fras yw ‘caseg lwyd’, a darllenai’r llên-gwerinwr Iorwerth Peate ef fel ‘Mair Sanctaidd’; y pwnco yw’r galw a’r ateb wrth y drws, brwydr fyrfyfyr o odl a phennill; adfywiwyd yr arfer yn Llangynwyd erbyn y 1960au a lledodd i ragor o drefi a phentrefi o’r 1970au; gwnaeth Aberystwyth Fari Lwyd fwyaf y byd i nodi’r mileniwm.",
         _HORN),
    _src("trev", "Trevelyan, Folk-Lore and Folk-Stories of Wales, 1909", "Trevelyan, Folk-Lore and Folk-Stories of Wales, 1909",
         "Folk-Lore and Folk-Stories of Wales, pp. 31–33", "Marie Trevelyan, London, 1909", "Marie Trevelyan, Llundain, 1909",
         "The Mari Llwyd: a man covered with a white sheet bearing a horse’s head adorned with coloured ribbons, papers and streamers; youths with burning brands; a party of men, several of them chosen for their quick wit and ready rhymes; the appeal at the door, the contest in verse, riddles and banter inside and outside the house; the winners let in to hot spiced beer and cakes; a later Punch and Judy; Llandaff, Trecynon in Aberdare and Llantwit Major still had their Mari Llwyd about 1900.",
         "Y Fari Lwyd: gŵr dan lien wen yn cario pen ceffyl wedi’i addurno â rhubanau, papurau a ffrydiau lliw; llanciau â ffaglau ynghyn; parti o ddynion, a nifer ohonynt wedi’u dewis am eu ffraethineb a’u rhigymau parod; yr erfyn wrth y drws, yr ymryson ar gân, posau a chellwair y tu mewn a’r tu allan i’r tŷ; y buddugwyr yn cael dod i mewn at gwrw poeth sbeislyd a theisennau; Pwnsh a Siwan yn ddiweddarach; roedd gan Landaf, Trecynon yn Aberdâr a Llanilltud Fawr eu Mari Lwyd o hyd tua 1900.",
         _TREV),
    _src("nef", "Dictionary of Welsh Biography, William Roberts (Nefydd)", "Y Bywgraffiadur, William Roberts (Nefydd)",
         "ROBERTS, WILLIAM (Nefydd; 1813–1872), Baptist minister, printer, author",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Nefydd, Baptist minister at Salem, Blaenau Gwent, from 1845, and an eisteddfodwr; his Crefydd yr Oesoedd Tywyll, neu Henafiaethau Defodol, Chwareuyddol, a Choelgrefyddol (Carmarthen, 1852) includes the prize essay from the Abergavenny eisteddfod on the Mari Lwyd, with notes on many customs like it.",
         "Nefydd, gweinidog y Bedyddwyr yn Salem, Blaenau Gwent, o 1845, ac eisteddfodwr; mae ei Grefydd yr Oesoedd Tywyll, neu Henafiaethau Defodol, Chwareuyddol, a Choelgrefyddol (Caerfyrddin, 1852) yn cynnwys y traethawd buddugol o eisteddfod y Fenni ar y Fari Lwyd, gyda nodiadau ar lawer o arferion tebyg.",
         _NEF),
    _src("folk", "Mari Arts, The Mari Lwyd", "Mari Arts, Y Fari Lwyd",
         "Y Fari Lwyd: the Mari Lwyd", "Mari Arts, folkwales.org.uk", "Mari Arts, folkwales.org.uk",
         "The Mari Lwyd, a midwinter custom of Glamorgan and Gwent; early 1900s photographs of parties in their Sunday best behind the Leader, with the Sergeant, the Merryman and Punch and Judy (Pwnsh a Siwan); Nefydd described the Mari in detail and wrote down twenty verses, which helped to keep the custom; Llangynwyd near Maesteg keeps it in its purest form every New Year’s Day, with the arrival verses and the pwnco before the Mari is let in; Mari parties were still common in the 1920s and 1930s, and by the 1960s a few held on, in Pentyrch and Pencoed; Llantrisant’s Mari was revived by its folk club in the style of the old.",
         "Y Fari Lwyd, arfer canol gaeaf Morgannwg a Gwent; lluniau o ddechrau’r 1900au o bartïon yn eu dillad gorau y tu ôl i’r Arweinydd, gyda’r Sarsiant, y Cellweiriwr a Phwnsh a Siwan; disgrifiodd Nefydd y Fari’n fanwl a chofnodi ugain pennill, a helpodd i gadw’r arfer; mae Llangynwyd ger Maesteg yn ei chadw yn ei ffurf buraf bob Dydd Calan, gyda phenillion y cyrraedd a’r pwnco cyn gadael y Fari i mewn; roedd partïon y Fari yn gyffredin o hyd yn y 1920au a’r 1930au, ac erbyn y 1960au daliai rhai ati, ym Mhentyrch a Phencoed; adfywiwyd Mari Llantrisant gan ei chlwb gwerin yn null yr hen.",
         _FOLK),
    _src("owen", "Trefor M. Owen, Welsh Folk Customs", "Trefor M. Owen, Welsh Folk Customs",
         "Welsh Folk Customs", "Trefor M. Owen, National Museum of Wales (Welsh Folk Museum), 1959",
         "Trefor M. Owen, Amgueddfa Genedlaethol Cymru (Amgueddfa Werin Cymru), 1959",
         "The customs of the Welsh year from the Welsh Folk Museum’s own records, among them the Christmas and New Year customs of the south: the Mari Lwyd, its party, its verses at the door and its season.",
         "Arferion blwyddyn Cymru o gofnodion yr Amgueddfa Werin ei hun, yn eu plith arferion Nadolig a Chalan y de: y Fari Lwyd, ei pharti, ei phenillion wrth y drws a’i thymor.",
         ""),
    _src("cal", "Amgueddfa Cymru, Collecting Calennig", "Amgueddfa Cymru, Hel Calennig",
         "New Year Traditions: Collecting Calennig", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "On New Year’s morning children rose early and went from door to door with a decorated apple, stuck with three sticks and dressed with box and hazelnuts, as bearers of good luck, singing short verses that welcomed the New Year and wished the household a good year, and were given food, gifts or money in return; the custom is still seen in some areas.",
         "Ar fore Calan codai plant yn gynnar a mynd o ddrws i ddrws ag afal addurnedig, a thair ffon ynddo a bocs a chnau cyll arno, fel cludwyr lwc dda, gan ganu penillion byr yn croesawu’r Flwyddyn Newydd ac yn dymuno blwyddyn dda i’r teulu, a chael bwyd, rhoddion neu arian yn dâl; gwelir yr arfer o hyd mewn rhai ardaloedd.",
         "https://museum.wales/blog/1188/New-Year-Traditions-Collecting-Calennig/"),
    _src("fag", "St Fagans, Christmas Traditions: The Mari Lwyd", "Sain Ffagan, Traddodiadau’r Nadolig: Y Fari Lwyd",
         "Christmas Traditions: The Mari Lwyd & Hunting of the Wren Performances", "St Fagans National Museum of History", "Amgueddfa Werin Cymru, Sain Ffagan",
         "The museum’s winter programme calls the Mari Lwyd and the Hunting of the Wren ‘unusual ancient Welsh winter traditions’ and lists the dates of its performances.",
         "Mae rhaglen aeaf yr amgueddfa yn galw’r Fari Lwyd a Hela’r Dryw yn ‘hen draddodiadau gaeaf Cymreig anarferol’ ac yn rhestru dyddiadau’r perfformiadau.",
         "https://museum.wales/stfagans/whatson/12761/Christmas-Traditions/",
         url_cy="https://amgueddfa.cymru/sainffagan/digwyddiadau/12761/Traddodiadaur-Nadolig--Perfformiadau-Y-Fari-Lwyd-a-Helar-Dryw/"),
    _src("llan", "Mari Arts, Mari Lwyd: Llangynwyd", "Mari Arts, Y Fari Lwyd: Llangynwyd",
         "Mari Lwyd: Llangynwyd", "Mari Arts, folkwales.org.uk", "Mari Arts, folkwales.org.uk",
         "Llangynwyd is the community closest to the heart of the Mari Lwyd tradition; the custom there was not unbroken, but the break was shorter than anywhere else; the Mari goes out from the Old House at Upper Llangynwyd on New Year’s Day.",
         "Llangynwyd yw’r gymuned agosaf at galon traddodiad y Fari Lwyd; nid oedd yr arfer yno’n ddi-dor, ond roedd y bwlch yn fyrrach nag yn unman arall; â’r Fari allan o’r Old House yn Llangynwyd Uchaf ar Ddydd Calan.",
         "https://www.folkwales.org.uk/arctd9.html"),
    _src("can", "Amgueddfa Cymru, Cân y Fari Lwyd", "Amgueddfa Cymru, Cân y Fari Lwyd",
         "Cân y Fari Lwyd", "Amgueddfa Cymru – Museum Wales, folk songs collection", "Amgueddfa Cymru, casgliad caneuon gwerin",
         "The Mari Lwyd song as recorded in 1953 near Bridgend, with notes: the party sang traditional verses outside the door, then came the pwnco, a dispute sung to the same tune in a mixture of traditional and improvised verses; the winners were let in to cakes, drink and perhaps a gift of money.",
         "Cân y Fari Lwyd fel y’i recordiwyd yn 1953 ger Pen-y-bont ar Ogwr, gyda nodiadau: canai’r parti benillion traddodiadol y tu allan i’r drws, yna dôi’r pwnco, dadl a genid ar yr un dôn mewn cyfuniad o benillion traddodiadol a rhai difyfyr; câi’r buddugwyr ddod i mewn at gacenni, diod ac efallai rodd ariannol.",
         "https://amgueddfa.cymru/casgliadau/caneuongwerin/?id=2"),
    _src("arch", "Archaeologia Cambrensis, 1849", "Archaeologia Cambrensis, 1849",
         "Archaeologia Cambrensis, vol. IV (1849), notes on the Abergavenny Eisteddfod", "Cambrian Archaeological Association, 1849", "Cymdeithas Hynafiaethau Cymru, 1849",
         "The Abergavenny Cymreigyddion held their fifteenth eisteddfod on 11 and 12 October 1848; the prize for the best account of the origin of the Mari Lwyd, or Pen Ceffyl, went to the Rev. W. Roberts, Baptist minister, Blaina Works.",
         "Cynhaliodd Cymreigyddion y Fenni eu pymthegfed eisteddfod ar 11 a 12 Hydref 1848; aeth y wobr am yr hanes gorau am darddiad y Fari Lwyd, neu’r Pen Ceffyl, i’r Parch. W. Roberts, gweinidog y Bedyddwyr, Gwaith Blaenau.",
         "https://archive.org/details/archaeologiacamb1849unse"),
])

TITLE = "The Mari Lwyd: The Grey Mare Who Sings at the Door"
TITLE_CY = "Y Fari Lwyd: Y Gaseg Lwyd sy’n Canu wrth y Drws"

P_EN = [
    "On a dark winter night in Glamorgan, between Christmas and Twelfth Night, there comes a knock at the door. Outside stands a company of men, and towering over them is a horse, or what is left of one: a white horse’s skull on a pole, its eye sockets glinting with glass, ribbons streaming from its ears, and a long white sheet hanging down to hide the man beneath. Its jaw snaps. Its leader starts to sing. This is the Mari Lwyd, the Grey Mare, and she has come to sing her way into the house.",
    "The Mari Lwyd is an ancient and joyful Welsh winter custom, and one of the most Welsh of all.[[cite:" + _K + "fag]] Its heart is a contest of wit sung in Cymraeg (Welsh) through a closed door, and its season is the merry darkness of midwinter. This is the story of the Grey Mare: what she looks like, who walks with her, how the battle of verses is fought, where she belongs, how she nearly slipped away, and how the Cymry (the Welsh) brought her proudly back.",
    "|| What | A horse’s skull on a pole, dressed with ribbons and a white sheet, carried from door to door",
    "|| Name | Mari Lwyd or Y Fari Lwyd, ‘the Grey Mare’",
    "|| When | Christmas Day to Twelfth Night, in some places continuing to Hen Galan (13 January in Amgueddfa Cymru’s account)",
    "|| Where | Traditionally in south Wales, especially Glamorgan, Monmouthshire and Carmarthenshire, and now across Wales",
    "|| The party | The Mari’s bearer and the Leader, sometimes joined by the Sergeant, the Merryman, Punch and Judy",
    "|| The contest | The pwnco, a battle of verses sung through the closed door",
    "|| Earliest account | 1798, on the Reverend J. Evans’s tour, printed in 1800",
    "|| Today | Kept at Llangynwyd every New Year’s Day, and revived in towns across Wales",
    "## The Grey Mare Herself",
    "The name is simple. Mari Lwyd means, near enough, the Grey Mare, and the folklorist Iorwerth Peate of the Welsh Folk Museum heard in it an older meaning, Holy Mary, from the days when the Christmas season in Wales was full of songs to the Virgin.[[cite:" + _K + "horn]] Both meanings suit her. She is a horse, and she comes at Christmas.",
    "Amgueddfa Cymru, which keeps several old Maris in its collection, describes her well. The head is a real horse’s skull, usually decorated with ribbons and rosettes, with eyes of glass from old bottles. The lower jaw is fixed on a spring so that the man underneath can make it snap shut, to the shrieks of anyone standing too close. A long white cloth hangs from the skull to cover the man who carries her, so that the whole figure looks like a ghostly white horse rearing up in the lamplight.[[cite:" + _K + "mw]] A good Mari was looked after from year to year. The same skull was often buried in lime after the season and dug up again each December, ready to go out once more.[[cite:" + _K + "mw]]",
    "The Mari from Llangynwyd in the national collection, made in the early 20th century, shows how much love went into her. Her skull is covered in cream stockinet, with white sheeting falling from it to hide the bearer. She has green glass eyes, and she is dressed with ribbons, tinsel, sequins and straw, with bells on her bridle.[[cite:" + _K + "obj]] When a skull could not be had, a Mari could be made of wood or paper, and a group of Swansea boys around 1935 even went out with a pillow for a head.[[cite:" + _K + "mw]] What mattered was not the bone but the spirit.",
    "The writer Marie Trevelyan, who gathered the customs of Glamorgan at the end of the 19th century, described the Mari as the old people remembered her:",
    "> The most prominent figure was a man covered with a white sheet. On his head and shoulders he bore a horse’s head, fantastically adorned with coloured ribbons, papers, and brilliant streamers. | Marie Trevelyan, Folk-Lore and Folk-Stories of Wales, 1909" + _c("trev"),
    "## The Company at the Door",
    "The Mari never came alone. She was brought by a party, usually all men, and even a small party had a Leader, who held the Mari’s reins, kept her in order and led the singing.[[cite:" + _K + "mw]] In the larger parties there were other characters too, and each had his part to play. There was the Sergeant, who helped to keep the company together. There was the Merryman, who played music and entertained the people of the house. And there were Punch and Judy, Pwnsh a Siwan in Cymraeg, a comic pair who teased the household and made the children laugh.[[cite:" + _K + "mw," + _K + "folk]]",
    "Photographs from the early 1900s show these parties standing proudly in their Sunday best, collars and hats and watch chains, with the Leader at the front and the Mari rearing above them.[[cite:" + _K + "folk]] They were not ragged beggars. They were the singers and the wits of the parish, out on the best nights of the year.",
    "Marie Trevelyan heard that, in the older days, the company was bigger still, with youths carrying burning brands to light the way and small boys dressed up as bears, foxes, squirrels and rabbits. Several of the men, she wrote, were chosen for their quick wit and ready rhymes.[[cite:" + _K + "trev]] And that, as everyone knew, was the whole game.",
    "## The Pwnco: A Battle of Verses",
    "When the Mari reached a house, she did not simply walk in. The door was shut, and it stayed shut. The company outside sang a verse asking to be let in to sing, and the household inside answered with a verse of its own, refusing them. Then the contest began. This was the pwnco, a battle of verses sung back and forth through the closed door between the Mari’s party and the people of the house.[[cite:" + _K + "mw," + _K + "horn]] Some verses were handed down, others made up on the spot.[[cite:" + _K + "can]] Each side tried to outdo the other with a sharper rhyme, a cleverer answer or a cheekier jibe. The verses were often mischievous, and a good pwnco could go on for as long as an hour.[[cite:" + _K + "mw]]",
    "One of the old opening verses, sung by the party as they arrive, is still known all over Glamorgan:",
    "> Wel dyma ni’n dwad, / Gyfeillion diniwad, / I ofyn am gennad i ganu. (Well, here we come, / Innocent friends, / To ask leave to sing.) | The traditional arrival verse of the Mari Lwyd, Glamorgan",
    "Marie Trevelyan describes the old order of things. The company asked leave to sing, then sang of the hard lot of the poor in the cold, dark days of winter, and begged the household to be generous with their cakes and beer. The householder would answer, sadly, that times had been bad and he had little to spare. Then came the real contest, of riddles and questions in verse, sung or spoken, inside and outside the house, with sarcasm, wit and merry banter.[[cite:" + _K + "trev]]",
    "If the household ran out of answers, the Mari had won, and the door was opened to her. That was what everyone wanted. A visit from the Mari was thought to bring good luck to a house for the year to come, and so, the museum notes, a household seldom let her party lose.[[cite:" + _K + "mw]] In she came, snapping and prancing, chasing the girls around the kitchen, while Punch and Judy played the fool and the Merryman struck up a tune. Then the great bowl of hot spiced beer was brought out, with cakes and other good things, and when the Mari moved on, the Leader found coins in his bag.[[cite:" + _K + "trev]]",
    "The pwnco is the heart of the custom. It shows a people for whom poetry was not a thing for books and colleges but a game played on the doorstep by farm workers and colliers, in their own language, for a cup of beer. It is the same Welsh gift for the quick, clever verse that fills the eisteddfod and the talwrn of the bards today.",
    "## Her Home in Glamorgan and Carmarthenshire",
    "The Mari Lwyd belongs to the south. The museum says that she was found almost wholly in south Wales, above all in Glamorgan, Monmouthshire and Carmarthenshire, with only one or two sightings ever reported in the north.[[cite:" + _K + "mw]] Her season ran from Christmas Day through Twelfth Night. In some places she went on to Hen Galan, the Old New Year. In its account of the Mari, Amgueddfa Cymru gives the date as 13 January.[[cite:" + _K + "mw]] She was not the only visitor at that season. On New Year’s morning the children of Wales went out early from door to door to collect their calennig, the New Year’s gift, many of them carrying an apple stuck with three sticks and dressed with box and hazelnuts, and singing short verses to wish each household a good year and receiving food, gifts or pennies in return.[[cite:" + _K + "cal]] The Mari by night and the calennig by morning filled the whole season with song.",
    "The earliest account of the Mari that the museum knows dates from 1798, the year of the Reverend J. Evans’s tour, and his A Tour through Part of North Wales, published in 1800, gave her first mention in print.[[cite:" + _K + "mw," + _K + "horn]] The custom was already well known when it first appeared in print in 1800. The 19th century was her great age. The museum calls the years from about 1850 to 1920 the boom years for the horses’ heads, when parish after parish in the south had its own Mari and its own famous Leader.[[cite:" + _K + "mw]]",
    "!! holy-llandaff",
    "Marie Trevelyan, writing about 1909, could still name places where the Grey Mare walked. The city of Llandaff, she said, every year provided the performers for a Christmas visiting custom of the Mari Lwyd kind, with several old Welsh customs attached; Trecynon, in Aberdare, had its Mari as late as 1900 or after; and Llantwit Major had its Mari, which visited several places in the Vale of Glamorgan.[[cite:" + _K + "trev]] Her list is a roll of honour: a cathedral city, an iron town and an old village of saints, all keeping the same midwinter custom.",
    "!! place-llanilltud",
    "## The Writers Who Kept Her Verses",
    "The Mari owes a great debt to one man who wrote her down. William Roberts, known by his bardic name Nefydd, was a Baptist minister, a printer, an author and an eisteddfodwr, who from 1845 served Salem chapel at Blaina in Monmouthshire.[[cite:" + _K + "nef"
    + "]] At the Abergavenny eisteddfod of 11 and 12 October 1848 he won the prize for the best account of the origin of the Mari Lwyd.[[cite:" + _K + "arch]] In 1852 he published at Carmarthen a book on the old customs of Wales, Crefydd yr Oesoedd Tywyll, and in it he printed the prize essay from the Abergavenny eisteddfod on the Mari Lwyd, with notes on many customs like it.[[cite:" + _K + "nef]]",
    "Nefydd described the Mari in close detail and wrote down twenty of her verses.[[cite:" + _K + "folk]] As a minister he hoped the old custom would be left to the antiquaries, but his careful book did just the opposite: it kept the Mari’s words safe for the generations who would one day bring her back. Twenty of her verses are still there in his pages, and it is right that his name is remembered with gratitude.",
    "It is fitting too that the prize essay came from Abergavenny. The eisteddfodau held there by the Cymreigyddion of Abergavenny in the 1830s and 1840s set out to gather and honour everything that was Welsh, the harp, the costume, the old manuscripts, and the customs of the people. The Mari Lwyd took her place among the treasures of the nation.",
    "Others wrote of her as well. Marie Trevelyan, whose book of 1909 is quoted above, gathered the memories of old people in Glamorgan and set down the order of the custom, the challenge and the answer, the feast and the money left in the Leader’s bag.[[cite:" + _K + "trev]] Trefor M. Owen, writing at the Welsh Folk Museum in 1959, put the Mari among the great customs of the Welsh year, and his Welsh Folk Customs is still the best place to start.[[cite:" + _K + "owen]]",
    "## The Lean Years",
    "In the first half of the 20th century the Grey Mare grew rare. The museum gives two reasons. As fewer people in parts of the south spoke Cymraeg, fewer households could answer the pwnco, for the contest was almost always sung in Welsh. Some Mari parties gained a name for rowdiness and drunkenness, and that went down badly as the chapels grew stronger.[[cite:" + _K + "mw]] Mari parties were still common in the 1920s and 1930s, but by the 1960s only a few held on, at places such as Pentyrch and Pencoed.[[cite:" + _K + "folk]]",
    "It is worth saying plainly that the Mari did not die because people stopped loving her. In the homes and the memories of the Cymry she never went away, and nowhere was the break shorter than at Llangynwyd.[[cite:" + _K + "llan]]",
    "## Llangynwyd Keeps the Faith",
    "Llangynwyd, a hilltop village above Maesteg in the historic district of Tir Iarll, is the Mari’s great stronghold. After a short break, the Mari was back at Llangynwyd by the 1960s.[[cite:" + _K + "llan," + _K + "horn]] There she still goes out every New Year’s Day in what Mari Arts calls her purest form: the party arrives, sings the old verses of arrival, and fights the pwnco with the household before the Mari is let in.[[cite:" + _K + "folk," + _K + "horn]] The Mari from Llangynwyd in the national museum, dressed in ribbons, tinsel and bells, is a reminder of how proudly the parish has kept its Grey Mare.[[cite:" + _K + "obj]]",
    "Llangynwyd is a fitting home. The village is famous in Welsh tradition as the home of the Maid of Cefn Ydfa and of Wil Hopcyn, and it has long been a place where the old songs and the old ways were cherished. When the Mari came back to the rest of Wales, it was to Llangynwyd that people looked to see how it was properly done.",
    "## The Grey Mare Rides Again",
    "From the 1970s the Mari Lwyd began to come back, first to one town, then another.[[cite:" + _K + "horn]] At Llantrisant the old Mari had faded away about the start of the Second World War, and the local folk club brought her back in the style of the original.[[cite:" + _K + "folk]] Llantrisant was part of a revival that spread across Wales. For the millennium, Aberystwyth made the largest Mari Lwyd in the world.[[cite:" + _K + "horn]]",
    "Today the museum speaks of a growing interest in the Mari Lwyd in recent years, and a resurgence of groups performing her across the whole of Wales, north as well as south.[[cite:" + _K + "mw]] She walks the streets of Cardiff and Swansea, she visits pubs and village halls, and she has gone further afield wherever Welsh people gather in winter. Schoolchildren make Maris of their own in class. And St Fagans National Museum of History stages her in its winter programme, among the old farmhouses and cottages that were her home.[[cite:" + _K + "mw]]",
    "!! place-stfagans",
    "The new Mari parties have learned the old verses again, from old printed pages such as Nefydd’s and from the songs that Llangynwyd kept. Some households practise their answers for weeks before the Mari calls, so that the pwnco can be fought properly, in Cymraeg, as it almost always was. In a small way, the Grey Mare has helped the language too, for there is no better reason to learn a few lines of Welsh verse than to stand on a doorstep at midnight and win a battle of wits with a horse.",
    "## Reading More",
    "Amgueddfa Cymru’s article on the Mari Lwyd, with its Collections Online, shows the old Maris of the museum, among them the Mari from Llangynwyd. Trefor M. Owen’s Welsh Folk Customs gives the custom its place in the Welsh year. Nefydd’s Crefydd yr Oesoedd Tywyll of 1852 holds the Abergavenny prize essay, and Marie Trevelyan’s Folk-Lore and Folk-Stories of Wales of 1909 is free to read online. The Horniman Museum in London and Mari Arts both tell the story of her return.",
    "The Mari Lwyd is the merriest thing in the Welsh year. A skull, a sheet and a few ribbons are carried through the midwinter dark by men who can make up a verse faster than most people can speak, to a door that only opens to the better poet. She nearly left Wales, and she came back stronger. Every winter that knock and the first notes of ‘Wel dyma ni’n dwad’ are heard again at the doors of Wales: Wales is still singing, and still winning.",
]

P_CY = [
    "Ar noson dywyll o aeaf ym Morgannwg, rhwng y Nadolig a Nos Ystwyll, daw cnoc ar y drws. Y tu allan saif cwmni o ddynion, ac yn codi uwch eu pennau mae ceffyl, neu’r hyn sy’n weddill o un: penglog ceffyl gwyn ar bolyn, gwydr yn disgleirio yn ei llygaid, rhubanau’n llifo o’i chlustiau, a llen wen hir yn hongian i lawr i guddio’r gŵr oddi tani. Mae ei gên yn clepian. Mae ei harweinydd yn dechrau canu. Hon yw’r Fari Lwyd, ac mae hi wedi dod i ganu ei ffordd i mewn i’r tŷ.",
    "Mae’r Fari Lwyd yn hen arfer gaeaf Cymreig llawen, ac yn un o’r rhai mwyaf Cymreig oll.[[cite:" + _K + "fag]] Ei chalon yw ymryson o ffraethineb a genir yn Gymraeg drwy ddrws caeedig, a’i thymor yw tywyllwch llon canol gaeaf. Dyma hanes y Gaseg Lwyd: sut olwg sydd arni, pwy sy’n cerdded gyda hi, sut yr ymleddir brwydr y penillion, ble mae ei chartref, sut y bu bron iddi lithro ymaith, a sut y daeth y Cymry â hi’n ôl yn falch.",
    "|| Beth | Penglog ceffyl ar bolyn, wedi’i gwisgo â rhubanau a llen wen, a gerir o ddrws i ddrws",
    "|| Enw | Mari Lwyd neu’r Fari Lwyd, ‘y Gaseg Lwyd’",
    "|| Pryd | Dydd Nadolig hyd Nos Ystwyll, ac mewn rhai mannau hyd yr Hen Galan (13 Ionawr yn ôl Amgueddfa Cymru)",
    "|| Ble | Yn draddodiadol yn ne Cymru, yn enwedig Morgannwg, Sir Fynwy a Sir Gaerfyrddin, a bellach ledled Cymru",
    "|| Y parti | Cludwr y Fari a’r Arweinydd, weithiau gyda’r Sarsiant, y Cellweiriwr, Pwnsh a Siwan",
    "|| Yr ymryson | Y pwnco, brwydr o benillion a genir drwy’r drws caeedig",
    "|| Yr hanes cynharaf | 1798, ar daith y Parchedig J. Evans, mewn print yn 1800",
    "|| Heddiw | Fe’i cedwir yn Llangynwyd bob Dydd Calan, ac fe’i hadfywiwyd mewn trefi ledled Cymru",
    "## Y Gaseg Lwyd ei Hun",
    "Mae’r enw’n syml. Ystyr Mari Lwyd, yn agos ddigon, yw’r Gaseg Lwyd, a chlywodd y llên-gwerinwr Iorwerth Peate o’r Amgueddfa Werin ystyr hŷn ynddo, Mair Sanctaidd, o’r dyddiau pan oedd tymor y Nadolig yng Nghymru yn llawn caneuon i’r Forwyn.[[cite:" + _K + "horn]] Mae’r ddau ystyr yn gweddu iddi. Ceffyl yw hi, a daw adeg y Nadolig.",
    "Mae Amgueddfa Cymru, sy’n cadw sawl hen Fari yn ei chasgliad, yn ei disgrifio’n dda. Penglog ceffyl go iawn yw’r pen, wedi’i haddurno fel arfer â rhubanau a rhosynnau, â llygaid o wydr hen boteli. Mae’r ên isaf ar sbring fel y gall y gŵr oddi tani wneud iddi gau’n glep, er mawr sgrech i unrhyw un sy’n sefyll yn rhy agos. Hongia lliain gwyn hir o’r benglog i guddio’r gŵr sy’n ei chario, fel bod y ffigur cyfan yn edrych fel ceffyl gwyn ysbrydol yn codi ar ei draed ôl yng ngolau’r lamp.[[cite:" + _K + "mw]] Gofelid am Fari dda o flwyddyn i flwyddyn. Cleddid yr un benglog yn aml mewn calch wedi’r tymor a’i chodi eto bob Rhagfyr, yn barod i fynd allan unwaith yn rhagor.[[cite:" + _K + "mw]]",
    "Dengys y Fari o Langynwyd yn y casgliad cenedlaethol, a wnaed ar ddechrau’r ugeinfed ganrif, gymaint o gariad a aeth iddi. Mae ei phenglog dan stocinét hufen, a llen wen yn disgyn ohoni i guddio’r cludwr. Mae ganddi lygaid gwydr gwyrdd, ac mae wedi’i gwisgo â rhubanau, tinsel, secwinau a gwellt, gyda chlychau ar ei hawenau.[[cite:" + _K + "obj]] Pan na ellid cael penglog, gellid gwneud Mari o bren neu bapur, ac aeth criw o fechgyn Abertawe tua 1935 allan â chlustog yn ben iddi hyd yn oed.[[cite:" + _K + "mw]] Nid yr asgwrn oedd yn bwysig ond yr ysbryd.",
    "Disgrifiodd yr awdures Marie Trevelyan, a gasglodd arferion Morgannwg ar ddiwedd y bedwaredd ganrif ar bymtheg, y Fari fel y cofiai’r hen bobl hi:",
    "> Y ffigur amlycaf oedd gŵr dan lien wen. Ar ei ben a’i ysgwyddau cariai ben ceffyl, wedi’i addurno’n ffansïol â rhubanau lliw, papurau a ffrydiau disglair. | Marie Trevelyan, Folk-Lore and Folk-Stories of Wales, 1909 (cyfieithiad)" + _c("trev"),
    "## Y Cwmni wrth y Drws",
    "Ni ddeuai’r Fari byth ar ei phen ei hun. Fe’i dygid gan barti, dynion i gyd fel arfer, ac roedd gan hyd yn oed barti bach Arweinydd, a ddaliai awenau’r Fari, a’i cadwai mewn trefn ac a arweiniai’r canu.[[cite:" + _K + "mw]] Yn y partïon mwy roedd cymeriadau eraill hefyd, a’i ran ei hun gan bob un. Roedd y Sarsiant, a helpai i gadw’r cwmni ynghyd. Roedd y Cellweiriwr, a ganai gerddoriaeth ac a ddiddanai bobl y tŷ. Ac roedd Pwnsh a Siwan, pâr digri a bryfociai’r teulu ac a wnâi i’r plant chwerthin.[[cite:" + _K + "mw," + _K + "folk]]",
    "Dengys lluniau o ddechrau’r 1900au y partïon hyn yn sefyll yn falch yn eu dillad gorau, coleri a hetiau a chadwyni watsh, a’r Arweinydd ar y blaen a’r Fari’n codi uwch eu pennau.[[cite:" + _K + "folk]] Nid cardotwyr carpiog oeddent. Hwy oedd cantorion a ffraethebwyr y plwyf, allan ar nosweithiau gorau’r flwyddyn.",
    "Clywodd Marie Trevelyan fod y cwmni’n fwy fyth yn yr hen ddyddiau, â llanciau’n cario ffaglau ynghyn i oleuo’r ffordd a bechgyn bach wedi’u gwisgo fel eirth, llwynogod, gwiwerod a chwningod. Dewisid nifer o’r dynion, meddai, am eu ffraethineb a’u rhigymau parod.[[cite:" + _K + "trev]] A dyna, fel y gwyddai pawb, oedd yr holl gêm.",
    "## Y Pwnco: Brwydr y Penillion",
    "Pan gyrhaeddai’r Fari dŷ, nid cerdded i mewn a wnâi. Roedd y drws ynghau, ac ynghau yr arhosai. Canai’r cwmni y tu allan bennill yn gofyn am gael dod i mewn i ganu, ac atebai’r teulu y tu mewn â phennill ei hun, yn eu gwrthod. Yna dechreuai’r ymryson. Hwn oedd y pwnco, brwydr o benillion a genid yn ôl ac ymlaen drwy’r drws caeedig rhwng parti’r Fari a phobl y tŷ.[[cite:" + _K + "mw," + _K + "horn]] Roedd rhai penillion wedi’u trosglwyddo i lawr, ac eraill wedi’u llunio yn y fan a’r lle.[[cite:" + _K + "can]] Ceisiai’r naill ochr guro’r llall â gwell odl, ateb clyfrach neu wawd mwy digywilydd. Roedd y penillion yn aml yn ddireidus, a gallai pwnco da bara cyhyd ag awr.[[cite:" + _K + "mw]]",
    "Mae un o’r hen benillion agoriadol, a genir gan y parti wrth gyrraedd, yn hysbys drwy Forgannwg o hyd:",
    "> Wel dyma ni’n dwad, / Gyfeillion diniwad, / I ofyn am gennad i ganu. | Pennill cyrraedd traddodiadol y Fari Lwyd, Morgannwg",
    "Disgrifia Marie Trevelyan drefn yr hen ddyddiau. Gofynnai’r cwmni ganiatâd i ganu, yna canent am dynged galed y tlodion yn nyddiau oer a thywyll y gaeaf, ac erfyn ar y teulu i fod yn hael â’u teisennau a’u cwrw. Atebai gŵr y tŷ, yn drist, fod yr amserau wedi bod yn ddrwg ac nad oedd ganddo fawr i’w sbario. Yna deuai’r gwir ymryson, o bosau a chwestiynau ar gân, wedi’u canu neu eu llefaru, y tu mewn a’r tu allan i’r tŷ, gyda gwawd, ffraethineb a chellwair llon.[[cite:" + _K + "trev]]",
    "Os rhedai’r teulu allan o atebion, roedd y Fari wedi ennill, ac agorid y drws iddi. Dyna a fynnai pawb. Credid bod ymweliad gan y Fari yn dod â lwc dda i dŷ am y flwyddyn i ddod, ac felly, medd yr amgueddfa, anaml y gadawai teulu i’w pharti golli.[[cite:" + _K + "mw]] I mewn â hi, yn clepian ac yn prancio, yn rhedeg ar ôl y merched o gwmpas y gegin, tra chwaraeai Pwnsh a Siwan y ffŵl ac y trawai’r Cellweiriwr diwn. Yna dygid allan y fowlen fawr o gwrw poeth sbeislyd, gyda theisennau a phethau da eraill, a phan symudai’r Fari ymlaen, câi’r Arweinydd arian yn ei gwdyn.[[cite:" + _K + "trev]]",
    "Y pwnco yw calon yr arfer. Mae’n dangos pobl nad oedd barddoniaeth iddynt yn beth i lyfrau a cholegau ond yn gêm a chwaraeid ar garreg y drws gan weision fferm a glowyr, yn eu hiaith eu hunain, am gwpanaid o gwrw. Yr un ddawn Gymreig am y pennill cyflym, clyfar sy’n llenwi’r eisteddfod a thalwrn y beirdd heddiw.",
    "## Ei Chartref ym Morgannwg a Sir Gaerfyrddin",
    "I’r de y perthyn y Fari Lwyd. Dywed yr amgueddfa y’i ceid bron yn gyfan gwbl yn ne Cymru, yn anad dim ym Morgannwg, Sir Fynwy a Sir Gaerfyrddin, gyda dim ond un neu ddau o adroddiadau amdani erioed yn y gogledd.[[cite:" + _K + "mw]] Rhedai ei thymor o Ddydd Nadolig drwy Nos Ystwyll. Mewn rhai mannau âi yn ei blaen hyd yr Hen Galan. Yn ei hanes am y Fari, rhydd Amgueddfa Cymru’r dyddiad fel 13 Ionawr.[[cite:" + _K + "mw]] Nid hi oedd yr unig ymwelydd yr adeg honno. Ar fore Calan âi plant Cymru allan yn gynnar o ddrws i ddrws i hel calennig, rhodd y Flwyddyn Newydd, llawer ohonynt yn cario afal a thair ffon ynddo a bocs a chnau cyll arno, gan ganu penillion byr i ddymuno blwyddyn dda i bob teulu a chael bwyd, rhoddion neu geiniogau yn dâl.[[cite:" + _K + "cal]] Llanwai’r Fari liw nos a’r galennig yn y bore y tymor cyfan â chân.",
    "Daw’r hanes cynharaf am y Fari y gŵyr yr amgueddfa amdano o 1798, blwyddyn taith y Parchedig J. Evans, a cheir y sôn cyntaf amdani mewn print yn ei A Tour through Part of North Wales, a gyhoeddwyd yn 1800.[[cite:" + _K + "mw," + _K + "horn]] Roedd yr arfer eisoes yn adnabyddus pan ymddangosodd gyntaf mewn print yn 1800. Y bedwaredd ganrif ar bymtheg oedd ei hoes fawr. Geilw’r amgueddfa y blynyddoedd o tua 1850 hyd 1920 yn flynyddoedd mawr pennau’r ceffylau, pan oedd gan blwyf ar ôl plwyf yn y de ei Fari ei hun a’i Harweinydd enwog ei hun.[[cite:" + _K + "mw]]",
    "!! holy-llandaff",
    "Gallai Marie Trevelyan, gan ysgrifennu tua 1909, enwi lleoedd lle cerddai’r Gaseg Lwyd o hyd. Rhoddai dinas Llandaf, meddai, bob blwyddyn y perfformwyr ar gyfer arfer ymweld Nadolig o fath y Fari Lwyd, a sawl hen arfer Cymreig ynghlwm wrtho; roedd gan Drecynon, yn Aberdâr, ei Mari mor ddiweddar ag 1900 neu wedi hynny; ac roedd gan Lanilltud Fawr ei Mari, a ymwelai â sawl lle ym Mro Morgannwg.[[cite:" + _K + "trev]] Rhestr anrhydedd yw ei rhestr: dinas gadeiriol, tref haearn a hen bentref y saint, yn cadw’r un arfer canol gaeaf.",
    "!! place-llanilltud",
    "## Yr Awduron a Gadwodd ei Phenillion",
    "Mae’r Fari yn ddyledus iawn i un gŵr a’i cofnododd. Roedd William Roberts, a adwaenid wrth ei enw barddol Nefydd, yn weinidog gyda’r Bedyddwyr, yn argraffydd, yn awdur ac yn eisteddfodwr, ac o 1845 bu’n gwasanaethu capel Salem ym Mlaenau Gwent yn Sir Fynwy.[[cite:" + _K + "nef"
    + "]] Yn eisteddfod y Fenni ar 11 a 12 Hydref 1848 enillodd y wobr am yr hanes gorau am darddiad y Fari Lwyd.[[cite:" + _K + "arch]] Yn 1852 cyhoeddodd yng Nghaerfyrddin lyfr ar hen arferion Cymru, Crefydd yr Oesoedd Tywyll, ac ynddo argraffodd y traethawd buddugol o eisteddfod y Fenni ar y Fari Lwyd, gyda nodiadau ar lawer o arferion tebyg.[[cite:" + _K + "nef]]",
    "Disgrifiodd Nefydd y Fari yn fanwl a chofnodi ugain o’i phenillion.[[cite:" + _K + "folk]] Fel gweinidog gobeithiai y gadewid yr hen arfer i’r hynafiaethwyr, ond gwnaeth ei lyfr gofalus yr union gyferbyn: cadwodd eiriau’r Fari’n ddiogel i’r cenedlaethau a fyddai un dydd yn dod â hi’n ôl. Mae ugain o’i phenillion yno o hyd yn ei dudalennau, ac mae’n iawn y cofir ei enw â diolch.",
    "Mae’n gweddu hefyd mai o’r Fenni y daeth y traethawd buddugol. Amcan yr eisteddfodau a gynhaliwyd yno gan Gymreigyddion y Fenni yn y 1830au a’r 1840au oedd casglu ac anrhydeddu popeth Cymreig, y delyn, y wisg, yr hen lawysgrifau, ac arferion y bobl. Cymerodd y Fari Lwyd ei lle ymhlith trysorau’r genedl.",
    "Ysgrifennodd eraill amdani hefyd. Casglodd Marie Trevelyan, y dyfynnir o’i llyfr o 1909 uchod, atgofion hen bobl Morgannwg a chofnodi trefn yr arfer, yr her a’r ateb, y wledd a’r arian a adewid ym mag yr Arweinydd.[[cite:" + _K + "trev]] Gosododd Trefor M. Owen, gan ysgrifennu yn yr Amgueddfa Werin yn 1959, y Fari ymhlith arferion mawr blwyddyn Cymru, a’i Welsh Folk Customs yw’r lle gorau i ddechrau o hyd.[[cite:" + _K + "owen]]",
    "## Y Blynyddoedd Prin",
    "Yn hanner cyntaf yr ugeinfed ganrif aeth y Gaseg Lwyd yn brin. Rhydd yr amgueddfa ddau reswm. Wrth i lai o bobl mewn rhannau o’r de siarad Cymraeg, gallai llai o deuluoedd ateb y pwnco, gan mai yn Gymraeg y cenid yr ymryson bron bob amser. Enillodd rhai o bartïon y Fari enw am fod yn swnllyd ac yn feddw, a gwgid ar hynny wrth i’r capeli dyfu’n gryfach.[[cite:" + _K + "mw]] Roedd partïon y Fari yn gyffredin o hyd yn y 1920au a’r 1930au, ond erbyn y 1960au dim ond ychydig a ddaliai ati, mewn lleoedd fel Pentyrch a Phencoed.[[cite:" + _K + "folk]]",
    "Mae’n werth dweud yn blaen na fu farw’r Fari am i bobl beidio â’i charu. Yng nghartrefi ac yng nghof y Cymry nid aeth hi byth ymaith, ac nid oedd y bwlch yn fyrrach yn unman nag yn Llangynwyd.[[cite:" + _K + "llan]]",
    "## Llangynwyd yn Cadw’r Ffydd",
    "Llangynwyd, pentref ar ben bryn uwchben Maesteg yn hen ardal Tir Iarll, yw cadarnle mawr y Fari. Wedi seibiant byr, roedd y Fari’n ôl yn Llangynwyd erbyn y 1960au.[[cite:" + _K + "llan," + _K + "horn]] Yno mae’n dal i fynd allan bob Dydd Calan yn yr hyn a eilw Mari Arts yn ei ffurf buraf: cyrhaedda’r parti, cân yr hen benillion cyrraedd, ac ymladd y pwnco â’r teulu cyn gadael y Fari i mewn.[[cite:" + _K + "folk," + _K + "horn]] Mae’r Fari o Langynwyd yn yr amgueddfa genedlaethol, yn ei rhubanau, ei thinsel a’i chlychau, yn ein hatgoffa mor falch y cadwodd y plwyf ei Gaseg Lwyd.[[cite:" + _K + "obj]]",
    "Mae Llangynwyd yn gartref addas. Mae’r pentref yn enwog yn nhraddodiad Cymru fel cartref Merch Cefn Ydfa a Wil Hopcyn, ac mae wedi bod yn lle ers tro lle trysorid yr hen ganeuon a’r hen ffyrdd. Pan ddaeth y Fari’n ôl i weddill Cymru, at Langynwyd yr edrychai pobl i weld sut y gwneid y peth yn iawn.",
    "## Y Gaseg Lwyd yn Marchogaeth Eto",
    "O’r 1970au dechreuodd y Fari Lwyd ddod yn ôl, yn gyntaf i un dref, yna i un arall.[[cite:" + _K + "horn]] Yn Llantrisant roedd yr hen Fari wedi pylu tua dechrau’r Ail Ryfel Byd, a daeth y clwb gwerin lleol â hi’n ôl yn null y gwreiddiol.[[cite:" + _K + "folk]] Roedd Llantrisant yn rhan o adfywiad a ledodd ledled Cymru. I nodi’r mileniwm, gwnaeth Aberystwyth y Fari Lwyd fwyaf yn y byd.[[cite:" + _K + "horn]]",
    "Heddiw sonia’r amgueddfa am ddiddordeb cynyddol yn y Fari Lwyd yn y blynyddoedd diwethaf, a chynnydd yn y grwpiau sy’n ei pherfformio drwy Gymru gyfan, y gogledd yn ogystal â’r de.[[cite:" + _K + "mw]] Mae’n cerdded strydoedd Caerdydd ac Abertawe, mae’n ymweld â thafarndai a neuaddau pentref, ac mae wedi mynd ymhellach lle bynnag y casgla Cymry yn y gaeaf. Mae plant ysgol yn gwneud Mariau eu hunain yn y dosbarth. Ac mae Amgueddfa Werin Cymru, Sain Ffagan, yn ei llwyfannu yn ei rhaglen aeaf, ymhlith yr hen ffermdai a’r bythynnod a fu’n gartref iddi.[[cite:" + _K + "mw]]",
    "!! place-stfagans",
    "Mae’r partïon Mari newydd wedi dysgu’r hen benillion eto, o hen dudalennau printiedig fel rhai Nefydd ac o’r caneuon a gadwodd Llangynwyd. Mae rhai teuluoedd yn ymarfer eu hatebion am wythnosau cyn i’r Fari alw, fel y gellir ymladd y pwnco’n iawn, yn Gymraeg, fel y gwnaed bron bob amser. Mewn ffordd fach, mae’r Gaseg Lwyd wedi helpu’r iaith hefyd, oherwydd nid oes gwell rheswm dros ddysgu ychydig linellau o farddoniaeth Gymraeg na sefyll ar garreg drws am hanner nos ac ennill brwydr ffraethineb â cheffyl.",
    "## Darllen Rhagor",
    "Dengys erthygl Amgueddfa Cymru ar y Fari Lwyd, gyda’i Chasgliadau Ar-lein, hen Fariau’r amgueddfa, yn eu plith y Fari o Langynwyd. Rhydd Welsh Folk Customs Trefor M. Owen ei lle i’r arfer ym mlwyddyn Cymru. Yn Crefydd yr Oesoedd Tywyll Nefydd o 1852 ceir traethawd buddugol y Fenni, ac mae Folk-Lore and Folk-Stories of Wales Marie Trevelyan o 1909 i’w ddarllen am ddim ar-lein. Mae Amgueddfa Horniman yn Llundain a Mari Arts ill dwy yn adrodd hanes ei dychweliad.",
    "Y Fari Lwyd yw’r peth llonnaf ym mlwyddyn Cymru. Cerir penglog, llen ac ychydig rubanau drwy dywyllwch canol gaeaf gan ddynion a all lunio pennill yn gynt nag y gall y rhan fwyaf o bobl siarad, at ddrws nad yw’n agor ond i’r gwell bardd. Bu bron iddi adael Cymru, a daeth yn ôl yn gryfach. Bob gaeaf clywir y gnoc honno a nodau cyntaf ‘Wel dyma ni’n dwad’ eto wrth ddrysau Cymru: mae Cymru’n dal i ganu, ac yn dal i ennill.",
]

STORY = dict(id="mari-lwyd", era="revival", art="book", mins=11, figs={},
  people=[], places=["stfagans"],
  links=[("story-nos-galan-races.html", "The Nos Galan races", "Rasys Nos Galan"),
         ("place-stfagans.html", "St Fagans National Museum of History", "Amgueddfa Werin Cymru, Sain Ffagan"),
         ("story-chapels.html", "Chapels of Wales", "Capeli Cymru"),
         ("story-eisteddfod.html", "The Eisteddfod", "Yr Eisteddfod"),
         ("story-cottages.html", "Cottages of Wales", "Bythynnod Cymru"),
         ("story-welsh-revival.html", "Yma o Hyd: how the Welsh language came back", "Yma o Hyd: sut y daeth y Gymraeg yn ôl")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The Mari Lwyd is a horse’s skull dressed in ribbons and a white sheet, carried from door to door in south Wales between Christmas and Twelfth Night. Her party sings for entry and the household answers in verse. Nearly lost, she came proudly back from Llangynwyd to all Wales.",
  sumCy="Penglog ceffyl mewn rhubanau a llen wen yw’r Fari Lwyd, a gerir o ddrws i ddrws yn ne Cymru rhwng y Nadolig a Nos Ystwyll. Cân ei pharti am gael dod i mewn, ac etyb y teulu ar gân. Bu bron ei cholli, ond daeth yn ôl yn falch o Langynwyd i Gymru gyfan.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "mari-lwyd": dict(cy_slug="mari-lwyd", picture="c:Mari Lwyd at Llangynwyd in the early 20th century.jpg",
        related=["chapels", "eisteddfod", "cottages", "cadrawd"],
        subjects=[], dwb=[],
        refs=[(_W, "Amgueddfa Cymru – Museum Wales", "Winter Folklore and Tradition: The Mari Lwyd", "online",
               "The national museum’s account of the Mari, her party, the pwnco and her return.",
               "Hanes yr amgueddfa genedlaethol am y Fari, ei pharti, y pwnco a’i dychweliad.", _MW),
              (_O, "William Roberts (Nefydd)", "Crefydd yr Oesoedd Tywyll", "Carmarthen, 1852",
               "With the Abergavenny eisteddfod’s prize essay on the Mari Lwyd and her verses.",
               "Gyda thraethawd buddugol eisteddfod y Fenni ar y Fari Lwyd a’i phenillion.", ""),
              (_B, "Trefor M. Owen", "Welsh Folk Customs", "National Museum of Wales, 1959",
               "The customs of the Welsh year, the Mari Lwyd among them, from the Welsh Folk Museum’s records.",
               "Arferion blwyddyn Cymru, y Fari Lwyd yn eu plith, o gofnodion yr Amgueddfa Werin.", ""),
              (_W, "Horniman Museum and Gardens", "The mystery of Mari Lwyd", "online",
               "The name, the first printed mention and the revival from Llangynwyd to Aberystwyth.",
               "Yr enw, y sôn printiedig cyntaf a’r adfywiad o Langynwyd i Aberystwyth.", _HORN),
              (_W, "Mari Arts", "Y Fari Lwyd", "folkwales.org.uk",
               "Llangynwyd’s New Year’s Day Mari, Nefydd’s twenty verses and the Llantrisant revival.",
               "Mari Dydd Calan Llangynwyd, ugain pennill Nefydd ac adfywiad Llantrisant.", _FOLK)]),
}
