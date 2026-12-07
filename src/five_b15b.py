"""Five-minute top-ups, batch b15b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LEWIS = ("Lewis 1849", "Lewis 1849")
_LEWIS_BY = ("Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)",
             "Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)")
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_CADW = ("Cadw", "Cadw")
_CADW_BY = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_CADW_URL = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id="


# ================================================================ people/ceri-richards
_c("f15b-wao-ceri", ("Welsh Arts Archive", "Archif Celf Cymru"),
   "Ceri Richards: ‘a great Welsh artist’, a new book by Mel Gooding",
   ("Welsh Arts Archive (Art On-Line Wales), on Mel Gooding’s Ceri Richards (2002)",
    "Archif Celf Cymru (Art On-Line Wales), am Ceri Richards gan Mel Gooding (2002)"),
   ("Gooding calls Richards a draughtsman of genius and a painter of rare energy and imagination, whose life-long engagement "
    "with modern European art began at the Royal College of Art in the mid-1920s; he read Kandinsky and responded to Picasso, "
    "Matisse and Ernst, and later Rubens and Delacroix; his imagination was fed by close attention to the forms of the natural "
    "world; his 1930s reliefs and paintings are a major contribution to symbolic surrealism and rank with the best European art "
    "of the period; much of his 1940s work gave a surrealist turn to an imagery that identified the war with the cyclic drama of "
    "nature, drawing on Rubens’s Rape of the Sabines, Delacroix’s Lion Hunt and the poetry of Dylan Thomas; in the late 1940s and "
    "early 1950s he painted music rooms, London costermongers and, for the 1951 Festival, Trafalgar Square; after the Cathédrale "
    "engloutie seascapes he painted Debussy’s Clair de Lune and Jardins sous la pluie, lighter and more graphic; recurring motifs: "
    "the human form, the arabesque, rocks and plants, sun, moon and roundel, seed-pod, leaf and flower, and musical instruments, "
    "especially the piano, tied to the cycles of nature and of human life and to the necessity of art; a graphic gift matching "
    "Delacroix, Matisse and Picasso; he represented Great Britain at the Venice Biennale in 1962; a gallery at the Glynn Vivian, "
    "Swansea, is dedicated to him.",
    "Mae Gooding yn galw Richards yn ddrafftsmon athrylithgar ac yn arlunydd o egni a dychymyg prin, y dechreuodd ei ymwneud "
    "oes â chelf fodern Ewrop yn y Coleg Celf Brenhinol yng nghanol y 1920au; darllenodd Kandinsky ac ymateb i Picasso, Matisse "
    "ac Ernst, ac yn ddiweddarach i Rubens a Delacroix; bwydid ei ddychymyg gan sylw manwl i ffurfiau byd natur; mae ei "
    "gerfweddau a’i luniau o’r 1930au yn gyfraniad mawr i swrealaeth symbolaidd ac ymhlith celf orau Ewrop y cyfnod; rhoddodd "
    "llawer o’i waith yn y 1940au dro swrealaidd i ddelweddau a uniaethai’r rhyfel â chylch natur, gan dynnu ar Rape of the "
    "Sabines Rubens, Lion Hunt Delacroix a barddoniaeth Dylan Thomas; ddiwedd y 1940au a dechrau’r 1950au peintiodd ystafelloedd "
    "cerdd, gwerthwyr stryd Llundain ac, ar gyfer Gŵyl 1951, Sgwâr Trafalgar; wedi morluniau’r Cathédrale engloutie peintiodd Clair "
    "de Lune a Jardins sous la pluie Debussy, yn ysgafnach ac yn fwy graffig; motiffau cyson: y ffurf ddynol, yr arabésg, creigiau "
    "a phlanhigion, haul, lleuad a chylch, coden hadau, deilen a blodyn, ac offerynnau cerdd, yn enwedig y piano, yn perthyn i "
    "gylchoedd natur a bywyd dyn ac i anghenraid celf; dawn linell i’w chymharu â Delacroix, Matisse a Picasso; cynrychiolodd "
    "Brydain Fawr yn Biennale Fenis yn 1962; mae oriel yn y Glynn Vivian, Abertawe, wedi’i chysegru iddo."),
   "https://welshartsarchive.org.uk/richards_article.htm")

ADD["person:ceri-richards"] = dict(
    en=[
        "## A Painter Who Learnt From the Masters",
        "When the Tate showed his life’s work in 1981, visitors could see how widely his eye had ranged. The critic Mel Gooding, "
        "who wrote a book about him in 2002, calls him a draughtsman of genius and a painter of rare energy and imagination. His "
        "long engagement with the modern art of Europe began at the Royal College of Art in the mid-1920s. He read Kandinsky and "
        "was deeply moved by him, and he answered with keen intelligence the work of Picasso, Matisse and Max Ernst. Later he "
        "widened his range again, to take in the old masters Rubens and Delacroix.[[cite:f15b-wao-ceri]]",
        "Gooding counts the reliefs and paintings Richards made in the 1930s as a major contribution to symbolic surrealism, among "
        "the best European art of that time. And through all his changes of style, his restless imagination was fed by close and "
        "patient attention to the forms and the energies of the natural world, the same world of tide, leaf and stone that he had "
        "known as a boy on the edge of Gower.[[cite:f15b-wao-ceri]]",
        "## War and the Turning of the Seasons",
        "That love of nature carried him through the war years in Cardiff. Much of his work of the 1940s gave a surrealist turn to "
        "pictures of upheaval, in which he linked the great disaster of the war with the endless cycle of nature, of growth, death "
        "and new life.[[cite:f15b-wao-ceri]]",
        "He found the same great themes in older art and in poetry: in Rubens’s Rape of the Sabines, in Delacroix’s Lion Hunt, and "
        "in the poems of his friend Dylan Thomas. Out of them, Gooding writes, he made a complex and utterly original response, as a "
        "poet might, to the events of his own time.[[cite:f15b-wao-ceri]]",
        "## Music Rooms and London Streets",
        "After the war his mood grew brighter. In the late 1940s and early 1950s he painted and drew music rooms, the costermongers "
        "who sold fruit and vegetables from their barrows in the London streets, and, for the Festival of Britain in 1951, "
        "Trafalgar Square. In these pictures, Gooding writes, brilliant colour, broken light and an exuberant music for the eye "
        "became part of the joy of home and city.[[cite:f15b-wao-ceri]]",
        "Music never left him. After his great seascapes on Debussy’s La Cathédrale engloutie, he turned to other pieces by the "
        "same composer, Clair de Lune and Jardins sous la pluie, gardens in the rain, in paintings lighter in mood and more like "
        "drawings in their handling.[[cite:f15b-wao-ceri]]",
        "## The Signs He Returned To",
        "For all the changes of style, one thread runs through his whole life’s work. It lies in the shapes and signs he came back "
        "to again and again: the human form, the arabesque, rocks and plants, the sun and the moon, the roundel, the seed-pod, the "
        "leaf and the flower, and musical instruments, above all the piano. They belong to the great cycles of nature and of human "
        "life, and to the other great theme of his work, that art is something people cannot live without.[[cite:f15b-wao-ceri]]",
        "Like Delacroix, Matisse and Picasso, whom he studied so closely, he had a rare gift of line, and it gave his pictures their "
        "clarity and their certainty. In 1962 he represented Great Britain at the Venice Biennale. Today a gallery of the Glynn "
        "Vivian in Swansea, where his first solo exhibition was held in 1930, is given over to his work, so that the tinplate "
        "worker’s son from Dunvant has a room of his own in the town where he first learnt to draw.[[cite:f15b-wao-ceri]]",
    ],
    cy=[
        "## Arlunydd a ddysgodd gan y meistri",
        "Pan ddangosodd y Tate waith ei oes yn 1981, gallai’r ymwelwyr weld mor eang y bu ei olwg. Mae’r beirniad Mel Gooding, a "
        "ysgrifennodd lyfr amdano yn 2002, yn ei alw’n ddrafftsmon athrylithgar ac yn arlunydd o egni a dychymyg prin. Dechreuodd "
        "ei ymwneud hir â chelf fodern Ewrop yn y Coleg Celf Brenhinol yng nghanol y 1920au. Darllenodd Kandinsky a chael ei gyffwrdd "
        "yn ddwfn ganddo, ac atebodd waith Picasso, Matisse a Max Ernst â deall craff. Yn ddiweddarach lledodd ei gwmpas eto, i "
        "gynnwys yr hen feistri Rubens a Delacroix.[[cite:f15b-wao-ceri]]",
        "Mae Gooding yn cyfrif y cerfweddau a’r lluniau a wnaeth Richards yn y 1930au yn gyfraniad mawr i swrealaeth symbolaidd, "
        "ymhlith celf orau Ewrop yn y cyfnod hwnnw. A thrwy ei holl newidiadau arddull, bwydid ei ddychymyg aflonydd gan sylw manwl "
        "ac amyneddgar i ffurfiau ac egnïon byd natur, yr un byd o lanw, deilen a charreg ag a adwaenai’n fachgen ar ymyl Gŵyr.[[cite:f15b-wao-ceri]]",
        "## Rhyfel a throad y tymhorau",
        "Cariodd y cariad hwnnw at natur ef drwy flynyddoedd y rhyfel yng Nghaerdydd. Rhoddodd llawer o’i waith yn y 1940au dro "
        "swrealaidd i luniau o gythrwfl, lle cysylltodd drychineb mawr y rhyfel â chylch diddiwedd natur, o dyfiant, angau a bywyd "
        "newydd.[[cite:f15b-wao-ceri]]",
        "Cafodd yr un themâu mawr mewn celf hŷn ac mewn barddoniaeth: yn Rape of the Sabines Rubens, yn Lion Hunt Delacroix, ac yng "
        "ngherddi ei gyfaill Dylan Thomas. Ohonynt, medd Gooding, lluniodd ymateb cymhleth a hollol wreiddiol, fel y gallai bardd ei "
        "wneud, i ddigwyddiadau ei oes ei hun.[[cite:f15b-wao-ceri]]",
        "## Ystafelloedd cerdd a strydoedd Llundain",
        "Wedi’r rhyfel goleuodd ei hwyliau. Ddiwedd y 1940au a dechrau’r 1950au peintiodd a lluniodd ystafelloedd cerdd, y "
        "gwerthwyr a werthai ffrwythau a llysiau o’u berfâu ar strydoedd Llundain, ac, ar gyfer Gŵyl Prydain yn 1951, Sgwâr "
        "Trafalgar. Yn y lluniau hyn, medd Gooding, daeth lliw llachar, goleuni toredig a cherddoriaeth hael i’r llygad yn rhan o "
        "lawenydd cartref a dinas.[[cite:f15b-wao-ceri]]",
        "Ni adawodd cerddoriaeth ef byth. Wedi ei forluniau mawr ar La Cathédrale engloutie Debussy, trodd at ddarnau eraill gan yr "
        "un cyfansoddwr, Clair de Lune a Jardins sous la pluie, gerddi yn y glaw, mewn lluniau ysgafnach eu naws ac yn debycach i "
        "ddarluniau yn eu trin.[[cite:f15b-wao-ceri]]",
        "## Yr arwyddion y dychwelai atynt",
        "Er yr holl newidiadau arddull, mae un edau’n rhedeg drwy holl waith ei oes. Fe’i ceir yn y siapiau a’r arwyddion y deuai’n "
        "ôl atynt dro ar ôl tro: y ffurf ddynol, yr arabésg, creigiau a phlanhigion, yr haul a’r lleuad, y cylch, y goden hadau, y "
        "ddeilen a’r blodyn, ac offerynnau cerdd, yn anad dim y piano. Maent yn perthyn i gylchoedd mawr natur a bywyd dyn, ac i "
        "thema fawr arall ei waith, fod celf yn rhywbeth na all pobl fyw hebddo.[[cite:f15b-wao-ceri]]",
        "Fel Delacroix, Matisse a Picasso, a astudiodd mor fanwl, roedd ganddo ddawn linell brin, a rhoddodd honno eu heglurder a’u "
        "sicrwydd i’w luniau. Yn 1962 cynrychiolodd Brydain Fawr yn Biennale Fenis. Heddiw mae un o orielau’r Glynn Vivian yn "
        "Abertawe, lle cynhaliwyd ei arddangosfa unigol gyntaf yn 1930, wedi’i rhoi i’w waith, fel bod gan fab y gweithiwr tun o "
        "Dreforgan ystafell ei hun yn y dref lle dysgodd dynnu llun gyntaf.[[cite:f15b-wao-ceri]]",
    ],
)


# ================================================================ people/cawrdaf
_c("f15b-cadw-abererch", _CADW, "Church of St Cawrdaf, Abererch (listed building 4317, Grade I)", _CADW_BY,
   ("The parish church stands in a large churchyard with slate tombstones at the W end of Abererch village; dedicated to "
    "Cawrdaf, a C6 royal saint from St Illtud’s college, probably a missionary to these parts as a disciple of St Seiriol; "
    "first recorded in the Norwich Taxatio of 1254, belonging to the Priory of Beddgelert; the present building is C14, on the "
    "site of an earlier one, extended E in the late C15 with a N aisle added in the early C16; stones in the W end of the nave "
    "floor said to be footings of a C13 church; nave and chancel of 10 roof bays with arch-braced collar-beam trusses on stone "
    "corbels; a 4-bay arcade of octagonal columns to the N aisle; in the N aisle a very fine C15 group of 5 stalls with "
    "misericords carved with roses and lilies and arms carved with upturned masks, and a book desk 3 stalls long with a carved "
    "frontal and a pew end of two clerics back to back each with a shield; the stalls are claimed to have come from Clynnog or "
    "from Bardsey; in the chancel an important C13 slab with a stepped cross over a shield with a diagonal sword.",
    "Saif eglwys y plwyf mewn mynwent fawr â cherrig beddau llechi ym mhen gorllewinol pentref Abererch; cysegrwyd hi i Gawrdaf, "
    "sant brenhinol o’r 6ed ganrif o goleg Illtud, cenhadwr i’r parthau hyn fel disgybl i Seiriol mae’n debyg; fe’i cofnodwyd gyntaf "
    "yn Nhrethiad Norwich 1254, yn eiddo i Briordy Beddgelert; o’r 14eg ganrif y mae’r adeilad presennol, ar safle un cynharach, "
    "a estynnwyd tua’r dwyrain ddiwedd y 15fed ganrif gydag ystlys ogleddol ddechrau’r 16eg; dywedir mai sylfeini eglwys o’r "
    "13eg ganrif yw cerrig ym mhen gorllewinol llawr corff yr eglwys; corff a changell o 10 bae to â chyplau trawst-croes ar "
    "gorbelau carreg; arcêd 4 bae o golofnau wythochrog i’r ystlys ogleddol; yn yr ystlys grŵp gwych o 5 sedd gôr o’r 15fed "
    "ganrif â misericordiau wedi’u cerfio â rhosynnau a lilïau a breichiau â mygydau, a desg lyfrau 3 sedd o hyd â blaen cerfiedig "
    "a phen côr o ddau glerig gefn wrth gefn pob un â tharian; honnir i’r seddau ddod o Glynnog neu o Enlli; yn y gangell slab "
    "pwysig o’r 13eg ganrif â chroes risiog dros darian â chleddyf ar draws."),
   _CADW_URL + "4317")
_c("f15b-lewis-abererch", _LEWIS, "Abererch", _LEWIS_BY,
   ("Abererch, a parish of 1613 inhabitants, 1½ mile from Pwllheli, on the sea-shore near the mouth of the river Eirch, from "
    "which it received its name; the church, dedicated to St Cawrdav, is an ancient and spacious building, twenty-six yards long "
    "and thirteen broad, of nave, north aisle and chancel, with two eastern windows enriched with tracery and stained glass; a "
    "very ancient monument of a figure in armour at the north side of the altar, without inscription; the MSS. of the celebrated "
    "Robert Vaughan say that the tomb of Thomas de Pyveliston or Puleston is at Abereirch.",
    "Abererch, plwyf o 1613 o drigolion, milltir a hanner o Bwllheli, ar lan y môr ger aber afon Erch, a roes ei henw iddo; mae’r "
    "eglwys, a gysegrwyd i Sant Cawrdaf, yn adeilad hynafol ac eang, chwe llath ar hugain o hyd a thair ar ddeg o led, o gorff, "
    "ystlys ogleddol a changell, â dwy ffenestr ddwyreiniol gyfoethog eu rhwyllwaith a’u gwydr lliw; cofeb hynafol iawn o ffigur "
    "mewn arfwisg ar ochr ogleddol yr allor, heb arysgrif; dywed llawysgrifau’r enwog Robert Vaughan fod bedd Thomas de "
    "Pyveliston neu Puleston yn Abererch."),
   _BHO + "pp1-12")
_c("f15b-cadw-llangoed", _CADW, "Church of St Cawdraf, Llangoed (listed building 5516, Grade II)", _CADW_BY,
   ("Listed in the Norwich Taxation of 1254; the only part suggesting use of the site then is a reset C12 cross slab, an incised "
    "cross on a base of 2 steps, forming the step to the doorway of the N transept; the N transept is early C17, dated 1612; the "
    "main body was built by Henry Kennedy, architect of Bangor, in 1881, perhaps on the foundations of the earlier church; the "
    "early C17 pulpit has an inscription ‘IN THE NAME OF IESUS. AMEN’ and the date 1622.",
    "Fe’i rhestrwyd yn Nhrethiad Norwich 1254; yr unig ran sy’n awgrymu defnyddio’r safle bryd hynny yw slab croes o’r 12fed "
    "ganrif wedi’i hailosod, croes wedi’i naddu ar sail o 2 ris, sy’n ffurfio gris drws y transept gogleddol; o ddechrau’r 17eg "
    "ganrif y mae’r transept gogleddol, dyddiedig 1612; codwyd prif gorff yr eglwys gan Henry Kennedy, pensaer o Fangor, yn 1881, "
    "efallai ar sylfeini’r eglwys gynharach; mae ar y pulpud o ddechrau’r 17eg ganrif arysgrif ‘IN THE NAME OF IESUS. AMEN’ a’r "
    "dyddiad 1622."),
   _CADW_URL + "5516")

ADD["person:cawrdaf"] = dict(
    en=[
        "## The Church of Abererch",
        "The church where those candles burned still stands at the western end of Abererch village, in a large churchyard full of "
        "slate gravestones. Cadw records that it is dedicated to Cawrdaf, a royal saint of the sixth century from the college of "
        "Saint Illtud, who probably came to these parts as a disciple of Saint Seiriol.[[cite:f15b-cadw-abererch]]",
        "The church is first recorded in the Norwich Taxation of 1254, when it belonged to the priory of Beddgelert. The building "
        "that stands today was raised in the fourteenth century on the site of an earlier one, and stones at the west end of the "
        "nave floor are said to be the footings of a church of the thirteenth century. In the late fifteenth century it was "
        "lengthened to the east, and early in the sixteenth century a large north aisle was added.[[cite:f15b-cadw-abererch]]",
        "When Samuel Lewis described it in 1849, Abererch was a parish of 1,613 people by the sea, near the mouth of the river Erch "
        "from which it took its name, a mile and a half from Pwllheli. He called the church of Saint Cawrdaf an ancient and spacious "
        "building, twenty-six yards long and thirteen broad, with a nave, a north aisle and a chancel, and its two east windows were "
        "rich with tracery and coloured glass.[[cite:f15b-lewis-abererch]]",
        "## The Stalls of the North Aisle",
        "Inside, the church keeps treasures of the late Middle Ages. Ten bays of old timber roof, with arch-braced trusses resting on "
        "stone corbels, run over the nave and chancel, and four arches on eight-sided columns open into the north aisle.[[cite:f15b-cadw-abererch]]",
        "In that aisle stands a very fine group of five stalls of the fifteenth century. Their misericords, the small ledges under "
        "the tip-up seats, are carved with roses and lilies, and their arms with upturned masks. With them goes a book desk three "
        "stalls long, with a carved front, and a pew end in the shape of two clerics standing back to back, each holding a shield. "
        "It has been said that the stalls came from the pilgrim church of Clynnog, or from Ynys Enlli.[[cite:f15b-cadw-abererch]]",
        "In the chancel lies an important slab of the thirteenth century, carved with a stepped cross over a shield and a sword.[[cite:f15b-cadw-abererch]] "
        "Lewis noticed another old monument, a figure in armour by the altar with no inscription, and he recorded that the "
        "manuscripts of the great antiquary Robert Vaughan place the tomb of Thomas de Puleston at Abererch.[[cite:f15b-lewis-abererch]]",
        "## Llangoed in Môn",
        "Cawrdaf’s name travelled north across the Menai too. The little church at Llangoed, near Penmon in Môn, is still his church, "
        "listed by Cadw as the Church of Saint Cawdraf, and like Abererch it appears in the Norwich Taxation of 1254.[[cite:f15b-cadw-llangoed]]",
        "The oldest thing there is a cross slab of the twelfth century, a cross cut on a base of two steps, which now forms the step "
        "of the doorway into the north transept. That transept was built in 1612. The main church was rebuilt in 1881 by the Bangor "
        "architect Henry Kennedy, perhaps on the old foundations, and inside is a carved pulpit dated 1622, with the words ‘In the "
        "name of Iesus. Amen’.[[cite:f15b-cadw-llangoed]]",
        "So the saint whom the Triads counted a chief minister of the Isle of Britain is still remembered at both ends of Gwynedd: in "
        "the great church of Abererch, with his well and his stone chair close by, and in the small church of Llangoed, where a "
        "cross cut eight hundred years ago still lies at the door.[[cite:f15b-cadw-abererch,f15b-cadw-llangoed]]",
    ],
    cy=[
        "## Eglwys Abererch",
        "Mae’r eglwys lle llosgai’r canhwyllau hynny yn sefyll o hyd ym mhen gorllewinol pentref Abererch, mewn mynwent fawr yn llawn "
        "o gerrig beddau llechi. Mae Cadw yn cofnodi iddi gael ei chysegru i Gawrdaf, sant brenhinol o’r chweched ganrif o goleg "
        "Illtud Sant, a ddaeth i’r parthau hyn yn ddisgybl i Seiriol Sant mae’n debyg.[[cite:f15b-cadw-abererch]]",
        "Fe gofnodir yr eglwys gyntaf yn Nhrethiad Norwich 1254, pan oedd yn eiddo i briordy Beddgelert. Codwyd yr adeilad sy’n sefyll "
        "heddiw yn y bedwaredd ganrif ar ddeg ar safle un cynharach, a dywedir mai sylfeini eglwys o’r drydedd ganrif ar ddeg yw’r "
        "cerrig ym mhen gorllewinol llawr y corff. Ddiwedd y bymthegfed ganrif fe’i hestynnwyd tua’r dwyrain, a dechrau’r unfed ganrif "
        "ar bymtheg ychwanegwyd ystlys ogleddol fawr.[[cite:f15b-cadw-abererch]]",
        "Pan ddisgrifiodd Samuel Lewis y lle yn 1849, plwyf o 1,613 o bobl ar lan y môr oedd Abererch, ger aber afon Erch a roes ei "
        "henw iddo, filltir a hanner o Bwllheli. Galwodd eglwys Sant Cawrdaf yn adeilad hynafol ac eang, chwe llath ar hugain o hyd a "
        "thair ar ddeg o led, gyda chorff, ystlys ogleddol a changell, ac roedd ei dwy ffenestr ddwyreiniol yn gyfoethog o rwyllwaith "
        "a gwydr lliw.[[cite:f15b-lewis-abererch]]",
        "## Seddau’r ystlys ogleddol",
        "Y tu mewn, mae’r eglwys yn cadw trysorau o ddiwedd yr Oesoedd Canol. Mae deg bae o hen do pren, â chyplau bwaog yn gorffwys "
        "ar gorbelau carreg, yn rhedeg dros y corff a’r gangell, a phedwar bwa ar golofnau wythochrog yn agor i’r ystlys ogleddol.[[cite:f15b-cadw-abererch]]",
        "Yn yr ystlys honno saif grŵp gwych iawn o bum sedd gôr o’r bymthegfed ganrif. Mae eu misericordiau, y silffoedd bach dan y "
        "seddau codi, wedi’u cerfio â rhosynnau a lilïau, a’u breichiau â mygydau wyneb i fyny. Gyda hwy mae desg lyfrau dair sedd o "
        "hyd, â blaen cerfiedig, a phen côr ar lun dau glerig yn sefyll gefn wrth gefn, pob un yn dal tarian. Dywedwyd i’r seddau ddod "
        "o eglwys bererindod Clynnog, neu o Ynys Enlli.[[cite:f15b-cadw-abererch]]",
        "Yn y gangell gorwedd slab pwysig o’r drydedd ganrif ar ddeg, wedi’i gerfio â chroes risiog dros darian a chleddyf.[[cite:f15b-cadw-abererch]] "
        "Sylwodd Lewis ar hen gofeb arall, ffigur mewn arfwisg wrth yr allor heb arysgrif, a chofnododd fod llawysgrifau’r hynafiaethydd "
        "mawr Robert Vaughan yn gosod bedd Thomas de Puleston yn Abererch.[[cite:f15b-lewis-abererch]]",
        "## Llangoed ym Môn",
        "Teithiodd enw Cawrdaf tua’r gogledd dros y Fenai hefyd. Ei eglwys ef o hyd yw’r eglwys fach yn Llangoed, ger Penmon ym Môn, a "
        "restrir gan Cadw yn Eglwys Sant Cawdraf, ac fel Abererch mae hi yn Nhrethiad Norwich 1254.[[cite:f15b-cadw-llangoed]]",
        "Y peth hynaf yno yw slab croes o’r ddeuddegfed ganrif, croes wedi’i naddu ar sail o ddau ris, sydd bellach yn ris i ddrws y "
        "transept gogleddol. Codwyd y transept hwnnw yn 1612. Ailgodwyd prif gorff yr eglwys yn 1881 gan y pensaer Henry Kennedy o "
        "Fangor, efallai ar yr hen sylfeini, ac oddi mewn mae pulpud cerfiedig dyddiedig 1622, â’r geiriau ‘In the name of Iesus. "
        "Amen’.[[cite:f15b-cadw-llangoed]]",
        "Felly mae’r sant a gyfrifai’r Trioedd yn un o gynweisiaid Ynys Prydain yn cael ei gofio o hyd ar ddau ben Gwynedd: yn eglwys "
        "fawr Abererch, â’i ffynnon a’i gadair garreg gerllaw, ac yn eglwys fach Llangoed, lle mae croes a naddwyd wyth gan mlynedd "
        "yn ôl yn gorwedd wrth y drws o hyd.[[cite:f15b-cadw-abererch,f15b-cadw-llangoed]]",
    ],
)


# ================================================================ towns/llanfairfechan
_c("f15b-dwb-north", ("DWB", "Y Bywgraffiadur"), "NORTH, HERBERT LUCK (1871–1941), architect",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Born at Leicester in 1871, son of Thomas and Fanny North; educated at Uppingham school and Jesus College, Cambridge; married "
    "Ida Maude Davies in 1897; settling at Llanfairfechan he became interested in the old buildings of Snowdonia; published The "
    "old churches of Arllechwedd (Bangor, 1906), The old cottages of Snowdonia (1908, with Henry Harold Hughes) and The Old "
    "Churches of Snowdonia (1924, with H. H. Hughes); died 9 February 1941.",
    "Ganwyd yng Nghaerlŷr yn 1871, mab Thomas a Fanny North; addysgwyd yn ysgol Uppingham a Choleg Iesu, Caergrawnt; priododd "
    "Ida Maude Davies yn 1897; wedi ymgartrefu yn Llanfairfechan daeth i ymddiddori yn hen adeiladau Eryri; cyhoeddodd The old "
    "churches of Arllechwedd (Bangor, 1906), The old cottages of Snowdonia (1908, gyda Henry Harold Hughes) a The Old Churches "
    "of Snowdonia (1924, gyda H. H. Hughes); bu farw 9 Chwefror 1941."),
   "https://biography.wales/article/s2-NORT-LUC-1871")
_c("f15b-cadw-wernisaf", _CADW, "Wern Isaf (formerly Rose Briars), Llanfairfechan (listed building 3567, Grade II*)", _CADW_BY,
   ("Reached from Park Road, sited high above Penmaenmawr Road with extensive views over Conwy Bay to Puffin Island and "
    "Anglesey; dated 1900; built for his own use by H. L. North, eminent North Wales architect, in Buckley brick with local granite "
    "dressings and Welsh slate roofs and sills; recessed doorway under a timber bressumer with the incised date ‘1900’ and "
    "monogram ‘HLN’; a remarkably complete interior with the plan unaltered from North’s designs: a polygonal entrance hall with "
    "rooms radiating from it, staircase with Arts and Crafts handrails and newels, and an exceptional canted suite of three "
    "intercommunicating rooms on the garden front; one of the most exceptional houses of its date and style in Wales.",
    "Fe’i cyrhaeddir o Park Road, yn uchel uwchlaw Ffordd Penmaenmawr gyda golygfeydd eang dros Fae Conwy i Ynys Seiriol a Môn; "
    "dyddiedig 1900; codwyd i’w ddefnydd ei hun gan H. L. North, pensaer amlwg yng Ngogledd Cymru, o frics Bwcle gydag addurniadau "
    "o wenithfaen lleol a thoeau a siliau o lechi Cymru; drws wedi’i encilio dan drawst pren â’r dyddiad ‘1900’ a’r monogram "
    "‘HLN’ wedi’u naddu; tu mewn rhyfeddol o gyflawn, a’r cynllun heb ei newid o waith North: cyntedd amlochrog ag ystafelloedd yn "
    "ymledu ohono, grisiau â chanllawiau a physt Celf a Chrefft, a chyfres eithriadol o dair ystafell gysylltiedig ar ochr yr ardd; "
    "un o dai mwyaf eithriadol ei gyfnod a’i arddull yng Nghymru."),
   _CADW_URL + "3567")
_c("f15b-cadw-close", _CADW, "Bryn Ffawydd, 17 The Close, Llanfairfechan (listed building 3544, Grade II)", _CADW_BY,
   ("Built c1928 by North & Padmore, Architects, of Llanfairfechan (Herbert Luck North, 1871–1941, and P. M. Padmore, b. 1896); The "
    "Close was laid out and developed between 1899 and 1945; its almost unaltered buildings, in materials making reference to local "
    "vernacular building styles, and its lay-out form a textbook example of a group of high quality Arts and Crafts domestic "
    "architecture unique in Wales; rough-cast render; roof in graded courses of small mainly grey slates from Gallt y Llan quarry, "
    "Snowdon; stepped brown-brick chimneys at the ridge; the roof sweeps down between cross gables.",
    "Codwyd tua 1928 gan North & Padmore, Penseiri, Llanfairfechan (Herbert Luck North, 1871–1941, a P. M. Padmore, g. 1896); "
    "gosodwyd a datblygwyd The Close rhwng 1899 a 1945; mae ei adeiladau, bron heb eu newid, mewn defnyddiau sy’n cyfeirio at "
    "ddulliau adeiladu brodorol lleol, a’i gynllun, yn enghraifft glasurol o grŵp o bensaernïaeth ddomestig Celf a Chrefft o safon "
    "uchel sy’n unigryw yng Nghymru; rendr garw; to o gyrsiau graddedig o lechi bach llwyd gan mwyaf o chwarel Gallt y Llan, "
    "Eryri; simneiau grisiog o frics brown ar y grib; mae’r to yn ysgubo i lawr rhwng talcenni croes."),
   _CADW_URL + "3544")

ADD["town:town-llanfairfechan"] = dict(
    en=[
        "## Herbert Luck North",
        "Centuries after Seiriol walked his paved way to Penmaenmawr, Llanfairfechan grew into a place of new building, and much of "
        "its beauty is the work of the architect Herbert Luck North. Born at Leicester in 1871, the son of Thomas and Fanny North, he "
        "was educated at Uppingham School and at Jesus College, Cambridge. In 1897 he married Ida Maude Davies, and once he had "
        "settled in the village he gave his heart to the old buildings of Eryri. As early as 1906 he published at Bangor The Old "
        "Churches of Arllechwedd, a study of the churches of his own district, two years before his book on the old cottages.[[cite:f15b-dwb-north]]",
        "## Wern Isaf",
        "In 1900 North built a house for himself, Wern Isaf, first called Rose Briars. It stands high above the Penmaenmawr road, "
        "reached by a private drive from Park Road, with wide views over Conwy Bay to Ynys Seiriol and Môn. It is built of Buckley "
        "brick with dressings of local granite, and its roofs and sills are of Welsh slate. Over the door, cut into the timber beam, "
        "are the date 1900 and his own monogram, HLN.[[cite:f15b-cadw-wernisaf]]",
        "Inside, the house is still almost exactly as North drew it. The rooms open out from a many-sided entrance hall. The "
        "staircase has handrails and posts in the Arts and Crafts style, and along the garden front runs a suite of three rooms that "
        "open into one another, set at angles to catch the view. Cadw lists it at Grade II* and calls it one of the most exceptional "
        "houses of its date and style in Wales.[[cite:f15b-cadw-wernisaf]]",
        "## The Close",
        "North did not build for himself alone. Close to Wern Isaf grew The Close, a group of houses laid out and built between 1899 "
        "and 1945. In his later years he worked with P. M. Padmore, born in 1896, as North and Padmore, architects of Llanfairfechan, "
        "and one of their houses there, Bryn Ffawydd, number 17, was built about 1928. Its front faces The Close with a gable at "
        "each end, the outer slopes of the roof running right down to the ground floor, and between them a large slated dormer "
        "with a broad window of small panes.[[cite:f15b-cadw-close]]",
        "Its walls are rough-cast, and its roof is laid in graded courses of small grey slates from the Gallt y Llan quarry on "
        "Snowdon, with stepped brick chimneys along the ridge. Between two gables the roof sweeps low towards the ground. Cadw notes "
        "that the materials of The Close call to mind the old building ways of the district, the same ways North had studied in the "
        "cottages and churches of Eryri.[[cite:f15b-cadw-close]]",
        "The houses of The Close are almost unaltered today. Cadw counts them, together with the way they are laid out, a textbook "
        "example of fine Arts and Crafts houses, a group unique in Wales.[[cite:f15b-cadw-close]]",
        "## Old Ways in New Houses",
        "So North’s two lives belong together: the scholar who drew the old cottages of Eryri with H. Harold Hughes, and the "
        "architect who built in local granite and Welsh slate under the mountain. When he died on 9 February 1941, Llanfairfechan, "
        "the little St Mary’s between the mountains and the sea, had gained a set of houses that are as much a part of its story as "
        "its Roman road, its great mountain fort on Penmaenmawr and Seiriol’s old highway through the rock.[[cite:f15b-dwb-north,f15b-cadw-wernisaf,f15b-cadw-close]]",
    ],
    cy=[
        "## Herbert Luck North",
        "Ganrifoedd wedi i Seiriol gerdded ei ffordd balmantog i Benmaenmawr, tyfodd Llanfairfechan yn lle o adeiladu newydd, ac mae "
        "llawer o’i harddwch yn waith y pensaer Herbert Luck North. Fe’i ganwyd yng Nghaerlŷr yn 1871, yn fab i Thomas a Fanny North, "
        "a chafodd ei addysg yn Ysgol Uppingham ac yng Ngholeg Iesu, Caergrawnt. Yn 1897 priododd Ida Maude Davies, ac wedi iddo "
        "ymgartrefu yn y pentref rhoes ei galon i hen adeiladau Eryri. Mor gynnar â 1906 cyhoeddodd ym Mangor The Old Churches of "
        "Arllechwedd, astudiaeth o eglwysi ei ardal ei hun, ddwy flynedd cyn ei lyfr ar yr hen fythynnod.[[cite:f15b-dwb-north]]",
        "## Wern Isaf",
        "Yn 1900 cododd North dŷ iddo’i hun, Wern Isaf, a elwid gyntaf yn Rose Briars. Saif yn uchel uwchlaw ffordd Penmaenmawr, ar "
        "ben lôn breifat o Park Road, gyda golygfeydd eang dros Fae Conwy i Ynys Seiriol a Môn. Fe’i codwyd o frics Bwcle gydag "
        "addurniadau o wenithfaen lleol, ac mae ei thoeau a’i siliau o lechi Cymru. Uwchben y drws, wedi’u naddu yn y trawst pren, mae’r "
        "dyddiad 1900 a’i fonogram ei hun, HLN.[[cite:f15b-cadw-wernisaf]]",
        "Y tu mewn, mae’r tŷ bron yn union fel y’i lluniodd North. Mae’r ystafelloedd yn agor allan o gyntedd amlochrog. Mae gan y "
        "grisiau ganllawiau a physt yn null Celf a Chrefft, ac ar hyd ochr yr ardd rhed cyfres o dair ystafell sy’n agor i’w gilydd, "
        "wedi’u gosod ar onglau i ddal yr olygfa. Mae Cadw yn ei restru’n Radd II* ac yn ei alw’n un o dai mwyaf eithriadol ei gyfnod "
        "a’i arddull yng Nghymru.[[cite:f15b-cadw-wernisaf]]",
        "## The Close",
        "Nid iddo’i hun yn unig yr adeiladodd North. Yn ymyl Wern Isaf tyfodd The Close, grŵp o dai a osodwyd ac a godwyd rhwng 1899 "
        "a 1945. Yn ei flynyddoedd olaf bu’n gweithio gyda P. M. Padmore, a aned yn 1896, fel North a Padmore, penseiri Llanfairfechan, "
        "a chodwyd un o’u tai yno, Bryn Ffawydd, rhif 17, tua 1928. Mae ei flaen yn wynebu The Close â thalcen ar bob pen, a "
        "llethrau allanol y to yn rhedeg i lawr hyd at y llawr isaf, a rhyngddynt ffenestr do fawr o lechi â ffenestr lydan o "
        "gwarelau bach.[[cite:f15b-cadw-close]]",
        "Mae ei waliau o rendr garw, a’i do wedi’i osod mewn cyrsiau graddedig o lechi bach llwyd o chwarel Gallt y Llan yn Eryri, "
        "gyda simneiau grisiog o frics ar hyd y grib. Rhwng dau dalcen mae’r to yn ysgubo’n isel tua’r llawr. Mae Cadw yn nodi bod "
        "defnyddiau The Close yn dwyn i gof hen ddulliau adeiladu’r ardal, yr un dulliau ag a astudiodd North ym mythynnod ac eglwysi "
        "Eryri.[[cite:f15b-cadw-close]]",
        "Mae tai The Close bron heb eu newid heddiw. Mae Cadw yn eu cyfrif, ynghyd â’r ffordd y’u gosodwyd, yn enghraifft glasurol o "
        "dai Celf a Chrefft gwych, grŵp sy’n unigryw yng Nghymru.[[cite:f15b-cadw-close]]",
        "## Hen ddulliau mewn tai newydd",
        "Felly mae dau fywyd North yn perthyn i’w gilydd: yr ysgolhaig a luniodd hen fythynnod Eryri gyda H. Harold Hughes, a’r pensaer "
        "a adeiladodd mewn gwenithfaen lleol a llechi Cymru dan y mynydd. Pan fu farw ar 9 Chwefror 1941, roedd Llanfairfechan, Llanfair "
        "fach rhwng y mynyddoedd a’r môr, wedi ennill casgliad o dai sydd yr un mor rhan o’i stori â’i ffordd Rufeinig, ei chaer fawr ar "
        "Benmaenmawr a hen briffordd Seiriol drwy’r graig.[[cite:f15b-dwb-north,f15b-cadw-wernisaf,f15b-cadw-close]]",
    ],
)


# ================================================================ battles/the-relief-of-peking
_RWF = ("RWF Records", "Cofnodion y Ffiwsilwyr")
_RWF_BY = ("A. D. L. Cary and S. McCance, Regimental Records of the Royal Welch Fusiliers, vol. II (1921)",
           "A. D. L. Cary ac S. McCance, Regimental Records of the Royal Welch Fusiliers, cyf. II (1921)")
_RWF_URL = "https://archive.org/details/royalwelchfusiliersvol2"
_c("f15b-rwf2-legation", _RWF, "1900: inside the British Legation after the relief, pp. 267–9", _RWF_BY,
   ("Inside the Legation there was not so much excitement among those rescued as might have been expected, as twelve hours or "
    "more had passed since deliverance was known to be near and the occasion was too solemn for noisy demonstrations; the ladies "
    "looked very pale and the rest haggard and worn, but all seemed wonderfully cheerful; on the Legation lawn ladies and "
    "children in cool white dresses and men in flannel suits dispensed tea and bread to troops in khaki stained with "
    "perspiration, covered with dust, unkempt and unshaved after their ten days’ march; the British main force covered quite "
    "seventeen miles that day, on the move from 2.15 a.m.; in the evening the officers were entertained by Sir Claude Macdonald, "
    "the chief dish being pony, as meat had become scarce; the RWF bivouacked in the Imperial Carriage Park next the Legation "
    "wall; two companies under Captain Gwynne held the Llama Temple in the Imperial City, about half a mile away.",
    "Y tu mewn i’r Llysgenhadaeth nid oedd cymaint o gyffro ymysg y rhai a achubwyd ag a ellid ei ddisgwyl, gan fod deuddeg awr "
    "neu fwy wedi mynd heibio ers gwybod bod gwaredigaeth yn agos a’r achlysur yn rhy ddwys i ddathlu’n swnllyd; roedd y "
    "boneddigesau’n welw iawn a’r lleill yn flinedig, ond pawb yn rhyfeddol o siriol; ar lawnt y Llysgenhadaeth rhannai merched a "
    "phlant mewn gwisgoedd gwyn a dynion mewn siwtiau gwlanen de a bara i filwyr mewn khaki wedi’u staenio gan chwys, yn llwch i "
    "gyd ac heb eillio wedi deng niwrnod o ymdaith; cerddodd prif lu Prydain dros ddwy filltir ar bymtheg y diwrnod hwnnw, ar "
    "symud ers 2.15 y bore; gyda’r nos croesawyd y swyddogion gan Syr Claude Macdonald, a merlyn oedd y prif saig gan fod cig yn "
    "brin; gwersyllodd y Ffiwsilwyr ym Mharc Cerbydau’r Ymerawdwr wrth wal y Llysgenhadaeth; daliodd dau gwmni dan y Capten Gwynne "
    "Deml y Lama yn y Ddinas Ymerodrol, tua hanner milltir i ffwrdd."),
   _RWF_URL)
_c("f15b-rwf2-weeks", _RWF, "1900: Colonel Bertie’s diary in Pekin, August to October, pp. 268–70", _RWF_BY,
   ("The work of pacification and of cleaning the streets was commenced; Bertie’s diary: 19 August, the men recovering from "
    "fatigue; 28 August, the triumphal march of the Allies through the Forbidden City, the Russians first with their band, then "
    "the Japanese, British, Americans, French, Germans, Austrians and Italians, the RWF represented by Bertie, Captain Hay, Mr "
    "Flower and 30 men; 29 August, 100 men under Captain Richards and Mr Flower sent to Coal Hill to relieve the Marines; 17 "
    "September, a force of about 3,000 Germans, Americans and British went to destroy temples 12 miles N.E. of the Chinese city "
    "used by the Boxers as a stronghold, the RWF 100 men under Major Dobell, returning on the 22nd without loss; 14 October, ‘We "
    "leave this on the 18th’; the RWF were relieved by part of the Australian contingent, landed on 15 September.",
    "Dechreuwyd ar waith heddychu a glanhau’r strydoedd; dyddiadur Bertie: 19 Awst, y dynion yn dod atynt eu hunain; 28 Awst, "
    "gorymdaith y Cynghreiriaid drwy’r Ddinas Waharddedig, y Rwsiaid yn gyntaf gyda’u band, yna’r Japaneaid, y Prydeinwyr, yr "
    "Americanwyr, y Ffrancwyr, yr Almaenwyr, yr Awstriaid a’r Eidalwyr, a’r Ffiwsilwyr yn cael eu cynrychioli gan Bertie, y Capten "
    "Hay, Mr Flower a 30 o ddynion; 29 Awst, anfon 100 dan y Capten Richards a Mr Flower i Coal Hill i ryddhau’r Môr-filwyr; 17 "
    "Medi, llu o tua 3,000 o Almaenwyr, Americanwyr a Phrydeinwyr yn mynd i ddinistrio temlau 12 milltir i’r gogledd-ddwyrain a "
    "ddefnyddid gan y Boxers yn gadarnle, a 100 o’r Ffiwsilwyr dan yr Uwchgapten Dobell, gan ddychwelyd ar yr 22ain heb golled; 14 "
    "Hydref, ‘Rydym yn gadael ar y 18fed’; rhyddhawyd y Ffiwsilwyr gan ran o fintai Awstralia, a laniodd ar 15 Medi."),
   _RWF_URL)
_c("f15b-rwf2-hongkong", _RWF, "1900: the return to Hong Kong, 3 November, pp. 271–2", _RWF_BY,
   ("On arrival at Hong Kong on 3 November the men were landed at Murray Pier and marched along the Praya, headed by the Royal "
    "Welch band and drums and fifes, to a position close to the Queen’s statue; Major-General Gascoigne said it was a magnificent "
    "thing for a regiment that one battalion should have been serving for twelve months in South Africa and another doing "
    "equally good work in the north of China, ‘a very proud thing indeed’; he remembered ‘a good few of your comrades left "
    "behind, who have found graves in the north of China. All honour to them’; he marched at the head of the regiment to the "
    "barracks, the band playing ‘Men of Harlech’ and the regimental march.",
    "Wedi cyrraedd Hong Kong ar 3 Tachwedd glaniwyd y dynion ym Mhier Murray a gorymdeithio ar hyd y Praya, dan arweiniad band y "
    "Ffiwsilwyr a’r drymiau a’r ffliwtiau, i ymyl cerflun y Frenhines; dywedodd yr Uwchfrigadydd Gascoigne ei bod yn beth gwych i "
    "gatrawd fod un fataliwn wedi gwasanaethu am ddeuddeg mis yn Ne Affrica ac un arall yn gwneud gwaith cystal yng ngogledd "
    "Tsieina, ‘peth balch iawn yn wir’; cofiodd am ‘nifer o’ch cymrodyr a adawyd ar ôl, a gafodd feddau yng ngogledd Tsieina. Pob "
    "anrhydedd iddynt’; gorymdeithiodd ar ben y gatrawd i’r barics, a’r band yn canu ‘Men of Harlech’ a’r ymdaith gatrodol."),
   _RWF_URL)
_c("f15b-rwf2-honours", _RWF, "1900–1901: the dispatch, rewards and the Legation Guard, pp. 273–4, 295", _RWF_BY,
   ("Bertie said he believed sanction would be obtained for ‘Pekin’ being inscribed on the Regimental Colours; Lieutenant-General "
    "Sir A. Gaselee’s dispatch of 17 January: ‘As the only British Infantry Corps with the force this regiment was invaluable to "
    "me’; London Gazette, 25 July 1901: Bertie awarded the C.B., Lieutenant F. J. Walwyn the D.S.O., Captain J. H. Gwynne promoted "
    "Brevet-Major; on 14 March 1901 four companies embarked for China to relieve the Australian contingent, and F and G "
    "companies, 110 men each, went to Pekin to act as Legation Guard; the regiment’s medals include the China Medal with bar "
    "‘Pekin 1900’.",
    "Dywedodd Bertie y credai y ceid caniatâd i arysgrifo ‘Pekin’ ar Liwiau’r Gatrawd; adroddiad yr Is-gadfridog Syr A. Gaselee, "
    "17 Ionawr: ‘Fel yr unig gatrawd o wŷr traed Prydeinig gyda’r llu, roedd y gatrawd hon yn amhrisiadwy i mi’; London Gazette, "
    "25 Gorffennaf 1901: C.B. i Bertie, D.S.O. i’r Is-gapten F. J. Walwyn, dyrchafu’r Capten J. H. Gwynne yn Uwchgapten brevet; ar "
    "14 Mawrth 1901 hwyliodd pedwar cwmni i Tsieina i ryddhau mintai Awstralia, ac aeth cwmnïau F a G, 110 o ddynion yr un, i Peking "
    "yn Warchodlu’r Llysgenhadaeth; mae medalau’r gatrawd yn cynnwys Medal Tsieina â’r bar ‘Pekin 1900’."),
   _RWF_URL)

ADD["battle:pekin1900"] = dict(
    en=[
        "## Inside the Legation",
        "That praise was written two months after the day of the relief. When the column came in on 14 August, there was less noise "
        "among the people rescued than might have been expected. More than twelve hours had passed since they first knew that help "
        "was near, and the moment felt too solemn for cheering. The ladies looked very pale and the rest worn out, but all of them "
        "seemed wonderfully cheerful.[[cite:f15b-rwf2-legation]]",
        "On the Legation lawn it looked like a garden party. Ladies and children in cool white dresses, and men in flannel suits, "
        "handed out tea and bread from the little they had left to soldiers in khaki stained with sweat, covered in dust and "
        "unshaven after a ten days’ march. The British main force had been on the move since a quarter past two in the morning and "
        "had covered about seventeen miles that day.[[cite:f15b-rwf2-legation]]",
        "That evening the officers dined with the British Minister, Sir Claude Macdonald, on a meal made mostly of pony, for meat had "
        "run short during the siege. The Royal Welch Fusiliers slept in the Imperial Carriage Park beside the Legation wall, and two "
        "companies under Captain Gwynne were sent to hold the Lama Temple in the Imperial City, about half a mile away.[[cite:f15b-rwf2-legation]]",
        "## Weeks in Peking",
        "Then the work of making peace and cleaning the streets began, and Colonel Bertie’s diary follows the weeks that came after. "
        "By 19 August the men were getting over the march. On 28 August the allies marched through the Forbidden City, the Russians "
        "first with their band, then the Japanese, the British, the Americans, the French, the Germans, the Austrians and the "
        "Italians, and the Royal Welch were there in the persons of Bertie himself, Captain Hay, Mr Flower and thirty men.[[cite:f15b-rwf2-weeks]]",
        "On 29 August a hundred Fusiliers under Captain Richards and Mr Flower went to Coal Hill to take over from the Marines. On 17 "
        "September a hundred men of the regiment under Major Dobell joined a force of about 3,000 Germans, Americans and British, "
        "which marched against temples twelve miles north-east of the city that the Boxers had used as a stronghold. They came back "
        "on the 22nd without losing a man.[[cite:f15b-rwf2-weeks]]",
        "In the middle of October the battalion made ready to leave. Its place in Peking was taken by part of the Australian "
        "contingent, which had landed in the middle of September.[[cite:f15b-rwf2-weeks]]",
        "## Home to Hong Kong",
        "On 3 November the men reached Hong Kong. They were landed at Murray Pier and marched along the Praya, behind the regiment’s "
        "band and its drums and fifes, to the Queen’s statue, where Major-General Gascoigne welcomed them. It was a very proud thing "
        "for a regiment, he said, that one battalion had served twelve months of hard work in South Africa while another did equally "
        "good work in the north of China. He asked them to remember the comrades who had found graves in China: ‘All honour to "
        "them.’[[cite:f15b-rwf2-hongkong]]",
        "Then the General marched at the head of the regiment to the barracks, and the band played ‘Men of Harlech’ and the "
        "regimental march.[[cite:f15b-rwf2-hongkong]]",
        "## The Honours of Peking",
        "The commander of the whole British force, Lieutenant-General Sir A. Gaselee, wrote in his dispatch of January 1901: ‘As the "
        "only British Infantry Corps with the force this regiment was invaluable to me.’ Colonel Bertie was made a Companion of the "
        "Bath, Lieutenant F. J. Walwyn won the Distinguished Service Order, and Captain J. H. Gwynne was made a brevet major.[[cite:f15b-rwf2-honours]]",
        "In March 1901 the Royal Welch went north again, and two companies of 110 men each marched into Peking as the guard of the "
        "Legations they had helped to relieve. The men of 1900 received the China Medal with the bar ‘Pekin 1900’, the same name "
        "that Colonel Bertie had hoped to see written on the Colours of the regiment.[[cite:f15b-rwf2-honours]]",
    ],
    cy=[
        "## Y tu mewn i’r Llysgenhadaeth",
        "Ysgrifennwyd y clod hwnnw ddeufis wedi dydd y rhyddhau. Pan ddaeth y golofn i mewn ar 14 Awst, roedd llai o sŵn ymysg y bobl "
        "a achubwyd nag y gellid ei ddisgwyl. Roedd dros ddeuddeg awr wedi mynd heibio ers iddynt wybod gyntaf fod help yn agos, ac "
        "roedd yr awr yn rhy ddwys i floeddio. Edrychai’r boneddigesau’n welw iawn a’r lleill wedi blino’n lân, ond roedd pob un yn "
        "rhyfeddol o siriol.[[cite:f15b-rwf2-legation]]",
        "Ar lawnt y Llysgenhadaeth roedd yn debyg i barti gardd. Rhannai merched a phlant mewn gwisgoedd gwyn ysgafn, a dynion mewn "
        "siwtiau gwlanen, de a bara o’r ychydig a oedd ganddynt ar ôl i filwyr mewn khaki wedi’i staenio gan chwys, yn llwch i gyd "
        "ac heb eillio wedi deng niwrnod o ymdaith. Bu prif lu Prydain ar symud ers chwarter wedi dau y bore, a cherddodd tua dwy "
        "filltir ar bymtheg y diwrnod hwnnw.[[cite:f15b-rwf2-legation]]",
        "Y noson honno ciniawodd y swyddogion gyda Gweinidog Prydain, Syr Claude Macdonald, ar bryd o ferlyn gan mwyaf, gan fod cig "
        "wedi mynd yn brin yn ystod y gwarchae. Cysgodd y Ffiwsilwyr Cymreig Brenhinol ym Mharc Cerbydau’r Ymerawdwr wrth wal y "
        "Llysgenhadaeth, ac anfonwyd dau gwmni dan y Capten Gwynne i ddal Teml y Lama yn y Ddinas Ymerodrol, tua hanner milltir i "
        "ffwrdd.[[cite:f15b-rwf2-legation]]",
        "## Wythnosau yn Peking",
        "Yna dechreuodd y gwaith o wneud heddwch a glanhau’r strydoedd, ac mae dyddiadur y Cyrnol Bertie yn dilyn yr wythnosau a "
        "ddaeth wedyn. Erbyn 19 Awst roedd y dynion yn dod dros yr ymdaith. Ar 28 Awst gorymdeithiodd y cynghreiriaid drwy’r Ddinas "
        "Waharddedig, y Rwsiaid yn gyntaf gyda’u band, yna’r Japaneaid, y Prydeinwyr, yr Americanwyr, y Ffrancwyr, yr Almaenwyr, yr "
        "Awstriaid a’r Eidalwyr, ac roedd y Ffiwsilwyr yno ym mherson Bertie ei hun, y Capten Hay, Mr Flower a deg ar hugain o ddynion.[[cite:f15b-rwf2-weeks]]",
        "Ar 29 Awst aeth cant o’r Ffiwsilwyr dan y Capten Richards a Mr Flower i Coal Hill i gymryd lle’r Môr-filwyr. Ar 17 Medi "
        "ymunodd cant o ddynion y gatrawd dan yr Uwchgapten Dobell â llu o tua 3,000 o Almaenwyr, Americanwyr a Phrydeinwyr, a "
        "ymdeithiodd yn erbyn temlau ddeuddeg milltir i’r gogledd-ddwyrain o’r ddinas a ddefnyddiwyd gan y Boxers yn gadarnle. "
        "Daethant yn ôl ar yr 22ain heb golli’r un dyn.[[cite:f15b-rwf2-weeks]]",
        "Ganol Hydref paratôdd y fataliwn i adael. Cymerwyd ei lle yn Peking gan ran o fintai Awstralia, a oedd wedi glanio ganol Medi.[[cite:f15b-rwf2-weeks]]",
        "## Adref i Hong Kong",
        "Ar 3 Tachwedd cyrhaeddodd y dynion Hong Kong. Fe’u glaniwyd ym Mhier Murray a gorymdeithio ar hyd y Praya, y tu ôl i fand y "
        "gatrawd a’i drymiau a’i ffliwtiau, i gerflun y Frenhines, lle croesawodd yr Uwchfrigadydd Gascoigne hwy. Roedd yn beth balch "
        "iawn i gatrawd, meddai, fod un fataliwn wedi gwasanaethu deuddeg mis o waith caled yn Ne Affrica tra gwnâi un arall waith "
        "cystal yng ngogledd Tsieina. Gofynnodd iddynt gofio’r cymrodyr a gafodd feddau yn Tsieina: ‘Pob anrhydedd iddynt.’[[cite:f15b-rwf2-hongkong]]",
        "Yna gorymdeithiodd y Cadfridog ar ben y gatrawd i’r barics, a chanodd y band ‘Men of Harlech’ ac ymdaith y gatrawd.[[cite:f15b-rwf2-hongkong]]",
        "## Anrhydeddau Peking",
        "Ysgrifennodd pennaeth holl lu Prydain, yr Is-gadfridog Syr A. Gaselee, yn ei adroddiad ym mis Ionawr 1901: ‘Fel yr unig "
        "gatrawd o wŷr traed Prydeinig gyda’r llu, roedd y gatrawd hon yn amhrisiadwy i mi.’ Gwnaed y Cyrnol Bertie yn Gydymaith y "
        "Baddon, enillodd yr Is-gapten F. J. Walwyn Urdd y Gwasanaeth Nodedig, a gwnaed y Capten J. H. Gwynne yn uwchgapten brevet.[[cite:f15b-rwf2-honours]]",
        "Ym mis Mawrth 1901 aeth y Ffiwsilwyr i’r gogledd eto, a gorymdeithiodd dau gwmni o 110 o ddynion yr un i mewn i Peking yn "
        "warchodlu’r Llysgenadaethau y buont yn helpu i’w rhyddhau. Derbyniodd dynion 1900 Fedal Tsieina â’r bar ‘Pekin 1900’, yr "
        "union enw y gobeithiai’r Cyrnol Bertie ei weld wedi’i ysgrifennu ar Liwiau’r gatrawd.[[cite:f15b-rwf2-honours]]",
    ],
)


# ================================================================ books/historia
_HB = ("Historia Brittonum", "Historia Brittonum")
_HB_BY = ("Nennius, History of the Britons, trans. J. A. Giles (Internet Medieval Sourcebook, Fordham University)",
          "Nennius, History of the Britons, cyf. J. A. Giles (Internet Medieval Sourcebook, Prifysgol Fordham)")
_HB_URL = "https://sourcebooks.web.fordham.edu/basis/nennius-full.asp"
_c("f15b-hb-brutus", _HB, "Chapters 7, 10, 11, 17 and 18: Brutus and the name of Britain", _HB_BY,
   ("Ch. 7: ‘The island of Britain derives its name from Brutus’; it measures eight hundred miles to its northern extremity and "
    "two hundred in breadth, and contains thirty-three cities. Ch. 10: Brutus, of the line of Aeneas and Silvius, was expelled "
    "from Italy, went among the Gauls and built the city of Turones, ‘at length he came to this island, named from him "
    "Britannia, dwelt there, and filled it with his own descendants’. Ch. 11: Brutus governed Britain at the time Eli the "
    "high-priest judged Israel. Ch. 17: ‘another account of this Brutus from the ancient books of our ancestors’: the first man "
    "in Europe was Alanus; his son Hisicion had four sons, Francus, Romanus, Alamanus and Bruttus, and from Hisicion arose four "
    "nations, the Franks, the Latins, the Germans and the Britons. Ch. 18: ‘The Britons were thus called from Brutus.’",
    "Pen. 7: ‘Mae ynys Prydain yn cael ei henw o Frutus’; mae’n wyth gan milltir hyd ei phen gogleddol a dau gan milltir o led, "
    "ac mae ynddi dair dinas ar ddeg ar hugain. Pen. 10: gyrrwyd Brutus, o linach Aeneas a Silvius, o’r Eidal, aeth ymhlith y "
    "Galiaid ac adeiladu dinas Turones, ‘o’r diwedd daeth i’r ynys hon, a enwyd ar ei ôl yn Britannia, a thrigo yno, a’i llenwi "
    "â’i ddisgynyddion ei hun’. Pen. 11: llywodraethai Brutus Brydain pan oedd Eli’r archoffeiriad yn barnu Israel. Pen. 17: "
    "hanes arall am Frutus ‘o hen lyfrau ein hynafiaid’: Alanus oedd y dyn cyntaf yn Ewrop; roedd gan ei fab Hisicion bedwar mab, "
    "Francus, Romanus, Alamanus a Bruttus, ac o Hisicion y daeth pedair cenedl, y Ffranciaid, y Lladinwyr, yr Almaenwyr a’r "
    "Brythoniaid. Pen. 18: ‘Felly y galwyd y Brythoniaid o Frutus.’"),
   _HB_URL)
_c("f15b-hb-emrys", _HB, "Chapters 40–42: the citadel in Gwynedd and the boy Ambrosius", _HB_BY,
   ("The king came to a province called Guenet and, surveying the mountains of Heremus, found on the summit of one a site for a "
    "citadel; the materials gathered disappeared in one night, a second and third time; his wise men said he must find a child "
    "born without a father; the messengers came to the field of Aelecti in the district of Glevesing, where boys were playing at "
    "ball, and one called another ‘boy without a father’; the boy questioned the wise men and told them of a pool under the "
    "pavement, two vases in it, a folded tent in them, and two serpents, one white and one red; the red, apparently weaker, at "
    "length drove the white out of the tent; the pool is the world, the tent the kingdom, ‘the red serpent is your dragon, but "
    "the white serpent is the dragon of the people who occupy several provinces and districts of Britain’, and at length the "
    "Britons shall rise and drive away the Saxon race; ‘I am called Ambrose (in British Embresguletic)’; the king assigned him "
    "that city with all the western provinces of Britain and went to the region named Gueneri, where he built Cair Guorthegirn.",
    "Daeth y brenin i dalaith o’r enw Guenet ac, wrth edrych dros fynyddoedd Heremus, cafodd ar gopa un ohonynt safle i gaer; "
    "diflannodd y defnyddiau a gasglwyd mewn un noson, yr eilwaith a’r drydedd waith; dywedodd ei ddoethion fod rhaid iddo gael "
    "plentyn a aned heb dad; daeth y negeswyr i faes Aelecti yn ardal Glywysing, lle chwaraeai bechgyn bêl, a galwodd un y llall "
    "yn ‘fachgen heb dad’; holodd y bachgen y doethion a dweud wrthynt am bwll dan y palmant, dau lestr ynddo, pabell wedi’i "
    "phlygu ynddynt, a dwy sarff, un wen ac un goch; o’r diwedd gyrrodd y goch, a ymddangosai’n wannaf, y wen o’r babell; y pwll "
    "yw’r byd, y babell yw’r deyrnas, ‘y sarff goch yw dy ddraig di, ond y sarff wen yw draig y bobl sy’n dal llawer o daleithiau "
    "ac ardaloedd Prydain’, ac o’r diwedd fe gyfyd y Brythoniaid a gyrru ymaith hil y Sacsoniaid; ‘Fe’m gelwir yn Ambros (yn y "
    "Frythoneg Embreis Guletic)’; rhoes y brenin y ddinas honno iddo gyda holl daleithiau gorllewin Prydain ac aeth i’r ardal a "
    "elwir Gueneri, lle cododd Gaer Guorthegirn."),
   _HB_URL)
_c("f15b-hb-cunedda", _HB, "Chapters 14 and 62: Cunedda, Maelgwn and the poets", _HB_BY,
   ("Ch. 14: the sons of Liethali held the country of the Dimetae, with Menavia, and Guiher and Cetgueli, till they were "
    "expelled from every part of Britain by Cunedda and his sons. Ch. 62: ‘Dutigirn at that time fought bravely against the "
    "nation of the Angles. At that time, Talhaiarn Cataguen was famed for poetry, and Neirin, and Taliesin and Bluchbard, and "
    "Cian, who is called Guenith Guaut, were all famous at the same time in British poetry. The great king, Mailcun, reigned "
    "among the Britons, i.e. in the district of Guenedota, because his great-great-grandfather, Cunedda, with his twelve sons, "
    "had come before from the left-hand part, i.e. from the country which is called Manau Gustodin, one hundred and forty-six "
    "years before Mailcun reigned, and expelled the Scots with much slaughter from those countries, and they never returned "
    "again to inhabit them.’",
    "Pen. 14: daliai meibion Liethali wlad y Dimetae, gyda Menavia, a Gŵyr a Chydweli, nes eu gyrru o bob rhan o Brydain gan "
    "Gunedda a’i feibion. Pen. 62: ‘Ymladdodd Dutigirn yr adeg honno’n ddewr yn erbyn cenedl yr Eingl. Yr adeg honno roedd "
    "Talhaearn Tad Awen yn enwog mewn barddoniaeth, a Neirin, a Thaliesin a Bluchbard, a Chian a elwir Gwenith Gwawd, yn enwog i "
    "gyd yr un pryd ym marddoniaeth y Brythoniaid. Teyrnasai’r brenin mawr Mailcun ymysg y Brythoniaid, sef yn ardal Gwynedd, "
    "oherwydd bod ei hendaid, Cunedda, gyda’i ddeuddeg mab, wedi dod o’r blaen o’r rhan chwith, sef o’r wlad a elwir Manaw "
    "Gododdin, gant a deugain a chwech o flynyddoedd cyn i Mailcun deyrnasu, a gyrru’r Scotiaid â lladdfa fawr o’r gwledydd "
    "hynny, ac ni ddychwelasant byth i fyw ynddynt.’"),
   _HB_URL)

ADD["book:historia"] = dict(
    en=[
        "## Brutus and the Name of Britain",
        "Whatever later hands joined to it, the History itself begins at the very beginning of the island’s story. ‘The island of "
        "Britain’, it says in J. A. Giles’s translation, ‘derives its name from Brutus.’ It measures the land, eight hundred miles "
        "to its northern end and two hundred across, and counts in it thirty-three cities.[[cite:f15b-hb-brutus]]",
        "Brutus came of the line of Aeneas of Troy and of his son Silvius. Driven out of Italy, he went among the Gauls and built the "
        "city of Turones, and at last he came to this island, which was named Britannia after him; he lived here and filled it with "
        "his own descendants. The History even sets him in time beside the Bible: he ruled Britain when Eli the high priest judged "
        "Israel.[[cite:f15b-hb-brutus]]",
        "The writer then gives a second account, taken, he says, from the ancient books of his forefathers. In it the first man to "
        "live in Europe was Alanus, whose son Hisicion had four sons, Francus, Romanus, Alamanus and Bruttus. From them came four "
        "nations, the Franks, the Latins, the Germans and the Britons, so that the Britons stand as brothers of the great peoples of "
        "Europe. ‘The Britons were thus called from Brutus.’[[cite:f15b-hb-brutus]]",
        "## The Boy Without a Father",
        "Of all the stories the History keeps, the best loved in Wales is that of Dinas Emrys. The king came into Gwynedd and, "
        "looking over the mountains of Eryri, found on the summit of one of them a place to build a fortress. But the timber and "
        "stone his craftsmen gathered vanished in a single night, and again a second and a third time.[[cite:f15b-hb-emrys]]",
        "His wise men told him to find a child born without a father. His messengers searched the whole land until they came to the "
        "field of Aelecti in Glywysing, where boys were playing at ball, and one of them called another ‘boy without a father’. The "
        "boy was brought to the king, and it was he who questioned the wise men. Under the floor, he said, there was a pool; in the "
        "pool, two vessels; in them a folded tent; and in the tent two sleeping serpents, one white and one red.[[cite:f15b-hb-emrys]]",
        "All was found as he said. The serpents fought, and the red one, which had seemed the weaker, at last drove the white out of "
        "the tent. The pool, said the boy, is the world and the tent the kingdom; the red serpent is the king’s own dragon, and the "
        "white is the dragon of the people who had taken many lands of Britain, whom the Britons would one day drive back over the "
        "sea. His name, he said, was Ambrose, in the British tongue Embreis Guletic, Emrys Wledig. The king gave him that fortress "
        "and all the western lands of Britain, and went away to build Cair Guorthegirn elsewhere.[[cite:f15b-hb-emrys]]",
        "## Cunedda and the Poets",
        "Later the History turns to the north and to Gwynedd. In the days when Dutigirn fought bravely against the Angles, it says, "
        "Talhaearn Tad Awen was famed for his poetry, and Neirin, and Taliesin, and Bluchbard, and Cian called Gwenith Gwawd, all "
        "famous at the same time in the poetry of the Britons.[[cite:f15b-hb-cunedda]]",
        "In the same chapter stands the great king Maelgwn, who reigned over the Britons in Gwynedd because his great-great-"
        "grandfather Cunedda had come with his twelve sons from Manaw Gododdin, a hundred and forty-six years before Maelgwn’s reign, "
        "and driven out the Scots, who never came back to live there. An earlier chapter adds that Cunedda and his sons drove the "
        "sons of Liethan out of Dyfed, Gŵyr and Cydweli.[[cite:f15b-hb-cunedda]]",
        "So the book that was gathered in Gwynedd in the days of Merfyn Frych gives the kingdom its own beginning: the coming of "
        "Cunedda from the north, the reign of Maelgwn, and the first poets of the Cymry singing at the same time.[[cite:f15b-hb-cunedda]]",
    ],
    cy=[
        "## Brutus ac enw Prydain",
        "Beth bynnag a ychwanegodd dwylo diweddarach ato, mae’r Hanes ei hun yn dechrau ar ddechrau un stori’r ynys. ‘Mae ynys Prydain’, "
        "meddai yng nghyfieithiad J. A. Giles, ‘yn cael ei henw o Frutus.’ Mae’n mesur y tir, wyth gan milltir i’w phen gogleddol a dau "
        "gan milltir ar draws, ac yn cyfrif ynddi dair dinas ar ddeg ar hugain.[[cite:f15b-hb-brutus]]",
        "Roedd Brutus o linach Aeneas o Gaerdroea a’i fab Silvius. Wedi ei yrru o’r Eidal, aeth ymhlith y Galiaid ac adeiladu dinas "
        "Turones, ac o’r diwedd daeth i’r ynys hon, a enwyd yn Britannia ar ei ôl; bu’n byw yma a’i llenwi â’i ddisgynyddion ei hun. "
        "Mae’r Hanes hyd yn oed yn ei osod mewn amser wrth ymyl y Beibl: llywodraethai Brydain pan oedd Eli’r archoffeiriad yn barnu "
        "Israel.[[cite:f15b-hb-brutus]]",
        "Yna mae’r awdur yn rhoi ail hanes, a gymerodd, meddai, o hen lyfrau ei hynafiaid. Yn hwnnw Alanus oedd y dyn cyntaf i fyw "
        "yn Ewrop, ac roedd gan ei fab Hisicion bedwar mab, Francus, Romanus, Alamanus a Bruttus. Ohonynt hwy y daeth pedair cenedl, y "
        "Ffranciaid, y Lladinwyr, yr Almaenwyr a’r Brythoniaid, fel bod y Brythoniaid yn frodyr i bobloedd mawr Ewrop. ‘Felly y galwyd "
        "y Brythoniaid o Frutus.’[[cite:f15b-hb-brutus]]",
        "## Y bachgen heb dad",
        "O’r holl hanesion a geidw’r Hanes, yr anwylaf yng Nghymru yw hanes Dinas Emrys. Daeth y brenin i Wynedd ac, wrth edrych dros "
        "fynyddoedd Eryri, cafodd ar gopa un ohonynt le i godi caer. Ond diflannodd y coed a’r cerrig a gasglodd ei grefftwyr mewn un "
        "noson, ac eto yr eilwaith a’r drydedd waith.[[cite:f15b-hb-emrys]]",
        "Dywedodd ei ddoethion wrtho am gael plentyn a aned heb dad. Chwiliodd ei negeswyr y wlad i gyd nes dod i faes Aelecti yng "
        "Nglywysing, lle roedd bechgyn yn chwarae pêl, a galwodd un ohonynt y llall yn ‘fachgen heb dad’. Dygwyd y bachgen at y brenin, "
        "ac ef a holodd y doethion. Dan y llawr, meddai, roedd pwll; yn y pwll, dau lestr; ynddynt babell wedi’i phlygu; ac yn y babell "
        "ddwy sarff yn cysgu, un wen ac un goch.[[cite:f15b-hb-emrys]]",
        "Cafwyd popeth fel y dywedodd. Ymladdodd y seirff, a’r un goch, a ymddangosai’n wannaf, o’r diwedd a yrrodd y wen o’r babell. "
        "Y pwll, meddai’r bachgen, yw’r byd a’r babell yw’r deyrnas; y sarff goch yw draig y brenin ei hun, a’r wen yw draig y bobl a "
        "gymerodd lawer o diroedd Prydain, y byddai’r Brythoniaid ryw ddydd yn eu gyrru’n ôl dros y môr. Ei enw, meddai, oedd Ambros, "
        "yn iaith y Brythoniaid Embreis Guletic, Emrys Wledig. Rhoes y brenin y gaer honno iddo a holl diroedd gorllewin Prydain, ac "
        "aeth ymaith i godi Caer Guorthegirn mewn man arall.[[cite:f15b-hb-emrys]]",
        "## Cunedda a’r beirdd",
        "Yn nes ymlaen try’r Hanes at y gogledd ac at Wynedd. Yn y dyddiau pan ymladdai Dutigirn yn ddewr yn erbyn yr Eingl, meddai, roedd "
        "Talhaearn Tad Awen yn enwog am ei farddoniaeth, a Neirin, a Thaliesin, a Bluchbard, a Chian a elwid Gwenith Gwawd, yn enwog i "
        "gyd yr un pryd ym marddoniaeth y Brythoniaid.[[cite:f15b-hb-cunedda]]",
        "Yn yr un bennod saif y brenin mawr Maelgwn, a deyrnasai ar y Brythoniaid yng Ngwynedd am fod ei hendaid Cunedda wedi dod gyda’i "
        "ddeuddeg mab o Fanaw Gododdin, gant a deugain a chwech o flynyddoedd cyn teyrnasiad Maelgwn, a gyrru allan y Scotiaid, na "
        "ddaethant byth yn ôl i fyw yno. Ychwanega pennod gynharach i Gunedda a’i feibion yrru meibion Liethan o Ddyfed, Gŵyr a "
        "Chydweli.[[cite:f15b-hb-cunedda]]",
        "Felly mae’r llyfr a gasglwyd yng Ngwynedd yn nyddiau Merfyn Frych yn rhoi i’r deyrnas ei dechreuad ei hun: dyfodiad Cunedda o’r "
        "gogledd, teyrnasiad Maelgwn, a beirdd cyntaf y Cymry yn canu yr un pryd.[[cite:f15b-hb-cunedda]]",
    ],
)


# ================================================================ people/gwen-john
_MW = ("Museum Wales", "Amgueddfa Cymru")
_MW_BY = ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein")
_c("f15b-mw-cats", _MW, "Gwen John, Cat studies (NMW A 5451)", _MW_BY,
   ("Gwen John acquired her first cat in 1904, a tortoiseshell that she named Edgar Quinet after the street in which she was "
    "living; she frequently captured her adored cats in spontaneous drawings; she wrote of one of her cats: ‘she is very "
    "important, perhaps the most important thing but that ought not to be, n’est pas?’; Edgar Quinet disappeared in 1908, and "
    "she wrote a poem about her loss; watercolour and pencil, 15.8 by 12.8 cm, purchased 1976; related items in the "
    "collection include Two cats sleeping, Seated tortoiseshell cat, Cat washing itself and the pencil drawing Girl with a cat, "
    "also purchased in 1976.",
    "Cafodd Gwen John ei chath gyntaf yn 1904, cath frith a enwodd yn Edgar Quinet ar ôl y stryd lle roedd yn byw; tynnai lun ei "
    "chathod annwyl yn aml mewn darluniau digymell; ysgrifennodd am un o’i chathod: ‘she is very important, perhaps the most "
    "important thing but that ought not to be, n’est pas?’; diflannodd Edgar Quinet yn 1908, ac ysgrifennodd gerdd am ei cholled; "
    "dyfrlliw a phensil, 15.8 wrth 12.8 cm, prynwyd 1976; ymhlith eitemau cysylltiedig yn y casgliad mae Two cats sleeping, "
    "Seated tortoiseshell cat, Cat washing itself a’r darlun pensil Girl with a cat, a brynwyd hefyd yn 1976."),
   "https://museum.wales/collections/online/object/4bbca3b5-681c-391e-bd60-cdc3791c31d9")
_c("f15b-mw-interior", _MW, "Gwen John, The Little Interior (NMW A 26035)", _MW_BY,
   ("This little picture is one of about twenty oil paintings Gwen John showed at the Chenil Gallery, London, in the summer of "
    "1926; the exhibition, arranged for her by her brother Augustus, was a critical and financial success; the setting is the "
    "artist’s home at 29 rue Terre Neuve, Meudon, and the table and teapot often appear in other paintings; oil on canvas, about "
    "1926, 22.2 by 27.3 cm; bequest, 2003; related items in the collection include Teapot, La Lampe, Flowers in a Vase "
    "and Plant in a pot.",
    "Mae’r llun bach hwn yn un o tua ugain o beintiadau olew a ddangosodd Gwen John yn Oriel Chenil, Llundain, yn haf 1926; bu’r "
    "arddangosfa, a drefnodd ei brawd Augustus iddi, yn llwyddiant gyda’r beirniaid ac yn ariannol; y lleoliad yw cartref yr "
    "arlunydd yn 29 rue Terre Neuve, Meudon, ac mae’r bwrdd a’r tebot yn ymddangos yn aml mewn peintiadau eraill; olew ar gynfas, "
    "tua 1926, 22.2 wrth 27.3 cm; cymynrodd, 2003; ymhlith eitemau cysylltiedig yn y casgliad mae Teapot, La Lampe, "
    "Flowers in a Vase a Plant in a pot."),
   "https://museum.wales/collections/online/object/2725e9ce-1e49-382e-a2c7-2fe8f44a4ecc/The-Little-Interior/")
_c("f15b-tate-gwenjohn", ("Tate", "Tate"), "Gwen John (display at Tate Britain)",
   ("Tate", "Tate"),
   ("After moving to Paris she continued to exhibit in London at venues such as the New English Art Club; she first worked in "
    "thin, smoothly painted layers with transparent glazes and later adopted a rougher surface with visible brushwork; she was "
    "concerned more with the volumes and forms of her sitters in space, ‘an affair of volumes’, than with their personalities; "
    "she moved to Meudon in 1911 and joined the Catholic church; she often painted in series, such as women lost in thought or "
    "reading; the display includes her Self-Portrait of 1902.",
    "Wedi symud i Baris parhaodd i arddangos yn Llundain mewn mannau fel y New English Art Club; ar y dechrau gweithiai mewn haenau "
    "tenau, llyfn gyda gwydreddau tryloyw ac yn ddiweddarach dewisodd wyneb garwach lle gwelid ôl y brwsh; roedd yn ymwneud mwy â "
    "chyfeintiau a ffurfiau ei gwrthrychau mewn gofod, ‘an affair of volumes’, nag â’u personoliaeth; symudodd i Meudon yn 1911 ac "
    "ymuno â’r eglwys Gatholig; peintiai’n aml mewn cyfresi, fel menywod ar goll yn eu meddyliau neu’n darllen; mae’r arddangosfa’n "
    "cynnwys ei Hunanbortread o 1902."),
   "https://www.tate.org.uk/visit/tate-britain/display/gwen-john")

ADD["person:gwen-john"] = dict(
    en=[
        "## Edgar Quinet",
        "Among the drawings that came to Cardiff in 1976 are many of her cats. She had her first cat in 1904, the year she came to "
        "Paris: a tortoiseshell that she named Edgar Quinet, after the street where she was then living. She drew her cats again "
        "and again, in quick drawings made from life as they slept, washed or sat watching, and the National Museum keeps sheets of "
        "these studies in watercolour and pencil.[[cite:f15b-mw-cats]]",
        "She loved them dearly. Of one of her cats she wrote, ‘she is very important, perhaps the most important thing but that "
        "ought not to be, n’est pas?’ When Edgar Quinet went missing in 1908, she wrote a poem about her loss.[[cite:f15b-mw-cats]]",
        "The Museum’s cat drawings are small, one of them less than sixteen centimetres by thirteen, and their titles tell their "
        "own story: Two Cats Sleeping, Seated Tortoiseshell Cat, Cat Washing Itself. With them came a pencil drawing, Girl with a "
        "Cat, in which a child and a cat sit together, the two loves of her art in one small sheet.[[cite:f15b-mw-cats]] "
        "The same patient eye that watched a cat curled asleep watched every sitter she painted.",
        "## An Affair of Volumes",
        "Her way of painting changed as the years went by. At first, the Tate explains, she worked in thin, smooth layers with "
        "see-through glazes; later she chose a rougher surface, where the strokes of the brush could be seen. What mattered to her "
        "was less the character of the person in front of her than the volumes and forms of a figure in space. For her, as the "
        "Tate puts it, a portrait was ‘an affair of volumes’.[[cite:f15b-tate-gwenjohn]]",
        "She often worked in series, painting women lost in thought or reading, so that one quiet subject could be seen again and "
        "again in slightly different light. Though she lived in France, she still sent her work to exhibitions in London, such as "
        "the New English Art Club, and at Tate Britain today hangs the Self-Portrait she painted in 1902, a young woman looking out "
        "steadily at the world.[[cite:f15b-tate-gwenjohn]]",
        "## The Little Interior",
        "In the summer of 1926 her brother Augustus arranged an exhibition of her work at the Chenil Gallery in London, with about "
        "twenty of her oil paintings. It was a success both with the critics and in sales, and it brought her quiet pictures before "
        "a new public in London.[[cite:f15b-mw-interior]]",
        "One of the pictures in that exhibition is The Little Interior, now in National Museum Cardiff. It is a small canvas, about "
        "22 centimetres by 27, painted in oil about 1926. It shows her own home at 29 rue Terre Neuve in Meudon, and the table and the teapot in it appear in "
        "other paintings of hers too, like old friends. It came to the Museum as a bequest in 2003, and it is one of several "
        "small still lifes of hers in the collection, with titles as plain as their subjects: Teapot, La Lampe, Flowers in a Vase "
        "and Plant in a Pot.[[cite:f15b-mw-interior]]",
        "In rooms like that one, small and still and painted with a quiet mind, the girl from Haverfordwest and Tenby made the "
        "pictures that would one day carry her name round the world, just as Augustus had foreseen. Today the cats, the teapot and "
        "the quiet women have come home to Wales, to the National Museum in Cardiff.[[cite:f15b-mw-interior,f15b-mw-cats]]",
    ],
    cy=[
        "## Edgar Quinet",
        "Ymhlith y darluniau a ddaeth i Gaerdydd yn 1976 mae llawer o’i chathod. Cafodd ei chath gyntaf yn 1904, y flwyddyn y daeth i "
        "Baris: cath frith a enwodd yn Edgar Quinet, ar ôl y stryd lle roedd yn byw ar y pryd. Tynnai lun ei chathod dro ar ôl tro, "
        "mewn darluniau cyflym o’r byw wrth iddynt gysgu, ymolchi neu eistedd yn gwylio, ac mae’r Amgueddfa Genedlaethol yn cadw "
        "dalennau o’r astudiaethau hyn mewn dyfrlliw a phensil.[[cite:f15b-mw-cats]]",
        "Roedd yn eu caru’n fawr. Am un o’i chathod ysgrifennodd, ‘she is very important, perhaps the most important thing but that "
        "ought not to be, n’est pas?’ Pan aeth Edgar Quinet ar goll yn 1908, ysgrifennodd gerdd am ei cholled.[[cite:f15b-mw-cats]]",
        "Mae darluniau cathod yr Amgueddfa yn fach, un ohonynt yn llai nag un centimetr ar bymtheg wrth dri ar ddeg, ac mae eu teitlau’n "
        "adrodd eu stori eu hun: Two Cats Sleeping, Seated Tortoiseshell Cat, Cat Washing Itself. Gyda hwy daeth darlun pensil, Girl "
        "with a Cat, lle mae plentyn a chath yn eistedd gyda’i gilydd, dau gariad ei chelf ar un ddalen fach.[[cite:f15b-mw-cats]] "
        "Yr un llygad amyneddgar a wyliai gath yn cysgu’n gylch a wyliai bob un a beintiodd.",
        "## Mater o gyfeintiau",
        "Newidiodd ei dull o beintio gyda’r blynyddoedd. Ar y dechrau, eglura’r Tate, gweithiai mewn haenau tenau, llyfn â gwydreddau "
        "tryloyw; yn ddiweddarach dewisodd wyneb garwach, lle gellid gweld ôl y brwsh. Yr hyn oedd yn bwysig iddi oedd llai cymeriad y "
        "sawl o’i blaen na chyfeintiau a ffurfiau ffigur mewn gofod. I’w thyb hi, fel y dywed y Tate, roedd portread yn ‘an affair of volumes’, yn fater "
        "o gyfeintiau.[[cite:f15b-tate-gwenjohn]]",
        "Gweithiai’n aml mewn cyfresi, gan beintio menywod ar goll yn eu meddyliau neu’n darllen, fel y gellid gweld un gwrthrych tawel "
        "dro ar ôl tro mewn goleuni ychydig yn wahanol. Er ei bod yn byw yn Ffrainc, anfonai ei gwaith o hyd i arddangosfeydd yn "
        "Llundain, fel y New English Art Club, ac yn Tate Britain heddiw mae’r Hunanbortread a beintiodd yn 1902, merch ifanc yn edrych "
        "allan yn ddiysgog ar y byd.[[cite:f15b-tate-gwenjohn]]",
        "## Y tu mewn bach",
        "Yn haf 1926 trefnodd ei brawd Augustus arddangosfa o’i gwaith yn Oriel Chenil yn Llundain, gyda thua ugain o’i pheintiadau "
        "olew. Bu’n llwyddiant gyda’r beirniaid ac o ran gwerthiant, a dug ei lluniau tawel gerbron cynulleidfa newydd yn Llundain.[[cite:f15b-mw-interior]]",
        "Un o’r lluniau yn yr arddangosfa honno yw The Little Interior, sydd bellach yn Amgueddfa Genedlaethol Caerdydd. Cynfas bach "
        "ydyw, tua 22 centimetr wrth 27, wedi’i beintio mewn olew tua 1926. Mae’n dangos ei chartref ei hun yn 29 rue Terre Neuve ym Meudon, ac mae’r bwrdd a’r tebot "
        "ynddo yn ymddangos mewn peintiadau eraill ganddi hefyd, fel hen gyfeillion. Daeth i’r Amgueddfa yn gymynrodd yn 2003, ac mae ymhlith bywyd llonydd bach eraill ganddi yn y casgliad, â "
        "theitlau mor syml â’u gwrthrychau: Teapot, La Lampe, Flowers in a Vase a Plant in a Pot.[[cite:f15b-mw-interior]]",
        "Mewn ystafelloedd fel honno, bach a llonydd ac wedi’u peintio â meddwl tawel, y gwnaeth y ferch o Hwlffordd a Dinbych-y-pysgod "
        "y lluniau a fyddai ryw ddydd yn cario’i henw o amgylch y byd, yn union fel y rhagwelodd Augustus. Heddiw mae’r cathod, y tebot "
        "a’r menywod tawel wedi dod adref i Gymru, i’r Amgueddfa Genedlaethol yng Nghaerdydd.[[cite:f15b-mw-interior,f15b-mw-cats]]",
    ],
)


# ================================================================ books/ricemarch-psalter
_LAW = ("Lawlor 1914", "Lawlor 1914")
_LAW_BY = ("H. J. Lawlor, The Psalter and Martyrology of Ricemarch (Henry Bradshaw Society, 1914), introduction",
           "H. J. Lawlor, The Psalter and Martyrology of Ricemarch (Henry Bradshaw Society, 1914), rhagymadrodd")
_LAW_URL = "https://archive.org/details/psalterandmartyr47rhgyuoft"
_c("f15b-lawlor-colours", _LAW, "The manuscript, its decoration and its date, pp. xvi–xxii", _LAW_BY,
   ("The manuscript contains 159 leaves of vellum (160 x 105 mm.) ruled for 24 lines; John (Ieuan) used only three pigments, "
    "red, yellow and green, laid on the vellum in patches and bands; the artist’s method can be learned from ff. 31–34, which "
    "remain unfinished: in the spaces left by Ithael he drew the ornamental letters in black and white, not in the order in "
    "which they come, then filled the interstices with colour and traced the outlines with red dots; the same colours are used "
    "in the first pages of the De Trinitate, after which only red and yellow; the date lies within the first nineteen-year "
    "period of the 532-year cycle on f. 26, between 1064 and 1082, the cycle being written before Easter (24 April) 1082; the "
    "Sunday letter f in the table on f. 25v points to the year 1079.",
    "Mae yn y llawysgrif 159 o ddalennau memrwn (160 x 105 mm.) wedi’u llinellu ar gyfer 24 llinell; defnyddiodd Ieuan dri lliw "
    "yn unig, coch, melyn a gwyrdd, wedi’u gosod ar y memrwn mewn clytiau a bandiau; gellir dysgu dull yr arlunydd o ddalennau "
    "31–34, sy’n anorffenedig: yn y bylchau a adawodd Ithael lluniodd y llythrennau addurnol mewn du a gwyn, nid yn eu trefn, yna "
    "llenwi’r gofodau â lliw ac olrhain yr amlinellau â dotiau coch; defnyddir yr un lliwiau ar ddalennau cyntaf y De Trinitate, ac "
    "wedyn coch a melyn yn unig; mae’r dyddiad o fewn cyfnod cyntaf o bedair blynedd ar bymtheg y cylch 532 mlynedd ar ddalen 26, "
    "rhwng 1064 a 1082, a ysgrifennwyd cyn y Pasg (24 Ebrill) 1082; mae’r llythyren Sul f yn y tabl ar ddalen 25v yn cyfeirio at y "
    "flwyddyn 1079."),
   _LAW_URL)
_c("f15b-lawlor-history", _LAW, "The history of the manuscript, pp. xxii–xxiv", _LAW_BY,
   ("Of its history from the end of the eleventh century to the beginning of the seventeenth nothing is known; it belonged to "
    "William Bedell, Provost of Trinity College, Dublin, 1627–29 and Bishop of Kilmore from 1629, whose signature is on f. 2; "
    "between 1623 and 1626, probably in 1624, he lent ‘the Psalter of David written by Ricemarcus in the Irish hand’ to "
    "Archbishop James Ussher, who esteemed it ‘for the translation’s sake (being not the Vulgar, but according to the Hebrew "
    "Verity)’ and for ‘the Tables and Kalender in the beginning’; Bedell planned to translate the Psalter into Irish and thought "
    "Ricemarch’s text might be its basis, and on 12 August 1628 asked Ussher for the manuscript; in his will he bequeathed his "
    "‘manuscript Psalter in the Irish character’ to Ussher; it reached its present resting place with Ussher’s books about 1665; "
    "how it came to Bedell is an enigma.",
    "Ni wyddys dim am ei hanes o ddiwedd yr unfed ganrif ar ddeg hyd ddechrau’r ail ar bymtheg; roedd yn eiddo i William Bedell, "
    "Profost Coleg y Drindod, Dulyn, 1627–29 ac Esgob Kilmore o 1629, y mae ei lofnod ar ddalen 2; rhwng 1623 a 1626, yn 1624 "
    "mae’n debyg, rhoes fenthyg ‘Salter Dafydd a ysgrifennwyd gan Ricemarcus yn y llaw Wyddelig’ i’r Archesgob James Ussher, a’i "
    "parchai ‘er mwyn y cyfieithiad (nid y Vulgate ond yn ôl y Gwirionedd Hebraeg)’ ac am ‘y Tablau a’r Calendr ar y dechrau’; "
    "bwriadai Bedell gyfieithu’r Salmau i’r Wyddeleg gan feddwl y gallai testun Rhygyfarch fod yn sail, ac ar 12 Awst 1628 gofynnodd "
    "i Ussher am y llawysgrif; yn ei ewyllys gadawodd ei ‘Salter llawysgrif yn y llythyren Wyddelig’ i Ussher; cyrhaeddodd ei "
    "chartref presennol gyda llyfrau Ussher tua 1665; dirgelwch yw sut y daeth i Bedell."),
   _LAW_URL)
_c("f15b-lawlor-bradshaw", _LAW, "Henry Bradshaw and the Martyrology; the school of Llanbadarn, pp. xiv, xxiv", _LAW_BY,
   ("The home of Sulien’s family was Ceredigion; John (Ieuan) son of Sulien was arch-priest of Llanbadarn; a younger Sulien, son "
    "of Ricemarch, a teacher of some eminence, is described as ‘a son of Padarn’; St David is not mentioned in the Martyrology, "
    "though St Padarn is duly commemorated on April 15th; in the nineteenth century J. O. Westwood described the book in his "
    "Palaeographia Sacra Pictoria (1843–5) and in Archaeologia Cambrensis; Henry Bradshaw visited Dublin in January 1877 to examine the book and "
    "discovered to his great surprise that it contained a copy of the Hieronymian Martyrology; before he left Ireland he "
    "numbered the leaves, made a collation and copied the Martyrology in full.",
    "Ceredigion oedd cartref teulu Sulien; roedd Ieuan fab Sulien yn archoffeiriad Llanbadarn; disgrifir Sulien iau, mab "
    "Rhygyfarch, athro o gryn fri, fel ‘mab i Badarn’; nid enwir Dewi Sant yn y Ferthyrdraeth, er bod Padarn Sant yn cael ei goffáu "
    "yn briodol ar 15 Ebrill; yn y bedwaredd ganrif ar bymtheg disgrifiodd J. O. Westwood y llyfr yn ei Palaeographia Sacra "
    "Pictoria (1843–5) ac yn Archaeologia Cambrensis; ymwelodd Henry Bradshaw â Dulyn ym mis Ionawr 1877 i archwilio’r llyfr a darganfod er syndod mawr "
    "iddo fod ynddo gopi o Ferthyrdraeth Jerôm; cyn gadael Iwerddon rhifodd y dalennau, gwneud coladiad a chopïo’r Ferthyrdraeth "
    "yn llawn."),
   _LAW_URL)

ADD["book:ricemarch-psalter"] = dict(
    en=[
        "## Three Colours and an Unfinished Page",
        "The work of the brothers can still be watched taking shape on the page. The book is small: its leaves of vellum measure "
        "about 16 centimetres by 10.5, and each is ruled for twenty-four lines. Ieuan used only three colours, red, yellow and green, "
        "laid on the vellum in patches and bands.[[cite:f15b-lawlor-colours]]",
        "Four of its leaves, folios 31 to 34, were never finished, and they show how he worked. Ithael wrote the text and left "
        "spaces for the great letters. Into those spaces Ieuan drew the ornamental letters in black and white, not in the order in "
        "which they come in the book. When he had drawn several, he filled the spaces between the lines with colour and traced the "
        "outlines with red dots. The same colours appear in the first pages of his copy of Saint Augustine, though after those "
        "pages he used only red and yellow.[[cite:f15b-lawlor-colours]]",
        "## Dating the Book",
        "The book carries its own clue to its age. On folio 26 is a great table for finding the date of Easter, a cycle of 532 "
        "years, and Lawlor showed that it was written within its first period of nineteen years, between 1064 and 1082. It must "
        "have been written before Easter Day, 24 April 1082, when its first line became of no use. A Sunday letter in the table on "
        "the page before points, he thought, to the year 1079 as the year when Ithael did his work.[[cite:f15b-lawlor-colours]]",
        "## Bedell and Ussher",
        "After that, the book is lost to sight for five hundred years: nothing at all is known of its story from the end of the "
        "eleventh century to the beginning of the seventeenth. Then it turns up in Ireland, in the hands of William Bedell, Provost "
        "of Trinity College, Dublin, from 1627 to 1629 and then Bishop of Kilmore, whose signature is on its second leaf. How it "
        "came to him, Lawlor says, is a mystery.[[cite:f15b-lawlor-history]]",
        "Some time between 1623 and 1626 Bedell lent ‘the Psalter of David written by Ricemarcus in the Irish hand’, as he called "
        "it, to Archbishop James Ussher, one of the great scholars of his age. Ussher prized it for its translation, ‘not the "
        "Vulgar, but according to the Hebrew Verity’, and for the tables and calendar at the beginning.[[cite:f15b-lawlor-history]]",
        "Bedell had a plan of his own. He wished to translate the Psalms into Irish, and he believed that Rhygyfarch’s text might be "
        "the ground of the new version, so on 12 August 1628 he wrote to Ussher asking to have the manuscript back. In his will he "
        "left his ‘manuscript Psalter in the Irish character’ to Ussher, and about 1665 it came with Ussher’s books to the library "
        "of Trinity College, where it rests today.[[cite:f15b-lawlor-history]]",
        "## Bradshaw’s Discovery",
        "Even when scholars began to describe it in the nineteenth century, no one knew all that it held. In January 1877 the Cambridge scholar Henry Bradshaw went to "
        "Dublin to examine it, and found to his great surprise that it held a copy of the Martyrology of Jerome. Before he left "
        "Ireland he numbered its leaves, worked through it page by page and copied the Martyrology in full.[[cite:f15b-lawlor-bradshaw]]",
        "In that calendar of the saints Lawlor noticed something that points straight back to the family of Sulien. Saint David is "
        "not named in it, but Saint Padarn is duly kept on 15 April. The home of the family was Ceredigion, Ieuan was archpriest of "
        "Llanbadarn, and a younger Sulien, son of Rhygyfarch and a teacher of note, was called ‘a son of Padarn’. The little book "
        "in Dublin is truly a book of Padarn’s church.[[cite:f15b-lawlor-bradshaw]]",
    ],
    cy=[
        "## Tri lliw a thudalen anorffenedig",
        "Gellir gwylio gwaith y brodyr yn cymryd ei siâp ar y dudalen o hyd. Llyfr bach ydyw: mae ei ddalennau memrwn tua 16 centimetr "
        "wrth 10.5, a phob un wedi’i llinellu ar gyfer pedair llinell ar hugain. Tri lliw yn unig a ddefnyddiodd Ieuan, coch, melyn a "
        "gwyrdd, wedi’u gosod ar y memrwn mewn clytiau a bandiau.[[cite:f15b-lawlor-colours]]",
        "Ni orffennwyd pedair o’i ddalennau, ffolios 31 i 34, ac maent yn dangos sut y gweithiai. Ysgrifennodd Ithael y testun a "
        "gadael bylchau i’r llythrennau mawr. I’r bylchau hynny lluniodd Ieuan y llythrennau addurnol mewn du a gwyn, nid yn y drefn y "
        "dônt yn y llyfr. Wedi iddo lunio sawl un, llenwodd y gofodau rhwng y llinellau â lliw ac olrhain yr amlinellau â dotiau coch. "
        "Mae’r un lliwiau i’w gweld ar dudalennau cyntaf ei gopi o Awstin Sant, er mai coch a melyn yn unig a ddefnyddiodd wedi’r "
        "tudalennau hynny.[[cite:f15b-lawlor-colours]]",
        "## Dyddio’r llyfr",
        "Mae’r llyfr yn cario’i gliw ei hun i’w oed. Ar ffolio 26 mae tabl mawr i gael dyddiad y Pasg, cylch o 532 o flynyddoedd, a "
        "dangosodd Lawlor iddo gael ei ysgrifennu o fewn ei gyfnod cyntaf o bedair blynedd ar bymtheg, rhwng 1064 a 1082. Rhaid ei fod "
        "wedi’i ysgrifennu cyn Sul y Pasg, 24 Ebrill 1082, pan aeth ei linell gyntaf yn ddiwerth. Mae llythyren Sul yn y tabl ar y "
        "dudalen cynt yn cyfeirio, yn ei farn ef, at 1079 fel y flwyddyn y gwnaeth Ithael ei waith.[[cite:f15b-lawlor-colours]]",
        "## Bedell ac Ussher",
        "Wedi hynny, mae’r llyfr o’r golwg am bum can mlynedd: ni wyddys dim o gwbl am ei hanes o ddiwedd yr unfed ganrif ar ddeg hyd "
        "ddechrau’r ail ar bymtheg. Yna mae’n ymddangos yn Iwerddon, yn nwylo William Bedell, Profost Coleg y Drindod, Dulyn, o 1627 i "
        "1629 ac yna Esgob Kilmore, y mae ei lofnod ar ei ail ddalen. Sut y daeth iddo, medd Lawlor, sy’n ddirgelwch.[[cite:f15b-lawlor-history]]",
        "Rywbryd rhwng 1623 a 1626 rhoes Bedell fenthyg ‘the Psalter of David written by Ricemarcus in the Irish hand’, fel y’i galwai, "
        "i’r Archesgob James Ussher, un o ysgolheigion mawr ei oes. Trysorai Ussher ef am ei gyfieithiad, ‘not the Vulgar, but "
        "according to the Hebrew Verity’, ac am y tablau a’r calendr ar y dechrau.[[cite:f15b-lawlor-history]]",
        "Roedd gan Bedell gynllun ei hun. Dymunai gyfieithu’r Salmau i’r Wyddeleg, a chredai y gallai testun Rhygyfarch fod yn sail i’r "
        "fersiwn newydd, felly ar 12 Awst 1628 ysgrifennodd at Ussher i ofyn am y llawysgrif yn ôl. Yn ei ewyllys gadawodd ei "
        "‘manuscript Psalter in the Irish character’ i Ussher, a thua 1665 daeth gyda llyfrau Ussher i lyfrgell Coleg y Drindod, lle "
        "mae’n gorffwys heddiw.[[cite:f15b-lawlor-history]]",
        "## Darganfyddiad Bradshaw",
        "Hyd yn oed pan ddechreuodd ysgolheigion ei ddisgrifio yn y bedwaredd ganrif ar bymtheg, ni wyddai neb y cyfan oedd ynddo. Ym mis Ionawr 1877 aeth yr ysgolhaig o Gaergrawnt, Henry Bradshaw, "
        "i Ddulyn i’w archwilio, a chael er syndod mawr iddo fod ynddo gopi o Ferthyrdraeth Jerôm. Cyn gadael Iwerddon rhifodd ei "
        "ddalennau, gweithio drwyddo dudalen wrth dudalen a chopïo’r Ferthyrdraeth yn llawn.[[cite:f15b-lawlor-bradshaw]]",
        "Yn y calendr saint hwnnw sylwodd Lawlor ar rywbeth sy’n cyfeirio’n syth yn ôl at deulu Sulien. Nid enwir Dewi Sant ynddo, ond "
        "cedwir gŵyl Padarn Sant yn briodol ar 15 Ebrill. Ceredigion oedd cartref y teulu, roedd Ieuan yn archoffeiriad Llanbadarn, a "
        "gelwid Sulien iau, mab Rhygyfarch ac athro o fri, yn ‘fab i Badarn’. Llyfr eglwys Padarn yn wir yw’r llyfr bach yn Nulyn.[[cite:f15b-lawlor-bradshaw]]",
    ],
)


# ================================================================ towns/mold
_c("f15b-lewis-mold-castle", _LEWIS, "Mold: the castle and its history", _LEWIS_BY,
   ("The British name Y Wyddgrûg, ‘a lofty and conspicuous hill’, came from the Bailey Hill, a mound partly natural and partly "
    "artificial on the north-west side of the town; the Normans called it Montault, of which Mold is supposed to be a contraction; "
    "William Rufus granted Mold to Eustace de Cruier, who probably built its castle; under Henry I it belonged to Robert, Seneschal "
    "of Chester, called Robert de Montalt, and was so strongly fortified that it resisted repeated attacks; in 1198 it was taken by "
    "the Welsh under Llewelyn ab Iorwerth, who kept it for some time; by the treaty of 1240 Davydd ab Llewelyn was allowed to keep "
    "Mold, but the next year was compelled to give it up; in 1245 Davydd took the castle by storm; in 1263 it was taken by Grufydd "
    "ab Gwenwynwyn, lord of Powys, who razed it; in 1322 Sir Grufydd Llwyd seized it; its final demolition is attributed to Owain "
    "Glyndwr; in 1645 the mansion of Gwysaney, garrisoned for the king, was taken by Sir William Brereton.",
    "Daeth yr enw Brythoneg Yr Wyddgrug, ‘bryn uchel ac amlwg’, o Fryn y Beili, twmpath rhannol naturiol a rhannol o waith dyn ar "
    "ochr ogledd-orllewinol y dref; galwodd y Normaniaid ef yn Montault, a thybir mai talfyriad ohono yw Mold; rhoes William Rufus "
    "yr Wyddgrug i Eustace de Cruier, a gododd ei chastell mae’n debyg; dan Harri I roedd yn eiddo i Robert, Distain Caer, a elwid "
    "Robert de Montalt, ac roedd mor gadarn fel y gwrthsafodd ymosodiadau dro ar ôl tro; yn 1198 cymerwyd ef gan y Cymry dan "
    "Lywelyn ab Iorwerth, a’i cadwodd am gyfnod; drwy gytundeb 1240 caniatawyd i Ddafydd ap Llywelyn gadw’r Wyddgrug, ond y "
    "flwyddyn wedyn gorfu iddo’i ildio; yn 1245 cymerodd Dafydd y castell drwy ymosod; yn 1263 cymerwyd ef gan Ruffudd ap "
    "Gwenwynwyn, arglwydd Powys, a’i chwalodd; yn 1322 cipiodd Syr Gruffudd Llwyd ef; priodolir ei ddymchwel terfynol i Owain "
    "Glyndŵr; yn 1645 cymerwyd plasty Gwysane, a oedd wedi’i gadw i’r brenin, gan Syr William Brereton."),
   _BHO + "pp213-223")
_c("f15b-lewis-mold-trade", _LEWIS, "Mold: the town, its minerals and trade", _LEWIS_BY,
   ("The town stands on a gentle slope in a small fertile plain watered by the river Alyn, and consists principally of one long "
    "street crossed by two smaller ones; the parish, with Nerquis and Tryddin, has about 20,000 acres; the western district is "
    "rich in lead-ore, though work is impeded by the Alyn, which runs underground for somewhat less than a mile; the eastern part "
    "has coal and ironstone, with cannel coal within two miles south of the town; in Argoed and Bistre is potters’-clay, with "
    "works for earthenware and fire-bricks and for smelting lead; a cotton-mill on the Alyn, built in 1792, lit with gas in 1812 "
    "and enlarged in 1825, employs more than 300 persons; markets on Wednesday and Saturday; an act of 1847 for a railway to the "
    "Chester and Holyhead line, through a district expected to yield 600,000 to 800,000 tons of minerals a year; by the act of "
    "1832 Mold was made a borough contributory with Flint; though Flint is the county town, the assizes are held at Mold in a "
    "handsome shire hall lately erected; a county-debt court was established in 1847.",
    "Saif y dref ar lethr esmwyth mewn gwastadedd bach ffrwythlon a ddyfrheir gan afon Alun, ac un stryd hir a groesir gan ddwy "
    "lai yw hi gan mwyaf; mae gan y plwyf, gyda Nercwys a Threuddyn, tua 20,000 o erwau; mae’r rhan orllewinol yn gyfoethog o fwyn "
    "plwm, er bod afon Alun, sy’n rhedeg dan y ddaear am ychydig llai na milltir, yn rhwystro’r gwaith; mae glo a mwyn haearn yn y "
    "rhan ddwyreiniol, a glo canel o fewn dwy filltir i’r de o’r dref; yn Argoed a Bistre mae clai crochenwyr, gyda gweithfeydd "
    "llestri a brics tân a thoddi plwm; mae melin gotwm ar afon Alun, a godwyd yn 1792, a oleuwyd â nwy yn 1812 ac a estynnwyd yn "
    "1825, yn cyflogi dros 300 o bobl; marchnadoedd ddydd Mercher a dydd Sadwrn; deddf 1847 ar gyfer rheilffordd i lein Caer a "
    "Chaergybi, drwy ardal y disgwylid iddi roi 600,000 i 800,000 tunnell o fwynau y flwyddyn; drwy ddeddf 1832 gwnaed yr "
    "Wyddgrug yn fwrdeistref ynghyd â’r Fflint; er mai’r Fflint yw tref y sir, cynhelir y brawdlysoedd yn yr Wyddgrug mewn neuadd "
    "sir hardd a godwyd yn ddiweddar; sefydlwyd llys mân-ddyledion y sir yn 1847."),
   _BHO + "pp213-223")

ADD["town:town-mold"] = dict(
    en=[
        "## The Castle on Bailey Hill",
        "The courts and the county hall stand in a town that grew up under a castle. Samuel Lewis, writing in 1849, explains that "
        "the name Yr Wyddgrug, ‘a lofty and conspicuous hill’, comes from the Bailey Hill, a great mound on the north-west side of "
        "the town, partly natural and partly raised by hand. The Normans who built on it called it Montault, the high mount, and "
        "the English name Mold is thought to be a shortening of that.[[cite:f15b-lewis-mold-castle]]",
        "William Rufus granted Mold to his follower Eustace de Cruer, who most likely built the first castle, and in the days of "
        "Henry I it belonged to Robert, the steward of Chester, called from this place Robert de Montalt. It was strong by nature "
        "and by art, and it stood through many attacks until Owain Gwynedd took it.[[cite:f15b-lewis-mold-castle]]",
        "The castle changed hands again and again as the princes of Gwynedd fought for their land. In 1198 Llywelyn ab Iorwerth "
        "took it and held it for some time. By the peace of 1240 his son Dafydd ap Llywelyn was allowed to keep Mold, though the "
        "next year he was made to give it up; in 1245 he won it back by storm. In 1263 Gruffudd ap Gwenwynwyn, lord of Powys, took "
        "it and razed it to the ground, and in 1322 Sir Gruffudd Llwyd seized it in his rising. Lewis believed that the castle was "
        "finally brought down in the days of Owain Glyndŵr, and in 1645, in the Civil War, the house of Gwysaney near the town, "
        "held for the king, was taken by Sir William Brereton.[[cite:f15b-lewis-mold-castle]]",
        "## Lead, Coal and Cotton",
        "In Lewis’s day Mold was a busy town of one long street and two smaller ones, on a gentle slope in a small fertile plain "
        "watered by the river Alun. The hills around it were rich in minerals. The west of the parish held lead ore in the "
        "limestone, though the work was hard, for the Alun runs underground there for almost a mile. The east held coal and "
        "ironstone, and there was cannel coal within two miles south of the town.[[cite:f15b-lewis-mold-trade]]",
        "At Argoed and Bistre there was potters’ clay, with works for earthenware and fire-bricks and for smelting lead. On the "
        "Alun stood a cotton mill, built in 1792, lit by gas in 1812 and enlarged in 1825, where more than 300 people worked. "
        "Markets were held on Wednesdays and Saturdays, and in 1847 an Act was passed for a railway from Mold to the Chester and "
        "Holyhead line, through country that was expected to send out 600,000 to 800,000 tons of minerals a year.[[cite:f15b-lewis-mold-trade]]",
        "## The Assize Town",
        "Mold was also becoming the place where the law of the county was kept. By the Reform Act of 1832 it was made a borough, "
        "sharing a member of parliament with Flint and other towns. Flint was still the county town, but for want of a hall there, "
        "and because Mold lay in the middle of the county, the assizes were held at Mold, in a handsome new shire hall, and a "
        "county court for debts was set up there in 1847.[[cite:f15b-lewis-mold-trade]]",
        "This was the Mold into which Daniel Owen was born in 1836, a town of mines and mills, chapels and courts, under the old "
        "castle mound of the princes. The life of such a town, its workers and its chapel people, would fill the novels that made "
        "him the foremost Welsh novelist of his century.[[cite:f15b-lewis-mold-trade,f15b-lewis-mold-castle]]",
    ],
    cy=[
        "## Y castell ar Fryn y Beili",
        "Saif y llysoedd a neuadd y sir mewn tref a dyfodd dan gastell. Mae Samuel Lewis, yn ysgrifennu yn 1849, yn egluro bod yr enw "
        "Yr Wyddgrug, ‘bryn uchel ac amlwg’, yn dod o Fryn y Beili, twmpath mawr ar ochr ogledd-orllewinol y dref, yn rhannol naturiol "
        "ac yn rhannol wedi’i godi â llaw. Galwodd y Normaniaid a adeiladodd arno ef yn Montault, y bryn uchel, a thybir mai talfyriad "
        "o hwnnw yw’r enw Saesneg Mold.[[cite:f15b-lewis-mold-castle]]",
        "Rhoes William Rufus yr Wyddgrug i’w ddilynwr Eustace de Cruer, a gododd y castell cyntaf yn ôl pob tebyg, ac yn nyddiau Harri "
        "I roedd yn eiddo i Robert, distain Caer, a elwid ar ôl y lle hwn yn Robert de Montalt. Roedd yn gadarn o ran natur a chrefft, "
        "a gwrthsafodd lawer ymosodiad nes i Owain Gwynedd ei gymryd.[[cite:f15b-lewis-mold-castle]]",
        "Newidiodd y castell ddwylo dro ar ôl tro wrth i dywysogion Gwynedd ymladd am eu tir. Yn 1198 cymerodd Llywelyn ab Iorwerth ef "
        "a’i ddal am gyfnod. Drwy heddwch 1240 caniatawyd i’w fab Dafydd ap Llywelyn gadw’r Wyddgrug, er y gorfodwyd ef i’w ildio y "
        "flwyddyn wedyn; yn 1245 enillodd ef yn ôl drwy ymosod. Yn 1263 cymerodd Gruffudd ap Gwenwynwyn, arglwydd Powys, ef a’i chwalu "
        "i’r llawr, ac yn 1322 cipiodd Syr Gruffudd Llwyd ef yn ei wrthryfel. Credai Lewis mai yn nyddiau Owain Glyndŵr y dymchwelwyd y "
        "castell o’r diwedd, ac yn 1645, yn y Rhyfel Cartref, cymerwyd plasty Gwysane ger y dref, a ddelid dros y brenin, gan Syr "
        "William Brereton.[[cite:f15b-lewis-mold-castle]]",
        "## Plwm, glo a chotwm",
        "Yn nyddiau Lewis roedd yr Wyddgrug yn dref brysur o un stryd hir a dwy lai, ar lethr esmwyth mewn gwastadedd bach ffrwythlon "
        "a ddyfrheir gan afon Alun. Roedd y bryniau o’i chwmpas yn gyfoethog o fwynau. Roedd mwyn plwm yn y calchfaen yng ngorllewin y "
        "plwyf, er bod y gwaith yn galed, gan fod afon Alun yn rhedeg dan y ddaear yno am bron i filltir. Yn y dwyrain roedd glo a mwyn "
        "haearn, a cheid glo canel o fewn dwy filltir i’r de o’r dref.[[cite:f15b-lewis-mold-trade]]",
        "Yn Argoed a Bistre roedd clai crochenwyr, gyda gweithfeydd llestri pridd a brics tân a thoddi plwm. Ar afon Alun safai melin "
        "gotwm, a godwyd yn 1792, a oleuwyd â nwy yn 1812 ac a estynnwyd yn 1825, lle gweithiai dros 300 o bobl. Cynhelid marchnadoedd "
        "ar ddyddiau Mercher a Sadwrn, ac yn 1847 pasiwyd Deddf i godi rheilffordd o’r Wyddgrug i lein Caer a Chaergybi, drwy wlad y "
        "disgwylid iddi anfon allan 600,000 i 800,000 tunnell o fwynau y flwyddyn.[[cite:f15b-lewis-mold-trade]]",
        "## Tref y brawdlys",
        "Roedd yr Wyddgrug hefyd yn dod yn lle i gadw cyfraith y sir. Drwy Ddeddf Diwygio 1832 fe’i gwnaed yn fwrdeistref, yn rhannu "
        "aelod seneddol â’r Fflint a threfi eraill. Y Fflint oedd tref y sir o hyd, ond gan nad oedd neuadd yno, a chan fod yr Wyddgrug "
        "yng nghanol y sir, yn yr Wyddgrug y cynhelid y brawdlysoedd, mewn neuadd sir hardd newydd, a sefydlwyd llys sirol i ddyledion "
        "yno yn 1847.[[cite:f15b-lewis-mold-trade]]",
        "Dyma’r Wyddgrug y ganwyd Daniel Owen iddi yn 1836, tref o byllau a melinau, capeli a llysoedd, dan hen dwmpath castell y "
        "tywysogion. Bywyd tref o’r fath, ei gweithwyr a phobl ei chapeli, a fyddai’n llenwi’r nofelau a’i gwnaeth yn brif nofelydd "
        "Cymraeg ei ganrif.[[cite:f15b-lewis-mold-trade,f15b-lewis-mold-castle]]",
    ],
)


# ================================================================ people/nidan
_c("f15b-lewis-llanidan", _LEWIS, "Llanidan", _LEWIS_BY,
   ("Llanidan, a parish in the hundred of Menai, Anglesey, 7 miles from Bangor, with 1370 inhabitants, on the western shore of "
    "the Menai; 4001 acres, of which 30 are common or waste, the lands in a good state of cultivation; Llanidan Hall, a seat of Lord "
    "Boston’s, commands fine prospects; the living is a vicarage with the perpetual curacies of Llanddaniel-Vab, Llanedwen and "
    "Llanvair-y-Cwmmwd annexed; Bryn Gwyn, a circular cavity 180 feet across, was surrounded by a great rampart of earth and stones "
    "and had near it a circle of stones, one of which, now part of the gable of a dwelling-house, is above twelve feet high; limestone is quarried and burnt, much of it shipped coastwise to Liverpool; fairs at Bryn Siencyn; the church, "
    "dedicated to St Nidan, was appropriated to the convent of Bethgelert, whose revenues shared the fate of that house in 1535; "
    "the advowson was granted by Queen Elizabeth to Edward Downam and Peter Ashton, sold in 1605 to Richard Prytherch of Myvyrian, "
    "passed by his daughter’s marriage to the Llwyds of Lligwy, and was later bought by Lord Uxbridge, who left it to the father of "
    "the present Lord Boston; the present church, built only a few years ago at some distance from the former, cost upwards of "
    "£600; the old church, mostly demolished, was one of the most important religious buildings in Anglesey, in an almost circular "
    "enclosure surrounded by ‘tall ancestral trees’, not twenty yards behind Lord Boston’s mansion; it was given up because it "
    "needed costly repair and the people had moved to Bryn Siencyn; a Church day school at Bryn Siencyn; the Rev. Henry Rowlands, "
    "author of Mona Antiqua Restaurata (1723), was vicar of the parish when he wrote it; Bôdowyr has a cromlech on upright stones; "
    "Caer Lêb, ‘the moated intrenchment’, a quadrangular area with a double rampart and ditch and foundations of square and "
    "circular buildings within; Castell Idris, on a rock, defended by three walls in the form of a crescent.",
    "Llanidan, plwyf yng nghantref Menai, Môn, 7 milltir o Fangor, â 1370 o drigolion, ar lan orllewinol y Fenai; 4001 o erwau, a 30 "
    "ohonynt yn dir comin neu ddiffaith, a’r tiroedd mewn cyflwr da; mae gan Blas Llanidan, un o gartrefi’r Arglwydd Boston, olygfeydd "
    "braf; ficeriaeth yw’r fywoliaeth gyda churadiaethau parhaol Llanddaniel-fab, Llanedwen a Llanfair-y-cwmwd ynghlwm; roedd Bryn "
    "Gwyn, pant crwn 180 troedfedd ar draws, wedi’i amgylchynu gan ragfur mawr o bridd a cherrig a chylch o feini gerllaw, ac mae un "
    "ohonynt, sydd bellach yn rhan o dalcen tŷ annedd, dros ddeuddeg troedfedd o uchder; cloddir a llosgir "
    "calchfaen, a llawer ohono’n cael ei gludo ar hyd yr arfordir i Lerpwl; ffeiriau ym Mrynsiencyn; cysegrwyd yr eglwys i Sant Nidan "
    "ac roedd yn eiddo i briordy Beddgelert, a rannodd dynged y tŷ hwnnw yn 1535; rhoddwyd yr hawl i benodi gan y Frenhines Elisabeth "
    "i Edward Downam a Peter Ashton, a’i gwerthu yn 1605 i Richard Prytherch o’r Myfyrian, aeth drwy briodas ei ferch i Lwydiaid "
    "Lligwy, ac fe’i prynwyd wedyn gan yr Arglwydd Uxbridge, a’i gadawodd i dad yr Arglwydd Boston presennol; codwyd yr eglwys "
    "bresennol ychydig flynyddoedd yn ôl beth pellter o’r hen un, am dros £600; roedd yr hen eglwys, a ddymchwelwyd gan mwyaf, yn un "
    "o adeiladau crefyddol pwysicaf Môn, mewn clos bron yn grwn wedi’i amgylchynu gan ‘goed tal yr hynafiaid’, lai nag ugain llath y "
    "tu ôl i blasty’r Arglwydd Boston; fe’i gadawyd am fod angen atgyweirio costus a bod y bobl wedi symud i Frynsiencyn; ysgol "
    "ddyddiol eglwysig ym Mrynsiencyn; roedd y Parch. Henry Rowlands, awdur Mona Antiqua Restaurata (1723), yn ficer y plwyf pan "
    "ysgrifennodd hi; mae cromlech ar feini unionsyth ym Modowyr; Caer Leb, ‘y gaer â ffos’, llecyn pedwar ochr â rhagfur dwbl a "
    "ffos a sylfeini adeiladau sgwâr a chrwn oddi mewn; Castell Idris, ar graig, wedi’i amddiffyn gan dri mur ar ffurf cilgant."),
   _BHO + "pp56-69")

ADD["person:nidan"] = dict(
    en=[
        "## A Church of Beddgelert",
        "While the calendars of Wales and of Aberdeen kept Nidan’s day, his church in Môn lived on through the centuries. Samuel "
        "Lewis, writing in 1849, describes Llanidan as a parish of 1,370 people on the western shore of the Menai, seven miles from "
        "Bangor. Its people quarried and burnt limestone, much of it shipped along the coast to Liverpool, and fairs were held at "
        "Bryn Siencyn near the strait. The parish covered some 4,000 acres of well-farmed land, and from Llanidan Hall, the home of Lord "
        "Boston, there were fine views across the water.[[cite:f15b-lewis-llanidan]]",
        "The church of Saint Nidan, Lewis records, belonged in the Middle Ages to the priory of Beddgelert, and its income shared "
        "the fate of that house in 1535. Queen Elizabeth granted the right to name its priest to Edward Downam and Peter Ashton, "
        "who sold it in 1605 to Richard Prytherch of Myfyrian. Through his daughter’s marriage it passed to the Lloyds of Lligwy, "
        "and later it was bought by Lord Uxbridge, who left it to the father of Lord Boston. In Lewis’s day the vicar of Llanidan cared for three more churches "
        "as well, Llanddaniel-fab, Llanedwen and Llanfair-y-cwmwd, so that Nidan’s church stood at the head of a small family of "
        "parishes along the Menai.[[cite:f15b-lewis-llanidan]]",
        "## The Old Church and the New",
        "Lewis saw the old church when most of it had already been taken down. It had been a fine church, he wrote, one of the most "
        "important in the whole of Môn, and it stood in a strange place: in an enclosure almost round, ringed with ‘tall ancestral "
        "trees’, less than twenty yards behind the mansion of Lord Boston.[[cite:f15b-lewis-llanidan]]",
        "Two reasons were given for leaving it. It needed so much repair that a new building seemed the better choice, and the "
        "people of the parish had moved towards Bryn Siencyn, so that a church there would be nearer to them. The new church was "
        "built a few years before Lewis wrote, some way from the old, at a cost of more than £600, and a Church day school was held "
        "at Bryn Siencyn too.[[cite:f15b-lewis-llanidan]]",
        "## Henry Rowlands of Llanidan",
        "Llanidan had one vicar whose name is known far beyond Môn. The Reverend Henry Rowlands was vicar of the parish when he "
        "wrote his great book on the antiquities of the island, Mona Antiqua Restaurata, published in 1723, and many of the "
        "monuments he described lay in his own parish.[[cite:f15b-lewis-llanidan]]",
        "Lewis lists some of them. At Bodowyr stands a cromlech, its capstone still resting on its upright stones. Caer Leb, ‘the "
        "moated fort’, is a four-sided enclosure with a double rampart and a broad ditch, and inside it are the foundations of square "
        "and round buildings. Castell Idris, on the top of a rock, was guarded on its open sides by three walls in the shape of a "
        "crescent, a strong place still in good order in Lewis’s day. At Bryn Gwyn there had been a great round hollow, 180 feet "
        "across, ringed by a bank of earth and stones, with a circle of standing stones beside it; one of them, more than twelve feet "
        "high, now forms part of the gable of a house.[[cite:f15b-lewis-llanidan]]",
        "So the parish that Nidan founded, the confessor of Penmon and the kinsman of the kings of the Old North, became in its "
        "turn the home of one of the first historians of Môn, and Nidan’s stone reliquary and his ever-filling stoup still wait in "
        "the old church among the trees.[[cite:f15b-lewis-llanidan,sp-nidan-lbs]]",
    ],
    cy=[
        "## Eglwys i Feddgelert",
        "Tra cadwai calendrau Cymru ac Aberdeen ddydd Nidan, parhaodd ei eglwys ym Môn i fyw drwy’r canrifoedd. Mae Samuel Lewis, yn "
        "ysgrifennu yn 1849, yn disgrifio Llanidan fel plwyf o 1,370 o bobl ar lan orllewinol y Fenai, saith milltir o Fangor. Cloddiai "
        "a llosgai ei phobl galchfaen, a llawer ohono’n cael ei gludo ar hyd yr arfordir i Lerpwl, a chynhelid ffeiriau ym Mrynsiencyn "
        "ger y culfor. Roedd y plwyf yn ymestyn dros ryw 4,000 o erwau o dir wedi’i ffermio’n dda, ac o Blas Llanidan, cartref yr Arglwydd "
        "Boston, roedd golygfeydd braf dros y dŵr.[[cite:f15b-lewis-llanidan]]",
        "Roedd eglwys Sant Nidan, medd Lewis, yn eiddo i briordy Beddgelert yn yr Oesoedd Canol, a rhannodd ei hincwm dynged y tŷ "
        "hwnnw yn 1535. Rhoes y Frenhines Elisabeth yr hawl i benodi ei hoffeiriad i Edward Downam a Peter Ashton, a’i gwerthodd yn 1605 "
        "i Richard Prytherch o’r Myfyrian. Drwy briodas ei ferch aeth i Lwydiaid Lligwy, ac yn ddiweddarach fe’i prynwyd gan yr "
        "Arglwydd Uxbridge, a’i gadawodd i dad yr Arglwydd Boston. Yn nyddiau Lewis gofalai ficer Llanidan am dair eglwys arall hefyd, "
        "Llanddaniel-fab, Llanedwen a Llanfair-y-cwmwd, fel bod eglwys Nidan ar ben teulu bach o blwyfi ar hyd y Fenai.[[cite:f15b-lewis-llanidan]]",
        "## Yr hen eglwys a’r newydd",
        "Gwelodd Lewis yr hen eglwys wedi i’r rhan fwyaf ohoni gael ei thynnu i lawr eisoes. Bu’n eglwys wych, ysgrifennodd, un o’r "
        "pwysicaf ym Môn i gyd, ac roedd mewn lle rhyfedd: mewn clos bron yn grwn, wedi’i amgylchynu gan ‘goed tal yr hynafiaid’, lai "
        "nag ugain llath y tu ôl i blasty’r Arglwydd Boston.[[cite:f15b-lewis-llanidan]]",
        "Rhoddwyd dau reswm dros ei gadael. Roedd angen cymaint o atgyweirio arni fel bod adeilad newydd yn ymddangos yn well dewis, ac "
        "roedd pobl y plwyf wedi symud tua Brynsiencyn, fel y byddai eglwys yno’n nes atynt. Codwyd yr eglwys newydd ychydig flynyddoedd "
        "cyn i Lewis ysgrifennu, beth pellter o’r hen, am fwy na £600, a chynhelid ysgol ddyddiol eglwysig ym Mrynsiencyn hefyd.[[cite:f15b-lewis-llanidan]]",
        "## Henry Rowlands o Lanidan",
        "Roedd gan Lanidan un ficer y mae ei enw’n hysbys ymhell y tu hwnt i Fôn. Roedd y Parchedig Henry Rowlands yn ficer y plwyf pan "
        "ysgrifennodd ei lyfr mawr ar hynafiaethau’r ynys, Mona Antiqua Restaurata, a gyhoeddwyd yn 1723, ac roedd llawer o’r henebion a "
        "ddisgrifiodd yn ei blwyf ei hun.[[cite:f15b-lewis-llanidan]]",
        "Mae Lewis yn rhestru rhai ohonynt. Ym Modowyr saif cromlech, a’i maen capan yn gorffwys o hyd ar ei meini unionsyth. Mae Caer "
        "Leb, ‘y gaer â ffos’, yn glos pedair ochr â rhagfur dwbl a ffos lydan, ac oddi mewn mae sylfeini adeiladau sgwâr a chrwn. "
        "Gwarchodid Castell Idris, ar ben craig, ar ei ochrau agored gan dri mur ar ffurf cilgant, lle cadarn a oedd mewn cyflwr da o "
        "hyd yn nyddiau Lewis. Ym Mryn Gwyn bu pant mawr crwn, 180 troedfedd ar draws, wedi’i amgylchynu gan glawdd o bridd a cherrig, "
        "gyda chylch o feini hirion wrth ei ymyl; mae un ohonynt, dros ddeuddeg troedfedd o uchder, bellach yn rhan o dalcen tŷ.[[cite:f15b-lewis-llanidan]]",
        "Felly daeth y plwyf a sefydlodd Nidan, cyffeswr Penmon a châr brenhinoedd yr Hen Ogledd, yn ei dro yn gartref i un o "
        "haneswyr cyntaf Môn, ac mae creirfa garreg Nidan a’i lestr dŵr sy’n ail-lenwi o hyd yn aros yn yr hen eglwys ymhlith y coed.[[cite:f15b-lewis-llanidan,sp-nidan-lbs]]",
    ],
)


# ================================================================ people/richard-burton
_c("f15b-crew-burton", ("Swansea University", "Prifysgol Abertawe"), "The Richard Burton Archive",
   ("Swansea University, Centre for Research into the English Literature and Language of Wales (CREW)",
    "Prifysgol Abertawe, Canolfan Ymchwil i Lên ac Iaith Saesneg Cymru (CREW)"),
   ("Burton’s diaries form part of a bequest of his papers to Swansea University by Sally Burton; they begin with a small volume "
    "kept in 1940 when he was fourteen, and cover 1960, 1965–1972 and 1975, with partial diaries for 1977–1983; they give an insight "
    "into the making of the man and of the actor and a view of the theatrical and film world, with directors, producers, actors, "
    "poets, novelists and royalty; they show a deeply cultured, widely-read and thoughtful man with a restless and intellectually "
    "hungry mind, sharp political opinions and a passionate and enduring involvement with Wales; he was a fine writer and an "
    "astute observer of others and of himself; 1965 has the filming of The Spy Who Came In From the Cold and Who’s Afraid of "
    "Virginia Woolf?; 1966 The Taming of the Shrew, working with Franco Zeffirelli, and Dr Faustus; 1970 a great deal on Frank Sinatra, views on actors and "
    "acting, life in Mexico, and the Oscar ceremony at which he was nominated as Best Actor but did not win; 1972 the filming of The Battle "
    "of Sutjeska in Yugoslavia, visits with Tito and his wife and Burton’s attempts to learn Serbo-Croat, and the filming of The "
    "Assassination of Trotsky in Rome and Bluebeard in Budapest; he was a compulsive reader of biography, fiction, political "
    "analysis, thrillers, detective novels and poetry in vast quantities; Melvyn Bragg had access to the diaries and quoted some "
    "sections in his biography, but there is a great deal he did not use; the diaries and associated bequests, including Raymond "
    "Williams’ papers, are the foundation stones of a planned Richard Burton Research Centre at Swansea University.",
    "Mae dyddiaduron Burton yn rhan o gymynrodd o’i bapurau i Brifysgol Abertawe gan Sally Burton; maent yn dechrau â chyfrol fach a "
    "gadwodd yn 1940 pan oedd yn bedair ar ddeg, ac yn cwmpasu 1960, 1965–1972 a 1975, gyda dyddiaduron rhannol am 1977–1983; rhoddant "
    "gip ar ffurfio’r dyn a’r actor a golwg ar fyd y theatr a’r ffilm, gyda chyfarwyddwyr, cynhyrchwyr, actorion, beirdd, nofelwyr a "
    "brenhinoedd; dangosant ddyn diwylliedig iawn, eang ei ddarllen a meddylgar, â meddwl aflonydd a newynog am wybodaeth, barn "
    "wleidyddol finiog ac ymlyniad angerddol a pharhaol wrth Gymru; roedd yn ysgrifennwr da ac yn sylwedydd craff ar eraill ac arno’i "
    "hun; yn 1965 ceir ffilmio The Spy Who Came In From the Cold a Who’s Afraid of Virginia Woolf?; yn 1966 The Taming of the Shrew, "
    "gweithio gyda Franco Zeffirelli, a Dr Faustus; yn 1970 llawer am Frank Sinatra, barn ar actorion ac actio, bywyd ym Mecsico, a "
    "seremoni’r Oscars lle’i henwebwyd yn Actor Gorau heb ennill; yn 1972 ffilmio The Battle of Sutjeska yn Iwgoslafia, ymweliadau â Tito a’i "
    "wraig ac ymdrechion Burton i ddysgu Serbo-Croateg, a ffilmio The Assassination of Trotsky yn Rhufain a Bluebeard yn Budapest; "
    "roedd yn darllen yn ddi-baid gofiannau, nofelau, dadansoddi gwleidyddol, nofelau ias, nofelau ditectif a barddoniaeth yn eu "
    "cannoedd; cafodd Melvyn Bragg weld y dyddiaduron a dyfynnu rhannau yn ei gofiant, ond mae llawer na ddefnyddiodd; y dyddiaduron "
    "a chymynroddion cysylltiedig, gan gynnwys papurau Raymond Williams, yw conglfeini Canolfan Ymchwil Richard Burton arfaethedig ym "
    "Mhrifysgol Abertawe."),
   "https://www.swansea.ac.uk/culture-communication/research/crew/crew-resources/archives-bibliographies/the-richard-burton-archive/")
_c("f15b-swansea-becoming", ("Swansea University", "Prifysgol Abertawe"),
   "New Richard Burton exhibition tells the story of an international star of stage and screen (17 November 2020)",
   ("Swansea University Press Office", "Swyddfa’r Wasg, Prifysgol Abertawe"),
   ("Becoming Richard Burton opened at National Museum Cardiff on Saturday 21 November 2020, a free exhibition and a partnership "
    "between Amgueddfa Cymru and Swansea University, following how Richard Jenkins, the boy from Pontrhydyfen and Taibach, Port "
    "Talbot, became Richard Burton; it showed his diaries, papers and personal objects to the public for the very first time, lent "
    "by the Richard Burton Archives, with costumes from the Shakespearean performances that launched his career and from "
    "Cleopatra; David Anderson, Director General: ‘It is indisputable that Richard Burton was and remains a national icon’; Sally "
    "Burton, his widow, donated many of the objects to Swansea University in 2005, creating the Richard Burton Archive; she said: "
    "‘Richard made a massive journey from Wales to the world stage.’",
    "Agorodd Becoming Richard Burton yn Amgueddfa Genedlaethol Caerdydd ddydd Sadwrn 21 Tachwedd 2020, arddangosfa am ddim ac yn "
    "bartneriaeth rhwng Amgueddfa Cymru a Phrifysgol Abertawe, yn dilyn sut y daeth Richard Jenkins, y bachgen o Bontrhydyfen a "
    "Thai-bach, Port Talbot, yn Richard Burton; dangosodd ei ddyddiaduron, ei bapurau a’i eiddo personol i’r cyhoedd am y tro cyntaf "
    "erioed, ar fenthyg gan Archifau Richard Burton, gyda gwisgoedd o’r perfformiadau Shakespeare a lansiodd ei yrfa ac o Cleopatra; "
    "David Anderson, y Cyfarwyddwr Cyffredinol: ‘Nid oes amheuaeth fod Richard Burton yn eicon cenedlaethol, a’i fod felly o hyd’; "
    "rhoes Sally Burton, ei weddw, lawer o’r eitemau i Brifysgol Abertawe yn 2005, gan greu Archif Richard Burton; meddai: ‘Gwnaeth "
    "Richard daith enfawr o Gymru i lwyfan y byd.’"),
   "https://www.swansea.ac.uk/press-office/news-events/news/2020/11/new-richard-burton-exhibition-tells-the-story-of-an-international-star-of-stage-and-screen.php")

ADD["person:richard-burton"] = dict(
    en=[
        "## The Diaries",
        "The diaries kept at Swansea let us hear Richard Burton in his own words. They came to the University as part of a gift of "
        "his papers from his widow, Sally Burton. They begin with a small volume he kept in 1940, when he was fourteen years old, "
        "and then cover 1960, the years from 1965 to 1972 and 1975, with parts of the years from "
        "1977 to 1983.[[cite:f15b-crew-burton]]",
        "They show how the man and the actor were made, and they open a window on the world of theatre and film in which he moved, "
        "peopled by great directors, producers and actors, poets and novelists, and even royalty. Above all, the University says, "
        "they show a deeply cultured, widely read and thoughtful man, with a restless and hungry mind, sharp opinions on politics, "
        "and a passionate and lasting love of Wales. He was a fine writer, and a sharp observer of others and of himself.[[cite:f15b-crew-burton]]",
        "## Films and Books",
        "The diaries follow him from film to film. In 1965 he was making The Spy Who Came in from the Cold and Who’s "
        "Afraid of Virginia Woolf?; in 1966 he filmed The Taming of the Shrew, with Franco Zeffirelli as director, and Doctor "
        "Faustus. In 1972 he was in Yugoslavia filming The Battle of Sutjeska, where he met President Tito and his wife and tried to "
        "learn Serbo-Croat, and then in Rome for The Assassination of Trotsky and in Budapest for Bluebeard. In 1970 he wrote much about Frank Sinatra, about actors and acting, and about "
        "life in Mexico, and of the Oscar ceremony at which he was nominated as Best Actor.[[cite:f15b-crew-burton]]",
        "Wherever he was, he read. The diaries show him reading without cease, biography and novels, politics and thrillers, "
        "detective stories and poetry, in vast quantities. The miner’s son from Pontrhydyfen, taught by Philip Burton to love "
        "the stage, never lost his hunger for books.[[cite:f15b-crew-burton]]",
        "There is still much to discover in them. The writer Melvyn Bragg was allowed to read the diaries and quoted parts of "
        "them in his life of Burton, but a great deal he did not use. Together with other gifts, among them the papers of the "
        "Welsh writer Raymond Williams, the diaries are the foundation stones of a planned Richard Burton Research Centre at Swansea.[[cite:f15b-crew-burton]]",
        "## Becoming Richard Burton",
        "In November 2020 the story of his life was told in full for the first time. Becoming Richard Burton, a free exhibition made "
        "by Amgueddfa Cymru and Swansea University together, opened at National Museum Cardiff on 21 November. It followed how "
        "Richard Jenkins, the boy from Pontrhydyfen and Taibach, became Richard Burton, the international star of stage and screen.[[cite:f15b-swansea-becoming]]",
        "For the first time his diaries, his papers and his own belongings were put on show to the public, lent by the Richard "
        "Burton Archives at Swansea, which Sally Burton had founded with her gift of 2005. Beside them stood costumes he had worn on "
        "stage in the Shakespeare plays that launched his career, and later in Cleopatra. ‘It is indisputable’, said the Museum’s "
        "Director General, David Anderson, ‘that Richard Burton was and remains a national icon.’[[cite:f15b-swansea-becoming]]",
        "Sally Burton summed up his life in one sentence: ‘Richard made a massive journey from Wales to the world stage.’ It began at "
        "2 Dan-y-bont in Pontrhydyfen, and in the diaries at Swansea and the treasures shown in Cardiff, Wales keeps the story of "
        "that journey safe.[[cite:f15b-swansea-becoming,f15b-crew-burton]]",
    ],
    cy=[
        "## Y dyddiaduron",
        "Mae’r dyddiaduron a gedwir yn Abertawe yn gadael inni glywed Richard Burton yn ei eiriau ei hun. Daethant i’r Brifysgol yn rhan "
        "o rodd o’i bapurau gan ei weddw, Sally Burton. Maent yn dechrau â chyfrol fach a gadwodd yn 1940, pan oedd yn bedair ar ddeg oed, "
        "ac yna’n cwmpasu 1960, y blynyddoedd o 1965 i 1972 a 1975, gyda rhannau o’r "
        "blynyddoedd o 1977 i 1983.[[cite:f15b-crew-burton]]",
        "Maent yn dangos sut y ffurfiwyd y dyn a’r actor, ac yn agor ffenestr ar fyd y theatr a’r ffilm y symudai ynddo, yn llawn "
        "cyfarwyddwyr, cynhyrchwyr ac actorion mawr, beirdd a nofelwyr, a hyd yn oed frenhinoedd. Yn anad dim, medd y Brifysgol, maent "
        "yn dangos dyn diwylliedig iawn, eang ei ddarllen a meddylgar, â meddwl aflonydd a newynog, barn finiog ar wleidyddiaeth, a "
        "chariad angerddol a pharhaol at Gymru. Roedd yn ysgrifennwr da, ac yn sylwedydd craff ar eraill ac arno’i hun.[[cite:f15b-crew-burton]]",
        "## Ffilmiau a llyfrau",
        "Mae’r dyddiaduron yn ei ddilyn o ffilm i ffilm. Yn 1965 roedd yn gwneud The Spy Who Came in from the Cold a Who’s Afraid "
        "of Virginia Woolf?; yn 1966 ffilmiodd The Taming of the Shrew, gyda Franco Zeffirelli yn cyfarwyddo, a Doctor Faustus. Yn 1972 "
        "roedd yn Iwgoslafia yn ffilmio The Battle of Sutjeska, lle cyfarfu â’r Arlywydd Tito a’i wraig a cheisio dysgu Serbo-Croateg, ac "
        "yna yn Rhufain ar gyfer The Assassination of Trotsky ac yn Budapest ar gyfer Bluebeard. Yn 1970 ysgrifennodd lawer am Frank Sinatra, am actorion ac actio, ac am fywyd "
        "ym Mecsico, ac am seremoni’r Oscars lle’i henwebwyd yn Actor Gorau.[[cite:f15b-crew-burton]]",
        "Lle bynnag yr oedd, darllenai. Mae’r dyddiaduron yn ei ddangos yn darllen yn ddi-baid, cofiannau a nofelau, gwleidyddiaeth a "
        "nofelau ias, straeon ditectif a barddoniaeth, yn eu cannoedd. Ni chollodd mab y glöwr o Bontrhydyfen, a ddysgwyd gan Philip "
        "Burton i garu’r llwyfan, ei newyn am lyfrau byth.[[cite:f15b-crew-burton]]",
        "Mae llawer i’w ddarganfod ynddynt o hyd. Cafodd yr awdur Melvyn Bragg ddarllen y dyddiaduron a dyfynnu rhannau ohonynt yn ei "
        "gofiant i Burton, ond mae llawer na ddefnyddiodd. Ynghyd â rhoddion eraill, yn eu plith bapurau’r awdur o Gymro Raymond Williams, "
        "y dyddiaduron yw conglfeini Canolfan Ymchwil Richard Burton arfaethedig yn Abertawe.[[cite:f15b-crew-burton]]",
        "## Becoming Richard Burton",
        "Ym mis Tachwedd 2020 adroddwyd hanes ei fywyd yn llawn am y tro cyntaf. Agorodd Becoming Richard Burton, arddangosfa am ddim a "
        "wnaed gan Amgueddfa Cymru a Phrifysgol Abertawe ar y cyd, yn Amgueddfa Genedlaethol Caerdydd ar 21 Tachwedd. Dilynai sut y "
        "daeth Richard Jenkins, y bachgen o Bontrhydyfen a Thai-bach, yn Richard Burton, seren ryngwladol y llwyfan a’r sgrin.[[cite:f15b-swansea-becoming]]",
        "Am y tro cyntaf rhoddwyd ei ddyddiaduron, ei bapurau a’i eiddo ei hun ar ddangos i’r cyhoedd, ar fenthyg gan Archifau Richard "
        "Burton yn Abertawe, a sefydlodd Sally Burton â’i rhodd yn 2005. Wrth eu hymyl safai gwisgoedd a wisgodd ar lwyfan yn y dramâu "
        "Shakespeare a lansiodd ei yrfa, ac yn ddiweddarach yn Cleopatra. ‘Nid oes amheuaeth’, meddai Cyfarwyddwr Cyffredinol yr "
        "Amgueddfa, David Anderson, ‘fod Richard Burton yn eicon cenedlaethol, a’i fod felly o hyd.’[[cite:f15b-swansea-becoming]]",
        "Crynhodd Sally Burton ei fywyd mewn un frawddeg: ‘Gwnaeth Richard daith enfawr o Gymru i lwyfan y byd.’ Dechreuodd yn 2 "
        "Dan-y-bont ym Mhontrhydyfen, ac yn y dyddiaduron yn Abertawe a’r trysorau a ddangoswyd yng Nghaerdydd, mae Cymru’n cadw hanes y "
        "daith honno’n ddiogel.[[cite:f15b-swansea-becoming,f15b-crew-burton]]",
    ],
)


# ================================================================ battles/cilcennin-the-night-attack
_c("f15b-lloyd2-cilcennin", ("Lloyd, History of Wales", "Lloyd, Hanes Cymru"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 633–4",
   ("J. E. Lloyd, A History of Wales, vol. II (1911)", "J. E. Lloyd, A History of Wales, cyf. II (1911)"),
   ("King John’s passage through Wales gave fresh vigour to Llywelyn’s enemies; on 8 September Rhys Gryg, with the help of royal "
    "troops, attacked Llandovery, held for his nephews Rhys and Owain, the close allies of the prince of Gwynedd, and the garrison "
    "capitulated on terms; about the end of November John restored Gwenwynwyn to southern Powys, and Maelgwn, having come to terms "
    "with the king, prepared to eject Rhys and Owain from northern Ceredigion; the chronicler of Strata Florida, friendly to "
    "Llywelyn, records that the two young princes with 300 chosen warriors made an onslaught by night upon Maelgwn’s camp at "
    "Cilcennin, put him to flight and captured his nephew Cynan ap Hywel and his chief counsellor Gruffydd ap Cadwgan; it was an "
    "indubitable victory, but had no great effect on the general situation, and the fortification of Builth at the king’s command "
    "by Engelard of Cigogné threatened the sons of Gruffydd ap Rhys from a new quarter; Lloyd dates the fight 1210; note: "
    "‘Gruffino filio Cadugan’ witnessed a charter of Maelgwn to Strata Florida in January 1198, and the ‘kynan’ of the Red Book of "
    "Hergest is a slip for ‘kadwgan’.",
    "Rhoes taith y Brenin John drwy Gymru egni newydd i elynion Llywelyn; ar 8 Medi ymosododd Rhys Gryg, gyda chymorth milwyr y "
    "brenin, ar Lanymddyfri, a ddelid dros ei neiaint Rhys ac Owain, cynghreiriaid agos tywysog Gwynedd, ac ildiodd y garsiwn ar "
    "amodau; tua diwedd Tachwedd adferodd John Wenwynwyn i dde Powys, a pharatôdd Maelgwn, wedi dod i gytundeb â’r brenin, i yrru Rhys "
    "ac Owain o ogledd Ceredigion; cofnoda croniclydd Ystrad Fflur, a oedd yn gyfeillgar i Lywelyn, i’r ddau dywysog ifanc gyda 300 o "
    "ryfelwyr dethol ymosod liw nos ar wersyll Maelgwn yng Nghilcennin, ei yrru ar ffo a dal ei nai Cynan ap Hywel a’i brif gynghorwr "
    "Gruffudd ap Cadwgan; roedd yn fuddugoliaeth ddiamheuol, ond heb fawr o effaith ar y sefyllfa gyffredinol, a bygythiai codi "
    "amddiffynfeydd Llanfair-ym-Muallt ar orchymyn y brenin gan Engelard de Cigogné feibion Gruffudd ap Rhys o gyfeiriad newydd; "
    "dyddia Lloyd yr ymladd i 1210; nodyn: tystiodd ‘Gruffino filio Cadugan’ i siarter Maelgwn i Ystrad Fflur ym mis Ionawr 1198, a "
    "llithriad am ‘kadwgan’ yw ‘kynan’ Llyfr Coch Hergest."),
   "https://archive.org/details/historyofwalesfr02lloyuoft")
_c("f15b-lewis-cilcennin", _LEWIS, "Kilkennin (Cîl-Cenin)", _LEWIS_BY,
   ("Kilkennin, a parish in the union of Aberaëron, Cardiganshire, 9¼ miles from Lampeter, with 647 inhabitants; remarkable in "
    "history as the scene of a slaughter committed in 1210 by Rhŷs and Owain ab Grufydd, at the head of a chosen band of 300 men, "
    "on a superior body of English and Welsh troops under their uncle Maelgwyn; unable to meet in open combat the force under "
    "their uncle’s command, they approached his camp secretly by night; the parish is on the road from Aberystwith to Lampeter, "
    "about 3400 acres, part arable, producing chiefly barley and oats, exceedingly hilly, sprinkled with oak, ash and fir, and partly skirted by the river Aëron; Tŷmawr and Tŷglyn "
    "are neat residences; besides the village is a hamlet called Newbridge, with a mill and a small woollen manufactory employing "
    "about six persons; the church, dedicated to St Cannen, was rebuilt about 1835 by public contributions, forty-eight feet long "
    "and twenty broad, with about 150 sittings; there are places of worship for Independents and Wesleyans; on the summit of an "
    "eminence are the remains of an ancient castle called Bwlch-y-Castell, of which no particulars have been recorded.",
    "Cilcennin, plwyf yn undeb Aberaeron, Ceredigion, 9¼ milltir o Lanbedr Pont Steffan, â 647 o drigolion; hynod yn hanes fel "
    "maes lladdfa a wnaed yn 1210 gan Rys ac Owain ap Gruffudd, ar ben mintai ddethol o 300 o wŷr, ar lu mwy o filwyr Seisnig a "
    "Chymreig dan eu hewythr Maelgwn; gan na allent wynebu llu eu hewythr mewn brwydr agored, daethant at ei wersyll yn ddirgel liw "
    "nos; mae’r plwyf ar y ffordd o Aberystwyth i Lanbedr, tua 3400 o erwau, rhan yn dir âr yn cynhyrchu haidd a cheirch gan mwyaf, yn fryniog iawn, â derw, onn a ffynidwydd yma a thraw, "
    "ac afon Aeron ar ran o’i ffin; mae Tŷ-mawr a Thŷ-glyn yn dai taclus; yn ogystal â’r pentref mae pentrefan o’r enw Pontnewydd, â "
    "melin a ffatri wlân fach yn cyflogi tua chwech o bobl; ailgodwyd yr eglwys, a gysegrwyd i Sant Cannen, tua 1835 drwy gyfraniadau "
    "cyhoeddus, wyth troedfedd a deugain o hyd ac ugain o led, â thua 150 o seddau; mae addoldai i’r Annibynwyr a’r Wesleaid; ar ben "
    "bryncyn mae olion hen gastell o’r enw Bwlch-y-Castell, na chofnodwyd dim amdano."),
   _BHO + "pp445-456")

ADD["battle:cilcennin1209"] = dict(
    en=[
        "## The Year of the King’s Army",
        "The night at Cilcennin had been won in a hard season for the young princes. J. E. Lloyd, the great historian of medieval "
        "Wales, who dates the fight to 1210, sets it in the year when King John marched through south Wales with his army. The "
        "king’s coming gave new heart to the enemies of Llywelyn ab Iorwerth, and among them were men of the house of the Lord Rhys "
        "himself.[[cite:f15b-lloyd2-cilcennin]]",
        "On 8 September Rhys Gryg, with the help of the king’s troops, attacked Llandovery, which was held for his nephews Rhys and "
        "Owain, the close allies of the prince of Gwynedd. The garrison gave up the castle on terms. About the end of November the "
        "king restored Gwenwynwyn to his lands in southern Powys, and Maelgwn, judging that his own day had come, made his peace with "
        "the king and made ready to drive the brothers out of northern Ceredigion.[[cite:f15b-lloyd2-cilcennin]]",
        "## Lloyd’s Reading of the Chronicle",
        "Lloyd notes that the chronicler of Strata Florida, who tells the story, was a friend of Llywelyn, and that he recorded the "
        "brothers’ victory with delight. In Lloyd’s telling, the two young princes and their three hundred chosen warriors fell on "
        "Maelgwn’s camp by night, sent him off in haste, and captured his nephew Cynan ap Hywel and his chief counsellor.[[cite:f15b-lloyd2-cilcennin]]",
        "That counsellor, Lloyd shows, was Gruffudd ap Cadwgan. The copy of the chronicle in the Red Book of Hergest calls him son of "
        "Cynan, but Lloyd took that for a slip of the pen, for a ‘Gruffino filio Cadugan’ had witnessed a charter of Maelgwn to "
        "Strata Florida in January 1198, so that the man taken at Cilcennin had stood at Maelgwn’s side for more than ten years.[[cite:f15b-lloyd2-cilcennin]]",
        "It was, Lloyd judged, a victory beyond doubt, but it did not change the wider war. Soon the king had Builth made strong by "
        "his captain Engelard de Cigogné, and the sons of Gruffudd ap Rhys found danger coming at them from a new direction.[[cite:f15b-lloyd2-cilcennin]]",
        "## Cilcennin in Later Years",
        "The village where the fight took place never forgot it. When Samuel Lewis described the parish in 1849, he began with the "
        "battle: the place was remarkable in history, he wrote, for the fight of Rhys and Owain and their chosen band of three "
        "hundred against their uncle’s larger army, which, unable to meet it in open field, they came upon secretly by night.[[cite:f15b-lewis-cilcennin]]",
        "In his day Cilcennin was a hilly parish of 647 people on the road from Aberystwyth to Lampeter, with oak, ash and fir trees "
        "and the river Aeron along part of its edge. Some 3,400 acres in all, part of it was ploughland that grew "
        "barley and oats, and Tŷ-mawr and Tŷ-glyn were its neat gentlemen’s houses. There was a hamlet called Newbridge, with a mill and a small woollen factory "
        "that gave work to about six people. The church of Saint Cannen had been rebuilt about 1835 by public gifts, forty-eight feet long with about 150 seats, and there were "
        "chapels for the Independents and the Wesleyans.[[cite:f15b-lewis-cilcennin]]",
        "On the top of a hill in the parish, Lewis noted, were the remains of an old castle called Bwlch-y-Castell, of which nothing "
        "had been recorded. Whoever raised it, it looks out over the same Ceredigion hills where the heirs of the Lord Rhys once "
        "struck in the dark for their inheritance.[[cite:f15b-lewis-cilcennin]]",
    ],
    cy=[
        "## Blwyddyn byddin y brenin",
        "Enillwyd y noson yng Nghilcennin mewn tymor caled i’r tywysogion ifanc. Mae J. E. Lloyd, hanesydd mawr Cymru’r Oesoedd Canol, "
        "sy’n dyddio’r ymladd i 1210, yn ei osod yn y flwyddyn pan ymdeithiodd y Brenin John drwy dde Cymru gyda’i fyddin. Rhoes dyfodiad "
        "y brenin galon newydd i elynion Llywelyn ab Iorwerth, ac yn eu plith roedd gwŷr o dŷ’r Arglwydd Rhys ei hun.[[cite:f15b-lloyd2-cilcennin]]",
        "Ar 8 Medi ymosododd Rhys Gryg, gyda chymorth milwyr y brenin, ar Lanymddyfri, a ddelid dros ei neiaint Rhys ac Owain, "
        "cynghreiriaid agos tywysog Gwynedd. Ildiodd y garsiwn y castell ar amodau. Tua diwedd Tachwedd adferodd y brenin Wenwynwyn i’w "
        "diroedd yn ne Powys, a chan farnu bod ei ddydd yntau wedi dod, gwnaeth Maelgwn ei heddwch â’r brenin a pharatoi i yrru’r "
        "brodyr o ogledd Ceredigion.[[cite:f15b-lloyd2-cilcennin]]",
        "## Darlleniad Lloyd o’r cronicl",
        "Noda Lloyd fod croniclydd Ystrad Fflur, sy’n adrodd yr hanes, yn gyfaill i Lywelyn, ac iddo gofnodi buddugoliaeth y brodyr "
        "yn llawen. Yn ôl Lloyd, ymosododd y ddau dywysog ifanc a’u tri chant o ryfelwyr dethol ar wersyll Maelgwn liw nos, ei yrru "
        "ymaith ar frys, a dal ei nai Cynan ap Hywel a’i brif gynghorwr.[[cite:f15b-lloyd2-cilcennin]]",
        "Y cynghorwr hwnnw, dengys Lloyd, oedd Gruffudd ap Cadwgan. Mae copi’r cronicl yn Llyfr Coch Hergest yn ei alw’n fab Cynan, "
        "ond barnai Lloyd mai llithriad pin oedd hynny, oherwydd bod ‘Gruffino filio Cadugan’ wedi tystio i siarter Maelgwn i Ystrad "
        "Fflur ym mis Ionawr 1198, fel bod y gŵr a ddaliwyd yng Nghilcennin wedi sefyll wrth ochr Maelgwn am fwy na deng mlynedd.[[cite:f15b-lloyd2-cilcennin]]",
        "Roedd yn fuddugoliaeth y tu hwnt i amheuaeth, barnai Lloyd, ond ni newidiodd y rhyfel ehangach. Cyn hir cafodd y brenin ei "
        "gapten Engelard de Cigogné i gryfhau Llanfair-ym-Muallt, a chafodd meibion Gruffudd ap Rhys berygl yn dod atynt o gyfeiriad "
        "newydd.[[cite:f15b-lloyd2-cilcennin]]",
        "## Cilcennin yn y blynyddoedd wedyn",
        "Ni anghofiodd y pentref lle bu’r ymladd mohono. Pan ddisgrifiodd Samuel Lewis y plwyf yn 1849, dechreuodd gyda’r frwydr: roedd "
        "y lle’n hynod yn hanes, ysgrifennodd, am frwydr Rhys ac Owain a’u mintai ddethol o dri chant yn erbyn byddin fwy eu hewythr, y "
        "daethant arni’n ddirgel liw nos gan na allent ei hwynebu mewn maes agored.[[cite:f15b-lewis-cilcennin]]",
        "Yn ei ddydd ef roedd Cilcennin yn blwyf bryniog o 647 o bobl ar y ffordd o Aberystwyth i Lanbedr Pont Steffan, â derw, onn a "
        "ffynidwydd ac afon Aeron ar hyd rhan o’i ffin. Tua 3,400 o erwau i gyd, roedd rhan ohono’n dir âr a dyfai haidd a cheirch, "
        "a Thŷ-mawr a Thŷ-glyn oedd ei dai bonedd taclus. Roedd pentrefan o’r enw Pontnewydd, â melin a ffatri wlân fach a roddai waith i "
        "tua chwech o bobl. Ailgodwyd eglwys Sant Cannen tua 1835 drwy roddion y cyhoedd, wyth troedfedd a deugain o hyd â thua 150 o seddau, ac roedd capeli i’r Annibynwyr a’r Wesleaid.[[cite:f15b-lewis-cilcennin]]",
        "Ar ben bryn yn y plwyf, nododd Lewis, roedd olion hen gastell o’r enw Bwlch-y-Castell, na chofnodwyd dim amdano. Pwy bynnag a’i "
        "cododd, mae’n edrych allan dros yr un bryniau yng Ngheredigion lle trawodd etifeddion yr Arglwydd Rhys yn y tywyllwch unwaith am "
        "eu hetifeddiaeth.[[cite:f15b-lewis-cilcennin]]",
    ],
)


# ================================================================ people/kelly-jones
_c("f15b-occ-stereo", ("Official Charts", "Official Charts"),
   "Tune! Stereophonics’ 30 biggest songs and Official Chart facts revealed (18 November 2026)",
   ("Carl Smith, Official Charts Company", "Carl Smith, Official Charts Company"),
   ("Nine Number 1 albums, 26 Top 40 singles; Kelly Jones, Richard Jones, Adam Zindani and Jamie Morrison mark thirty years with "
    "Tune! Ultimate Collection 96-26, a personally curated 30-track collection released on 20 November; Kelly: ‘I wanted all the "
    "big songs in one place’; in March 1997 Local Boy in the Photograph became the band’s first chart entry at Number 51, and "
    "reissued in 1998 reached Number 14; Word Gets Around entered the albums chart at Number 6 in September 1997 and has passed 1 "
    "million UK chart units; The Bartender and the Thief reached Number 3 in 1998; Performance and Cocktails (1999) was their first "
    "Number 1 album; between 1999 and 2007 they had five consecutive Number 1 studio albums, through to Pull the Pin; Just Enough "
    "Education to Perform (2001) spent five weeks at Number 1; 11 Top 10 singles; in March 2000 Mama Told Me Not to Come with Tom "
    "Jones reached Number 4; Oochya! (2022) was their eighth Number 1; Make ’Em Laugh, Make ’Em Cry, Make ’Em Wait (2025) their "
    "ninth, level with Take That and Bob Dylan; Dakota became their first and only Number 1 single in March 2005, with 37 weeks on "
    "the chart and 3.2 million UK chart units, more than 280 million UK audio streams and over 450,000 downloads; a 20th-anniversary "
    "reissue of Dakota topped the Official Vinyl Singles Chart in 2025; four songs have passed 1 million units: Dakota, Have a Nice "
    "Day (1.32 million), Handbags and Gladrags (1.27 million) and Maybe Tomorrow (1.21 million); the 2008 collection Best Of – Decade "
    "in the Sun peaked at Number 2 but is their biggest album, with 1.94 million chart units and 181 weeks on the albums chart; the band’s sign-off ‘Bant â ni! (Let’s go!)’.",
    "Naw albwm Rhif 1, 26 sengl yn y 40 Uchaf; mae Kelly Jones, Richard Jones, Adam Zindani a Jamie Morrison yn nodi deng mlynedd ar "
    "hugain gyda Tune! Ultimate Collection 96-26, casgliad o 30 cân a ddewiswyd ganddynt hwy, a ryddhawyd ar 20 Tachwedd; Kelly: ‘Ro’n "
    "i eisiau’r holl ganeuon mawr mewn un lle’; ym Mawrth 1997 daeth Local Boy in the Photograph yn gân gyntaf y band yn y siartiau "
    "yn Rhif 51, ac wedi’i hailryddhau yn 1998 cyrhaeddodd Rhif 14; aeth Word Gets Around i siart yr albymau yn Rhif 6 ym Medi 1997 ac "
    "mae wedi pasio miliwn o unedau siart; cyrhaeddodd The Bartender and the Thief Rif 3 yn 1998; Performance and Cocktails (1999) "
    "oedd eu halbwm Rhif 1 cyntaf; rhwng 1999 a 2007 cawsant bum albwm stiwdio Rhif 1 yn olynol, hyd at Pull the Pin; treuliodd Just "
    "Enough Education to Perform (2001) bum wythnos yn Rhif 1; 11 sengl yn y 10 Uchaf; ym Mawrth 2000 cyrhaeddodd Mama Told Me Not to "
    "Come gyda Tom Jones Rif 4; Oochya! (2022) oedd eu hwythfed Rhif 1; Make ’Em Laugh, Make ’Em Cry, Make ’Em Wait (2025) eu nawfed, "
    "yn gyfartal â Take That a Bob Dylan; Dakota oedd eu hunig sengl Rhif 1, ym Mawrth 2005, â 37 wythnos yn y siart a 3.2 miliwn o "
    "unedau, dros 280 miliwn o ffrydiau sain a thros 450,000 o lawrlwythiadau; aeth ailgyhoeddiad 20 mlynedd o Dakota i frig y Siart "
    "Senglau Feinyl yn 2025; mae pedair cân wedi pasio miliwn o unedau: Dakota, Have a Nice Day (1.32 miliwn), Handbags and Gladrags "
    "(1.27 miliwn) a Maybe Tomorrow (1.21 miliwn); cyrhaeddodd casgliad 2008 Best Of – Decade in the Sun Rif 2 ond dyma’u halbwm "
    "mwyaf, â 1.94 miliwn o unedau a 181 wythnos yn siart yr albymau; ffarwél y band ‘Bant â ni!’."),
   "https://www.officialcharts.com/chart-news/stereophonics-biggest-songs/")
_c("f15b-mw-stereo", ("Music Week", "Music Week"),
   "Stereophonics’ week one sales surge as band earn ninth No.1 album (2 May 2025)",
   ("Andre Paine, Music Week", "Andre Paine, Music Week"),
   ("Make ’Em Laugh, Make ’Em Cry, Make ’Em Wait, the band’s first album with EMI and their 13th studio album, is the Welsh band’s "
    "third consecutive chart-topper and ninth overall in a 28-year career; it opened at No.1 with 31,195 units (21,551 CDs, 7,161 vinyl albums, 1,323 downloads and 1,160 sales-equivalent streams), 29.62% more than "
    "Oochya! in its first week; Stereophonics are the 20th act in chart history with at least nine No.1 albums, and the only groups with more are the Beatles "
    "(15), the Rolling Stones (12), U2 (11), ABBA, Queen and Coldplay (10 each); Island EMI president "
    "Louis Bloom called them ‘one of the crown jewels in British music’.",
    "Make ’Em Laugh, Make ’Em Cry, Make ’Em Wait, albwm cyntaf y band gydag EMI a’u 13eg albwm stiwdio, yw trydydd albwm Rhif 1 y band "
    "o Gymru yn olynol a’r nawfed mewn gyrfa o 28 mlynedd; aeth yn syth i Rif 1 gyda 31,195 o unedau, 29.62% yn fwy nag Oochya! yn ei "
    "wythnos gyntaf; Stereophonics yw’r 20fed act yn hanes y siartiau â naw albwm Rhif 1 o leiaf, a’r unig grwpiau â mwy yw’r Beatles (15), y Rolling "
    "Stones (12), U2 (11), ABBA, Queen a Coldplay (10 yr un); galwodd llywydd Island EMI, Louis "
    "Bloom, hwy yn ‘un o dlysau’r goron yng ngherddoriaeth Prydain’."),
   "https://www.musicweek.com/labels/read/stereophonics-week-one-sales-surge-as-band-earn-ninth-no-1-album/091881")

ADD["person:kelly-jones"] = dict(
    en=[
        "## Local Boy in the Photograph",
        "That summer at Morfa crowned a climb that had begun only two years before. In March 1997 ‘Local Boy in the Photograph’ "
        "became the band’s first entry in the Official Singles Chart, at number 51. Reissued "
        "in 1998, it climbed to number 14.[[cite:f15b-occ-stereo]]",
        "Their first album, Word Gets Around, entered the albums chart at number 6 in September 1997, and it has since passed a "
        "million chart sales in Britain. The band’s first top ten single followed in 1998, when ‘The Bartender and the Thief’ "
        "reached number 3.[[cite:f15b-occ-stereo]]",
        "## Five Number Ones in a Row",
        "Then came a run few British bands have matched. Performance and Cocktails went straight in at number one in 1999, and from "
        "then until 2007 every studio album the band made went to number one, five in a row, ending with Pull the Pin. "
        "Of those, Just Enough Education to Perform, in 2001, stayed longest at the top, five weeks.[[cite:f15b-occ-stereo]]",
        "In March 2000 they joined their fellow Cymro Tom Jones on ‘Mama Told Me Not to Come’, which reached number 4. Over the "
        "years the band have had eleven top ten singles and twenty-six in the top forty.[[cite:f15b-occ-stereo]]",
        "‘Dakota’ was the greatest of them. It became their first and only number one single in March 2005, eight years after their "
        "first chart entry, and it stayed in the chart for thirty-seven weeks. It is by far their biggest song, with more than 3.2 "
        "million chart sales in Britain, and twenty years later, in 2025, a special anniversary reissue topped the vinyl singles chart. It has been streamed more than 280 million times in Britain alone, and sold more "
        "than 450,000 downloads.[[cite:f15b-occ-stereo]]",
        "Three more of their songs have passed a million chart sales in Britain: ‘Have a Nice Day’, their cover of ‘Handbags and "
        "Gladrags’, and ‘Maybe Tomorrow’. Their biggest album of all is not one of the number ones but the collection Best Of – Decade "
        "in the Sun, from 2008. It reached only number 2, yet it has sold 1.94 million and stayed on the albums chart for 181 weeks.[[cite:f15b-occ-stereo]]",
        "## Thirty Years On",
        "In 2025 the band released their thirteenth studio album, Make ’Em Laugh, Make ’Em Cry, Make ’Em Wait, their first with "
        "EMI. It went straight to number one, their third chart-topper in a row and ninth in all, with a bigger first week than "
        "Oochya! three years before: 31,195 copies sold in seven days, most of them on CD and vinyl.[[cite:f15b-mw-stereo]]",
        "With nine number one albums Stereophonics stand level with Take That and Bob Dylan, and they are only the twentieth act in "
        "the history of the British charts to reach nine. The only groups with more are the Beatles, the Rolling Stones, U2, ABBA, "
        "Queen and Coldplay. Louis Bloom, the head of their record label, called them ‘one of the crown "
        "jewels in British music’.[[cite:f15b-mw-stereo,f15b-occ-stereo]]",
        "In November 2026, thirty years after it all began, Kelly Jones, Richard Jones, Adam Zindani and Jamie Morrison marked the "
        "anniversary with Tune! Ultimate Collection 96-26, thirty songs that they chose themselves. ‘I wanted all the big songs in "
        "one place’, said Kelly. From the working men’s clubs of Cwmaman to the top of the charts, the boy from the Cynon Valley had "
        "carried the songs of his own small village to the whole of Britain.[[cite:f15b-occ-stereo]]",
    ],
    cy=[
        "## Local Boy in the Photograph",
        "Coronodd yr haf hwnnw ym Morfa ddringfa a ddechreuodd ddwy flynedd yn unig ynghynt. Ym mis Mawrth 1997 daeth ‘Local Boy in the "
        "Photograph’ yn gân gyntaf y band yn Siart Senglau Swyddogol Prydain, yn rhif 51. Wedi’i "
        "hailryddhau yn 1998, dringodd i rif 14.[[cite:f15b-occ-stereo]]",
        "Aeth eu halbwm cyntaf, Word Gets Around, i siart yr albymau yn rhif 6 ym mis Medi 1997, ac mae wedi pasio miliwn o werthiant "
        "siart ym Mhrydain ers hynny. Daeth sengl gyntaf y band yn y deg uchaf yn 1998, pan gyrhaeddodd ‘The Bartender and the Thief’ "
        "rif 3.[[cite:f15b-occ-stereo]]",
        "## Pum rhif un yn olynol",
        "Yna daeth rhediad na chyfatebodd llawer o fandiau Prydain iddo. Aeth Performance and Cocktails yn syth i rif un yn 1999, ac o "
        "hynny hyd 2007 aeth pob albwm stiwdio a wnaeth y band i rif un, pump yn olynol, gan orffen gyda Pull the Pin. "
        "O’r rheini, Just Enough Education to Perform, yn 2001, a arhosodd hiraf ar y brig, pum wythnos.[[cite:f15b-occ-stereo]]",
        "Ym mis Mawrth 2000 ymunasant â’u cyd-Gymro Tom Jones ar ‘Mama Told Me Not to Come’, a gyrhaeddodd rif 4. Dros y blynyddoedd "
        "cafodd y band un ar ddeg o senglau yn y deg uchaf a chwech ar hugain yn y deugain uchaf.[[cite:f15b-occ-stereo]]",
        "‘Dakota’ oedd y fwyaf ohonynt. Hi oedd eu hunig sengl rhif un, ym mis Mawrth 2005, wyth mlynedd wedi iddynt gyrraedd y siart "
        "gyntaf, ac arhosodd yn y siart am 37 wythnos. Hi yw eu cân fwyaf o bell ffordd, gyda mwy na 3.2 miliwn o "
        "werthiant siart ym Mhrydain, ac ugain mlynedd yn ddiweddarach, yn 2025, aeth ailgyhoeddiad pen-blwydd arbennig i frig siart y senglau feinyl. Fe’i ffrydiwyd dros 280 miliwn o weithiau ym Mhrydain yn unig, a "
        "gwerthodd dros 450,000 o lawrlwythiadau.[[cite:f15b-occ-stereo]]",
        "Mae tair cân arall ganddynt wedi pasio miliwn o werthiant siart ym Mhrydain: ‘Have a Nice Day’, eu fersiwn o ‘Handbags and "
        "Gladrags’, a ‘Maybe Tomorrow’. Nid un o’r albymau rhif un yw eu halbwm mwyaf oll ond y casgliad Best Of – Decade in the Sun, o "
        "2008. Cyrhaeddodd rif 2 yn unig, ac eto gwerthodd 1.94 miliwn ac arhosodd yn siart yr albymau am 181 wythnos.[[cite:f15b-occ-stereo]]",
        "## Deng mlynedd ar hugain yn ddiweddarach",
        "Yn 2025 rhyddhaodd y band eu trydydd albwm stiwdio ar ddeg, Make ’Em Laugh, Make ’Em Cry, Make ’Em Wait, eu cyntaf "
        "gydag EMI. Aeth yn syth i rif un, eu trydydd albwm ar y brig yn olynol a’r nawfed i gyd, gydag wythnos gyntaf fwy nag Oochya! "
        "dair blynedd ynghynt: 31,195 o gopïau mewn saith diwrnod, y rhan fwyaf ar gryno-ddisg a feinyl.[[cite:f15b-mw-stereo]]",
        "Gyda naw albwm rhif un mae Stereophonics yn gyfartal â Take That a Bob Dylan, a hwy yw’r ugeinfed act yn unig yn hanes siartiau "
        "Prydain i gyrraedd naw. Yr unig grwpiau â mwy yw’r Beatles, y Rolling Stones, U2, ABBA, Queen a Coldplay. Galwodd Louis Bloom, pennaeth eu label recordiau, hwy yn ‘un o dlysau’r goron yng ngherddoriaeth Prydain’.[[cite:f15b-mw-stereo,f15b-occ-stereo]]",
        "Ym mis Tachwedd 2026, ddeng mlynedd ar hugain wedi i’r cyfan ddechrau, nododd Kelly Jones, Richard Jones, Adam Zindani a Jamie "
        "Morrison y pen-blwydd gyda Tune! Ultimate Collection 96-26, deg ar hugain o ganeuon a ddewiswyd ganddynt hwy eu hunain. ‘Ro’n i "
        "eisiau’r holl ganeuon mawr mewn un lle’, meddai Kelly. O glybiau’r gweithwyr yng Nghwmaman i frig y siartiau, roedd y bachgen o "
        "Gwm Cynon wedi cario caneuon ei bentref bach ei hun i Brydain gyfan.[[cite:f15b-occ-stereo]]",
    ],
)


# ================================================================ people/gwerful-mechain
_c("f15b-howells-life", ("Howells 2001", "Howells 2001"),
   "Gwaith Gwerful Mechain ac Eraill, introduction: biography, pp. 1–4",
   ("Nerys Ann Howells (ed.), Gwaith Gwerful Mechain ac Eraill (Aberystwyth, Canolfan Uwchefrydiau Cymreig a Cheltaidd, 2001)",
    "Nerys Ann Howells (gol.), Gwaith Gwerful Mechain ac Eraill (Aberystwyth, Canolfan Uwchefrydiau Cymreig a Cheltaidd, 2001)"),
   ("Very little is known of her; the manuscripts usually call her ‘Gwerful Mechain’ or ‘Gwerful ferch Hywel Fychan’, and two call "
    "her ‘Gwerful ferch Hywel Fychan o Fechain ym Mhowys’; in Dafydd Llwyd’s cywydd sending Llywelyn ap Gutun as love-messenger she "
    "is ‘Gwerful, ferch ragorol fain / Hywel Fychan, haul Fechain’, and Llywelyn answers ‘Trafael faith at Werful fain / Ddifai wych o "
    "ddwy Fechain’; naming a poet after home or district was common among the men poets, such as Ieuan Dyfi, Dafydd Llwyd o "
    "Fathafarn, Siôn Ceri, Lewys Môn, Guto’r Glyn and Hywel Cilan, but it is unusual to find a woman’s name tied to a district in "
    "this way; Siôn Ceri, like Gwerful, came of the tribe of Idnerth Benfras; the cywydd of Syr Siôn Leiaf also refers to Gwerful as daughter of "
    "Hywel Fychan, ‘haul Fechain’; Hywel Fychan her father was a man of Llanfechain in "
    "Mechain Is Coed; she married John ap Llywelyn Fychan and appears to be the mother of two daughters named Mawd, one marrying "
    "Gruffudd ap Dafydd Llwyd of Ystrad Alun and the other Roger Draper, though it is quite possible she had one daughter who "
    "married twice; Enid Roberts held her a blood relation of Dafydd Llwyd, but the pedigrees show she belonged to the tribe of "
    "Idnerth Benfras, not to the Vaughans of Llwydiarth; Isaac Foulkes (1870) thought Gwerful Mechain a bardic name, and Richard "
    "Williams (1878) called her ‘Mary Vaughan or Fychan’; there has been confusion between Gwerful Mechain and Gwerful ferch Ieuan "
    "Fychan, wife of Tudur Penllyn, arising from a mixing of traditions with Gwerful Fychan of Caer-gai; Dafydd Johnston: Gwerful "
    "Fychan and Gwerful Mechain ‘have been mixed in folk memory’.",
    "Ychydig iawn a wyddys amdani; gelwir hi fynychaf yn y llawysgrifau yn ‘Gwerful Mechain’ neu ‘Gwerful ferch Hywel Fychan’, ac "
    "mewn dwy yn ‘Gwerful ferch Hywel Fychan o Fechain ym Mhowys’; yng nghywydd Dafydd Llwyd yn anfon Llywelyn ap Gutun yn llatai, "
    "hi yw ‘Gwerful, ferch ragorol fain / Hywel Fychan, haul Fechain’, ac ateb Llywelyn yw ‘Trafael faith at Werful fain / Ddifai wych "
    "o ddwy Fechain’; cyffredin oedd enwi bardd ar ôl ei gartref neu ei fro ymhlith y beirdd gwrywaidd, megis Ieuan Dyfi, Dafydd "
    "Llwyd o Fathafarn, Siôn Ceri, Lewys Môn, Guto’r Glyn a Hywel Cilan, ond anarferol yw cael enw merch wedi’i gysylltu â bro yn y "
    "modd hwn; roedd Siôn Ceri, fel Gwerful, o lwyth Idnerth Benfras; mae cywydd Syr Siôn Leiaf hefyd yn cyfeirio at Werful fel merch Hywel "
    "Fychan, ‘haul Fechain’; gŵr o Lanfechain ym Mechain Is Coed oedd Hywel Fychan ei thad; "
    "priododd John ap Llywelyn Fychan ac ymddengys ei bod yn fam i ddwy ferch o’r enw Mawd, un yn priodi Gruffudd ap Dafydd Llwyd o "
    "Ystrad Alun a’r llall Roger Draper, er ei bod yn ddigon posibl mai un ferch a oedd ganddi a briododd ddwywaith; daliai Enid "
    "Roberts ei bod yn perthyn o waed i Ddafydd Llwyd, ond dengys yr achau mai i lwyth Idnerth Benfras yr oedd yn perthyn, nid i "
    "Fychaniaid Llwydiarth; tybiai Isaac Foulkes (1870) mai enw barddol oedd Gwerful Mechain, a galwodd Richard Williams (1878) hi’n "
    "‘Mary Vaughan or Fychan’; bu dryswch rhwng Gwerful Mechain a Gwerful ferch Ieuan Fychan, gwraig Tudur Penllyn, yn deillio o "
    "gymysgu traddodiadau â Gwerful Fychan Caer-gai; Dafydd Johnston: mae Gwerful Fychan a Gwerful Mechain ‘wedi’u cymysgu ar gof "
    "gwlad’."),
   "https://adnoddau.s3.eu-west-2.amazonaws.com/Beirdd/19+Gwaith+Gwerful+Mechain.pdf")
_c("f15b-lewis-llanfechain", _LEWIS, "Llanvechan, or Llan-yn-Mechain", _LEWIS_BY,
   ("A parish in the union of Llanvyllin, Montgomeryshire, 7 miles from Oswestry, with 733 inhabitants; its name comes from its "
    "situation nearly in the centre of a beautiful vale of circular form, about three miles across, watered by the meandering "
    "river Cain, and so called Mechain, or Mach Cain, ‘the tract of the Cain’; about 5000 acres, fertile arable and pasture land; "
    "the church, dedicated to St Garmon, is an ancient and venerable structure near Fynnon Armon, the well of the patron saint, "
    "whose water was formerly held in such veneration that the baptismal font was invariably supplied with it; places of worship "
    "for Calvinistic and Wesleyan Methodists; remains of ancient British encampments near the church and above Bryngwyn.",
    "Plwyf yn undeb Llanfyllin, Sir Drefaldwyn, 7 milltir o Groesoswallt, â 733 o drigolion; daw ei enw o’i leoliad bron yng "
    "nghanol dyffryn hardd crwn, tua thair milltir ar draws, a ddyfrheir gan afon Cain yn ymdroelli, ac felly a elwir Mechain, neu "
    "Mach Cain, ‘tir y Cain’; tua 5000 o erwau, tir âr a phorfa ffrwythlon; mae’r eglwys, a gysegrwyd i Sant Garmon, yn adeilad "
    "hynafol a hybarch ger Ffynnon Armon, ffynnon y nawddsant, y parchid ei dŵr gynt gymaint fel y llenwid y bedyddfaen ohoni bob "
    "amser; addoldai i’r Methodistiaid Calfinaidd a’r Wesleaid; olion hen wersylloedd Brythonig ger yr eglwys ac uwchlaw Bryngwyn."),
   _BHO + "pp124-129")

ADD["person:gwerful-mechain"] = dict(
    en=[
        "## The Vale of the Cain",
        "Samuel Lewis, writing in 1849, explains the name of the land Gwerful sprang from. Llanfechain lies almost in the middle of a "
        "lovely round vale, about three miles across, watered by the winding river Cain, and so the whole district was called "
        "Mechain, Mach Cain, ‘the land of the Cain’. In his day the parish had 733 people and some 5,000 acres of rich farmland.[[cite:f15b-lewis-llanfechain]]",
        "Its church is dedicated to Saint Garmon, an ancient and venerable building, Lewis says, near Ffynnon Armon, the saint’s own "
        "well. Its water was once held in such honour that the font was always filled from it for baptisms. Near the church, and "
        "above Bryngwyn, were the remains of old hill forts of the Britons, and in Lewis’s day the parish had chapels for the Calvinistic "
        "and Wesleyan Methodists.[[cite:f15b-lewis-llanfechain]]",
        "## Named for Her Home",
        "It was from that vale that Gwerful took the name she is known by. Her editor, Nerys Ann Howells, notes that very little is "
        "known of her life. The manuscripts most often call her Gwerful Mechain or Gwerful ferch Hywel Fychan, and two of them call "
        "her ‘Gwerful ferch Hywel Fychan o Fechain ym Mhowys’, Gwerful daughter of Hywel Fychan of Mechain in Powys.[[cite:f15b-howells-life]]",
        "The poets of her day named her the same way. In the cywydd in which Dafydd Llwyd of Mathafarn sends Llywelyn ap Gutun to "
        "her as his messenger of love, she is ‘Gwerful, ferch ragorol fain / Hywel Fychan, haul Fechain’, the fine and excellent "
        "daughter of Hywel Fychan, the sun of Mechain. Llywelyn in his answer speaks of the long journey to Gwerful of the two "
        "Mechains. Another poet, Syr Siôn Leiaf, gives her the same proud title in his own cywydd: daughter of Hywel Fychan, the sun "
        "of Mechain.[[cite:f15b-howells-life]]",
        "Howells points out that it was common for a man poet to be named after his home or his district: Ieuan Dyfi, Dafydd Llwyd o "
        "Fathafarn, Siôn Ceri, Lewys Môn, Guto’r Glyn. But it is unusual to find a woman tied to a district in this way. Gwerful "
        "stood among the poets under the same kind of name as the men, and the poet Siôn Ceri even came of the same tribe as she, "
        "the line of Idnerth Benfras.[[cite:f15b-howells-life]]",
        "## Two Gwerfuls",
        "Because so little was written down about her, her story was tangled with others. Some held that she was a blood relation of "
        "Dafydd Llwyd through the Vaughans of Llwydiarth, but Howells shows from the pedigrees that she belonged to the tribe of "
        "Idnerth Benfras, not to that family. In 1870 Isaac Foulkes thought the name Gwerful Mechain was a bardic name, not that of "
        "a real woman, and in 1878 Richard Williams called her ‘Mary Vaughan or Fychan’.[[cite:f15b-howells-life]]",
        "There was confusion too with another Gwerful, the daughter of Ieuan Fychan and wife of the poet Tudur Penllyn, and with "
        "Gwerful Fychan of Caer-gai. As Professor Dafydd Johnston has said, the two Gwerfuls were mixed together in the memory of "
        "the people.[[cite:f15b-howells-life]]",
        "The pedigrees bring her family clear again. She married John ap Llywelyn Fychan and was the mother of Mawd, who may have "
        "married twice, to Gruffudd ap Dafydd Llwyd of Ystrad Alun and to Roger Draper. Through all the confusion, the poems "
        "kept her real: the voice of the daughter of Hywel Fychan, the sun of the vale of the Cain.[[cite:f15b-howells-life]]",
    ],
    cy=[
        "## Dyffryn y Cain",
        "Mae Samuel Lewis, yn ysgrifennu yn 1849, yn egluro enw’r wlad yr hanai Gwerful ohoni. Saif Llanfechain bron yng nghanol dyffryn "
        "crwn hyfryd, tua thair milltir ar draws, a ddyfrheir gan afon Cain yn ymdroelli, ac felly galwyd yr holl ardal yn Fechain, Mach "
        "Cain, ‘tir y Cain’. Yn ei ddydd ef roedd 733 o bobl yn y plwyf a thua 5,000 o erwau o dir ffermio cyfoethog.[[cite:f15b-lewis-llanfechain]]",
        "Cysegrwyd ei heglwys i Sant Garmon, adeilad hynafol a hybarch, medd Lewis, ger Ffynnon Armon, ffynnon y sant ei hun. Parchid ei "
        "dŵr gynt gymaint fel y llenwid y bedyddfaen ohoni bob amser ar gyfer bedydd. Ger yr eglwys, ac uwchlaw Bryngwyn, roedd olion hen "
        "fryngaerau’r Brythoniaid, ac yn nyddiau Lewis roedd capeli yn y plwyf i’r Methodistiaid Calfinaidd a’r Wesleaid.[[cite:f15b-lewis-llanfechain]]",
        "## Ei henwi ar ôl ei bro",
        "O’r dyffryn hwnnw y cafodd Gwerful yr enw yr adwaenir hi wrtho. Noda ei golygydd, Nerys Ann Howells, mai ychydig iawn a wyddys "
        "am ei bywyd. Gelwir hi amlaf yn y llawysgrifau yn Gwerful Mechain neu Gwerful ferch Hywel Fychan, ac mae dwy ohonynt yn ei galw’n "
        "‘Gwerful ferch Hywel Fychan o Fechain ym Mhowys’.[[cite:f15b-howells-life]]",
        "Felly hefyd y’i henwid gan feirdd ei hoes. Yn y cywydd lle mae Dafydd Llwyd o Fathafarn yn anfon Llywelyn ap Gutun ati’n llatai, "
        "hi yw ‘Gwerful, ferch ragorol fain / Hywel Fychan, haul Fechain’. Yn ei ateb mae Llywelyn yn canu: ‘Trafael faith at Werful fain / "
        "Ddifai wych o ddwy Fechain’. Mae bardd arall, Syr Siôn Leiaf, yn rhoi’r un teitl balch iddi yn ei gywydd yntau: merch Hywel "
        "Fychan, haul Fechain.[[cite:f15b-howells-life]]",
        "Mae Howells yn nodi mai cyffredin oedd enwi bardd gwryw ar ôl ei gartref neu ei fro: Ieuan Dyfi, Dafydd Llwyd o Fathafarn, Siôn "
        "Ceri, Lewys Môn, Guto’r Glyn. Ond anarferol yw cael merch wedi’i chysylltu â bro yn y modd hwn. Safai Gwerful ymhlith y beirdd dan "
        "yr un math o enw â’r dynion, ac roedd y bardd Siôn Ceri hyd yn oed o’r un llwyth â hi, llinach Idnerth Benfras.[[cite:f15b-howells-life]]",
        "## Dwy Werful",
        "Gan mai cyn lleied a ysgrifennwyd amdani, clymwyd ei hanes ag eraill. Daliai rhai ei bod yn perthyn o waed i Ddafydd Llwyd drwy "
        "Fychaniaid Llwydiarth, ond dengys Howells o’r achau mai i lwyth Idnerth Benfras yr oedd yn perthyn, nid i’r teulu hwnnw. Yn 1870 "
        "tybiai Isaac Foulkes mai enw barddol oedd Gwerful Mechain, nid enw merch o gig a gwaed, ac yn 1878 galwodd Richard Williams hi’n "
        "‘Mary Vaughan or Fychan’.[[cite:f15b-howells-life]]",
        "Bu dryswch hefyd â Gwerful arall, merch Ieuan Fychan a gwraig y bardd Tudur Penllyn, ac â Gwerful Fychan Caer-gai. Fel y dywedodd "
        "yr Athro Dafydd Johnston, cymysgwyd y ddwy Werful ar gof gwlad.[[cite:f15b-howells-life]]",
        "Mae’r achau’n dangos ei theulu’n glir eto. Priododd John ap Llywelyn Fychan ac roedd yn fam i Fawd, a briododd ddwywaith efallai, "
        "â Gruffudd ap Dafydd Llwyd o Ystrad Alun ac â Roger Draper. Drwy’r holl ddryswch, cadwodd y cerddi hi’n fyw: llais merch "
        "Hywel Fychan, haul dyffryn y Cain.[[cite:f15b-howells-life]]",
    ],
)


# ================================================================ towns/llanthony
_GER = ("Gerald of Wales", "Gerallt Gymro")
_GER_BY = ("Giraldus Cambrensis, The Itinerary through Wales, trans. Sir Richard Colt Hoare (Everyman edition)",
           "Gerallt Gymro, The Itinerary through Wales, cyf. Syr Richard Colt Hoare (argraffiad Everyman)")
_GER_URL = "https://archive.org/details/itinerarythroug00girauoft"
_c("f15b-gerald-nanthodeni", _GER, "Book I, chapter 3: Llanthony, the name and the air of the place", _GER_BY,
   ("The place was founded by two hermits in a solitary vale watered by the river Hodeni; from Hodeni it was called Lanhodeni, "
    "Lan signifying an ecclesiastical place, but the name in Welsh is Nanthodeni, nant signifying a running stream, and the "
    "inhabitants still call it Landewi Nanthodeni, the church of Saint David upon the Hodeni; the English corruptly call it "
    "Lanthoni; the rains are frequent, the winds boisterous and the clouds in winter almost continual; the air is heavy but "
    "healthy, diseases so rare that brethren worn out at the daughter house (the translator notes that mother and daughter mean the mother church in Wales and the daughter near Gloucester) retire to their mother’s lap and soon regain their "
    "health; the monks in their cloisters behold the tops of the mountains touching the heavens and herds of wild deer feeding on "
    "their summits; the sun is not visible above the heights until about the hour of prime; Roger, bishop of Salisbury, then "
    "prime minister to Henry I, praised the place to the king and ended: ‘the whole treasure of the king and his kingdom would not "
    "be sufficient to build such a cloister’, meaning the cloister of mountains by which the church is surrounded.",
    "Sefydlwyd y lle gan ddau feudwy mewn dyffryn unig a ddyfrheir gan afon Hodni; o’r Hodni fe’i galwyd yn Lanhodeni, gan fod Lan "
    "yn golygu lle eglwysig, ond yn Gymraeg Nanthodeni yw’r enw, nant yn golygu ffrwd redegog, ac mae’r trigolion yn ei alw o hyd yn "
    "Llanddewi Nant Hodni, eglwys Dewi Sant ar yr Hodni; mae’r Saeson yn ei alw’n llygredig yn Lanthoni; mae’r glaw yn aml, y gwyntoedd "
    "yn arw a’r cymylau yn y gaeaf bron yn ddi-baid; mae’r awyr yn drom ond yn iach, a chlefydau mor brin fel bod brodyr a flinwyd yn y "
    "tŷ merch (noda’r cyfieithydd mai’r fam yw’r fameglwys yng Nghymru a’r ferch yw’r tŷ ger Caerloyw) yn dychwelyd i arffed eu mam ac yn adennill eu hiechyd yn fuan; gwêl y mynachod yn eu clwystrau gopaon y mynyddoedd yn "
    "cyffwrdd â’r nefoedd a gyrroedd o geirw gwyllt yn pori ar eu pennau; nid yw’r haul i’w weld uwchlaw’r uchelderau hyd tua awr "
    "prim; canmolodd Roger, esgob Salisbury, prif weinidog Harri I, y lle i’r brenin gan orffen: ‘ni fyddai holl drysor y brenin a’i "
    "deyrnas yn ddigon i godi’r fath glwystr’, gan olygu’r clwystr o fynyddoedd sy’n amgylchu’r eglwys."),
   _GER_URL)
_c("f15b-gerald-poverty", _GER, "Book I, chapter 3: the founders’ wish for poverty, and the freestone", _GER_BY,
   ("William, a knight, who first discovered the place, and his companion Ervistus, a priest, having heard that ‘the church of "
    "Christ decreased in virtues as it increased in riches’, often devoutly asked the Lord that the place might never attain great "
    "possessions; they were exceedingly concerned when it began to be enriched by its first lord and patron, Hugh de Lacy, and "
    "from their love of poverty rejected many offers of manors and churches; although surrounded by lofty mountains, not stony or "
    "rocky but soft and covered with grass, freestones are frequently found there, easily cut and polished, and with these the "
    "church is beautifully built, and when all have been removed and no more can be found, a few days later they reappear in "
    "greater quantities; translator’s note: in 1108 the hermits raised a church consecrated by Urban, bishop of Llandaff, and "
    "Rameline, bishop of Hereford, dedicated to St John the Baptist, and with Hugh de Laci’s gifts and Archbishop Anselm’s consent "
    "founded a monastery of Austin canons, filled with forty from Holy Trinity, London, Merton in Surrey and Colchester.",
    "Byddai William, marchog a ddarganfu’r lle gyntaf, a’i gydymaith Ervistus, offeiriad, wedi clywed bod ‘eglwys Crist yn lleihau "
    "mewn rhinweddau wrth gynyddu mewn cyfoeth’, yn gweddïo’n daer ar i’r lle beidio byth ag ennill eiddo mawr; roeddent yn bryderus "
    "iawn pan ddechreuodd gael ei gyfoethogi gan ei arglwydd a’i noddwr cyntaf, Hugh de Lacy, ac o’u cariad at dlodi gwrthodasant "
    "lawer cynnig o faenorau ac eglwysi; er bod mynyddoedd uchel o’i amgylch, nid caregog ond meddal ac wedi’u gorchuddio â glaswellt, "
    "ceir yno gerrig nadd yn aml, hawdd eu torri a’u caboli, ac â’r rhain y codwyd yr eglwys yn hardd, a phan fo’r cwbl wedi’u symud a "
    "dim mwy i’w cael, ymhen ychydig ddyddiau ailymddangosant yn fwy niferus; nodyn y cyfieithydd: yn 1108 cododd y meudwyaid eglwys "
    "a gysegrwyd gan Urban, esgob Llandaf, a Rameline, esgob Henffordd, i Ioan Fedyddiwr, a gyda rhoddion Hugh de Laci a chaniatâd yr "
    "Archesgob Anselm sefydlwyd mynachlog o ganonau Awstinaidd, a llanwyd hi â deugain o’r Drindod Sanctaidd, Llundain, Merton yn "
    "Surrey a Colchester."),
   _GER_URL)

ADD["town:town-llanthony"] = dict(
    en=[
        "## The Church on the Hodni",
        "Long before Landor planted his trees or Father Ignatius built at Capel-y-ffin, Gerald of Wales had set down what the place "
        "meant. The priory stood, he wrote, in a lonely vale watered by the river Hodni, and the English name Lanthoni was only a "
        "careless form of the true one.[[cite:f15b-gerald-nanthodeni]]",
        "Gerald explains the name with care. Lan, he says, means a church place, so that it might be called Lanhodeni, the church "
        "on the Hodni. But its name in Cymraeg was Nanthodeni, from nant, a running stream, and the people of the valley still called "
        "it Landewi Nanthodeni, the church of Saint David on the Hodni: the same Llanddewi Nant Hodni that it is called in Cymraeg "
        "today.[[cite:f15b-gerald-nanthodeni]]",
        "He knew its weather too. The rain is frequent, he wrote, the winds are rough, and in winter the clouds hardly lift. Yet the "
        "air, though heavy, is healthy, and illness is so rare that canons worn out by long toil at the daughter house near "
        "Gloucester came back to the valley, to their mother’s lap, and soon found their health again.[[cite:f15b-gerald-nanthodeni]]",
        "## A Cloister of Mountains",
        "Gerald drew a picture of the canons’ life that is still true of the valley. Sitting in their cloister and breathing the "
        "fresh air, they could look up and see the tops of the mountains touching the sky, and herds of wild deer feeding on the "
        "summits. Even on a clear day the sun did not rise above the ridges until about the hour of prime, the early service of "
        "the morning.[[cite:f15b-gerald-nanthodeni]]",
        "In the days of Henry I, Roger, bishop of Salisbury and the king’s chief minister, came to see the place for himself. He "
        "went back and spent most of a day praising it to the king and his court, and ended with words that puzzled them all: ‘the "
        "whole treasure of the king and his kingdom would not be sufficient to build such a cloister.’ At last he explained his "
        "riddle. He meant the cloister of mountains that rings the church on every side.[[cite:f15b-gerald-nanthodeni]]",
        "## The Founders’ Prayer",
        "The two founders, William the knight and Ervistus the priest, had wanted the place to stay poor. They had heard the saying "
        "that the church of Christ grows less in virtue as it grows in riches, and Gerald writes that they often prayed that their "
        "house might never gain great possessions. They were deeply troubled when its first lord, Hugh de Lacy, and others began to "
        "enrich it, and for love of poverty they turned down many offers of manors and churches.[[cite:f15b-gerald-poverty]]",
        "Their translator adds the story of the building. In 1108 the hermits raised a church on the site of their cell, which was "
        "consecrated by Urban, bishop of Llandaf, and Rameline, bishop of Hereford, and dedicated to Saint John the Baptist. With the "
        "gifts of Hugh de Lacy and the consent of Archbishop Anselm they then founded a house of Augustinian canons, and filled it "
        "with forty brothers from Holy Trinity in London, Merton in Surrey and Colchester.[[cite:f15b-gerald-poverty]]",
        "Gerald ends with a wonder of the valley. The mountains round it are soft and grassy, not rocky, yet good freestone was "
        "often found there, easy to cut and polish, and the church was built beautifully from it. When all the stones had been "
        "gathered and no more could be found, a few days later, he says, they appeared again in greater numbers. So the valley that "
        "Gerald praised gave the canons both their cloister of mountains and the very stone of their church, in Dewi’s own valley.[[cite:f15b-gerald-poverty]]",
    ],
    cy=[
        "## Yr eglwys ar yr Hodni",
        "Ymhell cyn i Landor blannu ei goed neu i’r Tad Ignatius godi yng Nghapel-y-ffin, roedd Gerallt Gymro wedi cofnodi beth oedd "
        "ystyr y lle. Safai’r priordy, ysgrifennodd, mewn dyffryn unig a ddyfrheir gan afon Hodni, a ffurf ddiofal yn unig ar yr enw "
        "cywir oedd yr enw Saesneg Lanthoni.[[cite:f15b-gerald-nanthodeni]]",
        "Mae Gerallt yn egluro’r enw yn ofalus. Ystyr Lan, meddai, yw lle eglwysig, fel y gellid ei alw’n Lanhodeni, yr eglwys ar yr "
        "Hodni. Ond ei enw yn Gymraeg oedd Nanthodeni, o nant, ffrwd redegog, ac roedd pobl y dyffryn yn ei alw o hyd yn Landewi "
        "Nanthodeni, eglwys Dewi Sant ar yr Hodni: yr un Llanddewi Nant Hodni ag y’i gelwir yn Gymraeg heddiw.[[cite:f15b-gerald-nanthodeni]]",
        "Roedd yn adnabod ei dywydd hefyd. Mae’r glaw yn aml, ysgrifennodd, y gwyntoedd yn arw, ac yn y gaeaf prin y cyfyd y cymylau. "
        "Eto mae’r awyr, er yn drom, yn iach, a salwch mor brin fel y deuai canonau a flinwyd gan lafur hir yn y tŷ merch ger Caerloyw "
        "yn ôl i’r dyffryn, i arffed eu mam, a chael eu hiechyd eto’n fuan.[[cite:f15b-gerald-nanthodeni]]",
        "## Clwystr o fynyddoedd",
        "Tynnodd Gerallt lun o fywyd y canonau sy’n wir am y dyffryn o hyd. Wrth eistedd yn eu clwystr ac anadlu’r awyr iach, gallent "
        "edrych i fyny a gweld copaon y mynyddoedd yn cyffwrdd â’r awyr, a gyrroedd o geirw gwyllt yn pori ar y copaon. Hyd yn oed ar "
        "ddiwrnod clir ni chodai’r haul uwchlaw’r cribau hyd tua awr prim, gwasanaeth cynnar y bore.[[cite:f15b-gerald-nanthodeni]]",
        "Yn nyddiau Harri I daeth Roger, esgob Salisbury a phrif weinidog y brenin, i weld y lle drosto’i hun. Aeth yn ôl a threulio’r "
        "rhan fwyaf o ddiwrnod yn ei ganmol i’r brenin a’i lys, a gorffen â geiriau a’u drysodd i gyd: ‘ni fyddai holl drysor y brenin "
        "a’i deyrnas yn ddigon i godi’r fath glwystr.’ O’r diwedd eglurodd ei ddychymyg. Golygai’r clwystr o fynyddoedd sy’n amgylchu’r "
        "eglwys ar bob ochr.[[cite:f15b-gerald-nanthodeni]]",
        "## Gweddi’r sefydlwyr",
        "Roedd y ddau sefydlydd, William y marchog ac Ervistus yr offeiriad, wedi dymuno i’r lle aros yn dlawd. Roeddent wedi clywed y "
        "dywediad fod eglwys Crist yn lleihau mewn rhinwedd wrth gynyddu mewn cyfoeth, a dywed Gerallt iddynt weddïo’n aml na fyddai "
        "eu tŷ byth yn ennill eiddo mawr. Roeddent yn ofidus iawn pan ddechreuodd ei arglwydd cyntaf, Hugh de Lacy, ac eraill ei "
        "gyfoethogi, ac o gariad at dlodi gwrthodasant lawer cynnig o faenorau ac eglwysi.[[cite:f15b-gerald-poverty]]",
        "Mae eu cyfieithydd yn ychwanegu hanes yr adeiladu. Yn 1108 cododd y meudwyaid eglwys ar safle eu cell, a gysegrwyd gan Urban, "
        "esgob Llandaf, a Rameline, esgob Henffordd, i Ioan Fedyddiwr. Gyda rhoddion Hugh de Lacy a chaniatâd yr Archesgob Anselm "
        "sefydlasant wedyn dŷ o ganonau Awstinaidd, a’i lenwi â deugain o frodyr o’r Drindod Sanctaidd yn Llundain, Merton yn Surrey a "
        "Colchester.[[cite:f15b-gerald-poverty]]",
        "Mae Gerallt yn gorffen â rhyfeddod y dyffryn. Mae’r mynyddoedd o’i gwmpas yn feddal a glaswelltog, nid yn greigiog, ac eto ceid "
        "carreg nadd dda yno’n aml, hawdd ei thorri a’i chaboli, a chodwyd yr eglwys yn hardd ohoni. Pan gasglwyd yr holl gerrig a dim "
        "mwy i’w cael, ymhen ychydig ddyddiau, meddai, ymddangosent eto’n fwy niferus. Felly rhoes y dyffryn a "
        "ganmolodd Gerallt i’r canonau eu clwystr o fynyddoedd a charreg eu heglwys hefyd, yn nyffryn Dewi ei hun.[[cite:f15b-gerald-poverty]]",
    ],
)


# ================================================================ books/laws
_WADE = ("Wade-Evans 1909", "Wade-Evans 1909")
_WADE_BY = ("A. W. Wade-Evans, Welsh Medieval Law (Oxford, 1909)", "A. W. Wade-Evans, Welsh Medieval Law (Rhydychen, 1909)")
_WADE_URL = "https://archive.org/details/welshmedievallaw00howeuoft"
_c("f15b-wade-preface", _WADE, "Introduction, pp. li–lii: the Latin preface to the laws of Hywel Dda", _WADE_BY,
   ("‘King Howel, who was surnamed Good, that is, da, put together the laws of Britannia moderately and temperately with the "
    "unanimous consent and after the careful consideration of the wise men of his kingdom, namely, the men of Gwynedd, Powys, and "
    "Deheubarth’; he summoned from every pagus of his kingdom six men who excelled in authority and knowledge, and all the bishops, "
    "archbishops, abbots and priests of the whole of Wales, to the place called Ty Gweyn ar Taf, where they lived forty days and "
    "forty nights on bread and water; they regulated the indemnity for wrong-doing, cosp, diminishing the excesses, by determining "
    "the worth of every particular thing and the decision suitable in every case; then the archbishops, bishops, abbots and priests "
    "rose up together, assumed their robes, and leaned on their croziers with crosses and candles, and by common consent "
    "excommunicated those who should violate those laws and blessed those who should keep them.",
    "‘Lluniodd y Brenin Hywel, a gyfenwid Dda, gyfreithiau Prydain yn gymedrol ac yn gyfiawn gyda chydsyniad unfrydol ac wedi ystyriaeth "
    "ofalus doethion ei deyrnas, sef gwŷr Gwynedd, Powys a Deheubarth’; galwodd o bob cantref yn ei deyrnas chwe gŵr a ragorai mewn "
    "awdurdod a gwybodaeth, a holl esgobion, archesgobion, abadau ac offeiriaid Cymru gyfan, i’r lle a elwir Tŷ Gwyn ar Daf, lle "
    "buont yn byw ddeugain niwrnod a deugain nos ar fara a dŵr; rheolasant yr iawn am gamwedd, cosb, gan leihau’r gormodedd, drwy "
    "bennu gwerth pob peth a’r dyfarniad cymwys ym mhob achos; yna cododd yr archesgobion, yr esgobion, yr abadau a’r offeiriaid "
    "ynghyd, gwisgo’u gwisgoedd, a phwyso ar eu baglau gyda chroesau a chanhwyllau, a thrwy gydsyniad ysgymuno’r rhai a dorrai’r "
    "cyfreithiau hynny a bendithio’r rhai a’u cadwai."),
   _WADE_URL)
_c("f15b-wade-bards", _WADE, "Translation, the Book of Cyfnerth: the bard of the household and the chief of song", _WADE_BY,
   ("The bard of the household has a steer out of every spoil at which he is with the household, and one man’s share like every "
    "other man of the household; he sings the ‘Monarchy of Britain’ in front of them in the day of battle and fighting; when a "
    "bard solicits from a king, let him sing one song, from a breyr three songs, from a taeog until he is tired; he has his land "
    "free and his horse from the king; it is the second song he sings in the hall, for the chief of song is to begin; he sits "
    "second nearest to the chief of the household; he has a harp from the king and a gold ring from the queen when his office is "
    "given him, and the harp let him never part with; the chief of song sits on the left of the edling, has his land free, and "
    "sings first in the hall; a bard when he has won a chair is a chief of song; when the king wills to hear a song, let the chief "
    "of song sing two songs concerning God and the third of the chiefs; when the queen wills to hear a song in her chamber, let the "
    "bard of the household sing three songs, lest the hall be disturbed.",
    "Mae gan fardd teulu fustach o bob anrhaith y bo gyda’r teulu pan gaffer hi, a chyfran un gŵr fel pob gŵr arall o’r teulu; cân "
    "‘Unbeiniaeth Prydain’ o’u blaen yn nydd brwydr ac ymladd; pan erchi bardd gan frenin, caned un gân, gan uchelwr dair cân, gan "
    "daeog hyd onid el yn flin; mae ganddo ei dir yn rhydd a’i farch gan y brenin; ef a gân yr ail gân yn y neuadd, gan mai’r "
    "pencerdd sydd i ddechrau; eistedd yn ail nesaf at y penteulu; caiff delyn gan y brenin a modrwy aur gan y frenhines pan roddir "
    "ei swydd iddo, ac na ollynged y delyn byth; eistedd y pencerdd ar aswy’r edling, mae ganddo ei dir yn rhydd, a chân gyntaf yn y "
    "neuadd; bardd pan enillo gadair, hwnnw yw pencerdd; pan fynno’r brenin glywed cân, caned y pencerdd ddwy gân am Dduw a’r drydedd "
    "am y penaethiaid; pan fynno’r frenhines glywed cân yn ei hystafell, caned y bardd teulu dair cân, rhag aflonyddu’r "
    "neuadd."),
   _WADE_URL)
_c("f15b-wade-nawdd", _WADE, "Translation, the Book of Cyfnerth: the protection (nawdd) of the officers of the court", _WADE_BY,
   ("The protection of the chief groom continues whilst the best horse in the court shall continue running; that of the page of "
    "the chamber is from the time he goes to gather rushes until he finishes spreading the king’s bed; that of the bard of the "
    "household is to conduct the person to the chief of the household; that of the silentiary from the first command of silence "
    "to the last; that of the candlebearer from the time the first candle is lit until the last is extinguished; that of the "
    "footholder from the time he sits under the king’s feet until the king goes to the chamber; that of the cook from the first "
    "collop until he places the last dish before the king and queen; that of the mead brewer from the time he begins to prepare "
    "the mead vat until he covers it; that of the court physician from the time he goes to visit the sick with the king’s leave "
    "until he comes again to the court; that of the porter is to retain the person until the chief of the household comes through "
    "the gate.",
    "Mae nawdd y pengwastrawd yn parhau tra rhedo’r march gorau yn y llys; nawdd gwas ystafell o’r pan elo i gasglu brwyn hyd oni "
    "orffenno daenu gwely’r brenin; nawdd y bardd teulu yw hebrwng y dyn at y penteulu; nawdd y gostegwr o’r gosteg gyntaf hyd y "
    "diwethaf; nawdd y canhwyllydd o’r pan oleuer y gannwyll gyntaf hyd oni ddiffodder y ddiwethaf; nawdd y troediog o’r pan eisteddo "
    "dan draed y brenin hyd oni elo’r brenin i’r ystafell; nawdd y cog o’r golwyth cyntaf hyd oni osodo’r saig ddiwethaf gerbron y "
    "brenin a’r frenhines; nawdd y meddydd o’r pan ddechreuo baratoi’r cerwyn fedd hyd oni’i toe; nawdd meddyg y llys o’r pan elo i "
    "ymweld â’r claf gyda chennad y brenin hyd oni ddêl yn ôl i’r llys; nawdd y porthor yw cadw’r dyn hyd oni ddêl y penteulu drwy’r "
    "porth."),
   _WADE_URL)

ADD["book:laws"] = dict(
    en=[
        "## Forty Days at the White House",
        "Every one of those law books carries the same story of how the law began, and the Latin books tell it too. A. W. "
        "Wade-Evans printed one such preface in his Welsh Medieval Law of 1909. King Hywel, called the Good, it says, put together "
        "the laws of Britain moderately and fairly, with the agreement of the wise men of his kingdom, the men of Gwynedd, Powys and "
        "Deheubarth, gathered before him in one place.[[cite:f15b-wade-preface]]",
        "From every part of his kingdom he called six men who excelled in authority and learning, and with them all the bishops, "
        "abbots and priests of the whole of Wales, to the place called Tŷ Gwyn ar Daf, the White House on the Taf. There they "
        "stayed for forty days and forty nights, living on bread and water.[[cite:f15b-wade-preface]]",
        "Then they set the payments to be made for every wrong, and cut down those that had grown too heavy, by fixing the worth of "
        "every single thing and the right judgement in every case. When the work was done, the churchmen rose together, put on their "
        "robes and, leaning on their croziers, with crosses and candles, cursed all who would break those laws and blessed all who "
        "would keep them.[[cite:f15b-wade-preface]]",
        "## Song in the Hall",
        "The law that Hywel’s wise men set down gave the poets an honoured place at the king’s court. The bard of the household, the "
        "bardd teulu, had his land free and his horse from the king. When his office was given to him he received a harp from the "
        "king and a gold ring from the queen, and the harp he was never to part with. He sat second nearest to the chief of the "
        "household, and on the day of battle he sang ‘The Monarchy of Britain’ before the war band.[[cite:f15b-wade-bards]]",
        "Above him stood the pencerdd, the chief of song, and the law says plainly who that was: a poet who had won a chair. He sat "
        "on the left hand of the edling, the heir to the throne, and he sang first in the hall; the bard of the household sang the "
        "second song. When the king wished to hear a song, the chief of song sang two songs of God and a third of the chiefs. When "
        "the queen wished for a song in her own chamber, the bard of the household sang her three, so as not to disturb the "
        "hall.[[cite:f15b-wade-bards]]",
        "## The Protection of the Court",
        "The same books show the whole court at work, for every officer had his nawdd, his protection, which he could give to a "
        "person in need, and each lasted as long as a piece of his own work. The chief groom’s protection lasted while the best "
        "horse in the court was running. The page of the chamber’s lasted from the time he went to gather rushes until he had "
        "finished spreading the king’s bed.[[cite:f15b-wade-nawdd]]",
        "The candlebearer’s lasted from the lighting of the first candle until the last was put out, and the cook’s from the first "
        "collop of meat until he set the last dish before the king and the queen. The mead brewer’s ran from the time he began to "
        "prepare the vat of mead until he covered it, and the court physician’s from the time he went out, with the king’s leave, to "
        "visit the sick until he came back to the court.[[cite:f15b-wade-nawdd]]",
        "Read this way, the little worn law books are a picture of the Welsh court in words, the same court whose officers walk "
        "through the painted pages of Peniarth 28: the judge with his book, the falconer with his hawk, the porter at the gate, and "
        "the poets singing in the hall of the king.[[cite:f15b-wade-nawdd,f15b-wade-bards]]",
    ],
    cy=[
        "## Deugain niwrnod yn y Tŷ Gwyn",
        "Mae pob un o’r llyfrau cyfraith hynny’n cario’r un hanes am ddechrau’r gyfraith, ac fe’i hadroddir yn y llyfrau Lladin hefyd. "
        "Argraffodd A. W. Wade-Evans un rhagymadrodd o’r fath yn ei Welsh Medieval Law yn 1909. Lluniodd y Brenin Hywel, a elwid Dda, "
        "meddai, gyfreithiau Prydain yn gymedrol ac yn deg, gyda chydsyniad doethion ei deyrnas, gwŷr Gwynedd, Powys a Deheubarth, wedi’u "
        "casglu ger ei fron mewn un lle.[[cite:f15b-wade-preface]]",
        "O bob rhan o’i deyrnas galwodd chwe gŵr a ragorai mewn awdurdod a dysg, a chyda hwy holl esgobion, abadau ac offeiriaid Cymru "
        "gyfan, i’r lle a elwir Tŷ Gwyn ar Daf. Yno buont am ddeugain niwrnod a deugain nos, yn byw ar fara a dŵr.[[cite:f15b-wade-preface]]",
        "Yna pennwyd y taliadau am bob cam, a thorri i lawr y rhai a aethai’n rhy drwm, drwy bennu gwerth pob un peth a’r farn gywir ym "
        "mhob achos. Pan orffennwyd y gwaith, cododd y gwŷr eglwysig ynghyd, gwisgo’u gwisgoedd ac, yn pwyso ar eu baglau, gyda chroesau a "
        "chanhwyllau, melltithio pawb a dorrai’r cyfreithiau hynny a bendithio pawb a’u cadwai.[[cite:f15b-wade-preface]]",
        "## Cân yn y neuadd",
        "Rhoes y gyfraith a luniodd doethion Hywel le anrhydeddus i’r beirdd yn llys y brenin. Roedd gan y bardd teulu ei dir yn rhydd a’i "
        "farch gan y brenin. Pan roddid ei swydd iddo câi delyn gan y brenin a modrwy aur gan y frenhines, a’r delyn nid oedd byth i’w "
        "gollwng. Eisteddai’n ail nesaf at y penteulu, ac yn nydd brwydr canai ‘Unbeiniaeth Prydain’ o flaen y teulu.[[cite:f15b-wade-bards]]",
        "Uwch ei ben safai’r pencerdd, a dywed y gyfraith yn blaen pwy oedd hwnnw: bardd a enillodd gadair. Eisteddai ar law aswy’r "
        "edling, etifedd yr orsedd, a chanai gyntaf yn y neuadd; y bardd teulu a ganai’r ail gân. Pan fynnai’r brenin glywed cân, canai’r "
        "pencerdd ddwy gân am Dduw a’r drydedd am y penaethiaid. Pan fynnai’r frenhines gân yn ei hystafell ei hun, canai’r bardd teulu "
        "dair iddi, rhag aflonyddu ar y neuadd.[[cite:f15b-wade-bards]]",
        "## Nawdd y llys",
        "Mae’r un llyfrau’n dangos y llys cyfan wrth ei waith, oherwydd roedd gan bob swyddog ei nawdd, y gallai ei roi i rywun mewn "
        "angen, a pharhâi pob un cyhyd â darn o’i waith ei hun. Parhâi nawdd y pengwastrawd tra rhedai’r march gorau yn y llys. Parhâi "
        "nawdd gwas yr ystafell o’r pryd yr âi i gasglu brwyn hyd oni orffennai daenu gwely’r brenin.[[cite:f15b-wade-nawdd]]",
        "Parhâi nawdd y canhwyllydd o oleuo’r gannwyll gyntaf hyd oni ddiffoddid y ddiwethaf, a nawdd y cog o’r golwyth cig cyntaf hyd "
        "oni osodai’r saig olaf gerbron y brenin a’r frenhines. Rhedai nawdd y meddydd o’r pryd y dechreuai baratoi’r gerwyn fedd hyd oni "
        "thoai hi, a nawdd meddyg y llys o’r pryd yr âi allan, gyda chennad y brenin, i ymweld â’r claf hyd oni ddeuai’n ôl i’r llys.[[cite:f15b-wade-nawdd]]",
        "O’u darllen fel hyn, mae’r llyfrau cyfraith bach treuliedig yn llun o’r llys Cymreig mewn geiriau, yr un llys y mae ei swyddogion "
        "yn cerdded drwy dudalennau lliw Peniarth 28: yr ynad â’i lyfr, yr hebogydd â’i hebog, y porthor wrth y porth, a’r beirdd yn canu "
        "yn neuadd y brenin.[[cite:f15b-wade-nawdd,f15b-wade-bards]]",
    ],
)
