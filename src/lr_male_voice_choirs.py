"""The Welsh Male Voice Choirs: a ten-minute long read (story-male-voice-choirs.html, /en/long-reads/male-voice-choirs,
/cy/erthyglau/corau-meibion). One of the new 10-minute long reads, 3 December 2026 (src/kings_before_rome.py reads lr_*.py).

Read for this page: the Dictionary of Welsh Biography on Griffith Rhys Jones (Caradog), Thomas Stephen of the Rhondda
Glee Society (Chicago 1893), Eleazar Roberts (tonic sol-fa), John Roberts (Ieuan Gwyllt: Llyfr Tonau Cynulleidfaol
1859, the sol-fa edition of 1864, Y Cerddor Cymreig), Daniel James (Gwyrosydd, Calon Lân) and John Hughes (Cwm Rhondda,
1907); Amgueddfa Cymru's lithograph record of Caradog (Côr Mawr, 12 choirs, about 460 singers, Crystal Palace July 1872
and 1873); Treorchy Male Choir's own history 1883-1943 (Myfanwy 1883, William Thomas, Llanelli and Windsor 1895, the
Queen's baton, the Royal Welsh Male Choir); the Morriston Orpheus Choir's history (1935, Ivor Sims, the 1937 National,
Nazareth chapel bought in 1963); Gareth Williams, Valleys of Song (1998), facts only, in my own words.
Left out for lack of a firm source: the tours of particular choirs to Australia and South Africa (newspaper reports
found but not read in full).
House rules (EDITORIAL.md): proud; voice "I"; English place names on English pages (Treorchy, Morriston, Swansea).
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_CAR = "https://biography.wales/article/s-JONE-RHY-1834"
_COR = "https://museum.wales/collections/online/object/0bbe44b1-95a2-326a-b739-384e8312f973"
_TRE = "https://www.treorchymalechoir.com/1883-1943"
_STE = "https://biography.wales/article/s-STEP-THO-1856"
_ELE = "https://biography.wales/article/s-ROBE-ELE-1825"
_IEU = "https://biography.wales/article/s-ROBE-JOH-1822"
_DJ = "https://biography.wales/article/s-JAME-DAN-1847"
_JH = "https://biography.wales/article/s1-HUGH-JOH-1873"
_ORPH = "https://www.morristonorpheus.com/about/"

_K = "lr-choir-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


CITES = dict([
    _src("car", "Dictionary of Welsh Biography, Caradog", "Y Bywgraffiadur, Caradog",
         "JONES, GRIFFITH RHYS (Caradog; 1834–1897), conductor of ‘Côr Caradog’", "Robert David Griffith, Dictionary of Welsh Biography, 1959",
         "Robert David Griffith, Y Bywgraffiadur Cymreig, 1959",
         "Born 21 December 1834 at the Rose and Crown, Trecynon, Aberdare, his father an engineer at the Llwydcoed ironworks; apprenticed as a smith, and a fine violinist; at nineteen he took a choir to an eisteddfod at Aberavon, entered as ‘Côr Caradog’, which gave him his name; conductor of the Aberdare United Choir from 1858; moved to Treorchy in 1870 and formed a male voice choir; conducted the choir of 456 voices from all south Wales that won at the Crystal Palace on 10 July 1872, afterwards called ‘Côr Mawr’; died at Pontypridd on 4 December 1897 and buried at Aberdare, where Sir William Goscombe John’s statue of him stands on the square.",
         "Ganed 21 Rhagfyr 1834 yn y Rose and Crown, Trecynon, Aberdâr, a’i dad yn beiriannydd yng ngwaith haearn Llwydcoed; prentisiwyd ef yn of, ac roedd yn feiolinydd da; yn bedair ar bymtheg aeth â chôr i eisteddfod yn Aberafan, a gofrestrwyd fel ‘Côr Caradog’, a roddodd iddo’i enw; arweinydd Côr Unedig Aberdâr o 1858; symudodd i Dreorci yn 1870 a ffurfio côr meibion; arweiniodd y côr o 456 o leisiau o’r de i gyd a enillodd yn y Palas Grisial ar 10 Gorffennaf 1872, a elwid wedyn yn ‘Gôr Mawr’; bu farw ym Mhontypridd ar 4 Rhagfyr 1897 a’i gladdu yn Aberdâr, lle saif ei gerflun gan Syr William Goscombe John ar y sgwâr.",
         _CAR),
    _src("cor", "Amgueddfa Cymru, Caradog lithograph", "Amgueddfa Cymru, lithograff Caradog",
         "Lithograph of Griffith Rhys Jones (Caradog), Collections Online", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "Caradog led a choir from south Wales to victory in a competition at London’s Crystal Palace in July 1872 and 1873; the South Wales Choral Union, the Côr Mawr, was made up of 12 smaller choirs, about 460 people.",
         "Arweiniodd Caradog gôr o dde Cymru i fuddugoliaeth mewn cystadleuaeth ym Mhalas Grisial Llundain ym mis Gorffennaf 1872 a 1873; roedd Undeb Corawl De Cymru, y Côr Mawr, yn cynnwys 12 côr llai, tua 460 o bobl.",
         _COR),
    _src("tre", "Treorchy Male Choir, history 1883–1943", "Côr Meibion Treorci, hanes 1883–1943",
         "The choir’s history, 1883–1943", "Treorchy Male Choir", "Côr Meibion Treorci",
         "In July 1883 more than twenty men of the Treorchy Mixed Choir won first prize with ‘Myfanwy’ at an eisteddfod at the Red Cow, Treorchy, and in October the newly formed male choir won at Treherbert; William Thomas became conductor in 1885; the choir won the National Eisteddfod at Llanelli in August 1895 and gave a Royal Command Performance before Queen Victoria and the royal family at Windsor Castle on 29 November 1895; on 13 December 1895 William Thomas received a jewelled baton from the Queen; in January 1896 he chose 25 singers to form the Royal Welsh Male Choir.",
         "Ym mis Gorffennaf 1883 enillodd dros ugain o ddynion Côr Cymysg Treorci y wobr gyntaf â ‘Myfanwy’ mewn eisteddfod yn y Red Cow, Treorci, ac ym mis Hydref enillodd y côr meibion newydd yn Nhreherbert; daeth William Thomas yn arweinydd yn 1885; enillodd y côr yr Eisteddfod Genedlaethol yn Llanelli ym mis Awst 1895 a rhoi Perfformiad Brenhinol gerbron y Frenhines Victoria a’r teulu brenhinol yng Nghastell Windsor ar 29 Tachwedd 1895; ar 13 Rhagfyr 1895 cafodd William Thomas faton â gemau arno gan y Frenhines; ym mis Ionawr 1896 dewisodd 25 o gantorion i ffurfio’r Côr Meibion Cymreig Brenhinol.",
         _TRE),
    _src("ste", "Dictionary of Welsh Biography, Thomas Stephen", "Y Bywgraffiadur, Thomas Stephen",
         "STEPHEN, THOMAS (1856–1906), musician", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Born at Brynaman in 1856 and raised in Aberdare, where he sang in Caradog’s choral society; precentor at Bethesda, Ton, in the Rhondda, from 1877; conductor of the Rhondda Glee Society from its founding in 1878; a men’s choir he conducted won the prize at the Chicago World’s Fair eisteddfod in 1893, and prizes at the National and other eisteddfodau; he helped Joseph Parry stage his opera Sylvia.",
         "Ganed ym Mrynaman yn 1856 a’i fagu yn Aberdâr, lle canai yng nghymdeithas gorawl Caradog; codwr canu ym Methesda, y Ton, yn y Rhondda, o 1877; arweinydd Cymdeithas Gerddorol y Rhondda o’i sefydlu yn 1878; enillodd côr meibion dan ei arweiniad y wobr yn eisteddfod Ffair y Byd yn Chicago yn 1893, a gwobrau yn y Genedlaethol ac eisteddfodau eraill; helpodd Joseph Parry i lwyfannu ei opera Sylvia.",
         _STE),
    _src("ele", "Dictionary of Welsh Biography, Eleazar Roberts", "Y Bywgraffiadur, Eleazar Roberts",
         "ROBERTS, ELEAZAR (1825–1912), musician", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "A pioneer of the tonic sol-fa system in Wales, who travelled the country to explain it and set up music classes; author of Llawlyfr y Tonic Solffa and other handbooks.",
         "Arloeswr y tonic sol-ffa yng Nghymru, a deithiodd y wlad i’w esbonio ac i sefydlu dosbarthiadau cerdd; awdur Llawlyfr y Tonic Solffa a llawlyfrau eraill.",
         _ELE),
    _src("ieu", "Dictionary of Welsh Biography, Ieuan Gwyllt", "Y Bywgraffiadur, Ieuan Gwyllt",
         "ROBERTS, JOHN (Ieuan Gwyllt; 1822–1877), Calvinistic Methodist minister and musician",
         "Robert David Griffith, Dictionary of Welsh Biography, 1959", "Robert David Griffith, Y Bywgraffiadur Cymreig, 1959",
         "His Llyfr Tonau Cynulleidfaol, the congregational tune book, came out in April 1859; he began to study tonic sol-fa in 1863 and brought out a sol-fa edition in 1864; he founded and edited Y Cerddor Cymreig from 1861; he went to Aberdare in 1858 to edit Y Gwladgarwr; he founded singing festivals in Gwent and Glamorgan (1854), Eryri (1866) and Ardudwy (1868).",
         "Cyhoeddwyd ei Lyfr Tonau Cynulleidfaol ym mis Ebrill 1859; dechreuodd astudio’r tonic sol-ffa yn 1863 a chyhoeddi argraffiad sol-ffa yn 1864; sefydlodd a golygodd Y Cerddor Cymreig o 1861; aeth i Aberdâr yn 1858 i olygu Y Gwladgarwr; sefydlodd wyliau canu yng Ngwent a Morgannwg (1854), Eryri (1866) ac Ardudwy (1868).",
         _IEU),
    _src("dj", "Dictionary of Welsh Biography, Gwyrosydd", "Y Bywgraffiadur, Gwyrosydd",
         "JAMES, DANIEL (Gwyrosydd; 1847–1920), poet", "David Myrddin Lloyd, Dictionary of Welsh Biography, 1959",
         "David Myrddin Lloyd, Y Bywgraffiadur Cymreig, 1959",
         "Born at Treboeth, Swansea, in 1847; a puddler at the Morriston ironworks and then at the Landore tinplate works, later at Tredegar, Dowlais and Blaengarw, and at a colliery in Mountain Ash; his ‘Calon Lân’, printed in Caniadau Gwyrosydd (Cwmavon, 1892), became extremely popular; he died at Morriston in 1920.",
         "Ganed yn Nhreboeth, Abertawe, yn 1847; pwdlwr yng ngwaith haearn Treforys ac yna yng ngwaith tun Glandŵr, wedyn yn Nhredegar, Dowlais a Blaengarw, ac mewn glofa yn Aberpennar; daeth ei ‘Calon Lân’, a argraffwyd yn Caniadau Gwyrosydd (Cwmafan, 1892), yn hynod boblogaidd; bu farw yn Nhreforys yn 1920.",
         _DJ),
    _src("jh", "Dictionary of Welsh Biography, John Hughes", "Y Bywgraffiadur, John Hughes",
         "HUGHES, JOHN (1873–1932), composer of the hymn-tune ‘Cwm Rhondda’", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Born at Dowlais in 1873; went into the pit at twelve and rose to be an official of the Great Western colliery, Pontypridd; deacon and precentor at Salem; wrote ‘Cwm Rhondda’ for the anniversary services at Capel Rhondda, Pontypridd, in 1907.",
         "Ganed yn Nowlais yn 1873; aeth i’r pwll yn ddeuddeg oed a chodi’n swyddog yng nglofa’r Great Western, Pontypridd; diacon a chodwr canu yn Salem; ysgrifennodd ‘Cwm Rhondda’ ar gyfer cyrddau blynyddol Capel Rhondda, Pontypridd, yn 1907.",
         _JH),
    _src("orph", "Morriston Orpheus Choir, about", "Côr Orffews Treforys, amdanom",
         "About – The Morriston Orpheus", "Morriston Orpheus Choir", "Côr Orffews Treforys",
         "Since its beginning in April 1935, under the baton and guidance of Ivor E. Sims, the Morriston Orpheus Male Choir has kept to its ethos of ‘making music joyously’; it has an international reputation and is known as the Ambassadors of Song.",
         "Ers ei ddechrau ym mis Ebrill 1935, dan faton ac arweiniad Ivor E. Sims, mae Côr Meibion Orffews Treforys wedi cadw at ei arwyddair ‘making music joyously’ (gwneud miwsig yn llawen); mae ganddo enw da rhyngwladol ac fe’i gelwir yn Llysgenhadon y Gân.",
         _ORPH),
    _src("orph-hist", "Morriston Orpheus Choir, history", "Côr Orffews Treforys, hanes",
         "The Choir 1935–1985", "Morriston Orpheus Choir", "Côr Orffews Treforys",
         "The choir held its first rehearsal in Morriston in April 1935 under its founder conductor Ivor E. Sims; it won its first National Eisteddfod in 1937; in 1963 it bought Nazareth chapel and made it its home, the Ivor E. Sims Memorial Hall.",
         "Cynhaliodd y côr ei ymarfer cyntaf yn Nhreforys ym mis Ebrill 1935 dan ei arweinydd a’i sylfaenydd Ivor E. Sims; enillodd ei Eisteddfod Genedlaethol gyntaf yn 1937; yn 1963 prynodd gapel Nasareth a’i wneud yn gartref, Neuadd Goffa Ivor E. Sims.",
         None),   # the choir's old history page (morristonorpheus.com/the-story-of-the-choir-1935-85) is gone (404); kept without a link (21 Dec 2026)
    _src("orph-naz", "People’s Collection Wales, Nazareth Chapel, Morriston", "Casgliad y Werin Cymru, Capel Nasareth, Treforys",
         "Nazareth Chapel, Cwm Bath Road / Horeb Road, Morriston, Swansea, Glamorgan", "John Ball, People’s Collection Wales", "John Ball, Casgliad y Werin Cymru",
         "Nazareth Calvinistic Methodist chapel was built in 1892–99 by the architect William Williams of Swansea; in 1963 the Morriston Orpheus Choir bought the chapel and turned it into its permanent home, named by unanimous decision the Ivor E. Sims Memorial Hall; craftsmen from the choir’s own ranks redecorated and partly rebuilt it, and it was the choir’s home until the building burnt down in 1980.",
         "Codwyd capel Methodistiaid Calfinaidd Nasareth yn 1892–99 gan y pensaer William Williams o Abertawe; yn 1963 prynodd Côr Orffews Treforys y capel a’i droi’n gartref parhaol iddo, a’i enwi’n unfrydol yn Neuadd Goffa Ivor E. Sims; crefftwyr o rengoedd y côr ei hun a’i hailaddurnodd a’i ailgodi’n rhannol, a bu’n gartref i’r côr nes i’r adeilad losgi yn 1980.",
         "https://www.peoplescollection.wales/items/1602661"),
    _src("orph-mmvc", "Mansfield Male Voice Choir, 2026", "Côr Meibion Mansfield, 2026",
         "Mansfield and Morriston – Magnificent!", "Mansfield Male Voice Choir", "Côr Meibion Mansfield",
         "On a joint concert with the Morriston Orpheus Choir: in its early days the choir concentrated on competitions and local concerts; in 1937 it had its first success at the Royal National Eisteddfod in Machynlleth, and went on to win at the National on six further occasions; it broadcasts regularly on radio and television and has made over fifty recordings.",
         "Am gyngerdd ar y cyd â Chôr Orffews Treforys: yn ei ddyddiau cynnar canolbwyntiai’r côr ar gystadlaethau a chyngherddau lleol; yn 1937 cafodd ei lwyddiant cyntaf yn yr Eisteddfod Genedlaethol ym Machynlleth, ac aeth ymlaen i ennill yn y Genedlaethol chwe gwaith arall; mae’n darlledu’n gyson ar radio a theledu ac wedi gwneud dros hanner cant o recordiau.",
         "https://www.mansfieldmvc.co.uk/mansfield-and-morriston-magnificent/"),
    _src("vos", "Gareth Williams, Valleys of Song", "Gareth Williams, Valleys of Song",
         "Valleys of Song: Music and Society in Wales, 1840–1914", "Gareth Williams, University of Wales Press, 1998 (in my own words)",
         "Gareth Williams, Gwasg Prifysgol Cymru, 1998 (yn fy ngeiriau fy hun)",
         "The history of choral singing in industrial Wales: the chapels and their singing schools, the tonic sol-fa, the temperance societies, the eisteddfod competitions, and the great choirs of the coal, iron and tinplate towns.",
         "Hanes y canu corawl yng Nghymru ddiwydiannol: y capeli a’u hysgolion canu, y tonic sol-ffa, y cymdeithasau dirwest, cystadlaethau’r eisteddfod, a chorau mawr trefi’r glo, yr haearn a’r tun.",
         ""),
])

TITLE = "The Welsh Male Voice Choirs: How the Valleys Learned to Sing"
TITLE_CY = "Corau Meibion Cymru: Sut y Dysgodd y Cymoedd Ganu"

P_EN = [
    "There is no sound quite like it. A hundred men in dark blazers stand in rows on a chapel stage, a conductor lifts his hands, and out of the silence comes a chord so deep and full that it seems to rise from the ground itself. Then the tune begins, ‘Calon Lân’ or ‘Cwm Rhondda’, and every Welsh heart in the room stands up with it. The male voice choir, the côr meibion, is one of the great gifts of Wales to the world.",
    "This is the story of how it came to be: how the chapels taught a whole people to read music; how the tonic sol-fa and the eisteddfod turned colliers, tinplate men and quarrymen into singers; how Caradog took a choir of south Wales to the Crystal Palace and beat the best in Britain; how Treorchy sang for Queen Victoria; how the Rhondda, Morriston and a hundred other places built choirs that made their names known across the world; and how the Cymry (the Welsh) keep singing still.",
    "|| What | Choirs of men’s voices, tenors and basses, singing in four parts",
    "|| In Cymraeg | Côr meibion, plural corau meibion",
    "|| Roots | The chapels, the tonic sol-fa, the temperance halls and the eisteddfod",
    "|| Heartlands | The coal, iron, tinplate and slate towns of Wales",
    "|| A great victory | Caradog’s Côr Mawr at the Crystal Palace, London, July 1872 and 1873",
    "|| Royal command | Treorchy before Queen Victoria at Windsor Castle, 29 November 1895",
    "|| Hymns | ‘Calon Lân’ (words 1892) and ‘Cwm Rhondda’ (tune 1907)",
    "## A Nation That Sings in Chapel",
    "The male voice choir was born in chapel. In the 19th century the chapels of Wales, Baptist, Independent, Methodist and Wesleyan, filled every town and village, and in every one of them the whole congregation sang. There was no paid choir in a Welsh chapel. The people themselves sang the hymns, in four parts, men and women together, and the precentor, the codwr canu, stood up to lead them.[[cite:" + _K + "vos]]",
    "To sing well, a congregation needed good tunes and a shared book of them, and in 1859 it got one. John Roberts, known as Ieuan Gwyllt, a Calvinistic Methodist minister and musician, brought out his Llyfr Tonau Cynulleidfaol, the Congregational Tune Book, in April that year.[[cite:" + _K + "ieu]] He also founded and edited a music magazine in Cymraeg (Welsh), Y Cerddor Cymreig, from 1861, and he started singing festivals where many chapels came together to sing as one, in Gwent and Glamorgan from 1854, in Eryri from 1866 and in Ardudwy from 1868.[[cite:" + _K + "ieu]] From such beginnings came the cymanfa ganu, the great hymn-singing festival that is still held all over Wales and wherever the Welsh have settled.",
    "So the chapel gave the choir everything it needed: hundreds of trained voices, a love of the hymn tune, the habit of singing in parts, a building to sing in and a leader to follow. When men began to form choirs of their own, they were already singers.",
    "## The Tonic Sol-fa",
    "There was one more gift, and it was perhaps the most important of all. Most working people in Wales in the middle of the 19th century had never learned to read music in the old staff notation, with its lines, clefs and dots. Then came the tonic sol-fa, a simple way of writing music with the letters d, r, m, f, s, l, t, for doh, ray, me, fah, soh, lah, te, that anyone could learn in a few evenings.",
    "The great champion of the sol-fa in Wales was Eleazar Roberts, who travelled the country to explain it and set up music classes, and wrote a handbook in Cymraeg, Llawlyfr y Tonic Solffa.[[cite:" + _K + "ele]] Ieuan Gwyllt took it up too: he began to study the sol-fa in 1863, and the very next year he brought out an edition of his tune book in it.[[cite:" + _K + "ieu]] Soon the chapel vestries were full of evening classes, and children and grown men alike learned to sing at sight from the sol-fa sheet.[[cite:" + _K + "vos]]",
    "The result was a whole nation able to read music. A collier who left school at twelve could pick up a new anthem and sing his part on the first night. That is the hidden secret of the Welsh choirs: not only fine voices, of which Wales has always had plenty, but a people who had been taught, in their own chapels and in their own language, to read what they sang.",
    "## Temperance, Chapel and the Eisteddfod",
    "The choirs grew up alongside the temperance movement, which was strong in the chapels of Wales. Many choirs met in chapel vestries and temperance halls, and a night at choir practice was held up as a far better way for a working man to spend his evening than a night in the tavern.[[cite:" + _K + "vos]] The choir gave him company, purpose and pride, and something to work towards.",
    "That something was the eisteddfod. Every town and valley had its eisteddfodau, small and large, with prizes for choirs as well as for poets and soloists, and the National Eisteddfod crowned them all.[[cite:" + _K + "vos]] A choral competition was as fierce as any rugby match. Choirs rehearsed the set pieces for months, travelled by train with hundreds of supporters behind them, and came home either in despair or in triumph, to be met at the station by a brass band.",
    "Caradog himself began that way. At only nineteen, Griffith Rhys Jones of Aberdare took a choir to an eisteddfod at Aberavon, where the test piece was Beethoven’s ‘Hallelujah to the Father’. The winning choir was entered as Côr Caradog, Caradog’s choir, and the name stayed with him for the rest of his life.[[cite:" + _K + "car]]",
    "## Coal, Iron, Tinplate and Slate",
    "The 19th century turned south Wales into one of the great industrial regions of the world. Iron at Merthyr and Dowlais, coal in the Rhondda and the valleys around it, tinplate and copper around Swansea and Llanelli, and slate in the quarries of the north drew men in their tens of thousands. The new towns grew fast, and in every one of them the chapels and the choirs grew too.[[cite:" + _K + "vos]]",
    "The work was hard and dangerous, and it was done by men in gangs and shifts who depended on one another for their lives. Those same men sang together. The choir was the brotherhood of the pit and the works carried up into the light, and the deep voices of men who spent their days underground gave the Welsh male choir its famous dark, rich sound.",
    "The lives of the men who made the songs show how close the choirs were to the works. Caradog was the son of an engineer at the Llwydcoed ironworks and was himself apprenticed as a smith.[[cite:" + _K + "car]] Daniel James, Gwyrosydd, who wrote the words of ‘Calon Lân’, was a puddler at the Morriston ironworks and then worked at the Landore tinplate works, and later at Tredegar, Dowlais, Blaengarw and a colliery in Mountain Ash.[[cite:" + _K + "dj]] John Hughes, who wrote the tune ‘Cwm Rhondda’, went down the pit at the age of twelve and rose to be an official of the Great Western colliery at Pontypridd.[[cite:" + _K + "jh]] The music of Wales was made by working men.",
    "## Caradog and the Côr Mawr",
    "In 1870 Caradog moved to Treorchy in the Rhondda and formed a male voice choir there.[[cite:" + _K + "car]] Two years later came the chance that made him famous. A great choral competition was to be held at the Crystal Palace in London, open to the best choirs in Britain, and the singers of south Wales resolved to enter together.",
    "They formed the South Wales Choral Union: twelve smaller choirs joined into one, about 460 voices in all, drawn from across the coalfield, and Caradog was chosen to conduct them.[[cite:" + _K + "cor," + _K + "car]] They rehearsed in their own valleys and came together for the great day. On 10 July 1872, at the Crystal Palace, the choir of 456 voices from south Wales won, against rivals that included a London choir under Joseph Proudman.[[cite:" + _K + "car]] And they did it again: Amgueddfa Cymru records that Caradog led his choir from south Wales to victory at the Crystal Palace in July 1872 and in 1873 as well.[[cite:" + _K + "cor]]",
    "Wales went wild with joy. The choir was given a name of honour, the Côr Mawr, the Great Choir, and Caradog became a national hero.[[cite:" + _K + "car]] When he died at Pontypridd in December 1897, he was buried at Aberdare, and his statue by Sir William Goscombe John was set up on the square there, where he still stands with his baton raised.[[cite:" + _K + "car]] Every Welsh choir that has gone out to compete against the world since has walked in the footsteps of the Côr Mawr.",
    "## Treorchy, the Rhondda and Queen Victoria",
    "Treorchy, at the top of the Rhondda Fawr, became one of the great names in Welsh singing. In July 1883 more than twenty men from the Treorchy Mixed Choir won first prize at a small eisteddfod at the Red Cow in Treorchy, singing ‘Myfanwy’, and by October the newly formed Treorchy Male Choir was winning prizes of its own.[[cite:" + _K + "tre]] In 1885 William Thomas became its conductor, and under him the choir rose to the top.[[cite:" + _K + "tre]]",
    "!! indu-rhondda",
    "In August 1895 Treorchy won the chief choral prize at the National Eisteddfod at Llanelli. Three months later came the greatest honour of all. On 29 November 1895 the choir gave a Royal Command Performance before Queen Victoria and the royal family at Windsor Castle, and on 13 December the Queen sent William Thomas a jewelled baton.[[cite:" + _K + "tre]] Miners from the Rhondda had sung for the Queen in her own castle. In January 1896 Thomas chose twenty-five of his best singers to form the Royal Welsh Male Choir, which carried the name of the valley far beyond Wales.[[cite:" + _K + "tre]]",
    "The Rhondda had other great choirs too. The Rhondda Glee Society was founded in 1878 with Thomas Stephen, precentor at Bethesda chapel in Ton, as its conductor, and a men’s choir under his baton crossed the Atlantic and won the prize at the eisteddfod of the World’s Fair in Chicago in 1893.[[cite:" + _K + "ste]] Welsh voices had beaten the world in America. From then on, Welsh choirs travelled ever further, to the cities of the United States and Canada and across the British Empire, and wherever they went, the Welsh communities abroad turned out to hear them.",
    "## The Hymns of the Valleys",
    "Every choir has its favourites, and two hymns above all have become the songs of the Welsh male choir and of the whole nation. The first is ‘Calon Lân’, A Pure Heart. Its words were written by Daniel James, Gwyrosydd, the ironworker and tinplate man of Treboeth, and printed in his collection Caniadau Gwyrosydd at Cwmavon in 1892; the Dictionary of Welsh Biography calls the hymn extremely popular, which is, if anything, too modest.[[cite:" + _K + "dj]] Its plea is for a clean heart, full of goodness, rather than riches or fame, and it is sung at every rugby match, every wedding and every funeral in Wales.",
    "The second is the tune ‘Cwm Rhondda’, written by John Hughes, the colliery official and chapel precentor, for the anniversary services at Capel Rhondda, Pontypridd, in 1907.[[cite:" + _K + "jh]] Sung to William Williams Pantycelyn’s great hymn ‘Arglwydd, arwain trwy’r anialwch’, or in English as ‘Guide me, O thou great Jehovah’, it has gone round the world, and its rising ‘Bread of heaven’ is known in places that have never heard of the Rhondda.",
    "Alongside the hymns came the songs: ‘Myfanwy’, which Treorchy sang to win its first prize in 1883, the anthem ‘Hen Wlad fy Nhadau’, the folk songs, the operatic choruses and the great test pieces of the eisteddfod. A male choir’s concert is a whole history of Welsh music in an evening.",
    "## Morriston and the Orpheus",
    "Some of the most famous choirs of all came later. In April 1935, at Morriston near Swansea, the conductor Ivor E. Sims held the first rehearsal of a new choir, the Morriston Orpheus.[[cite:" + _K + "orph]] It won its first National Eisteddfod in 1937 and went on to become one of the best-known choirs in the world, recording, broadcasting and touring far and wide.[[cite:" + _K + "orph-hist," + _K + "orph-mmvc," + _K + "orph]]",
    "!! holy-tabernacl",
    "Morriston was a fitting home. It was the town where Daniel James had worked in the ironworks and where he died in 1920,[[cite:" + _K + "dj]] and it is the home of the Tabernacl, the great chapel often called the cathedral of Welsh Nonconformity. In 1963 the Orpheus bought the old Nazareth chapel in the town and made it the choir’s own home, the Ivor E. Sims Memorial Hall.[[cite:" + _K + "orph-hist," + _K + "orph-naz]] So the story came full circle: the choirs born in the chapels made their home in a chapel once more.",
    "## The Choirs Today",
    "The world has changed around the choirs. The pits have closed, the ironworks and tinplate works have gone, and many chapels have shut their doors. Yet the male voice choirs of Wales are still here. Treorchy, Morriston and scores of other choirs still rehearse two nights a week, still compete at the National Eisteddfod, and still travel to sing wherever they are asked.",
    "!! place-stadiwm",
    "They sing at weddings and funerals, at concerts in chapels and cathedrals, at the Royal Albert Hall in London when the Welsh choirs gather there in their hundreds, and at the national stadium in Cardiff, where seventy thousand people take up ‘Calon Lân’ and ‘Cwm Rhondda’ before a match and the sound rolls out over the city. New choirs have been formed, younger singers have joined the old, and women’s and mixed choirs flourish beside them.",
    "What has not changed is the spirit. The choirs were built by working people who taught themselves to read music in their chapel vestries, who sang after a shift underground, and who beat the best in Britain at the Crystal Palace and sang for a queen at Windsor. Every time a Welsh choir stands up to sing, it carries all of that with it.",
    "## Reading More",
    "The Dictionary of Welsh Biography has the lives of Caradog, Ieuan Gwyllt, Eleazar Roberts, Thomas Stephen, Gwyrosydd and John Hughes, free to read online. Gareth Williams’s Valleys of Song tells the whole story of music and society in Wales from 1840 to 1914. Treorchy Male Choir and the Morriston Orpheus Choir both tell their own histories on their websites, and Amgueddfa Cymru’s Collections Online has the picture of Caradog and the Côr Mawr.",
    "The Welsh male voice choir is the sound of the nation itself. It was made in chapel, taught by the sol-fa, tested in the eisteddfod, and carried out of the pits and the works by men who had every reason to be weary and chose to sing instead. When a Welsh choir opens ‘Calon Lân’, the Côr Mawr at the Crystal Palace, Treorchy at Windsor and every chapel in every valley sing with it, and the land of song is still singing.",
]

P_CY = [
    "Nid oes sain yn union debyg iddi. Saif cant o ddynion mewn siacedi tywyll yn rhesi ar lwyfan capel, cwyd yr arweinydd ei ddwylo, ac allan o’r distawrwydd daw cord mor ddwfn a llawn nes ymddangos fel petai’n codi o’r ddaear ei hun. Yna mae’r dôn yn dechrau, ‘Calon Lân’ neu ‘Cwm Rhondda’, a phob calon Gymreig yn yr ystafell yn codi gyda hi. Y côr meibion yw un o roddion mawr Cymru i’r byd.",
    "Dyma hanes sut y daeth i fod: sut y dysgodd y capeli genedl gyfan i ddarllen cerddoriaeth; sut y trodd y tonic sol-ffa a’r eisteddfod lowyr, gweithwyr tun a chwarelwyr yn gantorion; sut yr aeth Caradog â chôr o’r de i’r Palas Grisial a churo goreuon Prydain; sut y canodd Treorci i’r Frenhines Victoria; sut y cododd y Rhondda, Treforys a chant o leoedd eraill gorau a wnaeth eu henwau’n hysbys ar draws y byd; a sut mae’r Cymry’n dal i ganu.",
    "|| Beth | Corau o leisiau dynion, tenoriaid a baswyr, yn canu mewn pedwar llais",
    "|| Yn Saesneg | Male voice choir",
    "|| Gwreiddiau | Y capeli, y tonic sol-ffa, neuaddau dirwest a’r eisteddfod",
    "|| Cadarnleoedd | Trefi glo, haearn, tun a llechi Cymru",
    "|| Buddugoliaeth fawr | Côr Mawr Caradog yn y Palas Grisial, Llundain, Gorffennaf 1872 a 1873",
    "|| Gwŷs frenhinol | Treorci gerbron y Frenhines Victoria yng Nghastell Windsor, 29 Tachwedd 1895",
    "|| Emynau | ‘Calon Lân’ (geiriau 1892) a ‘Cwm Rhondda’ (tôn 1907)",
    "## Cenedl sy’n Canu yn y Capel",
    "Yn y capel y ganed y côr meibion. Yn y bedwaredd ganrif ar bymtheg llanwai capeli Cymru, y Bedyddwyr, yr Annibynwyr, y Methodistiaid a’r Wesleaid, bob tref a phentref, ac ym mhob un ohonynt canai’r gynulleidfa gyfan. Nid oedd côr cyflogedig mewn capel Cymreig. Canai’r bobl eu hunain yr emynau, mewn pedwar llais, dynion a merched ynghyd, a safai’r codwr canu i’w harwain.[[cite:" + _K + "vos]]",
    "I ganu’n dda, roedd angen tonau da ar gynulleidfa a llyfr cyffredin ohonynt, ac yn 1859 cafodd un. Cyhoeddodd John Roberts, a adwaenid fel Ieuan Gwyllt, gweinidog gyda’r Methodistiaid Calfinaidd a cherddor, ei Lyfr Tonau Cynulleidfaol ym mis Ebrill y flwyddyn honno.[[cite:" + _K + "ieu]] Sefydlodd a golygodd hefyd gylchgrawn cerdd yn Gymraeg, Y Cerddor Cymreig, o 1861, a dechreuodd wyliau canu lle deuai llawer o gapeli ynghyd i ganu fel un, yng Ngwent a Morgannwg o 1854, yn Eryri o 1866 ac yn Ardudwy o 1868.[[cite:" + _K + "ieu]] O ddechreuadau o’r fath y daeth y gymanfa ganu, yr ŵyl ganu emynau fawr a gynhelir o hyd drwy Gymru gyfan a lle bynnag yr ymgartrefodd y Cymry.",
    "Felly rhoddodd y capel bopeth yr oedd ei angen ar y côr: cannoedd o leisiau hyfforddedig, cariad at y dôn emyn, yr arfer o ganu mewn rhannau, adeilad i ganu ynddo ac arweinydd i’w ddilyn. Pan ddechreuodd dynion ffurfio corau eu hunain, roeddent eisoes yn gantorion.",
    "## Y Tonic Sol-ffa",
    "Roedd un rhodd arall, a hon efallai oedd y bwysicaf oll. Nid oedd y rhan fwyaf o bobl gyffredin Cymru yng nghanol y bedwaredd ganrif ar bymtheg erioed wedi dysgu darllen cerddoriaeth yn yr hen nodiant, â’i linellau, ei allweddi a’i ddotiau. Yna daeth y tonic sol-ffa, ffordd syml o ysgrifennu cerddoriaeth â’r llythrennau d, r, m, f, s, l, t, am doh, re, mi, ffa, so, la, ti, y gallai unrhyw un ei dysgu mewn ychydig nosweithiau.",
    "Pencampwr mawr y sol-ffa yng Nghymru oedd Eleazar Roberts, a deithiodd y wlad i’w esbonio ac i sefydlu dosbarthiadau cerdd, ac a ysgrifennodd lawlyfr yn Gymraeg, Llawlyfr y Tonic Solffa.[[cite:" + _K + "ele]] Cydiodd Ieuan Gwyllt ynddo hefyd: dechreuodd astudio’r sol-ffa yn 1863, a’r union flwyddyn wedyn cyhoeddodd argraffiad o’i lyfr tonau ynddo.[[cite:" + _K + "ieu]] Cyn hir roedd festrïoedd y capeli’n llawn dosbarthiadau nos, a dysgai plant a dynion fel ei gilydd ganu ar yr olwg gyntaf o’r ddalen sol-ffa.[[cite:" + _K + "vos]]",
    "Y canlyniad oedd cenedl gyfan a allai ddarllen cerddoriaeth. Gallai glöwr a adawodd yr ysgol yn ddeuddeg oed godi anthem newydd a chanu ei ran ar y noson gyntaf. Dyna gyfrinach gudd corau Cymru: nid lleisiau gwych yn unig, a bu digon o’r rheini yng Nghymru erioed, ond pobl a ddysgwyd, yn eu capeli eu hunain ac yn eu hiaith eu hunain, i ddarllen yr hyn a ganent.",
    "## Dirwest, Capel ac Eisteddfod",
    "Tyfodd y corau ochr yn ochr â’r mudiad dirwest, a oedd yn gryf yng nghapeli Cymru. Cyfarfyddai llawer côr yn festrïoedd capeli ac mewn neuaddau dirwest, a chyflwynid noson yn ymarfer y côr fel ffordd well o lawer i weithiwr dreulio’i noson na noson yn y dafarn.[[cite:" + _K + "vos]] Rhoddai’r côr gwmni, diben a balchder iddo, a rhywbeth i weithio tuag ato.",
    "Y rhywbeth hwnnw oedd yr eisteddfod. Roedd gan bob tref a chwm eu heisteddfodau, bach a mawr, â gwobrau i gorau yn ogystal ag i feirdd ac unawdwyr, a choronai’r Eisteddfod Genedlaethol hwy i gyd.[[cite:" + _K + "vos]] Roedd cystadleuaeth gorawl mor ffyrnig ag unrhyw gêm rygbi. Ymarferai corau’r darnau prawf am fisoedd, teithient ar y trên â channoedd o gefnogwyr y tu ôl iddynt, a deuent adref naill ai mewn anobaith neu mewn buddugoliaeth, i’w croesawu yn yr orsaf gan fand pres.",
    "Felly y dechreuodd Caradog ei hun. Yn ddim ond pedair ar bymtheg oed, aeth Griffith Rhys Jones o Aberdâr â chôr i eisteddfod yn Aberafan, lle’r oedd y darn prawf yn ‘Hallelujah to the Father’ gan Beethoven. Cofrestrwyd y côr buddugol fel Côr Caradog, a glynodd yr enw wrtho am weddill ei oes.[[cite:" + _K + "car]]",
    "## Glo, Haearn, Tun a Llechi",
    "Trodd y bedwaredd ganrif ar bymtheg dde Cymru’n un o ardaloedd diwydiannol mawr y byd. Tynnodd haearn ym Merthyr a Dowlais, glo yn y Rhondda a’r cymoedd o’i chwmpas, tun a chopr o gwmpas Abertawe a Llanelli, a llechi yn chwareli’r gogledd ddynion wrth eu degau o filoedd. Tyfodd y trefi newydd yn gyflym, ac ym mhob un ohonynt tyfodd y capeli a’r corau hefyd.[[cite:" + _K + "vos]]",
    "Roedd y gwaith yn galed a pheryglus, a gwnaed ef gan ddynion mewn criwiau a shifftiau a ddibynnai ar ei gilydd am eu bywydau. Canai’r un dynion hynny gyda’i gilydd. Brawdoliaeth y pwll a’r gwaith wedi’i chodi i’r golau oedd y côr, a rhoddodd lleisiau dwfn dynion a dreuliai eu dyddiau dan ddaear ei sain dywyll, gyfoethog enwog i’r côr meibion Cymreig.",
    "Dengys bywydau’r dynion a wnaeth y caneuon mor agos oedd y corau at y gweithfeydd. Mab i beiriannydd yng ngwaith haearn Llwydcoed oedd Caradog, a phrentisiwyd ef ei hun yn of.[[cite:" + _K + "car]] Pwdlwr yng ngwaith haearn Treforys oedd Daniel James, Gwyrosydd, a ysgrifennodd eiriau ‘Calon Lân’, ac yna gweithiodd yng ngwaith tun Glandŵr, ac wedyn yn Nhredegar, Dowlais, Blaengarw a glofa yn Aberpennar.[[cite:" + _K + "dj]] Aeth John Hughes, a ysgrifennodd y dôn ‘Cwm Rhondda’, i lawr y pwll yn ddeuddeg oed a chodi’n swyddog yng nglofa’r Great Western ym Mhontypridd.[[cite:" + _K + "jh]] Gweithwyr a wnaeth gerddoriaeth Cymru.",
    "## Caradog a’r Côr Mawr",
    "Yn 1870 symudodd Caradog i Dreorci yn y Rhondda a ffurfio côr meibion yno.[[cite:" + _K + "car]] Ddwy flynedd yn ddiweddarach daeth y cyfle a’i gwnaeth yn enwog. Roedd cystadleuaeth gorawl fawr i’w chynnal yn y Palas Grisial yn Llundain, yn agored i gorau gorau Prydain, a phenderfynodd cantorion y de gystadlu ynghyd.",
    "Ffurfiasant Undeb Corawl De Cymru: deuddeg côr llai wedi’u huno’n un, tua 460 o leisiau i gyd, o bob rhan o’r maes glo, a dewiswyd Caradog i’w harwain.[[cite:" + _K + "cor," + _K + "car]] Ymarferent yn eu cymoedd eu hunain a dod ynghyd ar gyfer y diwrnod mawr. Ar 10 Gorffennaf 1872, yn y Palas Grisial, enillodd y côr o 456 o leisiau o dde Cymru, yn erbyn cystadleuwyr a gynhwysai gôr o Lundain dan Joseph Proudman.[[cite:" + _K + "car]] A gwnaethant hynny eto: cofnoda Amgueddfa Cymru i Caradog arwain ei gôr o’r de i fuddugoliaeth yn y Palas Grisial ym mis Gorffennaf 1872 ac yn 1873 hefyd.[[cite:" + _K + "cor]]",
    "Aeth Cymru’n wyllt gan lawenydd. Rhoddwyd enw anrhydedd i’r côr, y Côr Mawr, a daeth Caradog yn arwr cenedlaethol.[[cite:" + _K + "car]] Pan fu farw ym Mhontypridd ym mis Rhagfyr 1897, fe’i claddwyd yn Aberdâr, a chodwyd ei gerflun gan Syr William Goscombe John ar y sgwâr yno, lle saif o hyd â’i faton i fyny.[[cite:" + _K + "car]] Mae pob côr Cymreig a aeth allan i gystadlu yn erbyn y byd ers hynny wedi cerdded yn ôl troed y Côr Mawr.",
    "## Treorci, y Rhondda a’r Frenhines Victoria",
    "Daeth Treorci, ym mhen uchaf y Rhondda Fawr, yn un o enwau mawr y canu Cymreig. Ym mis Gorffennaf 1883 enillodd dros ugain o ddynion o Gôr Cymysg Treorci y wobr gyntaf mewn eisteddfod fach yn y Red Cow yn Nhreorci, gan ganu ‘Myfanwy’, ac erbyn mis Hydref roedd Côr Meibion Treorci newydd yn ennill gwobrau ei hun.[[cite:" + _K + "tre]] Yn 1885 daeth William Thomas yn arweinydd iddo, a than ei arweiniad cododd y côr i’r brig.[[cite:" + _K + "tre]]",
    "!! indu-rhondda",
    "Ym mis Awst 1895 enillodd Treorci brif wobr y corau yn yr Eisteddfod Genedlaethol yn Llanelli. Dri mis yn ddiweddarach daeth yr anrhydedd fwyaf oll. Ar 29 Tachwedd 1895 rhoddodd y côr Berfformiad Brenhinol gerbron y Frenhines Victoria a’r teulu brenhinol yng Nghastell Windsor, ac ar 13 Rhagfyr anfonodd y Frenhines faton â gemau arno at William Thomas.[[cite:" + _K + "tre]] Roedd glowyr o’r Rhondda wedi canu i’r Frenhines yn ei chastell ei hun. Ym mis Ionawr 1896 dewisodd Thomas bump ar hugain o’i gantorion gorau i ffurfio’r Côr Meibion Cymreig Brenhinol, a gariodd enw’r cwm ymhell y tu hwnt i Gymru.[[cite:" + _K + "tre]]",
    "Roedd gan y Rhondda gorau mawr eraill hefyd. Sefydlwyd Cymdeithas Gerddorol y Rhondda yn 1878 â Thomas Stephen, codwr canu capel Bethesda yn y Ton, yn arweinydd, ac aeth côr meibion dan ei faton ar draws yr Iwerydd ac ennill y wobr yn eisteddfod Ffair y Byd yn Chicago yn 1893.[[cite:" + _K + "ste]] Roedd lleisiau Cymreig wedi curo’r byd yn America. O hynny ymlaen teithiai corau Cymru ymhellach o hyd, i ddinasoedd yr Unol Daleithiau a Chanada ac ar draws yr Ymerodraeth Brydeinig, a lle bynnag yr aent, deuai’r cymunedau Cymreig dramor allan i’w clywed.",
    "## Emynau’r Cymoedd",
    "Mae gan bob côr ei ffefrynnau, a daeth dau emyn yn anad dim yn ganeuon y côr meibion Cymreig a’r genedl gyfan. Y cyntaf yw ‘Calon Lân’. Ysgrifennwyd ei geiriau gan Daniel James, Gwyrosydd, gweithiwr haearn a thun o Dreboeth, a’u hargraffu yn ei gasgliad Caniadau Gwyrosydd yng Nghwmafan yn 1892; geilw’r Bywgraffiadur yr emyn yn hynod boblogaidd, sydd, os rhywbeth, yn rhy gymedrol.[[cite:" + _K + "dj]] Ei deisyfiad yw am galon lân, yn llawn daioni, yn hytrach na chyfoeth neu glod, ac fe’i cenir ym mhob gêm rygbi, pob priodas a phob angladd yng Nghymru.",
    "Yr ail yw’r dôn ‘Cwm Rhondda’, a ysgrifennwyd gan John Hughes, y swyddog glofa a’r codwr canu, ar gyfer cyrddau blynyddol Capel Rhondda, Pontypridd, yn 1907.[[cite:" + _K + "jh]] Wedi’i chanu ar emyn mawr William Williams Pantycelyn, ‘Arglwydd, arwain trwy’r anialwch’, neu yn Saesneg fel ‘Guide me, O thou great Jehovah’, mae wedi mynd o amgylch y byd, ac adwaenir ei ‘Bread of heaven’ esgynnol mewn lleoedd na chlywsant erioed am y Rhondda.",
    "Ochr yn ochr â’r emynau daeth y caneuon: ‘Myfanwy’, a ganodd Treorci i ennill ei wobr gyntaf yn 1883, yr anthem ‘Hen Wlad fy Nhadau’, y caneuon gwerin, y corawdau opera a darnau prawf mawr yr eisteddfod. Mae cyngerdd côr meibion yn hanes cyfan o gerddoriaeth Cymru mewn noson.",
    "## Treforys a’r Orffews",
    "Daeth rhai o’r corau enwocaf oll yn ddiweddarach. Ym mis Ebrill 1935, yn Nhreforys ger Abertawe, cynhaliodd yr arweinydd Ivor E. Sims ymarfer cyntaf côr newydd, Côr Orffews Treforys.[[cite:" + _K + "orph]] Enillodd ei Eisteddfod Genedlaethol gyntaf yn 1937 ac aeth ymlaen i fod yn un o gorau mwyaf adnabyddus y byd, yn recordio, yn darlledu ac yn teithio ymhell ac agos.[[cite:" + _K + "orph-hist," + _K + "orph-mmvc," + _K + "orph]]",
    "!! holy-tabernacl",
    "Roedd Treforys yn gartref addas. Dyma’r dref lle bu Daniel James yn gweithio yn y gwaith haearn a lle bu farw yn 1920,[[cite:" + _K + "dj]] ac yma mae’r Tabernacl, y capel mawr a elwir yn aml yn eglwys gadeiriol Anghydffurfiaeth Cymru. Yn 1963 prynodd yr Orffews hen gapel Nasareth yn y dref a’i wneud yn gartref i’r côr, Neuadd Goffa Ivor E. Sims.[[cite:" + _K + "orph-hist," + _K + "orph-naz]] Felly daeth y stori’n gylch cyfan: gwnaeth y corau a aned yn y capeli eu cartref mewn capel unwaith eto.",
    "## Y Corau Heddiw",
    "Mae’r byd wedi newid o gwmpas y corau. Caeodd y pyllau, aeth y gweithfeydd haearn a thun, a chaeodd llawer capel ei ddrysau. Eto mae corau meibion Cymru yma o hyd. Mae Treorci, Treforys a sgoriau o gorau eraill yn dal i ymarfer ddwy noson yr wythnos, yn dal i gystadlu yn yr Eisteddfod Genedlaethol, ac yn dal i deithio i ganu lle bynnag y gofynnir iddynt.",
    "!! place-stadiwm",
    "Canant mewn priodasau ac angladdau, mewn cyngherddau mewn capeli ac eglwysi cadeiriol, yn Neuadd Albert yn Llundain pan ddaw corau Cymru ynghyd yno yn eu cannoedd, ac yn y stadiwm genedlaethol yng Nghaerdydd, lle mae saith deg mil o bobl yn cydio yn ‘Calon Lân’ a ‘Cwm Rhondda’ cyn gêm a’r sain yn rholio allan dros y ddinas. Ffurfiwyd corau newydd, ymunodd cantorion iau â’r hen rai, ac mae corau merched a chorau cymysg yn ffynnu ochr yn ochr â hwy.",
    "Yr hyn nad yw wedi newid yw’r ysbryd. Adeiladwyd y corau gan bobl gyffredin a ddysgodd eu hunain i ddarllen cerddoriaeth yn festrïoedd eu capeli, a ganai ar ôl shifft dan ddaear, ac a gurodd oreuon Prydain yn y Palas Grisial a chanu i frenhines yn Windsor. Bob tro y saif côr Cymreig i ganu, mae’n cario hynny i gyd gydag ef.",
    "## Darllen Rhagor",
    "Mae gan y Bywgraffiadur Cymreig hanes bywydau Caradog, Ieuan Gwyllt, Eleazar Roberts, Thomas Stephen, Gwyrosydd a John Hughes, i’w darllen am ddim ar-lein. Adrodda Valleys of Song Gareth Williams yr holl hanes am gerddoriaeth a chymdeithas yng Nghymru o 1840 hyd 1914. Mae Côr Meibion Treorci a Chôr Orffews Treforys ill dau yn adrodd eu hanes eu hunain ar eu gwefannau, ac mae gan Gasgliadau Ar-lein Amgueddfa Cymru y llun o Garadog a’r Côr Mawr.",
    "Y côr meibion Cymreig yw sain y genedl ei hun. Fe’i gwnaed yn y capel, fe’i dysgwyd gan y sol-ffa, fe’i profwyd yn yr eisteddfod, ac fe’i cariwyd allan o’r pyllau a’r gweithfeydd gan ddynion a chanddynt bob rheswm i fod yn flinedig ac a ddewisodd ganu yn lle hynny. Pan fydd côr Cymreig yn agor ‘Calon Lân’, mae’r Côr Mawr yn y Palas Grisial, Treorci yn Windsor a phob capel ym mhob cwm yn canu gydag ef, ac mae gwlad y gân yn dal i ganu.",
]

STORY = dict(id="male-voice-choirs", era="industrial", art="book", mins=10, figs={},
  people=["caradog-griffith-rhys-jones", "daniel-james-gwyrosydd"], places=[],
  links=[("story-ivor-the-engine-wales.html", "Ivor the Engine", "Ivor the Engine"),
         ("person-caradog-griffith-rhys-jones.html", "Caradog (Griffith Rhys Jones)", "Caradog (Griffith Rhys Jones)"),
         ("person-daniel-james-gwyrosydd.html", "Daniel James (Gwyrosydd)", "Daniel James (Gwyrosydd)"),
         ("story-chapels.html", "Chapels of Wales", "Capeli Cymru"),
         ("story-eisteddfod.html", "The Eisteddfod", "Yr Eisteddfod"),
         ("story-coal.html", "Coal: the fuel of an empire", "Glo: tanwydd ymerodraeth"),
         ("person-joseph-parry.html", "Joseph Parry", "Joseph Parry")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The Welsh male voice choirs grew from the chapels, where singers learned to read music by the tonic sol-fa, and from the coal, iron and tinplate towns: from Caradog’s Côr Mawr at the Crystal Palace in 1872 and Treorchy before Queen Victoria in 1895 to the Morriston Orpheus, ‘Calon Lân’, ‘Cwm Rhondda’ and the choirs of today.",
  sumCy="Tyfodd corau meibion Cymru o’r capeli, lle dysgodd cantorion ddarllen cerddoriaeth drwy ddull y tonic sol-ffa. Mae’r erthygl yn dilyn y traddodiad o Gôr Mawr Caradog yn y Palas Grisial yn 1872 a chôr Treorci gerbron y Frenhines Victoria yn 1895 hyd at Gôr Orffews Treforys a chorau heddiw.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "male-voice-choirs": dict(cy_slug="corau-meibion", picture="c:Old photographs of the Moelwyn Male Voice Party, 1907, and a Blaenau Ffestiniog choir (1472334).jpg",
        related=["chapels", "eisteddfod", "coal", "iron-and-tinplate"],
        subjects=[], dwb=[],
        refs=[(_B, "Gareth Williams", "Valleys of Song: Music and Society in Wales, 1840–1914", "University of Wales Press, 1998",
               "The full history of the choirs, the chapels, the sol-fa and the eisteddfod in industrial Wales.",
               "Hanes llawn y corau, y capeli, y sol-ffa a’r eisteddfod yng Nghymru ddiwydiannol.", ""),
              (_W, "Robert David Griffith", "JONES, GRIFFITH RHYS (Caradog)", "Dictionary of Welsh Biography, 1959",
               "The life of Caradog and the Côr Mawr’s victory at the Crystal Palace.",
               "Bywyd Caradog a buddugoliaeth y Côr Mawr yn y Palas Grisial.", _CAR),
              (_W, "Robert David Griffith", "ROBERTS, JOHN (Ieuan Gwyllt)", "Dictionary of Welsh Biography, 1959",
               "The tune book of 1859, the sol-fa edition and the singing festivals.",
               "Llyfr tonau 1859, yr argraffiad sol-ffa a’r gwyliau canu.", _IEU),
              (_W, "Treorchy Male Choir", "History, 1883–1943", "online",
               "Myfanwy in 1883, Llanelli and Windsor in 1895, and the Royal Welsh Male Choir.",
               "Myfanwy yn 1883, Llanelli a Windsor yn 1895, a’r Côr Meibion Cymreig Brenhinol.", _TRE),
              (_W, "Morriston Orpheus Choir", "About – The Morriston Orpheus", "online",
               "The founding of the Orpheus in April 1935 under Ivor E. Sims, and the choir today.",
               "Sefydlu’r Orffews ym mis Ebrill 1935 dan Ivor E. Sims, a’r côr heddiw.", _ORPH),
              (_W, "John Ball", "Nazareth Chapel, Morriston", "People’s Collection Wales",
               "The chapel the Orpheus bought in 1963 and made its home, the Ivor E. Sims Memorial Hall.",
               "Y capel a brynodd yr Orffews yn 1963 a’i wneud yn gartref, Neuadd Goffa Ivor E. Sims.", "https://www.peoplescollection.wales/items/1602661")]),
}
