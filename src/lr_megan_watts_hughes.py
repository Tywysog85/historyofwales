"""Megan Watts Hughes of Dowlais, the singer who made her voice draw pictures: a long read (story-megan-watts-hughes.html,
/en/long-reads/megan-watts-hughes, /cy/erthyglau/megan-watts-hughes-lluniau-llais). For 12 February, her birthday.

Read for this page (no Wikipedia): Dictionary of Welsh Biography on her, Joseph Parry and Mary Davies; T. R. Roberts, Eminent Welshmen (1908);
her own article in the Century Magazine, 1891 (reprinted by the Net Advance of Physics, MIT); Rob Mullender-Ross, Public Domain Review, 2019;
J. Marine, draft article, University of Virginia, 2025 (cites the student records of the Royal Academy of Music); the Royal Society's programme
of 6 June 1888; Union Chapel archive; Mrs Russell Barrington, Life of Leighton, vol. 2 (1906); Islington Council's Barnsbury trail; Besant and Leadbeater.
Refused, so left alone: Art UK, Glynn Vivian, CRiSAP, Welsh Newspapers Online, hymnary.org, the Spectator archive, Disability Arts Cymru.
Sources differ: born 1842 (Dictionary of Welsh Biography) or 1847 (Roberts, Union Chapel, Marine); the day, 12 February, is agreed by the
Dictionary and Marine. Married 1871 (Dictionary) or 1872 (Union Chapel). The page gives both years of birth, and 1871.
"""
from lrkit import PD, CC0, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("mw-")
_DWB = "https://biography.wales/article/s-HUGH-WAT-1842"
_ROB = "https://archive.org/details/b31360269"
_CEN = "https://web.mit.edu/~redingtn/OldFiles/www/netadv/SP20140310.html"
_PDR = "https://publicdomainreview.org/essay/picturing-a-voice-margaret-watts-hughes-and-the-eidophone"
_MAR = "https://ihgc.as.virginia.edu/sites/uva-as-ihgc/files/2025-09/JMarine_Photos%20of%20Tone%20Mo%20Co.pdf"
_RS = "https://catalogues.royalsociety.org/CalmView/Record.aspx?src=CalmView.Catalog&id=PC%2f3%2f1%2f30"
_UC = "https://archive.unionchapel.org.uk/megan-margaret-watts-hughes-the-woman-who-saw-her-voice-and-attempted-to-wrangle-our-sunday-school"
_LEI = "https://archive.org/details/lifelettersworko02barr"
_ISL = "https://www.islington.gov.uk/-/media/sharepoint-lists/public-records/leisureandculture/information/factsheets/20192020/20191116barnsburylocalhistorytrail.pdf"
_JP = "https://biography.wales/article/s-PARR-JOS-1841"
_MD = "https://biography.wales/article/s-DAVI-MAR-1855"
_TF = "https://www.gutenberg.org/ebooks/16269"

FIGS = {
    "watts-cyfarthfa": fig("MerthyrTydfilCyfarthfaCastleFrontView.jpg", "Keith Willoughby", CC0,
        "Cyfarthfa Castle, Merthyr Tydfil. The museum in the castle keeps the glass plates that Megan Watts Hughes made with her voice",
        "Castell Cyfarthfa, Merthyr Tudful. Yn yr amgueddfa yn y castell y cedwir y platiau gwydr a wnaeth Megan Watts Hughes â’i llais", 1280, 776),
    "watts-dowlais": fig("George Childs Dowlais Ironworks 1840.jpg", "George Childs", PD,
        "The Dowlais Ironworks in 1840, painted by George Childs. Megan Watts was born in Dowlais in the same decade",
        "Gwaith Haearn Dowlais yn 1840, wedi’i baentio gan George Childs. Yn Nowlais y ganed Megan Watts yn yr un degawd", 1070, 732),
    "watts-parry": fig("Joseph Parry.jpg", "From Frederic Griffith, Notable Welsh Musicians, 1896", PD,
        "Joseph Parry of Merthyr, in Notable Welsh Musicians, 1896. Megan Watts Hughes sang with him on a tour of north Wales",
        "Joseph Parry o Ferthyr, yn Notable Welsh Musicians, 1896. Bu Megan Watts Hughes yn canu gydag ef ar daith drwy’r gogledd", 780, 1000),
}

CITES = dict([
    _src("dwb", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "HUGHES, MEGAN WATTS (1842–1907), vocalist", "Robert David Griffith, Dictionary of Welsh Biography, 1959", "Robert David Griffith, Y Bywgraffiadur Cymreig",
         "Her birth at Dowlais, her teachers, the concerts, the home for boys, the hymn tunes and the funeral.", "Ei geni yn Nowlais, ei hathrawon, y cyngherddau, y cartref i fechgyn, yr emyn-donau a’r angladd.", _DWB),
    _src("rob", "T. R. Roberts, 1908", "T. R. Roberts, 1908", "Eminent Welshmen: a short biographical dictionary, p. 547", "T. R. Roberts, Cardiff and Merthyr Tydfil, 1908", "T. R. Roberts, Caerdydd a Merthyr Tudful, 1908",
         "Written the year after she died: her parents from Fishguard, her voice, her tunes and her work for the poor.", "Ysgrifennwyd y flwyddyn ar ôl ei marw: ei rhieni o Abergwaun, ei llais, ei thonau a’i gwaith dros y tlodion.", _ROB),
    _src("cen", "Megan Watts Hughes, 1891", "Megan Watts Hughes, 1891", "Visible Sound: Voice-Figures", "Margaret Watts Hughes, Century Magazine 42 (1891), pp. 37–40, reprinted in The Net Advance of Physics", "Margaret Watts Hughes, Century Magazine 42 (1891), tt. 37–40, ailargraffwyd yn The Net Advance of Physics",
         "Her own account of the eidophone and of the flowers, ferns and trees that it made.", "Ei hadroddiad ei hun am yr eidoffon a’r blodau, y rhedyn a’r coed a wnâi.", _CEN),
    _src("pdr", "The Public Domain Review, 2019", "The Public Domain Review, 2019", "Picturing a Voice: Margaret Watts Hughes and the Eidophone", "Rob Mullender-Ross, The Public Domain Review, 27 November 2019", "Rob Mullender-Ross, The Public Domain Review, 27 Tachwedd 2019",
         "The plates at Cyfarthfa Castle, the visits of the Pall Mall Gazette and Emilie Barrington, and Bethania chapel.", "Y platiau yng Nghastell Cyfarthfa, ymweliadau’r Pall Mall Gazette ac Emilie Barrington, a chapel Bethania.", _PDR),
    _src("mar", "J. Marine, 2025", "J. Marine, 2025", "Photographs of Tone: Margaret Watts-Hughes’s Voice Figures", "J. Marine, Institute of the Humanities and Global Cultures, University of Virginia, 2025", "J. Marine, Institute of the Humanities and Global Cultures, Prifysgol Virginia, 2025",
         "The records of the Royal Academy of Music, what Jenny Lind said, the exhibitions of 1888 and 1889 and the newspapers.", "Cofnodion yr Academi Gerdd Frenhinol, geiriau Jenny Lind, arddangosfeydd 1888 a 1889 a’r papurau newydd.", _MAR),
    _src("rs", "The Royal Society, 6 June 1888", "Y Gymdeithas Frenhinol, 6 Mehefin 1888", "Programme for a Royal Society conversazione (PC/3/1/30)", "The Royal Society, catalogue of archives", "Y Gymdeithas Frenhinol, catalog yr archifau",
         "The list of everything on show that evening, with the voice figures as number 24.", "Rhestr o bopeth a ddangoswyd y noson honno, a’r lluniau llais yn rhif 24.", _RS),
    _src("uc", "Union Chapel archive", "Archif Union Chapel", "The woman who saw her voice and attempted to wrangle our Sunday School", "Union Chapel Archive, Islington", "Archif Union Chapel, Islington",
         "Her husband the deacon, her singing lessons and the home in Barnsbury Square.", "Ei gŵr y diacon, ei gwersi canu a’r cartref yn Barnsbury Square.", _UC),
    _src("lei", "Life of Leighton, 1906", "Life of Leighton, 1906", "The Life, Letters and Work of Frederic Leighton, vol. 2, pp. 217, 332–3", "Mrs Russell Barrington, London, 1906", "Mrs Russell Barrington, Llundain, 1906",
         "Her own note on singing Orfeo at Eton, and Leighton’s cheque in the last week of his life.", "Ei nodyn ei hun am ganu Orfeo yn Eton, a siec Leighton yn wythnos olaf ei fywyd.", _LEI),
    _src("isl", "Islington Council", "Cyngor Islington", "Barnsbury local history trail", "Islington Local History Centre", "Islington Local History Centre",
         "Mountford House in Barnsbury Square, a home for destitute boys from 1896.", "Mountford House yn Barnsbury Square, cartref i fechgyn anghenus o 1896.", _ISL),
    _src("jp", "Dictionary of Welsh Biography, Joseph Parry", "Y Bywgraffiadur, Joseph Parry", "PARRY, JOSEPH (1841–1903), musician", "Gwilym Prichard Ambrose, Dictionary of Welsh Biography, 1959", "Gwilym Prichard Ambrose, Y Bywgraffiadur Cymreig",
         "From the pit and the ironworks to the Royal Academy of Music.", "O’r pwll a’r gwaith haearn i’r Academi Gerdd Frenhinol.", _JP),
    _src("md", "Dictionary of Welsh Biography, Mary Davies", "Y Bywgraffiadur, Mary Davies", "DAVIES, MARY (1855–1930), singer", "Robert David Griffith, Dictionary of Welsh Biography, 1959", "Robert David Griffith, Y Bywgraffiadur Cymreig",
         "The pupil who became one of the best-known singers in Britain.", "Y disgybl a ddaeth yn un o gantorion enwocaf Prydain.", _MD),
    _src("tf", "Thought-Forms", "Thought-Forms", "Thought-Forms", "Annie Besant and C. W. Leadbeater, London, 1905", "Annie Besant a C. W. Leadbeater, Llundain, 1905",
         "Her work ‘should be in the hands of every student’.", "Dylai ei gwaith fod yn nwylo pob myfyriwr, meddent.", _TF),
])

TITLE = "Megan Watts Hughes, the Dowlais Singer Who Drew with Her Voice"
TITLE_CY = "Megan Watts Hughes, y Gantores a Dynnai Luniau â’i Llais"

P_EN = _own([
    "On the evening of 6 June 1888 the Royal Society of London opened its rooms at Burlington House to show off the wonders of the age. There was an electric eel. There were live ants in nests of glass. There was a bar of Welsh gold from Gwynfynydd, near Dolgellau, and a telephone that brought The Pirates of Penzance down the wire from the Savoy Theatre.[[rs]]",
    "Number 24 on the list was the work of a singer from Dowlais. It was a set of pictures, and she had made them with her voice.[[rs]] Her name was Megan Watts Hughes, and she was one of the first women ever to show work of her own at the Royal Society.[[cen,mar]]",
    "She sang into a tube, and flowers grew at the other end. They were daisies and marigolds and pansies in wet colour, and there were ferns and trees and serpents as well.[[cen]] Some of them are in Merthyr Tydfil today, on glass, in Cyfarthfa Castle.[[pdr]]",
    "!! watts-cyfarthfa",
    "|| Born | Dowlais, 12 February 1842 (Dictionary of Welsh Biography); 1847 in the dictionary of 1908",
    "|| Parents | Henry and Mary Watts, from Fishguard in Pembrokeshire",
    "|| Trained | The Royal Academy of Music, London, from 1864",
    "|| Invention | The eidophone, 1885",
    "|| Best-known hymn tune | Wilton Square",
    "|| Books | Voice Figures, 1891, and The Eidophone Voice Figures, 1904",
    "|| Died | London, 29 October 1907",
    "## The Girl from Dowlais",
    "Henry and Mary Watts came from Fishguard, on the Pembrokeshire coast, and like thousands of others they went east to the ironworks.[[rob,dwb]] In 1845 Dowlais had eighteen blast furnaces and more than seven thousand workers.[[cite:g09-graces-dowlaisco,cadw-dowlais]] Henry Watts did not make his name in the iron. He became superintendent of the Dowlais cemetery.[[dwb]]",
    "It was a hard town to be a child in. In the summer of 1849 the cholera killed nearly fifteen hundred people in Merthyr and Dowlais. A reporter who went there wrote that the streets were ‘black with funerals’, and that they rang all day with hymns.[[cite:bk-merthyr-and-dowlais-1849-l7]]",
    "!! watts-dowlais",
    "The family was a musical one.[[rob]] Megan thought of one place there as her second home, and that was Bethania, the chapel of the Welsh Independents in Dowlais.[[pdr]] Six hundred people went to its Sunday school.[[cite:bk-merthyr-and-dowlais-1849-l8]] She sang in school and she sang in chapel, and before long she was singing on the concert platforms of Merthyr and Aberdare.[[mar,dwb]]",
    "People wanted to know how far a voice like that could go. A committee was formed in the district to raise the money to train her, and after the music festival of Gwent and Morgannwg in 1863 there was enough to begin. She had lessons with Miss Sarah Ada Gedrych in Cardiff, and with Mr Mills, the organist of Llandaff Cathedral.[[dwb]]",
    "Then, in 1864, she went to London, to the Royal Academy of Music.[[dwb,mar]] She won the King’s Scholarship there, and money raised by the people at home helped to pay the rest.[[mar]]",
    "## Two Sisters in the Art",
    "Her teacher at the Academy was Manuel Garcia.[[dwb]] He was a famous singing master, and he was an inventor too. He had made the laryngoscope, an instrument for looking down the throat, so that he could train his singers better.[[mar]] So the girl from Dowlais was taught by a man who wanted to look at the voice as well as hear it.[[dwb,mar]]",
    "She was not strong. Illness broke into her studies, and she never finished the course.[[dwb]] She left in 1866, went back in 1867, and left for good in 1868.[[mar]] It did not stop her. The dictionary of eminent Welshmen that came out just after her death says that she was held to be one of the best sopranos of the day, and writes of ‘the penetrating sweetness of her voice’ and of its extraordinary effect on those who heard it.[[rob]]",
    "Jenny Lind was one of them. The Swedish Nightingale was one of the most famous singers in the world, and she and Megan sang duets together.[[dwb]] The Merthyr Express remembered what Lind had said of her. ‘Two sisters only have I in the art,’ she said, and she named them: Madame Schumann, and Mrs Megan Watts Hughes.[[mar]]",
    "She sang Orpheus twice in Gluck’s opera.[[dwb]] One of those performances was got up by the boys of Eton College, who had formed a society among themselves to get to know the music of the great masters. A niece of Charles Darwin sang Eurydice, and the painter Frederic Leighton was in the choruses. She met him often in the 1870s at musical evenings in St James’s, where, she said, he would sing the tenor parts of the old madrigals ‘very heartily’.[[lei]]",
    "## Wilton Square",
    "In 1871 she married Hugh Lloyd Hughes, an official of a bank in London.[[dwb,rob]] He was a deacon at Union Chapel in Islington.[[uc]] With the wedding she gave up the career of a public singer, though not the singing.[[rob]]",
    "She toured north Wales with Joseph Parry.[[dwb]] They had come up by the same road. Parry was born in Merthyr in 1841, went down the pit at nine and into the ironworks at twelve, and the people of Wales had paid for him too to go to the Royal Academy of Music.[[jp]]",
    "!! watts-parry",
    "-> person-joseph-parry.html | Joseph Parry of Merthyr, composer of Myfanwy",
    "She taught. One of her pupils was a London Welsh girl named Mary Davies, who became a star of the concert halls and later the president of the Welsh Folk Song Society.[[md]] Megan wrote about singing in chapel in Y Drysorfa, and about training the voices of children for the Cymmrodorion at the National Eisteddfod.[[rob,uc]]",
    "She wrote tunes as well. Abernant, Canonsbury and New Jewin are hers, and so is Wilton Square, the one that Welsh congregations kept.[[rob,dwb]] Her song Y Gwcw ar y Fedwen, the cuckoo on the birch tree, was sung for years.[[dwb]] A short time before she died she brought out a book on the art of singing.[[rob]]",
    "At Union Chapel she offered to teach the Sunday school to sing. A letter of February 1878 asks the deacons for a room to do it in. Until then she had been teaching the children of the neighbourhood in her own house. It was uphill work. A newspaper of about 1890 complained that a good many of the little boys did not sing at all.[[uc]]",
    "## The Boys",
    "She saw where those children went when the lesson was over. They went back to poverty, and she could not leave it at that.[[uc]] Soon after her marriage she had opened a home for boys who had nothing and nobody.[[dwb]] It became the great work of her life. She set up one thing after another for the poor of north London, and there was an orphanage of hers in Holloway Road.[[rob]]",
    "Later the home was at Mountford House in Barnsbury Square, a grand house of the 1830s on the site of an old moat. It was a home for destitute boys from 1896.[[uc,isl]]",
    "It lived on gifts, and her old friends helped. In January 1896 Lord Leighton, President of the Royal Academy, was in bed with a bad cough, and he had only days to live. Somebody wrote a letter down for him. ‘I see that you want a contribution for Mrs Watts Hughes’ Home for Boys,’ it says. ‘I therefore enclose a cheque.’ There was to be a lecture for the home on 29 January, and he took tickets for it. By the time it was given he had been dead for four days.[[lei]]",
    "## A Perfect Geometrical Figure",
    "In 1885 she wanted to measure something. How strong was a note? Nobody had made an instrument to tell her, so she made one.[[mar,cen]]",
    "It was very simple. She took a hollow vessel and stretched a sheet of soft rubber across its mouth, as tight as a drum. A tube led into it. She sang down the tube, and the rubber trembled. If she put sand or seeds on top, she could see how far her voice made them jump.[[cen,pdr]]",
    "One day in May 1885 the seeds did not jump off. She was singing, and she watched them. They did not scatter over the edge and across the table, as they always did when the note was loud. They drew together, and lay still, and they had ‘resolved themselves into a perfect geometrical figure’.[[pdr]]",
    "She called the instrument the eidophone, which is Greek for a picture and a sound.[[cen,mar]] The pictures she called voice figures.[[cen]]",
    "A German, Ernst Chladni, had made sand dance into patterns with a violin bow a hundred years before, and she knew about him and said so in her book.[[mar]] What she did next was all her own.",
    "## How to Sing a Daisy",
    "She tried milk on the rubber, and water, and coloured glycerine. If she sang too hard, the water leapt up in a shower of spray. She tried a paste of wet colour. One day, looking closely at the paste, she saw in the middle of each moving patch a tiny shape ‘like a forget-me-not flower’.[[cen]]",
    "After that she worked at the flowers, and she left instructions. Put a little wet colour in the middle of the disc. Sing one note, and hold it perfectly steady, not too loud. The colour gathers itself into a heap. Keep singing. The edges of the heap begin to tremble, and that is the moment to swell the note. ‘Suddenly all around the heap petals shoot out like those of a daisy.’ And if the petals come out crooked, sing the same note again and let it fade, and they will all go back into the heap and wait for the singer to try once more.[[cen]]",
    "The higher the note, the more petals there were. A daisy could have six, or it could have thirty. Some had two or three layers of petals, one over another, and now and then the middle of the flower rose up in steps with a cross on the top. With more water in the paste she got pansies, with their petals in threes.[[cen]] The Pall Mall Gazette came to see it in 1890. The colour crept together at her first note, the paper said, as promptly as soldiers in camp when they hear the bugle.[[pdr]]",
    "To keep a flower she laid a sheet of glass upon it.[[mar]] The most delicate ones sank a little as they dried, and she was sorry for that. ‘Great care and delicacy in singing are demanded,’ she wrote, and there could be no better training for a voice.[[cen]]",
    "Then she turned it all over. She painted a sheet of glass, took a small eidophone in her hand, and moved it across the wet glass while she sang into it. It left behind it a line for every tremble of the note, as fine as an engraving. She drew spirals like that, and serpents, and things like ferns and trees standing in a landscape.[[cen,pdr]] Every line in them was sung.",
    "She made discs of many sizes, one inch round and thirty-seven inches round, so that there should be one to suit every pair of lungs.[[pdr]]",
    "## The Windows at Islington",
    "London came to look. She showed the figures to the Musical Association and at the Royal Institution, and in June 1888 at the Royal Society.[[cen,rs]] The next year they were on show in the New Gallery with the work of the Arts and Crafts movement, and people pushed to get near them. One reviewer had no patience with it, and called it ‘pseudo-scientific trifling’.[[mar]]",
    "The writer Emilie Barrington went to the boys’ home itself, and in October 1889 she wrote to the Spectator about what she saw. There were no blinds or curtains across the lower panes of the windows. There were voice figures instead, ‘wonderful designs in colour; strange, beautiful things’. She thought of Alice in Wonderland, and of shells at the bottom of the sea.[[pdr]]",
    "So the boys who had come in off the streets of Islington lived with coloured windows, as if they were in a church, and the light came to them through a Dowlais woman’s voice.[[pdr]]",
    "## The Voice of God",
    "In 1891 she told the story in the Century Magazine of New York, and in a small book. A bigger one, The Eidophone Voice Figures, followed in 1904.[[mar,pdr]] She did not claim to be a scientist. She had worked ‘as a vocalist’, she said, with her own voice for her instrument, and others must work out the laws of it.[[cen]]",
    "But she had her own idea of what she had found, and it came out of Bethania. She would sing the flowers into shape indoors, and then step outside and see their likeness in the flowers and the trees. She hoped that she had come upon one more link in the great chain of a universe that, as the Bible says, ‘took its shape at the voice of God’.[[cen]]",
    "Others took it up in their own way. In their book Thought-Forms, Annie Besant and C. W. Leadbeater wrote that her work ‘should be in the hands of every student’.[[tf]] In the middle of the twentieth century a Swiss, Hans Jenny, found the same flowers over again by himself, and made a new subject out of them. He called it cymatics.[[cen]]",
    "## Thirty Boys",
    "Megan Watts Hughes died on 29 October 1907. They buried her in Abney Park cemetery in north London. Thirty boys from the home were there, and Mary Davies, her old pupil, gave the address.[[dwb]]",
    "One newspaper wrote of the voice figures as if they had been a lady’s hobby. Sedley Taylor, a Cambridge man who had made a sound-picture instrument of his own, would not have it. He wrote to defend her work in the science of sound.[[mar]]",
    "Then the plates went out of sight. For a long time they were thought to be lost.[[pdr]] They were at home. They are in the museum at Cyfarthfa Castle, in the town where the cemetery superintendent’s daughter made her name as a singer: blue spirals with the notes written beside them, a daisy, and great green sprays of leaves that never grew on any tree.[[pdr,mar]]",
    "No machine plays the plates back. They are for the eye. Dowlais raised the money to send a voice to London, and the voice made its way in concert halls, and in chapels, and in a house full of boys who had no home. In the end it came back to Merthyr on sheets of glass. Hold one of them to the light, and there is the note, every tremble of it, just as she sang it.[[pdr,cen,dwb]]",
])

P_CY = _own([
    "Gyda’r nos ar 6 Mehefin 1888 agorodd y Gymdeithas Frenhinol yn Llundain ei hystafelloedd yn Burlington House i ddangos rhyfeddodau’r oes. Roedd yno lysywen drydan. Roedd yno forgrug byw mewn nythod o wydr. Roedd yno far o aur Cymru o Wynfynydd, ger Dolgellau, a theleffon a ddôi â The Pirates of Penzance i lawr y wifren o Theatr y Savoy.[[rs]]",
    "Gwaith cantores o Ddowlais oedd rhif 24 ar y rhestr. Set o luniau oedd, ac roedd hi wedi’u gwneud â’i llais.[[rs]] Megan Watts Hughes oedd ei henw, ac roedd hi’n un o’r merched cyntaf erioed i ddangos ei gwaith ei hun yn y Gymdeithas Frenhinol.[[cen,mar]]",
    "Canai i mewn i diwb, a thyfai blodau yn y pen arall. Llygaid y dydd a gold Mair a thrilliwiau mewn lliw gwlyb oeddent, ac roedd rhedyn a choed a seirff yno hefyd.[[cen]] Mae rhai ohonynt ym Merthyr Tudful heddiw, ar wydr, yng Nghastell Cyfarthfa.[[pdr]]",
    "!! watts-cyfarthfa",
    "|| Ganed | Dowlais, 12 Chwefror 1842 (Y Bywgraffiadur Cymreig); 1847 yng ngeiriadur 1908",
    "|| Rhieni | Henry a Mary Watts, o Abergwaun yn Sir Benfro",
    "|| Hyfforddiant | Yr Academi Gerdd Frenhinol, Llundain, o 1864",
    "|| Dyfais | Yr eidoffon, 1885",
    "|| Emyn-dôn enwocaf | Wilton Square",
    "|| Llyfrau | Voice Figures, 1891, a The Eidophone Voice Figures, 1904",
    "|| Bu farw | Llundain, 29 Hydref 1907",
    "## Y Ferch o Ddowlais",
    "O Abergwaun, ar arfordir Sir Benfro, y dôi Henry a Mary Watts, ac fel miloedd o rai eraill aethant tua’r dwyrain at y gweithfeydd haearn.[[rob,dwb]] Yn 1845 roedd gan Ddowlais ddeunaw ffwrnais chwyth a mwy na saith mil o weithwyr.[[cite:g09-graces-dowlaisco,cadw-dowlais]] Nid yn yr haearn y gwnaeth Henry Watts ei enw. Daeth yn arolygwr mynwent Dowlais.[[dwb]]",
    "Tref galed i fod yn blentyn ynddi oedd hi. Yn haf 1849 lladdodd y colera bron bymtheg cant o bobl ym Merthyr a Dowlais. Ysgrifennodd gohebydd a aeth yno fod y strydoedd yn ddu gan angladdau, a’u bod yn atseinio drwy’r dydd ag emynau.[[cite:bk-merthyr-and-dowlais-1849-l7]]",
    "!! watts-dowlais",
    "Teulu cerddorol oeddent.[[rob]] Bethania, capel yr Annibynwyr Cymraeg yn Nowlais, oedd ail gartref Megan, yn ei golwg hi.[[pdr]] Âi chwe chant o bobl i’w ysgol Sul.[[cite:bk-merthyr-and-dowlais-1849-l8]] Canai yn yr ysgol a chanai yn y capel, a chyn hir roedd yn canu ar lwyfannau cyngerdd Merthyr ac Aberdâr.[[mar,dwb]]",
    "Roedd pobl am wybod pa mor bell y gallai llais felly fynd. Ffurfiwyd pwyllgor yn yr ardal i godi’r arian i’w hyfforddi, ac ar ôl gŵyl gerdd Gwent a Morgannwg yn 1863 roedd digon i ddechrau. Cafodd wersi gyda Miss Sarah Ada Gedrych yng Nghaerdydd, a chyda Mr Mills, organydd Eglwys Gadeiriol Llandaf.[[dwb]]",
    "Yna, yn 1864, aeth i Lundain, i’r Academi Gerdd Frenhinol.[[dwb,mar]] Enillodd Ysgoloriaeth y Brenin yno, a helpodd arian a godwyd gan y bobl gartref i dalu’r gweddill.[[mar]]",
    "## Dwy Chwaer yn y Gelfyddyd",
    "Manuel Garcia oedd ei hathro yn yr Academi.[[dwb]] Athro canu enwog oedd ef, a dyfeisiwr hefyd. Ef a wnaeth y laryngosgop, offeryn i edrych i lawr y gwddf, er mwyn hyfforddi ei gantorion yn well.[[mar]] Felly dysgwyd y ferch o Ddowlais gan ddyn a fynnai edrych ar y llais yn ogystal â’i glywed.[[dwb,mar]]",
    "Nid oedd yn gryf. Torrodd salwch ar draws ei hastudiaethau, ac ni orffennodd y cwrs.[[dwb]] Gadawodd yn 1866, aeth yn ôl yn 1867, a gadawodd am byth yn 1868.[[mar]] Ni rwystrodd hynny mohoni. Yn ôl y geiriadur o Gymry enwog a ddaeth allan yn fuan ar ôl ei marw, cyfrifid hi’n un o sopranos gorau’r dydd, ac mae’n sôn am felyster treiddgar ei llais ac am ei effaith ryfeddol ar y rhai a’i clywai.[[rob]]",
    "Roedd Jenny Lind yn un ohonynt. Roedd Eos Sweden yn un o gantorion enwocaf y byd, a chanai hi a Megan ddeuawdau gyda’i gilydd.[[dwb]] Cofiai’r Merthyr Express yr hyn a ddywedodd Lind amdani. Dwy chwaer yn unig oedd ganddi yn y gelfyddyd, meddai, ac enwodd hwy: Madame Schumann, a Mrs Megan Watts Hughes.[[mar]]",
    "Canodd ran Orffews ddwywaith yn opera Gluck.[[dwb]] Bechgyn Coleg Eton a drefnodd un o’r perfformiadau hynny, wedi iddynt ffurfio cymdeithas ymhlith ei gilydd i ddod i adnabod cerddoriaeth y meistri mawr. Nith i Charles Darwin a ganai Eurydice, ac roedd yr arlunydd Frederic Leighton yn y cytganau. Cyfarfu ag ef yn aml yn y 1870au mewn nosweithiau cerdd yn St James’s, lle byddai, meddai hi, yn canu rhannau tenor yr hen fadrigalau yn galonnog iawn.[[lei]]",
    "## Wilton Square",
    "Yn 1871 priododd Hugh Lloyd Hughes, swyddog mewn banc yn Llundain.[[dwb,rob]] Roedd yn ddiacon yn Union Chapel yn Islington.[[uc]] Gyda’r briodas rhoddodd y gorau i yrfa’r gantores gyhoeddus, ond nid i’r canu.[[rob]]",
    "Aeth ar daith drwy’r gogledd gyda Joseph Parry.[[dwb]] Ar hyd yr un ffordd y daethai’r ddau. Ganed Parry ym Merthyr yn 1841, aeth i lawr y pwll yn naw oed ac i’r gwaith haearn yn ddeuddeg, ac roedd pobl Cymru wedi talu iddo yntau fynd i’r Academi Gerdd Frenhinol.[[jp]]",
    "!! watts-parry",
    "-> person-joseph-parry.html | Joseph Parry o Ferthyr, cyfansoddwr Myfanwy",
    "Bu’n dysgu eraill. Un o’i disgyblion oedd merch o Gymry Llundain o’r enw Mary Davies, a ddaeth yn seren y neuaddau cyngerdd ac yn ddiweddarach yn llywydd Cymdeithas Alawon Gwerin Cymru.[[md]] Ysgrifennodd Megan am ganu cynulleidfaol yn Y Drysorfa, ac am hyfforddi lleisiau plant i’r Cymmrodorion yn yr Eisteddfod Genedlaethol.[[rob,uc]]",
    "Ysgrifennai donau hefyd. Hi biau Abernant, Canonsbury a New Jewin, a hi biau Wilton Square, yr un a gadwodd cynulleidfaoedd Cymru.[[rob,dwb]] Bu canu mawr ar ei chân, Y Gwcw ar y Fedwen, am flynyddoedd.[[dwb]] Ychydig cyn ei marw cyhoeddodd lyfr ar gelfyddyd canu.[[rob]]",
    "Yn Union Chapel cynigiodd ddysgu’r ysgol Sul i ganu. Mae llythyr o fis Chwefror 1878 yn gofyn i’r diaconiaid am ystafell i wneud hynny. Tan hynny bu’n dysgu plant y gymdogaeth yn ei thŷ ei hun. Gwaith caled ydoedd. Cwynodd papur newydd tua 1890 nad oedd llawer iawn o’r bechgyn bach yn canu o gwbl.[[uc]]",
    "## Y Bechgyn",
    "Gwelai i ble yr âi’r plant hynny pan oedd y wers ar ben. Aent yn ôl i dlodi, ac ni allai hi adael y peth ar hynny.[[uc]] Yn fuan ar ôl priodi roedd wedi agor cartref i fechgyn nad oedd ganddynt ddim na neb.[[dwb]] Daeth yn waith mawr ei bywyd. Sefydlodd un peth ar ôl y llall er lles tlodion gogledd Llundain, ac roedd ganddi gartref i blant amddifad yn Holloway Road.[[rob]]",
    "Yn ddiweddarach roedd y cartref ym Mountford House yn Barnsbury Square, tŷ mawreddog o’r 1830au ar safle hen ffos. Bu’n gartref i fechgyn anghenus o 1896.[[uc,isl]]",
    "Ar roddion yr oedd yn byw, a helpodd ei hen ffrindiau. Ym mis Ionawr 1896 roedd yr Arglwydd Leighton, Llywydd yr Academi Frenhinol, yn sâl yn ei wely a dyddiau ganddo i fyw. Peswch drwg oedd arno, ac ysgrifennodd rhywun lythyr drosto. Gwelai fod angen cyfraniad at gartref Mrs Watts Hughes i fechgyn, meddai, ac felly dyma siec. Roedd darlith i fod dros y cartref ar 29 Ionawr, a chymerodd docynnau iddi. Erbyn ei thraddodi roedd wedi marw ers pedwar diwrnod.[[lei]]",
    "## Ffigur Geometrig Perffaith",
    "Yn 1885 roedd arni eisiau mesur rhywbeth. Pa mor gryf oedd nodyn? Nid oedd neb wedi gwneud offeryn a ddywedai hynny wrthi, felly gwnaeth hi un.[[mar,cen]]",
    "Peth syml iawn ydoedd. Cymerodd lestr gwag ac estyn dalen o rwber meddal dros ei geg, mor dynn â drwm. Arweiniai tiwb i mewn iddo. Canai i lawr y tiwb, a chrynai’r rwber. Os rhoddai dywod neu hadau ar ei ben, gallai weld pa mor bell y gwnâi ei llais iddynt neidio.[[cen,pdr]]",
    "Un diwrnod ym mis Mai 1885 ni neidiodd yr hadau i ffwrdd. Roedd hi’n canu, a gwyliodd hwy. Ni wasgarasant dros yr ymyl ac ar draws y bwrdd, fel y gwnaent bob amser pan oedd y nodyn yn uchel. Tynasant at ei gilydd, a gorwedd yn llonydd, ac roeddent wedi ffurfio ffigur geometrig perffaith.[[pdr]]",
    "Galwodd yr offeryn yn eidoffon, sef Groeg am lun a sain.[[cen,mar]] Lluniau llais y galwodd hi’r lluniau, ‘voice figures’.[[cen]]",
    "Roedd Almaenwr, Ernst Chladni, wedi gwneud i dywod ddawnsio’n batrymau â bwa feiolin gan mlynedd ynghynt, a gwyddai hi amdano a dweud hynny yn ei llyfr.[[mar]] Hi ei hun biau’r hyn a wnaeth nesaf.",
    "## Sut i Ganu Llygad y Dydd",
    "Rhoddodd gynnig ar laeth ar y rwber, a dŵr, a glyserin lliw. Os canai’n rhy galed, tasgai’r dŵr i fyny’n gawod. Rhoddodd gynnig ar bast o liw gwlyb. Un diwrnod, wrth edrych yn fanwl ar y past, gwelodd yng nghanol pob darn symudol siâp bychan bach tebyg i flodyn n’ad-fi’n-angof.[[cen]]",
    "Ar ôl hynny gweithiodd ar y blodau, a gadawodd gyfarwyddiadau. Rhowch ychydig o liw gwlyb yng nghanol y ddisg. Canwch un nodyn, a’i ddal yn berffaith wastad, heb fod yn rhy uchel. Mae’r lliw’n ymgasglu’n bentwr. Daliwch i ganu. Mae ymylon y pentwr yn dechrau crynu, a dyna’r foment i chwyddo’r nodyn. Yn sydyn mae petalau’n saethu allan o amgylch y pentwr fel rhai llygad y dydd. Ac os daw’r petalau allan yn gam, canwch yr un nodyn eto a gadael iddo bylu, ac fe ânt i gyd yn ôl i’r pentwr ac aros i’r canwr roi cynnig arall arni.[[cen]]",
    "Po uchaf y nodyn, mwyaf o betalau oedd. Gallai llygad y dydd gael chwech, neu gallai gael deg ar hugain. Roedd gan rai ddwy neu dair haen o betalau, y naill dros y llall, ac ambell waith codai canol y blodyn yn risiau a chroes ar y brig. Gyda mwy o ddŵr yn y past câi drilliwiau, a’u petalau fesul tri.[[cen]] Daeth gohebydd o’r Pall Mall Gazette i’w weld yn 1890. Ymgasglai’r lliw wrth ei nodyn cyntaf, meddai’r papur, mor brydlon â milwyr mewn gwersyll pan glywant y biwgl.[[pdr]]",
    "I gadw blodyn gosodai ddalen o wydr arno.[[mar]] Suddai’r rhai mwyaf cain ychydig wrth sychu, ac roedd yn ddrwg ganddi am hynny. Gofynnai’r gwaith am ofal mawr a chynildeb wrth ganu, meddai, ac ni allai fod gwell hyfforddiant i lais.[[cen]]",
    "Yna trodd y cyfan drosodd. Peintiai ddalen o wydr, cymerai eidoffon bach yn ei llaw, a’i symud ar draws y gwydr gwlyb wrth ganu i mewn iddo. Gadawai linell ar ei ôl am bob cryniad yn y nodyn, mor fain ag ysgythriad. Tynnai droellau felly, a seirff, a phethau tebyg i redyn ac i goed yn sefyll mewn tirlun.[[cen,pdr]] Roedd pob llinell ynddynt wedi’i chanu.",
    "Gwnaeth ddisgiau o lawer maint, un fodfedd o’u hamgylch a dwy fodfedd ar bymtheg ar hugain o’u hamgylch, fel y byddai un i siwtio pob pâr o ysgyfaint.[[pdr]]",
    "## Y Ffenestri yn Islington",
    "Daeth Llundain i edrych. Dangosodd y lluniau i’r Musical Association ac yn y Sefydliad Brenhinol, ac ym mis Mehefin 1888 yn y Gymdeithas Frenhinol.[[cen,rs]] Y flwyddyn wedyn roeddent i’w gweld yn y New Gallery gyda gwaith y mudiad Celf a Chrefft, a byddai pobl yn gwthio i fynd yn agos atynt. Nid oedd gan un adolygydd amynedd â’r peth, a galwodd ef yn chwarae plant ffug-wyddonol.[[mar]]",
    "Aeth yr awdures Emilie Barrington i gartref y bechgyn ei hun, ac ym mis Hydref 1889 ysgrifennodd at y Spectator am yr hyn a welodd. Nid oedd na bleindiau na llenni ar draws cwareli isaf y ffenestri. Lluniau llais oedd yno yn eu lle, cynlluniau rhyfeddol mewn lliw, pethau dieithr a hardd. Meddyliodd am Alice in Wonderland, ac am gregyn ar waelod y môr.[[pdr]]",
    "Felly roedd y bechgyn a ddaethai i mewn oddi ar strydoedd Islington yn byw gyda ffenestri lliw, fel pe baent mewn eglwys, a dôi’r golau atynt drwy lais gwraig o Ddowlais.[[pdr]]",
    "## Llais Duw",
    "Yn 1891 adroddodd yr hanes yn y Century Magazine yn Efrog Newydd, ac mewn llyfr bach. Daeth un mwy, The Eidophone Voice Figures, yn 1904.[[mar,pdr]] Ni honnai fod yn wyddonydd. Fel cantores y gweithiasai, meddai, a’i llais ei hun yn offeryn iddi, a gwaith eraill oedd canfod y deddfau.[[cen]]",
    "Ond roedd ganddi ei syniad ei hun am yr hyn a ganfu, ac o Fethania y daeth. Byddai’n canu’r blodau i’w ffurf yn y tŷ, ac yna’n camu allan a gweld eu tebyg yn y blodau a’r coed. Gobeithiai ei bod wedi taro ar un ddolen arall yng nghadwyn fawr bydysawd a gafodd ei lun, fel y dywed y Beibl, wrth lais Duw.[[cen]]",
    "Cydiodd eraill ynddo yn eu ffordd eu hunain. Yn eu llyfr Thought-Forms ysgrifennodd Annie Besant a C. W. Leadbeater y dylai ei gwaith fod yn nwylo pob myfyriwr.[[tf]] Yng nghanol yr ugeinfed ganrif daeth gŵr o’r Swistir, Hans Jenny, o hyd i’r un blodau eto ar ei ben ei hun, a gwneud pwnc newydd ohonynt. Cymateg oedd ei enw ef arno.[[cen]]",
    "## Deg ar Hugain o Fechgyn",
    "Bu farw Megan Watts Hughes ar 29 Hydref 1907. Claddwyd hi ym mynwent Abney Park yng ngogledd Llundain. Roedd deg ar hugain o fechgyn y cartref yn yr angladd, a Mary Davies, ei hen ddisgybl, a draddododd yr anerchiad.[[dwb]]",
    "Ysgrifennodd un papur newydd am y lluniau llais fel pe baent yn hobi i foneddiges. Nid oedd Sedley Taylor, gŵr o Gaergrawnt a oedd wedi gwneud ei offeryn ei hun i ddangos sain mewn lliw, am dderbyn hynny. Ysgrifennodd i amddiffyn ei gwaith yng ngwyddor sain.[[mar]]",
    "Yna aeth y platiau o’r golwg. Am amser hir credid eu bod ar goll.[[pdr]] Gartref yr oeddent. Maent yn yr amgueddfa yng Nghastell Cyfarthfa, yn y dref lle y gwnaeth merch arolygwr y fynwent ei henw fel cantores: troellau glas a’r nodau wedi’u hysgrifennu wrth eu hymyl, llygad y dydd, a chwistrelliadau mawr gwyrdd o ddail na thyfodd ar yr un goeden erioed.[[pdr,mar]]",
    "Nid oes peiriant yn chwarae’r platiau’n ôl. I’r llygad y maent. Cododd Dowlais yr arian i anfon llais i Lundain, a gwnaeth y llais ei ffordd mewn neuaddau cyngerdd, ac mewn capeli, ac mewn tŷ’n llawn bechgyn heb gartref. Yn y diwedd daeth yn ôl i Ferthyr ar ddalennau o wydr. Daliwch un ohonynt at y golau, a dyna’r nodyn, bob cryniad ohono, yn union fel y canodd hi ef.[[pdr,cen,dwb]]",
])

STORY = dict(id="megan-watts-hughes", era="industrial", art="book", mins=11, figs=FIGS, people=["joseph-parry"], places=[],
  links=[("person-joseph-parry.html", "Joseph Parry", "Joseph Parry"), ("town-merthyr-tydfil.html", "Merthyr Tydfil", "Merthyr Tudful")],
  en=TITLE, cy=TITLE_CY,
  sumEn="She sang into a tube, and daisies, ferns and trees appeared in wet colour at the other end. The story of Megan Watts Hughes of Dowlais, who sang with Jenny Lind, gave homeless boys a home, and left her voice on glass at Cyfarthfa Castle.",
  sumCy="Canai i mewn i diwb, ac ymddangosai llygaid y dydd, rhedyn a choed mewn lliw gwlyb yn y pen arall. Hanes Megan Watts Hughes o Ddowlais, a ganodd gyda Jenny Lind, a roddodd gartref i fechgyn digartref, ac a adawodd ei llais ar wydr yng Nghastell Cyfarthfa.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"megan-watts-hughes": dict(cy_slug="megan-watts-hughes-lluniau-llais", picture="c:MerthyrTydfilCyfarthfaCastleFrontView.jpg",
    related=[], subjects=["industry", "modern"], dwb=["s-HUGH-WAT-1842"],
    refs=[
      (_O, "Margaret Watts Hughes", "Visible Sound: Voice-Figures", "Century Magazine, 1891, reprinted by The Net Advance of Physics",
       "The eidophone in her own words.", "Yr eidoffon yn ei geiriau ei hun.", _CEN),
      (_O, "Rob Mullender-Ross", "Picturing a Voice: Margaret Watts Hughes and the Eidophone", "The Public Domain Review, 27 November 2019",
       "With photographs of the plates at Cyfarthfa Castle.", "Gyda ffotograffau o’r platiau yng Nghastell Cyfarthfa.", _PDR),
      (_O, "Robert David Griffith", "HUGHES, MEGAN WATTS (1842–1907), vocalist", "Dictionary of Welsh Biography",
       "Her life.", "Ei bywyd.", _DWB),
      (_B, "T. R. Roberts", "Eminent Welshmen: a Short Biographical Dictionary", "Cardiff and Merthyr Tydfil, 1908",
       "An entry written the year after she died.", "Cofnod a ysgrifennwyd y flwyddyn ar ôl ei marw.", _ROB),
      (_O, "J. Marine", "Photographs of Tone: Margaret Watts-Hughes’s Voice Figures", "University of Virginia, 2025",
       "The exhibitions and the newspapers.", "Yr arddangosfeydd a’r papurau newydd.", _MAR),
      (_O, "Union Chapel Archive", "The woman who saw her voice", "Union Chapel, Islington",
       "The Sunday school and the home for boys.", "Yr ysgol Sul a’r cartref i fechgyn.", _UC),
    ])}
