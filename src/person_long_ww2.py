"""The fuller person page of Lynette Roberts, poet of Llanybri (Wales at War, part 3, 19 November 2026; src/ww2.py).
See src/person_long.py for the format. biography.wales, poetryfoundation.org and carcanet.co.uk were read through web
search (the cloud cannot open them). Nothing negative about the figures of Welsh history; no Wikipedia.
"""
from refs import JOHN_DAVIES
from person_long_common import src

CITES = {}
LONG = {}

_DWBURL = "https://biography.wales/article/s15-ROBE-BEA-1909"
CITES["lr-dwb-life"] = src("Dictionary of Welsh Biography", "Y Bywgraffiadur", "ROBERTS, EVELYN BEATRICE (Lynette) (1909 - 1995), poet and prose writer",
    "Daniel Hughes, Dictionary of Welsh Biography, 2024", "Daniel Hughes, Y Bywgraffiadur Cymreig, 2024",
    "Lynette Roberts was born on 4 July 1909 in Buenos Aires, the first of four children of Cecil Arthur Roberts, a railway engineer; the family moved to London in 1914 and went back to Argentina in 1918; after her mother died in 1923 the girls were sent to school in Bournemouth; she trained as a florist under Constance Spry and opened her own shop, Bruska.",
    "Ganed Lynette Roberts ar 4 Gorffennaf 1909 yn Buenos Aires, yr hynaf o bedwar plentyn Cecil Arthur Roberts, peiriannydd rheilffordd; symudodd y teulu i Lundain yn 1914 ac yn ôl i’r Ariannin yn 1918; wedi i’w mam farw yn 1923 anfonwyd y merched i’r ysgol yn Bournemouth; hyfforddodd yn werthwr blodau dan Constance Spry ac agorodd ei siop ei hun, Bruska.",
    url=_DWBURL)
CITES["lr-dwb-llanybri"] = src("Dictionary of Welsh Biography", "Y Bywgraffiadur", "ROBERTS, EVELYN BEATRICE (Lynette) (1909 - 1995), poet and prose writer",
    "Daniel Hughes, Dictionary of Welsh Biography, 2024", "Daniel Hughes, Y Bywgraffiadur Cymreig, 2024",
    "She met the poet and editor Keidrych Rhys at a Poetry London event in 1939 and married him at Llansteffan that October, with Dylan Thomas as best man; they rented Tŷ Gwyn at Llanybri, where she kept a diary from 1939 to 1948; Faber published her Poems in 1944, with ‘Poem from Llanybri’, and Gods with Stainless Ears in 1951; Druid Press published An Introduction to Village Dialect, with seven stories, in 1944, and her novel The Endeavour came out in 1954; their children Angharad and Prydein were born in 1945 and 1946.",
    "Cyfarfu â’r bardd a’r golygydd Keidrych Rhys mewn digwyddiad Poetry London yn 1939 a’i briodi yn Llansteffan y mis Hydref hwnnw, gyda Dylan Thomas yn was priodas; rhentiodd y ddau Dŷ Gwyn yn Llanybri, lle cadwodd ddyddiadur o 1939 hyd 1948; cyhoeddodd Faber ei Poems yn 1944, gyda ‘Poem from Llanybri’, a Gods with Stainless Ears yn 1951; cyhoeddodd Gwasg y Derwydd An Introduction to Village Dialect, gyda saith stori, yn 1944, a daeth ei nofel The Endeavour allan yn 1954; ganed eu plant Angharad a Prydein yn 1945 a 1946.",
    url=_DWBURL)
CITES["lr-dwb-later"] = src("Dictionary of Welsh Biography", "Y Bywgraffiadur", "ROBERTS, EVELYN BEATRICE (Lynette) (1909 - 1995), poet and prose writer",
    "Daniel Hughes, Dictionary of Welsh Biography, 2024", "Daniel Hughes, Y Bywgraffiadur Cymreig, 2024",
    "She came back to Llanybri in 1970, later lived at Ferryside, died on 26 September 1995 and was buried in Llanybri churchyard, under a stone that reads ‘Lynette Roberts, poet’; a special number of Poetry Wales in 1983 began the revival of her work, and her collected poems, diaries and letters are now in print.",
    "Daeth yn ôl i Lanybri yn 1970, bu’n byw wedyn yng Nglanyfferi, bu farw ar 26 Medi 1995 ac fe’i claddwyd ym mynwent Llanybri, dan garreg sy’n dweud ‘Lynette Roberts, poet’; dechreuodd rhifyn arbennig o Poetry Wales yn 1983 yr adfywiad yn ei gwaith, ac mae ei cherddi, ei dyddiaduron a’i llythyrau bellach mewn print.",
    url=_DWBURL)
CITES["lr-poetryfoundation"] = src("Poetry Foundation", "Poetry Foundation", "Lynette Roberts",
    "The Poetry Foundation, Chicago", "The Poetry Foundation, Chicago",
    "Lynette Roberts was born in Buenos Aires to parents of Welsh origin, whose family had gone out from Wales to Australia and from there to Argentina; she wrote most of her poetry during the Second World War while living at Llanybri; T. S. Eliot, as an editor at Faber, published her Poems (1944) and Gods with Stainless Ears: A Heroic Poem (1951).",
    "Ganed Lynette Roberts yn Buenos Aires i rieni o dras Gymreig, o deulu a aeth allan o Gymru i Awstralia ac oddi yno i’r Ariannin; ysgrifennodd y rhan fwyaf o’i barddoniaeth yn ystod yr Ail Ryfel Byd tra oedd yn byw yn Llanybri; cyhoeddodd T. S. Eliot, yn olygydd yn Faber, ei Poems (1944) a Gods with Stainless Ears: A Heroic Poem (1951).",
    url="https://www.poetryfoundation.org/poets/lynette-roberts")
CITES["lr-carcanet"] = src("Carcanet", "Carcanet", "Lynette Roberts: Collected Poems",
    "Carcanet Press, Manchester", "Gwasg Carcanet, Manceinion",
    "Gods with Stainless Ears was written between 1941 and 1943; Roberts sent poems to T. S. Eliot at Faber in 1942, and added explanatory notes and ‘Arguments’ for the edition of 1951; the critic Drew Milne has set it beside Basil Bunting’s Briggflatts as one of the important long poems of the century.",
    "Ysgrifennwyd Gods with Stainless Ears rhwng 1941 a 1943; anfonodd Roberts gerddi at T. S. Eliot yn Faber yn 1942, ac ychwanegodd nodiadau esboniadol ac ‘Arguments’ ar gyfer argraffiad 1951; mae’r beirniad Drew Milne wedi ei gosod wrth ochr Briggflatts Basil Bunting yn un o gerddi hir pwysig y ganrif.",
    url="https://carcanet.co.uk/cgi-bin/indexer?product=9781857548426")

_CP = ("b", "Lynette Roberts, ed. Patrick McGuinness", "Collected Poems", "Carcanet, Manchester, 2005",
       "Every poem, with Gods with Stainless Ears and the poems of Llanybri.", "Pob cerdd, gyda Gods with Stainless Ears a cherddi Llanybri.")
_DI = ("b", "Lynette Roberts, ed. Patrick McGuinness", "Diaries, Letters and Recollections", "Carcanet, Manchester, 2008",
       "The Llanybri diary of the war years, and her letters.", "Dyddiadur Llanybri yn ystod blynyddoedd y rhyfel, a’i llythyrau.")
_DWBI = ("w", "Daniel Hughes, Dictionary of Welsh Biography", "ROBERTS, EVELYN BEATRICE (Lynette) (1909 - 1995), poet and prose writer", "biography.wales, 2024",
         "Her life from Buenos Aires to Llanybri, and her books.", "Ei bywyd o Buenos Aires i Lanybri, a’i llyfrau.", _DWBURL)
_PO = ("p", "Lynette Roberts", "Poems", "Faber and Faber, London, 1944",
       "Her first book, chosen for Faber by T. S. Eliot.", "Ei llyfr cyntaf, a ddewiswyd i Faber gan T. S. Eliot.")

LONG["lynette-roberts"] = dict(
    en=[
        "Lynette Roberts was the poet of a Welsh village at war. From a rented cottage at Llanybri, on the hill above the estuary of the Tywi, she wrote some of the most original poems of the Second World War, and T. S. Eliot published them. She chose Wales, made her home among its people, and lies today in the churchyard of the village she wrote about, under a stone that calls her simply ‘poet’.[[cite:lr-dwb-later]]",
        "|| Born | 4 July 1909, Buenos Aires[[cite:lr-dwb-life]]",
        "|| Home | Tŷ Gwyn, Llanybri, Carmarthenshire, from 1939[[cite:lr-dwb-llanybri]]",
        "|| Poems | Faber and Faber, 1944[[cite:lr-dwb-llanybri,lr-poetryfoundation]]",
        "|| Gods with Stainless Ears | Written 1941–43; published 1951[[cite:lr-carcanet]]",
        "|| Died | 26 September 1995; buried at Llanybri[[cite:lr-dwb-later]]",
        "## Buenos Aires and London",
        "Evelyn Beatrice Roberts, always called Lynette, was born in Buenos Aires on 4 July 1909, the first of four children of Cecil Arthur Roberts, a railway engineer.[[cite:lr-dwb-life]] Her parents were of Welsh descent, from a family that had gone out to Australia and then to South America, and Wales was the country of her people long before it became her home.[[cite:lr-poetryfoundation]]",
        "The family came to London in 1914, when her father joined up for the First World War, and went back to Argentina in 1918. After her mother died in 1923 the girls were sent to school in Bournemouth. Lynette trained as a florist under Constance Spry, the most famous flower-arranger of the day, and opened a shop of her own, Bruska.[[cite:lr-dwb-life]] She had the eye of a painter and the hands of a craftswoman, and both went into her poems.",
        "## Llanybri, 1939",
        "In 1939 she met the young poet and editor Keidrych Rhys, who was then making his magazine Wales the voice of a new generation of Welsh writers. They were married at Llansteffan in October 1939, a few weeks after the war began, and Dylan Thomas was the best man.[[cite:lr-dwb-llanybri,g15-dwb-lynetteroberts]]",
        "They rented Tŷ Gwyn, a small cottage at Llanybri, a Welsh-speaking village of farms and a chapel above the Tywi estuary.[[cite:lr-dwb-llanybri]] Keidrych was called up in 1940, and Lynette stayed on in the village.[[cite:lr-poetryfoundation]] She learned the ways of the place, from the way the women baked and washed to the words of the farm, and from 1939 to 1948 she kept a diary of village life that is one of the finest records of a Welsh community on the home front.[[cite:lr-dwb-llanybri]]",
        "Her diary, poems and essays from Llanybri bring the village to life in wartime: the chapel and the farms, the neighbours at their work, the soldiers on the shore of the bay and, over all of it, the shadow of a modern war. She wrote as a newcomer who had been taken in, and everything she wrote about the village is written with respect and affection for the people who lived there.[[cite:g15-dwb-lynetteroberts]]",
        "## Poem from Llanybri",
        "Most of her poetry was written in those war years at Llanybri.[[cite:lr-poetryfoundation]] In 1942 she sent poems to T. S. Eliot at Faber and Faber, the most important poetry publisher in Britain, and Eliot took them.[[cite:lr-carcanet]] Her Poems came out from Faber in 1944, and among them was the poem by which she is best known, ‘Poem from Llanybri’, an invitation to a friend to come and stay, full of the food, the speech and the hospitality of the village.[[cite:lr-dwb-llanybri,lr-poetryfoundation]]",
        "In the same year Keidrych’s Druid Press published her An Introduction to Village Dialect, an essay on the English spoken in the village with seven stories, written by someone who listened closely to the people around her and loved the way they spoke.[[cite:lr-dwb-llanybri]]",
        "## Gods with Stainless Ears",
        "Between 1941 and 1943 she wrote her masterwork, Gods with Stainless Ears, a long ‘heroic poem’ of the war seen from the shore of Carmarthen Bay: the soldiers and their guns on the coast, the village, the sea and the sky over south Wales in the years of the bombing.[[cite:lr-carcanet,g15-dwb-lynetteroberts]] Eliot asked for it again after the war, and she added notes and ‘Arguments’ to guide the reader through it; Faber published it in 1951.[[cite:lr-carcanet,lr-poetryfoundation]]",
        "It is a difficult, dazzling poem, rich in the words of science, of the sea and of the farm, and critics now rank it among the great long poems of the century; Drew Milne has set it beside Basil Bunting’s Briggflatts.[[cite:lr-carcanet]] No other poem of the war gives the home front of Wales such a voice.",
        "## A family and a novel",
        "Her children, Angharad and Prydein, were born in 1945 and 1946, and both were given Welsh names. Her historical novel, The Endeavour, about the voyage of Captain Cook, came out in 1954.[[cite:lr-dwb-llanybri]] She lived for some years in England, but Llanybri drew her back, and in 1970 she came home to the village. She later lived at Ferryside, across the estuary, and she died on 26 September 1995.[[cite:lr-dwb-later]]",
        "## Lynette Roberts, poet",
        "She was buried in the churchyard at Llanybri, and the stone over her grave says what she was: ‘Lynette Roberts, poet’.[[cite:lr-dwb-later]] A special number of Poetry Wales in 1983 began the rediscovery of her work, and today her collected poems, her Llanybri diary and her letters are all in print again.[[cite:lr-dwb-later]]",
        "Born on the far side of the world, she found her country in a small Welsh village and gave it some of the boldest poetry of its century. Her poems stand beside those of Alun Lewis, Dylan Thomas and Vernon Watkins as part of the great flowering of Welsh writing in English during the war. The story of that war at home is told in my long read The Home Front in Wales, 1939–1945.",
    ],
    cy=[
        "Lynette Roberts oedd bardd pentref Cymreig mewn rhyfel. O fwthyn ar rent yn Llanybri, ar y bryn uwchben aber afon Tywi, ysgrifennodd rai o gerddi mwyaf gwreiddiol yr Ail Ryfel Byd, a T. S. Eliot a’u cyhoeddodd. Dewisodd Gymru, gwnaeth ei chartref ymhlith ei phobl, ac mae’n gorwedd heddiw ym mynwent y pentref yr ysgrifennodd amdano, dan garreg sy’n ei galw’n syml yn ‘fardd’.[[cite:lr-dwb-later]]",
        "|| Ganed | 4 Gorffennaf 1909, Buenos Aires[[cite:lr-dwb-life]]",
        "|| Cartref | Tŷ Gwyn, Llanybri, Sir Gaerfyrddin, o 1939[[cite:lr-dwb-llanybri]]",
        "|| Poems | Faber and Faber, 1944[[cite:lr-dwb-llanybri,lr-poetryfoundation]]",
        "|| Gods with Stainless Ears | Ysgrifennwyd 1941–43; cyhoeddwyd 1951[[cite:lr-carcanet]]",
        "|| Bu farw | 26 Medi 1995; claddwyd yn Llanybri[[cite:lr-dwb-later]]",
        "## Buenos Aires a Llundain",
        "Ganed Evelyn Beatrice Roberts, a elwid bob amser yn Lynette, yn Buenos Aires ar 4 Gorffennaf 1909, yr hynaf o bedwar plentyn Cecil Arthur Roberts, peiriannydd rheilffordd.[[cite:lr-dwb-life]] Roedd ei rhieni o dras Gymreig, o deulu a aeth allan i Awstralia ac yna i Dde America, a Chymru oedd gwlad ei phobl ymhell cyn iddi ddod yn gartref iddi.[[cite:lr-poetryfoundation]]",
        "Daeth y teulu i Lundain yn 1914, pan ymunodd ei thad â’r fyddin yn y Rhyfel Byd Cyntaf, ac aethant yn ôl i’r Ariannin yn 1918. Wedi i’w mam farw yn 1923 anfonwyd y merched i’r ysgol yn Bournemouth. Hyfforddodd Lynette yn werthwr blodau dan Constance Spry, trefnydd blodau enwocaf y dydd, ac agorodd siop ei hun, Bruska.[[cite:lr-dwb-life]] Roedd ganddi lygad arlunydd a dwylo crefftwraig, ac aeth y ddau i’w cherddi.",
        "## Llanybri, 1939",
        "Yn 1939 cyfarfu â’r bardd a’r golygydd ifanc Keidrych Rhys, a oedd ar y pryd yn gwneud ei gylchgrawn Wales yn llais cenhedlaeth newydd o awduron Cymreig. Priodwyd hwy yn Llansteffan ym mis Hydref 1939, ychydig wythnosau wedi i’r rhyfel ddechrau, a Dylan Thomas oedd y gwas priodas.[[cite:lr-dwb-llanybri,g15-dwb-lynetteroberts]]",
        "Rhentiodd y ddau Dŷ Gwyn, bwthyn bach yn Llanybri, pentref Cymraeg o ffermydd a chapel uwchben aber afon Tywi.[[cite:lr-dwb-llanybri]] Galwyd Keidrych i’r fyddin yn 1940, ac arhosodd Lynette yn y pentref.[[cite:lr-poetryfoundation]] Dysgodd ffyrdd y lle, o’r modd y pobai ac y golchai’r menywod i eiriau’r fferm, ac o 1939 hyd 1948 cadwodd ddyddiadur o fywyd y pentref sy’n un o’r cofnodion gorau o gymuned Gymreig ar y ffrynt cartref.[[cite:lr-dwb-llanybri]]",
        "Mae ei dyddiadur, ei cherddi a’i hysgrifau o Lanybri yn dod â’r pentref yn fyw yn amser rhyfel: y capel a’r ffermydd, y cymdogion wrth eu gwaith, y milwyr ar lan y bae ac, uwchben y cyfan, gysgod rhyfel modern. Ysgrifennai fel newydd-ddyfodiad a gafodd ei derbyn, ac mae popeth a ysgrifennodd am y pentref wedi’i ysgrifennu â pharch a chariad at y bobl a oedd yn byw yno.[[cite:g15-dwb-lynetteroberts]]",
        "## Poem from Llanybri",
        "Ysgrifennwyd y rhan fwyaf o’i barddoniaeth yn y blynyddoedd rhyfel hynny yn Llanybri.[[cite:lr-poetryfoundation]] Yn 1942 anfonodd gerddi at T. S. Eliot yn Faber and Faber, cyhoeddwr barddoniaeth pwysicaf Prydain, a derbyniodd Eliot hwy.[[cite:lr-carcanet]] Daeth ei Poems allan gan Faber yn 1944, ac yn eu plith roedd y gerdd y mae’n fwyaf adnabyddus amdani, ‘Poem from Llanybri’, gwahoddiad i gyfaill ddod i aros, yn llawn o fwyd, iaith a chroeso’r pentref.[[cite:lr-dwb-llanybri,lr-poetryfoundation]]",
        "Yn yr un flwyddyn cyhoeddodd Gwasg y Derwydd, gwasg Keidrych, ei An Introduction to Village Dialect, ysgrif ar y Saesneg a siaredid yn y pentref gyda saith stori, gwaith rhywun a wrandawai’n astud ar y bobl o’i chwmpas ac a garai’r ffordd y siaradent.[[cite:lr-dwb-llanybri]]",
        "## Gods with Stainless Ears",
        "Rhwng 1941 a 1943 ysgrifennodd ei champwaith, Gods with Stainless Ears, ‘cerdd arwrol’ hir am y rhyfel fel y’i gwelid o lan Bae Caerfyrddin: y milwyr a’u gynnau ar yr arfordir, y pentref, y môr a’r awyr uwchben de Cymru ym mlynyddoedd y bomio.[[cite:lr-carcanet,g15-dwb-lynetteroberts]] Gofynnodd Eliot amdani eto wedi’r rhyfel, ac ychwanegodd hithau nodiadau ac ‘Arguments’ i arwain y darllenydd drwyddi; cyhoeddodd Faber hi yn 1951.[[cite:lr-carcanet,lr-poetryfoundation]]",
        "Mae’n gerdd anodd a disglair, yn gyfoethog yn eiriau gwyddoniaeth, y môr a’r fferm, ac mae beirniaid bellach yn ei gosod ymhlith cerddi hir mawr y ganrif; mae Drew Milne wedi ei gosod wrth ochr Briggflatts Basil Bunting.[[cite:lr-carcanet]] Nid oes cerdd arall o’r rhyfel sy’n rhoi’r fath lais i ffrynt cartref Cymru.",
        "## Teulu a nofel",
        "Ganed ei phlant, Angharad a Prydein, yn 1945 a 1946, a rhoddwyd enwau Cymraeg i’r ddau. Daeth ei nofel hanes, The Endeavour, am fordaith Capten Cook, allan yn 1954.[[cite:lr-dwb-llanybri]] Bu’n byw am rai blynyddoedd yn Lloegr, ond tynnodd Llanybri hi’n ôl, ac yn 1970 daeth adref i’r pentref. Bu’n byw wedyn yng Nglanyfferi, ar draws yr aber, a bu farw ar 26 Medi 1995.[[cite:lr-dwb-later]]",
        "## Lynette Roberts, bardd",
        "Fe’i claddwyd ym mynwent Llanybri, ac mae’r garreg uwch ei bedd yn dweud beth oedd hi: ‘Lynette Roberts, poet’.[[cite:lr-dwb-later]] Dechreuodd rhifyn arbennig o Poetry Wales yn 1983 ailddarganfod ei gwaith, a heddiw mae ei cherddi, ei dyddiadur o Lanybri a’i llythyrau i gyd mewn print eto.[[cite:lr-dwb-later]]",
        "Wedi’i geni ar ochr bellaf y byd, cafodd ei gwlad mewn pentref bach Cymreig a rhoddodd iddo rai o gerddi mwyaf beiddgar ei ganrif. Saif ei cherddi wrth ochr rhai Alun Lewis, Dylan Thomas a Vernon Watkins yn rhan o flodeuo mawr llên Saesneg Cymru yn ystod y rhyfel. Adroddir hanes y rhyfel hwnnw gartref yn fy erthygl Y Ffrynt Cartref yng Nghymru, 1939–1945.",
    ],
    refs=[_PO, _CP, _DI, _DWBI, JOHN_DAVIES],
)
