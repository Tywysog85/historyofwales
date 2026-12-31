"""Thin sections joined into full chapters, group n6 (31 Dec 2026). How the tables work: src/joined.py."""
JOIN = {}
MOVE = {}
FIX = {}

JOIN["event:The Pennal Letter"] = (23, [
    (None, [0]), (17, [17]), (12, [12, 13]), (14, [4, 1, 6, 14, 5, 2, 16]), (15, [15]), (18, [18]), (19, [19]), (21, [21]),
    (20, [20, 7, 9, 3, 8, 10]), (22, [22, 11])])
MOVE["event:The Pennal Letter"] = [
    ("!! church", "after", "The letter came out of a synod"),
    ("Pennal lies near Machynlleth", "before", "The place where all this was settled"),
]
FIX["event:The Pennal Letter"] = [
    ("## What Owain Asked of the Pope", "## What Owain Asked For"),
    ("## Yr hyn a ofynnodd Owain gan y Pab", "## Yr hyn y gofynnodd Owain amdano"),
    ("The letter written in that small village belonged to", "The letter to Charles belonged to"),
    ("Roedd y llythyr a ysgrifennwyd yn y pentref bach hwnnw’n rhan", "Roedd y llythyr at Siarl yn rhan"),
    ("Owain promised to recognise Benedict XIII as pope. In return Wales would have its own church, with clergy who could serve in Welsh, and St Davids would be its archbishopric.",
     "In return for his promise to recognise Benedict XIII as pope, Wales would have its own church, with clergy who could serve in Welsh, and St Davids would once more be the seat of its archbishop."),
    ("Addawodd Owain gydnabod Bened XIII yn bab. Yn gyfnewid câi Cymru ei heglwys ei hun, gyda chlerigwyr a fedrai wasanaethu yn Gymraeg, a Thyddewi yn archesgobaeth iddi.",
     "Yn gyfnewid am ei addewid i gydnabod Bened XIII yn bab, câi Cymru ei heglwys ei hun, gyda chlerigwyr a fedrai wasanaethu yn Gymraeg, a byddai Tyddewi unwaith eto yn sedd ei harchesgob."),
    ("He asked the pope for much more", "Owain asked the pope for much more"),
    ("Gofynnodd gan y pab am lawer mwy", "Gofynnodd Owain i’r pab am lawer mwy"),
    ("Owain asked that all his supporters", "He asked that all his supporters"),
    ("Gofynnodd Owain am faddeuant", "Gofynnodd am faddeuant"),
    ("The two universities asked for at Pennal, one in the north and one in the south, were", "The two universities asked for at Pennal were"),
    ("Y ddwy brifysgol y gofynnwyd amdanynt ym Mhennal, un yn y gogledd ac un yn y de, oedd", "Y ddwy brifysgol y gofynnwyd amdanynt ym Mhennal oedd"),
    ("Owain was taking up a cause two centuries old.", "In asking for an archbishop at St Davids, Owain was taking up a cause two centuries old."),
    ("Achos dwy ganrif oed yr oedd Owain yn ei godi.", "Wrth ofyn am archesgob yn Nhyddewi, achos dwy ganrif oed yr oedd Owain yn ei godi."),
    # short paragraphs run together
    ("Wales would also have two universities, one in the north and one in the south.[[cite:g20-guardian-drakeford,g02-bbc-wales-ch10]]", ""),
    ("Byddai gan Gymru hefyd ddwy brifysgol, un yn y gogledd ac un yn y de.[[cite:g20-guardian-drakeford,g02-bbc-wales-ch10]]", ""),
    ("Behind the plan was probably his chancellor Gruffudd Young.[[cite:g20-canolfan-pennal,g20-guardian-drakeford,g02-bbc-wales-ch10,gl-young-dwb]]",
     "Behind the plan was probably his chancellor Gruffudd Young.[[cite:g20-canolfan-pennal,g20-guardian-drakeford,g02-bbc-wales-ch10,gl-young-dwb]] The archbishop’s province would reach well beyond Wales, taking in Exeter, Bath, Hereford, Worcester, Coventry and Lichfield.[[cite:k5-ogs-pennal]]"),
    ("St Davids was to be the seat of an archbishop of Wales once more. His province would reach well beyond Wales, taking in Exeter, Bath, Hereford, Worcester, Coventry and Lichfield.[[cite:k5-ogs-pennal]]", ""),
    ("Y tu ôl i’r cynllun, yn ôl pob tebyg, roedd ei ganghellor Gruffudd Young.[[cite:g20-canolfan-pennal,g20-guardian-drakeford,g02-bbc-wales-ch10,gl-young-dwb]]",
     "Y tu ôl i’r cynllun, yn ôl pob tebyg, roedd ei ganghellor Gruffudd Young.[[cite:g20-canolfan-pennal,g20-guardian-drakeford,g02-bbc-wales-ch10,gl-young-dwb]] Byddai talaith yr archesgob yn ymestyn ymhell y tu hwnt i Gymru, gan gynnwys Caerwysg, Caerfaddon, Henffordd, Caerwrangon, Coventry a Chaerlwytgoed.[[cite:k5-ogs-pennal]]"),
    ("Roedd Tyddewi i fod yn sedd archesgob Cymru unwaith eto. Byddai ei dalaith yn ymestyn ymhell y tu hwnt i Gymru, gan gynnwys Caerwysg, Caerfaddon, Henffordd, Caerwrangon, Coventry a Chaerlwytgoed.[[cite:k5-ogs-pennal]]", ""),
    ("should be kept in Wales.[[cite:k5-ogs-pennal]]",
     "should be kept in Wales.[[cite:k5-ogs-pennal]] Wales would also have two universities, one in the north and one in the south.[[cite:g20-guardian-drakeford,g02-bbc-wales-ch10]] And he wrote that his nation had for many years been oppressed by “the fury of the barbarous Saxons”.[[cite:g20-canolfan-pennal]]"),
    ("In the letter Owain wrote that his nation had for many years been oppressed by “the fury of the barbarous Saxons”.[[cite:g20-canolfan-pennal]]", ""),
    ("gael ei gadw yng Nghymru.[[cite:k5-ogs-pennal]]",
     "gael ei gadw yng Nghymru.[[cite:k5-ogs-pennal]] Byddai gan Gymru hefyd ddwy brifysgol, un yn y gogledd ac un yn y de.[[cite:g20-guardian-drakeford,g02-bbc-wales-ch10]] Ac ysgrifennodd fod ei genedl ers blynyddoedd lawer wedi’i gormesu gan gynddaredd y Saeson barbaraidd.[[cite:g20-canolfan-pennal]]"),
    ("Yn y llythyr ysgrifennodd Owain fod ei genedl ers blynyddoedd lawer wedi’i gormesu gan gynddaredd y Saeson barbaraidd.[[cite:g20-canolfan-pennal]]", ""),
    ("## The Parchment in Paris", "## The Letter in Paris and Its Copies in Wales"),
    ("## Y memrwn ym Mharis", "## Y llythyr ym Mharis a’i gopïau yng Nghymru"),
    ("The letter that came out of their counsel is a long one.", "The letter itself is a long one."),
    ("Mae’r llythyr a ddaeth o’u cyngor yn un hir.", "Mae’r llythyr ei hun yn un hir."),
    ("In the national archives of France it is kept under the numbers J516 B.40 and J516.29.[[cite:g20-canolfan-pennal]]", ""),
    ("Yn archifau cenedlaethol Ffrainc fe’i cedwir dan y rhifau J516 B.40 a J516.29.[[cite:g20-canolfan-pennal]]", ""),
    ("acknowledged obedience to the pope.[[cite:t2a-brad-ms]]",
     "acknowledged obedience to the pope.[[cite:t2a-brad-ms]] In the national archives of France the letter is kept under the numbers J516 B.40 and J516.29.[[cite:g20-canolfan-pennal]]"),
    ("ufudd-dod i’r pab ynddo.[[cite:t2a-brad-ms]]",
     "ufudd-dod i’r pab ynddo.[[cite:t2a-brad-ms]] Yn archifau cenedlaethol Ffrainc cedwir y llythyr dan y rhifau J516 B.40 a J516.29.[[cite:g20-canolfan-pennal]]"),
    ("The letter is kept in the national archives of France. It came to", "The letter came to"),
    ("Cedwir y llythyr yn archifau cenedlaethol Ffrainc. Daeth i Lyfrgell", "Daeth y llythyr i Lyfrgell"),
    ("In 2009 copies were given to six Welsh institutions.", "Six institutions received them."),
    ("Yn 2009 rhoddwyd copïau i chwe sefydliad Cymreig.", "Chwe sefydliad a’u cafodd."),
    ("The place where all this was settled was a small one.", "The place where the letter was written was a small one."),
    ("Lle bach oedd y fan lle trefnwyd hyn oll.", "Lle bach oedd y fan lle ysgrifennwyd y llythyr."),
    ("Pennal lies near Machynlleth.[[cite:g20-bbc-pennal-2000]] Stones and bricks from the nearby Roman fort of Cefn Caer were used over the centuries to rebuild its church.[[cite:g20-castlewales-pennal]]", ""),
    ("Saif Pennal ger Machynlleth.[[cite:g20-bbc-pennal-2000]] Defnyddiwyd cerrig a briciau o gaer Rufeinig Cefn Caer gerllaw dros y canrifoedd i ailgodi ei heglwys.[[cite:g20-castlewales-pennal]]", ""),
    ("a fine view down the Dyfi to Cardigan Bay.[[cite:t3d-lewis-pennal]]",
     "a fine view down the Dyfi to Cardigan Bay.[[cite:t3d-lewis-pennal]] Stones and bricks from the fort were used over the centuries to rebuild the village church.[[cite:g20-castlewales-pennal]]"),
    ("i lawr y Ddyfi i Fae Ceredigion.[[cite:t3d-lewis-pennal]]",
     "i lawr y Ddyfi i Fae Ceredigion.[[cite:t3d-lewis-pennal]] Defnyddiwyd cerrig a briciau o’r gaer dros y canrifoedd i ailgodi eglwys y pentref.[[cite:g20-castlewales-pennal]]"),
    ("The place where the letter was written was a small one.", "Pennal, near Machynlleth, where the letter was written, is a small place.[[cite:g20-bbc-pennal-2000]]"),
    ("Lle bach oedd y fan lle ysgrifennwyd y llythyr.", "Lle bach yw Pennal, ger Machynlleth, lle ysgrifennwyd y llythyr.[[cite:g20-bbc-pennal-2000]]"),
]

JOIN["person:bleddyn-fardd"] = (12, [(None, [0]), (1, [1, 2, 3]), (5, [5, 4]), (7, [6, 7]), (8, [8]), (9, [9, 10, 11])])
FIX["person:bleddyn-fardd"] = [
    ("## Lords of Gwynedd and Edeirnion", "## Lords of Gwynedd, Edeirnion and the South"),
    ("## Arglwyddi Gwynedd ac Edeirnion", "## Arglwyddi Gwynedd, Edeirnion a’r De"),
    ("## The Elegy for Llywelyn", "## The Elegies for Owain Goch and Llywelyn"),
    ("## Y Farwnad i Lywelyn", "## Y Marwnadau i Owain Goch a Llywelyn"),
    ("## His Own Last Confession", "## His Last Confession and His Legacy"),
    ("## Ei Gyffes Olaf ei Hun", "## Ei Gyffes Olaf a’i Etifeddiaeth"),
]

JOIN["place:bodnant"] = (14, [(None, [0]), (2, [1, 2]), (3, [3, 4, 5]), (7, [6, 7, 8]), (10, [9, 10]), (13, [11, 12, 13])])
FIX["place:bodnant"] = [
    ("## Colonel Forbes and the Old Park", "## Colonel Forbes’s Park in the Vale of Conwy"),
    ("## Y Cyrnol Forbes a’r Hen Barc", "## Parc y Cyrnol Forbes yn Nyffryn Conwy"),
    ("## Henry Pochin and the Pinetum", "## Henry Pochin and Edward Milner"),
    ("## Henry Pochin a’r Pinetwm", "## Henry Pochin ac Edward Milner"),
    ("## The Dell", "## The Rhododendrons and the Dell"),
    ("## Y Dell", "## Y Rhododendronau a’r Dell"),
    ("## A Garden for Wales", "## The Garden Today"),
    ("## Gardd i Gymru", "## Yr Ardd Heddiw"),
    ("The garden was already known", "Pochin’s garden was already known"),
    ("Roedd yr ardd eisoes yn hysbys", "Roedd gardd Pochin eisoes yn hysbys"),
]

JOIN["person:non-evans"] = (13, [(None, [0]), (1, [1]), (2, [2]), (3, [3]), (6, [6]), (4, [4]), (5, [5, 7]), (8, [8]), (10, [9, 10]),
                                 (11, [11]), (12, [12])])
FIX["person:non-evans"] = [
    ("## Fifty Caps at the Arms Park", "## Fifty Caps and a Broken Leg"),
    ("## Hanner Cant o Gapiau ym Mharc yr Arfau", "## Hanner Cant o Gapiau a Choes wedi Torri"),
    ("## A Fourth Sport: Wrestling", "## 2010: The World Cup and a Fourth Sport"),
    ("## Pedwaredd Gamp: Reslo", "## 2010: Cwpan y Byd a Phedwaredd Gamp"),
    ("To get there she caught the bus from her village", "To get to Steadman’s she caught the bus from her village"),
    ("I gyrraedd yno daliai’r bws o’i phentref", "I gyrraedd clwb Steadman daliai’r bws o’i phentref"),
    ("the draw set her against the Indian wrestler Geeta in her first bout; Geeta went on", "the two met, as drawn, in her first bout; Geeta went on"),
]

JOIN["event:Victory at Hyddgen"] = (18, [(None, [0]), (13, [10, 13]), (15, [15]), (1, [1, 5, 16, 6]), (11, [4, 11]), (2, [14, 2]),
                                         (12, [7, 12]), (3, [3, 8, 9]), (17, [17])])
MOVE["event:Victory at Hyddgen"] = [("Near the Covenant Stones, John Morgan", "after", "The fight on the boggy moorland")]
FIX["event:Victory at Hyddgen"] = [
    ("no warrior lords living on the labour of others, Lloyd wrote, but worked the land themselves. J. E. Lloyd describes",
     "no warrior lords living on the labour of others, J. E. Lloyd wrote, but worked the land themselves. Lloyd describes"),
    ("ar lafur eraill oeddent, meddai Lloyd, ond pobl a weithiai’r tir eu hunain. Disgrifia J. E. Lloyd hwy",
     "ar lafur eraill oeddent, meddai J. E. Lloyd, ond pobl a weithiai’r tir eu hunain. Disgrifia Lloyd hwy"),
    # the odds and the ground go into the account of the fight
    ("Owain won against what seem to have been overwhelming odds. His opponents were mainly of the Flemish stock settled in Pembrokeshire, and the boggy mountain ground, little changed since, was no friend to an attacking force.[[cite:g19-bbc-hyddgen]]", ""),
    ("Enillodd Owain yn erbyn yr hyn a ymddengys yn llu llawer mwy. O’r dras Fflemaidd a ymsefydlodd yn Sir Benfro yr oedd y rhan fwyaf o’i elynion, ac nid oedd tir corsiog y mynydd, nad yw wedi newid fawr ers hynny, yn gyfaill i lu a ymosodai.[[cite:g19-bbc-hyddgen]]", ""),
    ("more than a legion of recruiting sergeants could have done.[[cite:g31-ogs-hyddgen]]",
     "more than a legion of recruiting sergeants could have done.[[cite:g31-ogs-hyddgen]] The odds against him seem to have been overwhelming, but the ground itself, little changed since, was no friend to an attacking force.[[cite:g19-bbc-hyddgen]]"),
    ("nag y gallai lleng o swyddogion recriwtio.[[cite:g31-ogs-hyddgen]]",
     "nag y gallai lleng o swyddogion recriwtio.[[cite:g31-ogs-hyddgen]] Ymddengys fod y llu yn ei erbyn yn llawer mwy, ond nid oedd y tir ei hun, nad yw wedi newid fawr ers hynny, yn gyfaill i lu a ymosodai.[[cite:g19-bbc-hyddgen]]"),
    ("Hyddgen was fought where Owain had chosen to make his stand. Bradley tells", "He had chosen where to make his stand. A. G. Bradley tells"),
    ("Ymladdwyd Hyddgen lle dewisasai Owain sefyll. Adrodda Bradley", "Owain ei hun a ddewisodd ble i sefyll. Adrodda A. G. Bradley"),
    ("A. G. Bradley, writing in 1901, told it", "Bradley, writing in 1901, told it"),
    ("Adroddodd A. G. Bradley, yn ysgrifennu yn 1901, yr hanes", "Adroddodd Bradley, yn ysgrifennu yn 1901, yr hanes"),
    # the Covenant Stones and the monument go to the battlefield
    (" Two blocks of white quartz above the Afon Hyddgen are called Glyndŵr’s Covenant Stones, where tradition holds that Owain “held parley, and made his covenant”.[[cite:g31-coflein-covenant,g19-bbc-hyddgen]] A monument to the battle now stands at the east end of the Nant-y-moch dam.[[cite:g31-coflein-hyddgen]]", ""),
    (" Gelwir dau faen o gwarts gwyn uwchben Afon Hyddgen yn Gerrig Cyfamod Glyndŵr, lle, yn ôl traddodiad, y bu Owain yn trafod ac yn gwneud ei gyfamod.[[cite:g31-coflein-covenant,g19-bbc-hyddgen]] Heddiw saif cofeb i’r frwydr ym mhen dwyreiniol argae Nant-y-moch.[[cite:g31-coflein-hyddgen]]", ""),
    ("Near the Covenant Stones, John Morgan",
     "Two blocks of white quartz above the Afon Hyddgen are called Glyndŵr’s Covenant Stones, where tradition holds that Owain “held parley, and made his covenant”.[[cite:g31-coflein-covenant,g19-bbc-hyddgen]] Near them, John Morgan"),
    ("Ger Cerrig y Cyfamod, awgryma",
     "Gelwir dau faen o gwarts gwyn uwchben Afon Hyddgen yn Gerrig Cyfamod Glyndŵr, lle, yn ôl traddodiad, y bu Owain yn trafod ac yn gwneud ei gyfamod.[[cite:g31-coflein-covenant,g19-bbc-hyddgen]] Yn eu hymyl, awgryma"),
    ("are the only source for it.[[cite:g31-coflein-hyddgen]]",
     "are the only source for it. A monument to the battle now stands at the east end of the Nant-y-moch dam.[[cite:g31-coflein-hyddgen]]"),
    ("yw’r unig ffynhonnell amdani.[[cite:g31-coflein-hyddgen]]",
     "yw’r unig ffynhonnell amdani. Heddiw saif cofeb i’r frwydr ym mhen dwyreiniol argae Nant-y-moch.[[cite:g31-coflein-hyddgen]]"),
    ("Until then the south had been slow to move.", "Until that summer the south had been slow to move."),
    ("Hyd hynny buasai’r de yn araf i symud.", "Hyd yr haf hwnnw buasai’r de yn araf i symud."),
    ("In October, in answer to Hyddgen, Henry IV led his troops on an expedition to Strata Florida.[[cite:k5-ogs-1401]]", ""),
    ("Ym mis Hydref, mewn ateb i Hyddgen, arweiniodd Harri IV ei filwyr ar ymgyrch i Ystrad Fflur.[[cite:k5-ogs-1401]]", ""),
    ("In October Henry IV led a great army", "In October, in answer to Hyddgen,[[cite:k5-ogs-1401]] Henry IV led a great army"),
    ("Ym mis Hydref arweiniodd Harri IV fyddin fawr", "Ym mis Hydref, mewn ateb i Hyddgen,[[cite:k5-ogs-1401]] arweiniodd Harri IV fyddin fawr"),
    ("In 1401 too, when the king’s army came looking for Owain, Llywelyn ap Gruffudd Fychan of Caeo, ‘a man very noble and bountiful’, led it",
     "When the king’s army came looking for Owain in 1401, Llywelyn ap Gruffudd Fychan of Caeo, in Adam of Usk’s words ‘a man very noble and bountiful’, led it"),
    ("Yn 1401 hefyd, pan ddaeth byddin y brenin i chwilio am Owain, arweiniodd Llywelyn ap Gruffudd Fychan o Gaeo, ‘gŵr bonheddig iawn a hael’, hi i’r cyfeiriad anghywir er mwyn",
     "Pan ddaeth byddin y brenin i chwilio am Owain yn 1401, fe’i harweiniwyd i’r cyfeiriad anghywir gan Lywelyn ap Gruffudd Fychan o Gaeo, ‘gŵr bonheddig iawn a hael’ yng ngeiriau Adda o Frynbuga, er mwyn"),
    ("Llywelyn ap Gruffudd Fychan of Caeo was a man of open hand. Adam of Usk called him ‘very noble and bountiful’, and said his household spent sixteen tuns of wine every year.[[cite:g03-adam-usk-1401]]", ""),
    ("in the king’s presence, and since 2001 his statue has stood there by the castle.", "in the king’s presence. He was a man of open hand, whose household, Adam said, spent sixteen tuns of wine every year. Since 2001 his statue has stood at Llandovery by the castle."),
    ("Gŵr llawagored oedd Llywelyn ap Gruffudd Fychan o Gaeo. Galwodd Adda o Frynbuga ef yn ‘fonheddig a hael iawn’, a dweud bod ei aelwyd yn gwario un ar bymtheg o dunelli gwin bob blwyddyn.[[cite:g03-adam-usk-1401]]", ""),
    ("ym mhresenoldeb y brenin, ac er 2001 mae ei gerflun yn sefyll yno wrth y castell.", "ym mhresenoldeb y brenin. Gŵr llawagored ydoedd, a’i aelwyd, meddai Adda, yn gwario un ar bymtheg o dunelli gwin bob blwyddyn. Er 2001 mae ei gerflun yn sefyll yn Llanymddyfri wrth y castell."),
    ("That summer also brought Owain into touch", "The summer of 1401 also brought Owain into touch"),
    ("Daeth yr haf hwnnw hefyd ag Owain", "Daeth haf 1401 hefyd ag Owain"),
    ("nas gwyddys, yn ystod haf 1401.", "nas gwyddys, yn ystod yr haf hwnnw."),
    ("during that summer of 1401.", "during that summer."),
    ("His statue at Llandovery shows an empty helmet", "It shows an empty helmet"),
    ("Mae ei gerflun yn Llanymddyfri yn dangos helm", "Mae’n dangos helm"),
]

JOIN["event:Wales in Magna Carta"] = (18, [(None, [0]), (10, [2, 10]), (15, [15]), (16, [16]), (3, [4, 3, 6]), (1, [9, 1, 5, 11]),
                                           (17, [12, 7, 17]), (13, [13]), (14, [8, 14])])
MOVE["event:Wales in Magna Carta"] = [("When John died in October 1216", "before", "Llywelyn held firm all the same")]
FIX["event:Wales in Magna Carta"] = [
    ("## The Parliament at Aberdyfi", "## War Again, and the Parliament at Aberdyfi"),
    ("## Y Senedd yn Aberdyfi", "## Rhyfel Eto, a’r Senedd yn Aberdyfi"),
    ("## Laws Made in Wales", "## The Charter Lives On"),
    ("## Cyfreithiau a Wnaed yng Nghymru", "## Y Siarter yn Parhau"),
    ("If the question of Arwystli shows how long the charter’s plan for Wales went on mattering, the summer of 1212 shows how the princes came to have a place in it at all.",
     "The summer of 1212 shows how the princes came to have a place in the charter at all."),
    ("Os yw cwestiwn Arwystli yn dangos am ba hyd y parhaodd cynllun y siarter i Gymru o bwys, mae haf 1212 yn dangos sut y daeth y tywysogion i gael lle ynddo o gwbl.",
     "Mae haf 1212 yn dangos sut y daeth y tywysogion i gael lle yn y siarter o gwbl."),
    ("ond cyrhaeddodd llythyrau’r brenin yn ei rybuddio", "ond cafodd y brenin lythyrau yn ei rybuddio"),
    ("The clause before it shows how carefully", "The next clause shows how carefully"),
    ("Mae’r cymal o’i flaen yn dangos", "Mae’r cymal nesaf yn dangos"),
    ("The charter lived on. The version", "The charter itself lived on. The version"),
    ("Parhaodd y siarter. Mae fersiwn", "Parhaodd y siarter ei hun. Mae fersiwn"),
]

JOIN["person:dominic-dale"] = (12, [(None, [0]), (1, [1]), (2, [2]), (3, [3]), (4, [4]), (5, [5]), (7, [6, 7]), (8, [8]), (9, [9]), (10, [10]),
                                    (11, [11])])
FIX["person:dominic-dale"] = [
    ("## The PTC and the Shoot Out", "## The Spaceman and the Shoot Out"),
    ("## Y PTC a’r Shoot Out", "## The Spaceman a’r Shoot Out"),
    ("On the strength of that run he turned professional the following year. In 1992 the professional circuit was thrown open to all comers, and Dominic Dale turned professional that year. It was the most famous intake",
     "On the strength of that run he turned professional the following year, 1992, when the professional circuit was thrown open to all comers. It was the most famous intake"),
    ("Ar sail y rhediad hwnnw trodd yn broffesiynol y flwyddyn ganlynol. Yn 1992 agorwyd y gylchdaith broffesiynol i bawb, a throdd Dominic Dale yn broffesiynol y flwyddyn honno. Dyma’r garfan",
     "Ar sail y rhediad hwnnw trodd yn broffesiynol y flwyddyn ganlynol, 1992, pan agorwyd y gylchdaith broffesiynol i bawb. Dyma’r garfan"),
    ("That spring he beat Andrew Higginson", "In the spring of 2014 he beat Andrew Higginson"),
    ("Y gwanwyn hwnnw curodd Andrew Higginson", "Yng ngwanwyn 2014 curodd Andrew Higginson"),
]

JOIN["place:pennal"] = (18, [(None, [0]), (8, [8, 9]), (10, [1, 10, 11]), (12, [12]), (2, [4, 2, 6]), (13, [13]), (14, [14]), (16, [16]),
                             (15, [15, 3, 7, 5]), (17, [17])])
FIX["place:pennal"] = [
    ("## The fort at Cefn Caer", "## The Roman Fort and the Parish"),
    ("## Y gaer yng Nghefn Caer", "## Y gaer Rufeinig a’r plwyf"),
    ("## The Yellow Seal", "## The Yellow Seal and the Letter Today"),
    ("## Y sêl felen", "## Y sêl felen a’r llythyr heddiw"),
    ("In the letter Owain offered to recognise Benedict XIII, the pope at Avignon, in return for the help of the King of France. Of the English he wrote that his nation had long been ‘oppressed by the fury of the barbarous Saxons’.[[cite:k5-ogs-pennal,g25-guardian-pennal,g25-canolfan-pennal]]", ""),
    ("Yn y llythyr cynigiodd Owain gydnabod Benedict XIII, y pab yn Avignon, yn gyfnewid am gymorth Brenin Ffrainc. Am y Saeson ysgrifennodd fod ei genedl ers tro wedi’i ‘gorthrymu gan gynddaredd y Sacsoniaid barbaraidd’.[[cite:k5-ogs-pennal,g25-guardian-pennal,g25-canolfan-pennal]]", ""),
    ("He pledged Wales to Pope Benedict XIII and set out a Wales with its own church",
     "In return for the king’s help he offered to recognise Benedict XIII, the pope at Avignon, and he set out a Wales with its own church"),
    ("Addawodd Gymru i’r Pab Bened XIII a gosod allan Gymru â’i heglwys ei hun",
     "Yn gyfnewid am gymorth y brenin cynigiodd gydnabod Bened XIII, y pab yn Avignon, a gosododd allan Gymru â’i heglwys ei hun"),
    ("a state apart from England.[[cite:g20-canolfan-pennal,k5-ogs-pennal,g25-bbc-pennal2000,g20-guardian-drakeford]]",
     "a state apart from England.[[cite:g20-canolfan-pennal,k5-ogs-pennal,g25-bbc-pennal2000,g20-guardian-drakeford]] Of the English he wrote that his nation had long been ‘oppressed by the fury of the barbarous Saxons’.[[cite:k5-ogs-pennal,g25-guardian-pennal,g25-canolfan-pennal]]"),
    ("yn wladwriaeth ar wahân i Loegr.[[cite:g20-canolfan-pennal,k5-ogs-pennal,g25-bbc-pennal2000,g20-guardian-drakeford]]",
     "yn wladwriaeth ar wahân i Loegr.[[cite:g20-canolfan-pennal,k5-ogs-pennal,g25-bbc-pennal2000,g20-guardian-drakeford]] Am y Saeson ysgrifennodd fod ei genedl ers tro wedi’i ‘gorthrymu gan gynddaredd y Sacsoniaid barbaraidd’.[[cite:k5-ogs-pennal,g25-guardian-pennal,g25-canolfan-pennal]]"),
    ("The letter, with Owain’s seal, is kept in the national archives of France in Paris. It came home for", "The letter came home for"),
    ("Cedwir y llythyr, gyda sêl Owain, yn archifau cenedlaethol Ffrainc ym Mharis. Daeth adref ar gyfer", "Daeth y llythyr adref ar gyfer"),
    ("The church is open every day as part", "The church of St Peter ad Vincula is open every day as part"),
    ("Mae’r eglwys ar agor bob dydd yn rhan", "Mae eglwys Sant Pedr ad Vincula ar agor bob dydd yn rhan"),
    # Lleucu Llwyd and her poet in one paragraph
    ("Pennal was the home of Lleucu Llwyd, beloved of the poet Llywelyn Goch ap Meurig Hen, who sang her elegy, Marwnad Lleucu Llwyd.[[cite:g72-gllg]]", ""),
    ("Pennal oedd cynefin Lleucu Llwyd, cariad y bardd Llywelyn Goch ap Meurig Hen, a ganodd ei marwnad, Marwnad Lleucu Llwyd.[[cite:g72-gllg]]", ""),
    ("Lleucu Llwyd’s poet, Llywelyn Goch ap Meurig Hen, was a man of Meirionnydd, of the gentry",
     "Pennal was the home of Lleucu Llwyd, beloved of the poet Llywelyn Goch ap Meurig Hen, who sang her elegy, Marwnad Lleucu Llwyd.[[cite:g72-gllg]] He was a man of Meirionnydd, of the gentry"),
    ("Gŵr o Feirionnydd oedd bardd Lleucu Llwyd, Llywelyn Goch ap Meurig Hen, o’r teulu",
     "Pennal oedd cynefin Lleucu Llwyd, cariad y bardd Llywelyn Goch ap Meurig Hen, a ganodd ei marwnad, Marwnad Lleucu Llwyd.[[cite:g72-gllg]] Gŵr o Feirionnydd oedd ef, o’r teulu"),
    ("It sets out a vision of a strong Wales", "The letter gives a vision of a strong Wales"),
    ("Mae’n gosod allan weledigaeth o Gymru gref", "Mae’r llythyr yn rhoi gweledigaeth o Gymru gref"),
]

JOIN["event:The Book of Taliesin"] = (22, [(None, [0]), (1, [1, 10, 2, 11, 7, 8]), (16, [16, 17]), (18, [18]), (19, [19]),
                                           (5, [4, 6, 3, 12, 5]), (13, [13, 14, 15]), (20, [20, 9]), (21, [21])])
FIX["event:The Book of Taliesin"] = [
    ("## The poems of Urien", "## What the Book Holds"),
    ("## Cerddi Urien", "## Beth sydd yn y llyfr"),
    ("## From Hengwrt to Aberystwyth", "## The Book’s Road to Aberystwyth"),
    ("## O Hengwrt i Aberystwyth", "## Taith y llyfr i Aberystwyth"),
    ("## Into Print", "## The Poems in Print and in History"),
    ("## I’r wasg", "## Y cerddi mewn print ac mewn hanes"),
    ("The odes sing of Urien Rheged, of his son Owain and of Gwallawg, with Urien’s victories at Argoed Llwyfain and Gwen Ystrad, and Yspeil",
     "The odes sing of Urien’s victories at Argoed Llwyfain and Gwen Ystrad, and of King Gwallawg too, and Yspeil"),
    ("Mae’r awdlau’n canu i Urien Rheged, i’w fab Owain ac i Wallawg, gyda buddugoliaethau Urien yn Argoed Llwyfain a Gwen Ystrad, ac mae Yspeil",
     "Mae’r awdlau’n canu am fuddugoliaethau Urien yn Argoed Llwyfain a Gwen Ystrad, ac i’r Brenin Gwallawg hefyd, ac mae Yspeil"),
    ("Beside the poems to Urien, with his battles at Gwen Ystrad and Argoed Llwyfain, the book holds", "Beside the poems to Urien the book holds"),
    ("Wrth ymyl y cerddi i Urien, gyda’i frwydrau yng Ngwen Ystrad ac Argoed Llwyfain, mae’r llyfr", "Wrth ymyl y cerddi i Urien mae’r llyfr"),
    # the date of Armes Prydein goes to the prophecy, the 1910 edition to the printed books
    ("Sir Ifor Williams dated Armes Prydein, the great prophecy of the book, to about 930, in the days of Æthelstan.[[cite:armes-williams]] Gwenogvryn Evans printed a fine edition of the book in 1910, a faithful copy of the original line by line.[[cite:g10-dwb-taliesin]]", ""),
    ("Dyddiodd Syr Ifor Williams Armes Prydein, proffwydoliaeth fawr y llyfr, i tua 930, yn nyddiau Æthelstan.[[cite:armes-williams]] Argraffodd Gwenogvryn Evans argraffiad gwych o’r llyfr yn 1910, yn gopi ffyddlon o’r gwreiddiol linell wrth linell.[[cite:g10-dwb-taliesin]]", ""),
    ("and Cad Goddeu, the Battle of the Trees.[[cite:g10-mj-taliesin,armes-williams,g01-mj-preiddeu]]",
     "and Cad Goddeu, the Battle of the Trees.[[cite:g10-mj-taliesin,armes-williams,g01-mj-preiddeu]] Sir Ifor Williams dated Armes Prydein to about 930, in the days of Æthelstan.[[cite:armes-williams]]"),
    ("a Chad Goddeu, Brwydr y Coed.[[cite:g10-mj-taliesin,armes-williams,g01-mj-preiddeu]]",
     "a Chad Goddeu, Brwydr y Coed.[[cite:g10-mj-taliesin,armes-williams,g01-mj-preiddeu]] Dyddiodd Syr Ifor Williams Armes Prydein i tua 930, yn nyddiau Æthelstan.[[cite:armes-williams]]"),
    ("In Ifor Williams’s judgement", "In Sir Ifor Williams’s judgement"),
    ("Ym marn Ifor Williams", "Ym marn Syr Ifor Williams"),
    ("as the oldest history of the Britons.", "as the oldest history of the Britons. In 1910 Gwenogvryn Evans printed a fine edition of the book itself, a faithful copy of the original line by line.[[cite:g10-dwb-taliesin]]"),
    ("â hanes hynaf y Brythoniaid.", "â hanes hynaf y Brythoniaid. Yn 1910 argraffodd Gwenogvryn Evans argraffiad gwych o’r llyfr ei hun, yn gopi ffyddlon o’r gwreiddiol linell wrth linell.[[cite:g10-dwb-taliesin]]"),
    ("It was at Hengwrt by 1655", "The Book of Taliesin was at Hengwrt by 1655"),
    ("Roedd yn yr Hengwrt erbyn 1655", "Roedd Llyfr Taliesin yn yr Hengwrt erbyn 1655"),
    ("ym Mheniarth a’i rhoi o’r diwedd", "ym Mheniarth, a’i roi o’r diwedd"),
    # the shining brow goes to Gwion Bach, the five poets and the grave to the poet of history
    ("The old text of Gwion Bach tells how he was reborn as a child ‘iesin ei dalcen’, with a shining brow, and so was named Taliesin.[[cite:ps-taliesin]] The Historia Brittonum names him",
     "The Historia Brittonum names Taliesin"),
    ("Mae hen chwedl Gwion Bach yn adrodd sut y’i ganed eilwaith yn blentyn ‘iesin ei dalcen’, ac felly y cafodd yr enw Taliesin.[[cite:ps-taliesin]] Mae’r Historia Brittonum yn ei enwi",
     "Mae’r Historia Brittonum yn enwi Taliesin"),
    ("who knew all things past, present and to come.[[cite:n0212a-dwb-taliesin]]",
     "who knew all things past, present and to come.[[cite:n0212a-dwb-taliesin]] The old text tells how he was reborn as a child ‘iesin ei dalcen’, with a shining brow, and so was given the name.[[cite:ps-taliesin]]"),
    ("a wyddai bob peth a fu, sydd ac a fydd.[[cite:n0212a-dwb-taliesin]]",
     "a wyddai bob peth a fu, sydd ac a fydd.[[cite:n0212a-dwb-taliesin]] Mae’r hen destun yn adrodd sut y’i ganed eilwaith yn blentyn ‘iesin ei dalcen’, ac felly y cafodd yr enw.[[cite:ps-taliesin]]"),
    # short paragraphs run together
    ("The poems open with initial letters that tend to alternate between red and green, though the scribe did not always keep to the pattern.[[cite:g19-mj-taliesin-contents]]", ""),
    ("Mae’r cerddi’n agor â phriflythrennau sy’n tueddu i newid rhwng coch a gwyrdd, er na chadwodd y copïydd at y patrwm bob tro.[[cite:g19-mj-taliesin-contents]]", ""),
    ("Its first leaf is lost. John Davies of Mallwyd copied it",
     "The poems open with initial letters that tend to alternate between red and green, though the scribe did not always keep to the pattern.[[cite:g19-mj-taliesin-contents]] The first leaf of the book is lost. John Davies of Mallwyd copied it"),
    ("Collwyd ei ddalen gyntaf. Copïodd John Davies o Fallwyd ef",
     "Mae’r cerddi’n agor â phriflythrennau sy’n tueddu i newid rhwng coch a gwyrdd, er na chadwodd y copïydd at y patrwm bob tro.[[cite:g19-mj-taliesin-contents]] Collwyd dalen gyntaf y llyfr. Copïodd John Davies o Fallwyd ef"),
]

JOIN["event:The letters come to Epynt"] = (13, [(None, [0]), (8, [8, 1]), (4, [4, 2, 12]), (9, [9]), (10, [10]), (6, [6, 11, 5]), (7, [3, 7])])
MOVE["event:The letters come to Epynt"] = [
    ("!! board", "before", "When the letters came, two hundred and nineteen"),
    ("For some, the farm was the whole story", "after", "Ivor Morgan had farmed Neuadd Llwyd"),
    ("Many believed they would come home", "after", "When Iorwerth Peate came up"),
]
FIX["event:The letters come to Epynt"] = [
    # the officer and the Plygain go into the story of the list
    ("In September 1939 an officer had come to take down the names of the farms. That Christmas morning the Plygain was sung at Capel y Babell.[[cite:ep-tomos]]", ""),
    ("Ym mis Medi 1939 roedd swyddog wedi dod i nodi enwau’r ffermydd. Y bore Nadolig hwnnw canwyd y Plygain yng Nghapel y Babell.[[cite:ep-tomos]]", ""),
    ("When the officer came to Cilieni school in September 1939, a few weeks after the new war began, the families",
     "In September 1939, a few weeks after the new war began, an officer came to Cilieni school to take down the names of the farms.[[cite:ep-tomos]] The families"),
    ("Pan ddaeth y swyddog i ysgol Cilieni ym Medi 1939, ychydig wythnosau wedi i’r rhyfel newydd ddechrau, nid oedd y teuluoedd",
     "Ym Medi 1939, ychydig wythnosau wedi i’r rhyfel newydd ddechrau, daeth swyddog i ysgol Cilieni i nodi enwau’r ffermydd.[[cite:ep-tomos]] Nid oedd y teuluoedd"),
    ("The following January the soldiers came back,",
     "That Christmas morning the Plygain was sung at Capel y Babell.[[cite:ep-tomos]] The following January the soldiers came back,"),
    ("Y mis Ionawr canlynol daeth y milwyr yn ôl,",
     "Y bore Nadolig hwnnw canwyd y Plygain yng Nghapel y Babell.[[cite:ep-tomos]] Y mis Ionawr canlynol daeth y milwyr yn ôl,"),
    # the month for the lambing is told once
    ("The notices told the families to be gone in the spring of 1940. They asked for time to finish the lambing, and the final day was set at 30 June.[[cite:ep-tomos,ep-nfu]]", ""),
    ("Dywedai’r rhybuddion fod y teuluoedd i fynd yng ngwanwyn 1940. Gofynasant am amser i orffen yr ŵyna, a phennwyd y diwrnod olaf ar 30 Mehefin.[[cite:ep-tomos,ep-nfu]]", ""),
    ("They were given another month, and that was all.[[cite:ep10-tomos-detail]]",
     "They were given another month to finish the lambing, and that was all.[[cite:ep10-tomos-detail]] The final day was set at 30 June.[[cite:ep-tomos,ep-nfu]] The letters gave the families a date; they could not give them back what they were losing."),
    ("Cawsant fis arall, a dyna’r cyfan.[[cite:ep10-tomos-detail]]",
     "Cawsant fis arall i orffen yr ŵyna, a dyna’r cyfan.[[cite:ep10-tomos-detail]] Pennwyd y diwrnod olaf ar 30 Mehefin.[[cite:ep-tomos,ep-nfu]] Rhoddodd y llythyrau ddyddiad i’r teuluoedd; ni allent roi’n ôl iddynt yr hyn yr oeddent yn ei golli."),
    ("‘It was war time, and there weren’t many options locally.’[[cite:ep10-nfu-families]] The letters gave the families a date; they could not give them back what they were losing.",
     "‘It was war time, and there weren’t many options locally.’[[cite:ep10-nfu-families]]"),
    ("‘Adeg rhyfel oedd hi, ac nid oedd llawer o ddewis yn lleol.’[[cite:ep10-nfu-families]] Rhoddodd y llythyrau ddyddiad i’r teuluoedd; ni allent roi’n ôl iddynt yr hyn yr oeddent yn ei golli.",
     "‘Adeg rhyfel oedd hi, ac nid oedd llawer o ddewis yn lleol.’[[cite:ep10-nfu-families]]"),
    ("Ivor Morgan had come to Neuadd Llwyd when he was eight", "Ivor had come to Neuadd Llwyd when he was eight"),
    ("Daethai Ivor Morgan i Neuadd Llwyd", "Daethai Ivor i Neuadd Llwyd"),
    # the last day
    ("When Iorwerth Peate came up to measure and photograph the homes on the last day, one young woman asked him", "One young woman asked him"),
    ("Pan ddaeth Iorwerth Peate i fyny i fesur a ffotograffu’r cartrefi ar y diwrnod olaf, gofynnodd un wraig ifanc iddo", "Gofynnodd un wraig ifanc iddo"),
    ("Many believed they would come home when the war was over. Thomas Morgan went back every day to his house, Glandŵr",
     "One of them was Thomas Morgan. He went back every day to his house, Glandŵr"),
    ("Credai llawer y deuent adref pan fyddai’r rhyfel drosodd. Âi Thomas Morgan yn ôl", "Un ohonynt oedd Thomas Morgan. Âi yn ôl"),
    # the names close the page
    (" The families who read the letters of 2 March 1940 took the names of their farms with them wherever they went, and more than eighty years later their grandchildren still know them.", ""),
    (" Aeth y teuluoedd a ddarllenodd lythyrau 2 Mawrth 1940 ag enwau eu ffermydd gyda nhw i ble bynnag yr aethant, a thros wyth deg mlynedd yn ddiweddarach mae eu hwyrion yn dal i’w gwybod.", ""),
    ("was published again by Y Lolfa in 2023.[[cite:ep-review-hughes]]",
     "was published again by Y Lolfa in 2023.[[cite:ep-review-hughes]] The families who read the letters of 2 March 1940 took the names of their farms with them wherever they went, and more than eighty years later their grandchildren still know them."),
    ("eto gan Y Lolfa yn 2023.[[cite:ep-review-hughes]]",
     "eto gan Y Lolfa yn 2023.[[cite:ep-review-hughes]] Aeth y teuluoedd a ddarllenodd lythyrau 2 Mawrth 1940 ag enwau eu ffermydd gyda nhw i ble bynnag yr aethant, a thros wyth deg mlynedd yn ddiweddarach mae eu hwyrion yn dal i’w gwybod."),
]

# the reader's mends (31 Dec 2026)
for _k, _f in {
    "event:The Pennal Letter": [
        ("Bradley says that Owain now wrote to Charles", "A. G. Bradley says that Owain now wrote to Charles"),
        ("Dywed Bradley fod Owain bellach yn ysgrifennu at Siarl", "Dywed A. G. Bradley fod Owain bellach yn ysgrifennu at Siarl"),
        ("A. G. Bradley explains that it was", "Bradley explains that it was"),
        ("Mae A. G. Bradley yn egluro", "Mae Bradley yn egluro")],
    "event:Victory at Hyddgen": [
        ("## The Standard on Pumlumon", "## Harsh Laws and the Standard on Pumlumon"),
        ("## Y faner ar Bumlumon", "## Cyfreithiau caled a’r faner ar Bumlumon"),
        ("The men who marched against him came", "The men who marched against Owain came"),
        ("Deuai’r gwŷr a fartsiodd yn ei erbyn o deuluoedd", "Deuai’r gwŷr a fartsiodd yn erbyn Owain o deuluoedd")],
    "event:Wales in Magna Carta": [
        ("Watkin took up those words.", "Thomas Glyn Watkin took up those words in his lecture."),
        ("Cydiodd Watkin yn y geiriau hynny.", "Cydiodd Thomas Glyn Watkin yn y geiriau hynny yn ei ddarlith.")],
    "place:pennal": [
        ("Four centuries after Owain’s synod, Samuel Lewis", "In 1849, four centuries after Owain’s synod, Samuel Lewis"),
        ("Bedair canrif wedi synod Owain, cafodd Samuel Lewis", "Yn 1849, bedair canrif wedi synod Owain, cafodd Samuel Lewis")],
    "event:The Book of Taliesin": [
        ("In Skene’s English it runs", "In W. F. Skene’s English it runs"),
        ("Yn Saesneg Skene mae’n rhedeg", "Yn Saesneg W. F. Skene mae’n rhedeg"),
        ("W. F. Skene explains", "Skene explains"),
        ("eglura W. F. Skene", "eglura Skene"),
        ("That understanding was the life’s work", "That understanding of the two Taliesins was the life’s work"),
        ("oedd y ddealltwriaeth honno.", "oedd y ddealltwriaeth honno o’r ddau Daliesin.")],
    "event:The letters come to Epynt": [
        ("gave the farms numbers instead of names.", "gave the farms numbers instead of names: Farm 1, Farm 2."),
        ("rifau i’r ffermydd yn lle enwau.", "rifau i’r ffermydd yn lle enwau: Fferm 1, Fferm 2."),
        ("yng nghanol yr wyna", "yng nghanol yr ŵyna")],
}.items():
    FIX[_k] = FIX.get(_k, []) + _f
# two pictures set beside the paragraphs they show
MOVE["person:non-evans"] = MOVE.get("person:non-evans", []) + [
    ("!! armspark", "after", "She came home from New Zealand to a milestone"),
    ("!! brewery", "after", "In February 2010 she scored a try"),
]
