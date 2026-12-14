"""Ten-minute top-up, batch o0212a (2 December 2026): the person page Ceri Richards. Lines go after the earlier
write-ups (five_b15b.py). Read from the Dunvant Male Choir's history of Thomas Coslett Richards, Kettle's Yard
(University of Cambridge), the University of Warwick Art Collection, Amgueddfa Cymru's Collections Online, the Martin
Tinney Gallery's 2014 exhibition notice (via Meer), Tate, the Art Gallery of South Australia and Art and Christianity's
Ecclesiart listings for Derby Cathedral and Liverpool Metropolitan Cathedral."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_c("o0212a-dunvant-tcr", ("Dunvant Male Choir", "Côr Meibion Dyfnant"), "T. C. Richards, 1895–1920",
   ("Dunvant Male Choir, history of the choir", "Côr Meibion Dyfnant, hanes y côr"),
   ("Thomas Coslett Richards, born 1870, one of six children of Richard Richards, a stone mason; with Abraham Bevan and John "
    "Owen Thomas he founded the Ebenezer Male Voice Choir in 1895, aged 25, and was its first official conductor for about 25 "
    "years; Ebenezer Chapel was his spiritual home and the centre of the village’s music and drama, and he defended mixing "
    "sacred and secular activities there; he founded and directed the Ebenezer Dramatic Society, played on the wing for Dunvant "
    "XV and was a member of the diaconate; ‘a gentle and caring man’, he turned down promotion at the Fairwood Tinplate Works in "
    "Gowerton because it meant working on the Sabbath.",
    "Thomas Coslett Richards, ganed 1870, un o chwech o blant Richard Richards, saer maen; gydag Abraham Bevan a John Owen Thomas "
    "sefydlodd Gôr Meibion Ebenezer yn 1895, yn 25 oed, a bu’n arweinydd swyddogol cyntaf iddo am tua 25 mlynedd; Capel Ebenezer "
    "oedd ei gartref ysbrydol a chanolfan cerddoriaeth a drama’r pentref, ac amddiffynnodd gymysgu gweithgarwch crefyddol a "
    "seciwlar yno; sefydlodd a chyfarwyddodd Gymdeithas Ddrama Ebenezer, chwaraeodd ar yr asgell i dîm rygbi Dyfnant ac roedd yn "
    "aelod o’r diaconiaeth; ‘dyn addfwyn a gofalus’, gwrthododd ddyrchafiad yng Ngwaith Tun Fairwood yn Nhre-gŵyr am ei fod yn "
    "golygu gweithio ar y Sul."),
   "https://dunvantchoir.wales/thomas-coslett-richards-1895-1920")

_c("o0212a-nmw-father", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Ceri Richards, The Artist’s Father (1942)",
   ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   ("A drawing in pencil on paper, dated 1942; catalogued as a portrait of a male figure in a cap, under the headings drawing, "
    "works on paper, fine art and family group.",
    "Llun pensil ar bapur, dyddiedig 1942; wedi’i gatalogio’n bortread o ddyn mewn cap, dan y penawdau darlun, gweithiau ar "
    "bapur, celfyddyd gain a grŵp teuluol."),
   "https://museum.wales/collections/online/object/1c857448-e429-3b09-9e7d-6ff644096bc9/The-Artists-Father/")

_c("o0212a-kettles", ("Kettle’s Yard", "Kettle’s Yard"), "Ceri Richards",
   ("Kettle’s Yard, University of Cambridge", "Kettle’s Yard, Prifysgol Caergrawnt"),
   ("Born in Dunvant; trained at Swansea School of Art and the Royal College of Art, 1920–27; for about ten years afterwards "
    "worked as a draughtsman for advertising agencies; became known by showing at the International Surrealist Exhibition in "
    "London in 1936; Henry Moore helped him to a teaching post at Chelsea, which let him work as a full-time artist; after the war "
    "took on public commissions in Oxford, Aldeburgh, Derby and Liverpool; his work explores the cycles of nature and the links "
    "between painting, poetry and music; a friend of the poets Vernon Watkins and Dylan Thomas; died in London.",
    "Ganed yn Nyfnant; hyfforddodd yn Ysgol Gelf Abertawe a’r Coleg Celf Brenhinol, 1920–27; am tua deng mlynedd wedyn bu’n "
    "ddrafftsmon i asiantaethau hysbysebu; daeth yn adnabyddus drwy arddangos yn yr International Surrealist Exhibition yn Llundain "
    "yn 1936; helpodd Henry Moore ef i gael swydd ddysgu yn Chelsea, a’i galluogodd i weithio’n arlunydd llawn amser; wedi’r rhyfel "
    "derbyniodd gomisiynau cyhoeddus yn Rhydychen, Aldeburgh, Derby a Lerpwl; mae ei waith yn archwilio cylchoedd natur a’r cysylltiad "
    "rhwng peintio, barddoniaeth a cherddoriaeth; cyfaill i’r beirdd Vernon Watkins a Dylan Thomas; bu farw yn Llundain."),
   "https://www.kettlesyard.cam.ac.uk/bio/ceri-richards/")

_c("o0212a-warwick", ("University of Warwick", "Prifysgol Warwick"), "Ceri Richards",
   ("University of Warwick Art Collection", "Casgliad Celf Prifysgol Warwick"),
   ("Born 1903, Dunvant; died 1971, London; son of a Welsh-speaking tinplate worker; Swansea School of Art 1921–24, Royal "
    "College of Art 1924–27; joined the Objective Abstractions group in 1934 and showed in the International Surrealist Exhibition "
    "of 1936; head of painting at Cardiff School of Art in the war; taught at Chelsea Polytechnic 1947–57, the Slade 1955–58 and the "
    "Royal College of Art 1958–60; poetry and music a strong influence all his life; deeply affected by the Picasso exhibition at "
    "the Victoria and Albert Museum in 1946; designed opera sets, notably for Britten’s Noye’s Fludde; stained glass for Derby "
    "Cathedral and the Cathedral of Christ the King, Liverpool, and in 1966 the Tabernacle there; major exhibitions at the Tate in "
    "1981 and the National Museum of Wales in 2002; the collection holds Arrangement for Piano, Girl at Piano and Blue Shadow (1950).",
    "Ganed 1903, Dyfnant; bu farw 1971, Llundain; mab i weithiwr tun Cymraeg ei iaith; Ysgol Gelf Abertawe 1921–24, y Coleg Celf "
    "Brenhinol 1924–27; ymunodd â grŵp Objective Abstractions yn 1934 ac arddangos yn yr International Surrealist Exhibition yn 1936; "
    "pennaeth peintio Ysgol Gelf Caerdydd yn ystod y rhyfel; dysgodd yn Chelsea Polytechnic 1947–57, y Slade 1955–58 a’r Coleg Celf "
    "Brenhinol 1958–60; barddoniaeth a cherddoriaeth yn ddylanwad cryf ar hyd ei oes; effeithiwyd arno’n ddwfn gan arddangosfa Picasso "
    "yn Amgueddfa Victoria ac Albert yn 1946; cynlluniodd setiau opera, yn enwedig i Noye’s Fludde Britten; gwydr lliw i Eglwys "
    "Gadeiriol Derby ac i Eglwys Gadeiriol Crist y Brenin, Lerpwl, ac yn 1966 y Tabernacl yno; arddangosfeydd mawr yn y Tate yn 1981 ac "
    "yn Amgueddfa Genedlaethol Cymru yn 2002; mae’r casgliad yn cadw Arrangement for Piano, Girl at Piano a Blue Shadow (1950)."),
   "https://warwick.ac.uk/services/art/artist/ceririchards")

_c("o0212a-meer-dylan", ("Meer, 2014", "Meer, 2014"), "Ceri Richards: The Dylan Thomas Works",
   ("Meer, notice of the exhibition at the Martin Tinney Gallery, Cardiff, 6 March to 5 April 2014",
    "Meer, hysbysiad am yr arddangosfa yn Oriel Martin Tinney, Caerdydd, 6 Mawrth i 5 Ebrill 2014"),
   ("Shown for the centenary of Dylan Thomas’s birth; in October 1953, a year after the Collected Poems, Richards visited the "
    "Boat House at Laugharne, and the two ‘immediately struck up a rapport’, though they met only once; soon after Thomas’s death "
    "in New York Richards made drawings on the poems, the Homage to Dylan Thomas; the Twelve Lithographs for Six Poems by Dylan "
    "Thomas (1965) were ‘the grand culmination’ of the association, taking up many themes of the Homage; the show held the Dylan "
    "Thomas suite and the Under Milk Wood lithographs, and the oil The force that through the green fuse drives the flower (1965), "
    "shown at the Tate retrospective of 1981; Richards a contemporary of and frequent co-exhibitor with Henry Moore, Ben Nicholson, "
    "John Piper and Graham Sutherland; the Tate holds over 90 of his works.",
    "Fe’i dangoswyd ar gyfer canmlwyddiant geni Dylan Thomas; ym mis Hydref 1953, flwyddyn wedi’r Collected Poems, ymwelodd Richards "
    "â’r Boat House yn Nhalacharn, a tharawodd y ddau ‘berthynas ar unwaith’, er mai unwaith yn unig y cyfarfuont; yn fuan wedi "
    "marwolaeth Thomas yn Efrog Newydd gwnaeth Richards ddarluniau ar y cerddi, yr Homage to Dylan Thomas; y Twelve Lithographs for "
    "Six Poems by Dylan Thomas (1965) oedd ‘penllanw mawr’ y berthynas, gan godi llawer o themâu’r Homage; roedd yn yr arddangosfa "
    "gyfres Dylan Thomas a lithograffau Under Milk Wood, a’r olew The force that through the green fuse drives the flower (1965), a "
    "ddangoswyd yn arddangosfa’r Tate yn 1981; roedd Richards yn gyfoeswr i Henry Moore, Ben Nicholson, John Piper a Graham "
    "Sutherland ac yn arddangos gyda hwy’n aml; mae’r Tate yn cadw dros 90 o’i weithiau."),
   "https://meer.com/en/7561-ceri-richards-the-dylan-thomas-works")

_c("o0212a-nmw-homage", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Ceri Richards, Homage to Dylan Thomas (1954–1955), NMW A(L) 608",
   ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   ("Graphite, Indian ink and watercolour on paper, 1954–1955; 56.8 cm high and 39.4 cm wide.",
    "Graffit, inc India a dyfrlliw ar bapur, 1954–1955; 56.8 cm o uchder a 39.4 cm o led."),
   "https://museum.wales/collections/online/object/1acc5c64-4159-399d-9f88-152e573f976b")

_c("o0212a-tate-cath", ("Tate", "Tate"), "Ceri Richards, Cathédrale Engloutie III (1959)", ("Tate", "Tate"),
   ("Tate’s collection pages list Cathédrale Engloutie III (1959), Cathédrale Engloutie II (1959) and La Cathédrale Engloutie "
    "(Arabesque 3) (1961) among the works of Ceri Richards it holds.",
    "Mae tudalennau casgliad y Tate yn rhestru Cathédrale Engloutie III (1959), Cathédrale Engloutie II (1959) a La Cathédrale "
    "Engloutie (Arabesque 3) (1961) ymhlith gweithiau Ceri Richards sydd ganddo."),
   "https://www.tate.org.uk/art/artworks/richards-cathedrale-engloutie-iii-p06468")

_c("o0212a-agsa", ("Art Gallery of South Australia", "Oriel Gelf De Awstralia"),
   "Ceri Richards, The sunken cathedral (La cathédrale engloutie), 1962", ("Art Gallery of South Australia", "Oriel Gelf De Awstralia"),
   ("Oil and collage on canvas, 30.0 x 34.3 cm, signed ‘Ceri Richards VII. 62’; accession number 0.1982.",
    "Olew a cholaj ar gynfas, 30.0 x 34.3 cm, wedi’i lofnodi ‘Ceri Richards VII. 62’; rhif derbyn 0.1982."),
   "https://agsa.sa.gov.au/collection-publications/collection/works/the-sunken-cathedral-la-cathedrale-engloutie/25541")

_c("o0212a-derby", ("Ecclesiart", "Ecclesiart"), "Ceri Richards: All Souls and All Saints windows",
   ("Art and Christianity, Ecclesiart listings", "Art and Christianity, rhestrau Ecclesiart"),
   ("Stained glass, 1964, in the Gibbs nave of Derby Cathedral, on permanent display; All Saints is the east window of the "
    "south aisle and All Souls the east window of the north aisle; commissioned by Ron Beddoes, Provost of Derby Cathedral; the "
    "windows inspired the designs of three stoles by Leonard Childs; Richards grew up in a household where music and poetry were "
    "central; he made bodies of work on Dylan Thomas and a series of sunken cathedrals on Debussy, and won a prize at the 1962 "
    "Venice Biennale.",
    "Gwydr lliw, 1964, yng nghorff Gibbs Eglwys Gadeiriol Derby, i’w gweld yn barhaol; All Saints yw ffenestr ddwyreiniol yr "
    "eil ddeheuol ac All Souls ffenestr ddwyreiniol yr eil ogleddol; fe’u comisiynwyd gan Ron Beddoes, Profost Eglwys Gadeiriol "
    "Derby; ysbrydolodd y ffenestri gynlluniau tair ystola gan Leonard Childs; magwyd Richards ar aelwyd lle’r oedd cerddoriaeth a "
    "barddoniaeth yn ganolog; gwnaeth gyrff o waith ar Dylan Thomas a chyfres o eglwysi suddedig ar Debussy, ac enillodd wobr ym "
    "Miennale Fenis 1962."),
   "https://artandchristianity.org/ecclesiart-listings/ceri-richards-all-souls-and-all-saints-windows")

_c("o0212a-liverpool", ("Ecclesiart", "Ecclesiart"), "Ceri Richards: Windows, tabernacle and reredos",
   ("Art and Christianity, Ecclesiart listings", "Art and Christianity, rhestrau Ecclesiart"),
   ("1966, Chapel of the Blessed Sacrament, Liverpool Metropolitan Cathedral, on permanent display; gilt metal, glass and enamel, "
    "the reredos in oil on canvas; reredos and glass conceived as a single triptych with forms flowing into one another; the glass "
    "has curving forms in blues and golds evoking the heavens; the reredos suggests shafts of sunlight moving through space, a "
    "dynamic backdrop to the Eucharist; the enamel tabernacle has a central organic motif between a chalice and the eucharistic "
    "bread; Richards: ‘Temperamentally I feel attuned to the movement and dynamism that lie in nature and events.’",
    "1966, Capel y Sacrament Bendigaid, Eglwys Gadeiriol Fetropolitan Lerpwl, i’w gweld yn barhaol; metel euraid, gwydr ac enamel, "
    "a’r reredos mewn olew ar gynfas; lluniwyd y reredos a’r gwydr yn un triptych â’r ffurfiau’n llifo i’w gilydd; mae gan y gwydr "
    "ffurfiau crwm mewn glas ac aur sy’n awgrymu’r nefoedd; mae’r reredos yn awgrymu pelydrau o heulwen yn symud drwy’r gofod, yn "
    "gefndir bywiog i’r Ewcharist; mae gan y tabernacl enamel fotiff organig yn y canol rhwng caregl a bara’r cymun; Richards: "
    "‘Temperamentally I feel attuned to the movement and dynamism that lie in nature and events.’"),
   "https://artandchristianity.org/ecclesiart-listings/ceri-richards-windows-reredos-tabernacle")


ADD["person:ceri-richards"] = dict(
    en=[
        "## The Choirmaster of Ebenezer",
        "To understand why music filled the pictures of Ceri Richards, it helps to begin in the chapel at Dunvant. His father, "
        "Thomas Coslett Richards, was born in 1870, one of the six children of a stonemason, Richard Richards. In 1895, at the age "
        "of twenty-five, he joined with Abraham Bevan and John Owen Thomas to found the Ebenezer Male Voice Choir, and he was its "
        "first conductor for about twenty-five years.[[cite:o0212a-dunvant-tcr]]",
        "Ebenezer Chapel was far more than a place of worship to him. It was the centre of the music and the drama of the village, "
        "and he stood up for the mixing of sacred and everyday things there, even when some of the members frowned on it. He founded "
        "and directed the Ebenezer Dramatic Society, played on the wing for the Dunvant rugby team and served as a deacon. The choir "
        "remembers him as a gentle and caring man, who turned down promotion at the Fairwood Tinplate Works in Gowerton because the "
        "new post would have meant working on the Sabbath.[[cite:o0212a-dunvant-tcr]]",
        "!! land-three-cliffs",
        "This was the Cymraeg-speaking home into which Ceri was born in 1903, a home of hymns, part-songs, plays and poems, a few "
        "miles from the cliffs and bays of Gower.[[cite:o0212a-warwick]] He never forgot it. In 1942, in the middle of the war, he "
        "drew his father in pencil, a quiet study of an older man in a cap, which is kept today by Amgueddfa Cymru – Museum Wales "
        "in Cardiff.[[cite:o0212a-nmw-father]]",
        "## Drawing for a Living",
        "Leaving the Royal College of Art in 1927 did not make him a full-time painter at once. For about ten years he earned his "
        "living as a draughtsman for advertising agencies in London, a training in clean, sure line that never left him.[[cite:o0212a-kettles]] "
        "In his own time he kept pushing forward. In 1934 he joined the group of young painters known as the Objective "
        "Abstractions, and in 1936 he showed his work at the International Surrealist Exhibition in London, the show that first made "
        "his name known.[[cite:o0212a-warwick]][[cite:o0212a-kettles]]",
        "Among the artists who noticed him was the sculptor Henry Moore, who helped him to a teaching post at Chelsea, and the "
        "steady income from it at last let him work as a full-time artist.[[cite:o0212a-kettles]] He was to spend much of his life "
        "in the company of the leading British artists of his day, showing his work alongside Moore, Ben Nicholson, John Piper and "
        "Graham Sutherland.[[cite:o0212a-meer-dylan]]",
        "## A Teacher in London",
        "After the war years in Cardiff he went back to London, and teaching became a large part of his life there. He taught at "
        "Chelsea Polytechnic from 1947 to 1957, at the Slade School of Fine Art from 1955 to 1958, and at his old college, the Royal "
        "College of Art, from 1958 to 1960.[[cite:o0212a-warwick]] Those years in the London art schools put him in front of a "
        "whole generation of young painters.",
        "His own eye was still learning too. The great exhibition of Picasso’s work at the Victoria and Albert Museum in 1946 moved "
        "him deeply, and the energy of the Spanish master runs through the crowded, joyful pictures he painted in the years "
        "that followed.[[cite:o0212a-warwick]]",
        "## One Meeting at Laugharne",
        "Richards had drawn on the poems of Dylan Thomas for years before the two men ever met. In October 1953, a year after the "
        "Collected Poems came out, he went to see the poet at the Boat House in Laugharne, and the two struck up a friendship at "
        "once. It was the only time they met. A few weeks later Dylan Thomas died in New York.[[cite:o0212a-meer-dylan]]",
        "!! place-talacharn",
        "Richards answered the loss in the way he knew best. Soon after the poet’s death he made a series of drawings on the poems, "
        "gathered under the title Homage to Dylan Thomas.[[cite:o0212a-meer-dylan]] One of them, drawn in 1954 and 1955 in "
        "graphite, Indian ink and watercolour, is in the national collection in Cardiff.[[cite:o0212a-nmw-homage]]",
        "He went on returning to the poems for the rest of his life. In 1965 he published Twelve Lithographs for Six Poems by Dylan "
        "Thomas, the grand crowning of his long bond with the poet’s work, in which many of the themes of the Homage drawings came "
        "back. The same year he painted in oil The force that through the green fuse drives the flower, which was shown at the Tate "
        "in 1981, and he also made a set of lithographs for Under Milk Wood. When Wales marked a hundred years since the poet’s birth "
        "in 2014, these works were brought together again in an exhibition in Cardiff.[[cite:o0212a-meer-dylan]]",
        "## The Sunken Cathedral",
        "If Dylan Thomas gave him his poems, Claude Debussy gave him his music. Richards saw in the French composer’s piano prelude "
        "La Cathédrale engloutie, the sunken cathedral, a picture waiting to be painted, and he came back to it again and again in "
        "the late 1950s and early 1960s.[[cite:o0212a-derby]] The Tate holds two versions painted in 1959, Cathédrale Engloutie II "
        "and III, and a third from 1961, La Cathédrale Engloutie (Arabesque 3).[[cite:o0212a-tate-cath]]",
        "The series travelled far beyond Britain. A small version in oil and collage, signed ‘Ceri Richards VII. 62’ and so finished "
        "in July 1962, the summer of his prize at Venice, is in the Art Gallery of South Australia in Adelaide, on the other side of "
        "the world from Dunvant.[[cite:o0212a-agsa]]",
        "That was fitting, for his art had long been welcome abroad. He represented Britain in many international touring "
        "exhibitions, so that people in cities far from Wales came to know the shapes and colours of a painter from a Gower "
        "village.[[cite:o0212a-meer-dylan]] Through all of it the same few threads held his work together: the cycles of nature, "
        "and the close bond between painting, poetry and music that he had first known in his father’s chapel. His friendships "
        "with two poets of his own Swansea country, Vernon Watkins and Dylan Thomas, kept those threads strong to the very "
        "end.[[cite:o0212a-kettles]]",
        "## Noah’s Ark and Other Stages",
        "Music led him into the theatre too. He designed sets for the opera, above all for Benjamin Britten’s Noye’s Fludde, the "
        "story of Noah and the Flood set to music.[[cite:o0212a-warwick]] "
        "It was one of a run of public commissions after the war, for Aldeburgh, Oxford, Derby and Liverpool, that took his art "
        "out of the gallery and into the places where people gather.[[cite:o0212a-kettles]]",
        "## Saints and Souls at Derby",
        "In 1964 the Provost of Derby Cathedral, Ron Beddoes, asked him for two windows for the Gibbs nave of the "
        "cathedral. Richards answered with a pair: All Saints, the east window of the south aisle, and All Souls, the east window of the "
        "north aisle. They are still there, and they inspired in turn the designs of three stoles made by Leonard Childs.[[cite:o0212a-derby]] "
        "So the boy who grew up in a household where music and poetry were at the centre of life ended by filling a great church "
        "with coloured light.[[cite:o0212a-derby]]",
        "## Light and Gold at Liverpool",
        "In Liverpool his task was larger still. For the Chapel of the Blessed Sacrament in the Metropolitan Cathedral he designed the "
        "stained glass, the painted reredos behind the altar and, in 1966, the tabernacle, all thought of together as one great "
        "three-part picture in which the shapes flow from one part into the next.[[cite:o0212a-liverpool]][[cite:o0212a-warwick]]",
        "The glass is full of curving forms in blues and golds that call up the heavens. The reredos, painted in oil on canvas, is "
        "more tightly built, with shafts of light moving through space, a living backdrop to the Mass. On the enamel tabernacle a "
        "growing shape stands at the centre between a chalice and the bread of the Eucharist. Richards summed up his way of working "
        "in a single sentence: ‘Temperamentally I feel attuned to the movement and dynamism that lie in nature and events.’[[cite:o0212a-liverpool]]",  # feelings-ok (quotation)
        "## A Life’s Work Brought Together",
        "After his death his reputation kept growing. The Tate holds more than ninety of his works, and after its great exhibition of "
        "1981 the National Museum of Wales mounted its own major show of his work in 2002.[[cite:o0212a-meer-dylan]][[cite:o0212a-warwick]] "
        "His pictures are found today in collections far from Wales as well; the University of Warwick, for one, keeps two of his "
        "piano pictures, Arrangement for Piano and Girl at Piano, and Blue Shadow of 1950.[[cite:o0212a-warwick]] Wherever they hang, "
        "they carry something of the chapel, the choir and the music of the Dunvant home where his story began.",
    ],
    cy=[
        "## Arweinydd Côr Ebenezer",
        "Er mwyn deall pam y llanwodd cerddoriaeth luniau Ceri Richards, mae’n help dechrau yn y capel yn Nyfnant. Ganed ei dad, "
        "Thomas Coslett Richards, yn 1870, yn un o chwech o blant saer maen, Richard Richards. Yn 1895, yn bump ar hugain oed, "
        "ymunodd ag Abraham Bevan a John Owen Thomas i sefydlu Côr Meibion Ebenezer, a bu’n arweinydd cyntaf iddo am tua phum "
        "mlynedd ar hugain.[[cite:o0212a-dunvant-tcr]]",
        "Roedd Capel Ebenezer yn llawer mwy na man addoli iddo. Ef oedd canolfan cerddoriaeth a drama’r pentref, a safodd dros "
        "gymysgu pethau sanctaidd a phethau bob dydd yno, hyd yn oed pan wgai rhai o’r aelodau ar hynny. Sefydlodd a chyfarwyddodd "
        "Gymdeithas Ddrama Ebenezer, chwaraeodd ar yr asgell i dîm rygbi Dyfnant a gwasanaethodd yn ddiacon. Mae’r côr yn ei gofio’n "
        "ddyn addfwyn a gofalus, a wrthododd ddyrchafiad yng Ngwaith Tun Fairwood yn Nhre-gŵyr am y byddai’r swydd newydd wedi golygu "
        "gweithio ar y Sul.[[cite:o0212a-dunvant-tcr]]",
        "!! land-three-cliffs",
        "Dyma’r aelwyd Gymraeg y ganed Ceri iddi yn 1903, aelwyd o emynau, rhan-ganeuon, dramâu a cherddi, ychydig filltiroedd o "
        "glogwyni a baeau Gŵyr.[[cite:o0212a-warwick]] Nid anghofiodd hi byth. Yn 1942, ynghanol y rhyfel, tynnodd lun ei dad mewn "
        "pensil, astudiaeth dawel o ddyn hŷn mewn cap, a gedwir heddiw gan Amgueddfa Cymru yng Nghaerdydd.[[cite:o0212a-nmw-father]]",
        "## Tynnu Lluniau Am Fywoliaeth",
        "Ni wnaeth gadael y Coleg Celf Brenhinol yn 1927 ef yn beintiwr llawn amser ar unwaith. Am tua deng mlynedd enillodd ei "
        "fywoliaeth yn ddrafftsmon i asiantaethau hysbysebu yn Llundain, hyfforddiant mewn llinell lân a sicr na adawodd mohono "
        "byth.[[cite:o0212a-kettles]] Yn ei amser ei hun daliodd ati i wthio ymlaen. Yn 1934 ymunodd â’r grŵp o beintwyr ifanc a "
        "elwid yr Objective Abstractions, ac yn 1936 dangosodd ei waith yn yr International Surrealist Exhibition yn Llundain, yr "
        "arddangosfa a wnaeth ei enw’n hysbys gyntaf.[[cite:o0212a-warwick]][[cite:o0212a-kettles]]",
        "Ymhlith yr artistiaid a sylwodd arno roedd y cerflunydd Henry Moore, a’i helpodd i gael swydd ddysgu yn Chelsea, a’r "
        "incwm cyson ohoni a’i galluogodd o’r diwedd i weithio’n arlunydd llawn amser.[[cite:o0212a-kettles]] Treuliodd lawer o’i "
        "oes yng nghwmni arlunwyr Prydeinig blaenaf ei ddydd, gan arddangos ei waith ochr yn ochr â Moore, Ben Nicholson, John Piper "
        "a Graham Sutherland.[[cite:o0212a-meer-dylan]]",
        "## Athro yn Llundain",
        "Wedi blynyddoedd y rhyfel yng Nghaerdydd aeth yn ôl i Lundain, a daeth dysgu’n rhan fawr o’i fywyd yno. Bu’n dysgu yn "
        "Chelsea Polytechnic o 1947 hyd 1957, yn Ysgol Gelfyddyd Gain y Slade o 1955 hyd 1958, ac yn ei hen goleg, y Coleg Celf "
        "Brenhinol, o 1958 hyd 1960.[[cite:o0212a-warwick]] Rhoddodd y blynyddoedd hynny yn ysgolion celf Llundain ef o flaen "
        "cenhedlaeth gyfan o beintwyr ifanc.",
        "Roedd ei lygad ei hun yn dal i ddysgu hefyd. Cyffrowyd ef i’r byw gan arddangosfa fawr o waith Picasso yn Amgueddfa "
        "Victoria ac Albert yn 1946, ac mae egni’r meistr o Sbaen yn rhedeg drwy’r lluniau llawn a llawen a beintiodd yn y "
        "blynyddoedd wedyn.[[cite:o0212a-warwick]]",
        "## Un Cyfarfod yn Nhalacharn",
        "Roedd Richards wedi tynnu ar gerddi Dylan Thomas ers blynyddoedd cyn i’r ddau ddyn gyfarfod erioed. Ym mis Hydref 1953, "
        "flwyddyn wedi i’r Collected Poems ymddangos, aeth i weld y bardd yn y Boat House yn Nhalacharn, a daeth y ddau’n gyfeillion "
        "ar unwaith. Dyna’r unig dro y cyfarfuont. Ychydig wythnosau wedyn bu farw Dylan Thomas yn Efrog Newydd.[[cite:o0212a-meer-dylan]]",
        "!! place-talacharn",
        "Atebodd Richards y golled yn y ffordd a wyddai orau. Yn fuan wedi marwolaeth y bardd gwnaeth gyfres o ddarluniau ar y "
        "cerddi, dan y teitl Homage to Dylan Thomas.[[cite:o0212a-meer-dylan]] Mae un ohonynt, a dynnwyd yn 1954 ac 1955 mewn "
        "graffit, inc India a dyfrlliw, yn y casgliad cenedlaethol yng Nghaerdydd.[[cite:o0212a-nmw-homage]]",
        "Dychwelodd at y cerddi weddill ei oes. Yn 1965 cyhoeddodd Twelve Lithographs for Six Poems by Dylan Thomas, coron fawr ei "
        "gwlwm hir â gwaith y bardd, lle daeth llawer o themâu darluniau’r Homage yn ôl. Yr un flwyddyn peintiodd mewn olew The "
        "force that through the green fuse drives the flower, a ddangoswyd yn y Tate yn 1981, a gwnaeth hefyd gyfres o lithograffau "
        "i Under Milk Wood. Pan nododd Cymru gan mlynedd ers geni’r bardd yn 2014, daethpwyd â’r gweithiau hyn ynghyd eto mewn "
        "arddangosfa yng Nghaerdydd.[[cite:o0212a-meer-dylan]]",
        "## Yr Eglwys Suddedig",
        "Os rhoddodd Dylan Thomas ei gerddi iddo, rhoddodd Claude Debussy ei gerddoriaeth. Gwelodd Richards ym mhrelŵd piano’r "
        "cyfansoddwr o Ffrainc, La Cathédrale engloutie, yr eglwys gadeiriol suddedig, lun a oedd yn aros i’w beintio, a dychwelodd "
        "ato dro ar ôl tro ddiwedd y 1950au a dechrau’r 1960au.[[cite:o0212a-derby]] Mae’r Tate yn cadw dwy fersiwn a beintiwyd yn "
        "1959, Cathédrale Engloutie II a III, a thrydedd o 1961, La Cathédrale Engloutie (Arabesque 3).[[cite:o0212a-tate-cath]]",
        "Teithiodd y gyfres ymhell y tu hwnt i Brydain. Mae fersiwn fach mewn olew a cholaj, wedi’i llofnodi ‘Ceri Richards VII. 62’ "
        "ac felly wedi’i gorffen ym mis Gorffennaf 1962, haf ei wobr yn Fenis, yn Oriel Gelf De Awstralia yn Adelaide, yr ochr "
        "arall i’r byd i Ddyfnant.[[cite:o0212a-agsa]]",
        "Roedd hynny’n addas, oherwydd bu croeso i’w gelfyddyd dramor ers tro. Cynrychiolodd Brydain mewn llawer o "
        "arddangosfeydd rhyngwladol teithiol, fel y daeth pobl mewn dinasoedd ymhell o Gymru i adnabod ffurfiau a lliwiau "
        "peintiwr o bentref ar gyrion Gŵyr.[[cite:o0212a-meer-dylan]] Drwy’r cyfan, yr un ychydig edafedd a gadwai ei waith ynghyd: "
        "cylchoedd natur, a’r cwlwm agos rhwng peintio, barddoniaeth a cherddoriaeth a adnabu gyntaf yng nghapel ei dad. Cadwodd "
        "ei gyfeillgarwch â dau fardd o’i fro ei hun yn ardal Abertawe, Vernon Watkins a Dylan Thomas, yr edafedd hynny’n gryf hyd "
        "y diwedd un.[[cite:o0212a-kettles]]",
        "## Arch Noa a Llwyfannau Eraill",
        "Arweiniodd cerddoriaeth ef i’r theatr hefyd. Cynlluniodd setiau i’r opera, yn anad dim i Noye’s Fludde Benjamin Britten, "
        "hanes Noa a’r Dilyw ar gân.[[cite:o0212a-warwick]] "
        "Roedd yn un o gyfres o gomisiynau cyhoeddus wedi’r rhyfel, i Aldeburgh, Rhydychen, Derby a Lerpwl, a aeth â’i gelfyddyd "
        "allan o’r oriel ac i’r mannau lle mae pobl yn ymgynnull.[[cite:o0212a-kettles]]",
        "## Saint ac Eneidiau yn Derby",
        "Yn 1964 gofynnodd Profost Eglwys Gadeiriol Derby, Ron Beddoes, iddo am ddwy ffenestr i gorff Gibbs yr "
        "eglwys gadeiriol. Atebodd Richards â phâr: All Saints, ffenestr ddwyreiniol yr eil ddeheuol, ac All Souls, ffenestr "
        "ddwyreiniol yr eil ogleddol. Maen nhw yno o hyd, ac ysbrydolasant yn eu tro gynlluniau tair ystola a wnaed gan Leonard "
        "Childs.[[cite:o0212a-derby]] Felly llanwodd y bachgen a fagwyd ar aelwyd lle’r oedd cerddoriaeth a barddoniaeth wrth wraidd "
        "bywyd eglwys fawr â goleuni lliw.[[cite:o0212a-derby]]",
        "## Goleuni ac Aur yn Lerpwl",
        "Yn Lerpwl roedd ei dasg yn fwy fyth. I Gapel y Sacrament Bendigaid yn yr Eglwys Gadeiriol Fetropolitan cynlluniodd y gwydr "
        "lliw, y reredos wedi’i beintio y tu ôl i’r allor ac, yn 1966, y tabernacl, a’r cyfan wedi’i feddwl gyda’i gilydd yn un llun "
        "mawr tair rhan lle mae’r ffurfiau’n llifo o un rhan i’r nesaf.[[cite:o0212a-liverpool]][[cite:o0212a-warwick]]",
        "Mae’r gwydr yn llawn ffurfiau crwm mewn glas ac aur sy’n galw’r nefoedd i gof. Mae’r reredos, mewn olew ar gynfas, wedi’i "
        "adeiladu’n dynnach, â phelydrau o oleuni’n symud drwy’r gofod, yn gefndir byw i’r Offeren. Ar y tabernacl enamel saif ffurf "
        "sy’n tyfu yn y canol rhwng caregl a bara’r Ewcharist. Crynhodd Richards ei ffordd o weithio mewn un frawddeg: "
        "‘Temperamentally I feel attuned to the movement and dynamism that lie in nature and events’, sef bod ei anian yn cydsymud ag "
        "egni a bywiogrwydd natur a digwyddiadau.[[cite:o0212a-liverpool]]",
        "## Gwaith Oes Wedi’i Gasglu Ynghyd",
        "Wedi ei farw parhaodd ei fri i dyfu. Mae’r Tate yn cadw mwy na naw deg o’i weithiau, ac wedi arddangosfa fawr y Tate yn "
        "1981 cynhaliodd Amgueddfa Genedlaethol Cymru ei harddangosfa fawr ei hun o’i waith yn 2002.[[cite:o0212a-meer-dylan]][[cite:o0212a-warwick]] "
        "Ceir ei luniau heddiw mewn casgliadau ymhell o Gymru hefyd; mae Prifysgol Warwick, er enghraifft, yn cadw dau o’i luniau "
        "piano, Arrangement for Piano a Girl at Piano, a Blue Shadow o 1950.[[cite:o0212a-warwick]] Lle bynnag y maent yn hongian, "
        "maent yn cario rhywbeth o’r capel, y côr a cherddoriaeth yr aelwyd yn Nyfnant lle dechreuodd ei hanes.",
    ],
)
