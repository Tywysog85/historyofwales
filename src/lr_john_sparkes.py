"""John Sparkes of West Cross, Swansea, comedian and actor: a long read (story-john-sparkes-comedian.html,
/en/long-reads/john-sparkes-comedian, /cy/erthyglau/john-sparkes-comedian). A living person: his public work only, nothing about his family.

Read for this page (no Wikipedia): BBC News (an interview, 2017); Absolutely Productions (interviews of 2005 and 2014, news of 2013
to 2015, and the page on Siadwel); his agent, Vivienne Clore; the British Comedy Guide (his credits, and the pages on Naked Video,
Absolutely, The Absolutely Radio Show, Siadwel and Shaun the Sheep); Chortle; UK Broadcast News on the BAFTA Cymru Awards, 2001;
Absolutely Andy; Cartoon Brew, 2026; Sky. Pontypandy, Mumbles and Fishguard: the site's own sources.
Birthday: 9 January 1954 (BBC News and the British Comedy Guide).
Dates that differ: BBC News puts his start in Naked Video in 1984; the series began on 12 May 1986 (British Comedy Guide), and the page
says 1986. The third Siadwel radio series is 2016 in one BCG list and 2017 in another, so the page gives the start, 2014, and the number of series.
"""
from lrkit import CC0, PD, SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-js-")
_BB = "https://www.bbc.co.uk/news/uk-wales-39719084"
_A14 = "https://www.absolutely.biz/siadwel-retuns-friday-21st-march-on-bbc-radio-wales"
_A05 = "https://www.absolutely.biz/interview-with-pete-baikie-and-john-sparkes/"
_ASI = "https://absolutely.biz/portfolio/siadwel"
_A13 = "https://www.absolutely.biz/john-sparkes-to-return-as-siadwel-for-2-live-recordings-in-wales/"
_A15 = "https://www.absolutely.biz/siadwel-returns-for-the-second-time-starting-friday-10th-july-at-630pm-on-bbc-radio-wales/"
_VC = "https://www.vivienneclore.com/john-sparkes"
_BG = "https://www.comedy.co.uk/people/john_sparkes/"
_NV = "https://www.comedy.co.uk/tv/naked_video/"
_AB = "https://www.comedy.co.uk/tv/absolutely/"
_AR = "https://www.comedy.co.uk/radio/absolutely_radio_show/"
_SI = "https://www.comedy.co.uk/radio/siadwell/"
_S3 = "https://www.comedy.co.uk/radio/siadwell/episodes/3/1/"
_SM = "https://www.comedy.co.uk/film/shaun_the_sheep_movie/"
_SH = "https://www.comedy.co.uk/tv/shaun_the_sheep/"
_CH = "https://www.chortle.co.uk/review/2006/01/01/34560/absolutely_presents_john_sparkes_and_pete_baikie"
_RF = "https://www.4rfv.co.uk/industrynews/3368/winners_of_bafta_cymru_awards_announced"
_AA = "https://www.absolutelyandy.com/absolutely/what/index.htm"
_CB = "https://www.cartoonbrew.com/feature-film/shaun-the-sheep-the-beast-of-mossy-bottom-trailer-263546.html"
_SK = "https://www.sky.com/watch/shaun-the-sheep-the-beast-of-mossy-bottom"
_SR = "https://screenrant.com/shaun-sheep-2-movie-voice-cast-character-guide/"

FIGS = {
    "js-grand": fig("Grand Theatre - geograph.org.uk - 1485009.jpg", "Colin Smith", SA2,
        "The Grand Theatre in Swansea, where John Sparkes and his friends put on a sketch they had written",
        "Theatr y Grand yn Abertawe, lle perfformiodd John Sparkes a’i ffrindiau sgets o’u gwaith eu hunain", 480, 640),
    "js-mumbles": fig("The Mumbles light house, Glamorganshire (1130083).jpg", "National Library of Wales", CC0,
        "The Mumbles lighthouse in an old engraving: his first job was in the bank at Mumbles",
        "Goleudy’r Mwmbwls mewn hen engrafiad: yn y banc yn y Mwmbwls y cafodd ei swydd gyntaf", 1000, 678),
    "js-fishguard": fig("Fishguard Harbour.JPG", "Tim A Lee", PD,
        "The old harbour at Fishguard, in Pembrokeshire, the town from which Hugh Pugh reports",
        "Yr hen harbwr yn Abergwaun, sir Benfro, y dref y mae Hugh Pugh yn adrodd ohoni", 1024, 768),
}

CITES = dict([
    _src("bbc", "BBC News, 8 June 2017", "BBC News, 8 Mehefin 2017", "Peppa Pig: Comedian John Sparkes behind cartoon voices", "BBC News, Wales", "BBC News, Cymru",
         "Born in Swansea on 9 January 1954, brought up in West Cross; the Gang Show, the bank, the degree and the classroom; the vegetarian restaurant; Peppa Pig, voice by voice.",
         "Ganed yn Abertawe ar 9 Ionawr 1954, magwyd yn West Cross; y Gang Show, y banc, y radd a’r ystafell ddosbarth; y bwyty llysieuol; Peppa Pig, lais wrth lais.", _BB),
    _src("again", "Absolutely Productions, 2014", "Absolutely Productions, 2014", "Siadwel returns: an interview with John Sparkes", "Absolutely Productions, 19 March 2014", "Absolutely Productions, 19 Mawrth 2014",
         "How Siadwel came back; Gravel, the school and the poems; the four episodes.", "Sut y daeth Siadwel yn ôl; Gravel, yr ysgol a’r cerddi; y pedair pennod.", _A14),
    _src("tins", "Absolutely Productions, 2005", "Absolutely Productions, 2005", "Interview with Pete Baikie and John Sparkes", "Absolutely Productions", "Absolutely Productions",
         "The film cans in the HTV basement, Hugh Pugh, and Frank Hovis at Edinburgh.", "Y caniau ffilm yn seler HTV, Hugh Pugh, a Frank Hovis yng Nghaeredin.", _A05),
    _src("siad", "Absolutely Productions, Siadwel", "Absolutely Productions, Siadwel", "Siadwel, by John Sparkes", "Absolutely Productions", "Absolutely Productions",
         "The bank at Mumbles, the cabaret years, Naked Video, six series of Barry Welsh, Peppa Pig, and four Welsh BAFTAs.",
         "Y banc yn y Mwmbwls, blynyddoedd y cabaret, Naked Video, chwe chyfres Barry Welsh, Peppa Pig, a phedair BAFTA Cymru.", _ASI),
    _src("club", "Absolutely Productions, 2013", "Absolutely Productions, 2013", "John Sparkes to return as Siadwel for two live recordings in Wales", "Absolutely Productions, 29 November 2013", "Absolutely Productions, 29 Tachwedd 2013",
         "The recordings at the BBC Club in Cardiff.", "Y recordiadau yng Nghlwb y BBC yng Nghaerdydd.", _A13),
    _src("horribly", "Absolutely Productions, 2015", "Absolutely Productions, 2015", "Siadwel returns for the second time", "Absolutely Productions, 6 July 2015", "Absolutely Productions, 6 Gorffennaf 2015",
         "Dai Horribly and the man who invented the No Smoking sign.", "Dai Horribly a’r dyn a ddyfeisiodd yr arwydd Dim Ysmygu.", _A15),
    _src("clore", "Vivienne Clore", "Vivienne Clore", "John Sparkes", "Vivienne Clore, his agent", "Vivienne Clore, ei asiant",
         "The four Welsh BAFTAs, year by year; Ghost Story; the voices of the stop-frame Fireman Sam.", "Y pedair BAFTA Cymru, fesul blwyddyn; Ghost Story; lleisiau’r Fireman Sam stop-symud.", _VC),
    _src("guide", "British Comedy Guide, John Sparkes", "British Comedy Guide, John Sparkes", "John Sparkes", "British Comedy Guide", "British Comedy Guide",
         "His credits from 1986 to 2026, and the nomination at Edinburgh in 1987.", "Ei gredydau o 1986 hyd 2026, a’r enwebiad yng Nghaeredin yn 1987.", _BG),
    _src("naked", "British Comedy Guide, Naked Video", "British Comedy Guide, Naked Video", "Naked Video", "British Comedy Guide", "British Comedy Guide",
         "First shown on BBC 2 on 12 May 1986; five series, to 1991.", "Dangoswyd gyntaf ar BBC 2 ar 12 Mai 1986; pum cyfres, hyd 1991.", _NV),
    _src("abso", "British Comedy Guide, Absolutely", "British Comedy Guide, Absolutely", "Absolutely", "British Comedy Guide", "British Comedy Guide",
         "First shown on Channel 4 on 23 May 1989; the six performers and their characters.", "Dangoswyd gyntaf ar Channel 4 ar 23 Mai 1989; y chwe pherfformiwr a’u cymeriadau.", _AB),
    _src("radio", "British Comedy Guide, The Absolutely Radio Show", "British Comedy Guide, The Absolutely Radio Show", "The Absolutely Radio Show", "British Comedy Guide", "British Comedy Guide",
         "The reunion of 2013, its award, and the radio series that followed.", "Aduniad 2013, ei wobr, a’r gyfres radio a ddilynodd.", _AR),
    _src("shad", "British Comedy Guide, Siadwel", "British Comedy Guide, Siadwel", "Siadwel", "British Comedy Guide", "British Comedy Guide",
         "How to say the name; three series on BBC Radio Wales.", "Sut i ddweud yr enw; tair cyfres ar BBC Radio Wales.", _SI),
    _src("sheep", "British Comedy Guide, Shaun the Sheep", "British Comedy Guide, Shaun the Sheep", "Shaun the Sheep", "British Comedy Guide", "British Comedy Guide",
         "From 2007: seven series, and Bitzer and the Farmer with their ‘formal, fun-free ways’.", "O 2007: saith cyfres, a Bitzer a’r Ffermwr a’u ffyrdd ffurfiol, di-hwyl.", _SH),
    _src("nan", "British Comedy Guide, Siadwel, series 3", "British Comedy Guide, Siadwel, cyfres 3", "Births, Deaths, Marriages and Shopping", "British Comedy Guide", "British Comedy Guide",
         "Nan and the balaclava.", "Nan a’r balaclafa.", _S3),
    _src("city", "British Comedy Guide, Shaun the Sheep Movie", "British Comedy Guide, Shaun the Sheep Movie", "Shaun the Sheep Movie", "British Comedy Guide", "British Comedy Guide",
         "The Farmer is taken away, and Shaun, Bitzer and the flock go to the Big City to rescue him.", "Mae’r Ffermwr yn cael ei gludo ymaith, a Shaun, Bitzer a’r praidd yn mynd i’r Ddinas Fawr i’w achub.", _SM),
    _src("chortle", "Chortle, Edinburgh 2005", "Chortle, Caeredin 2005", "Absolutely Presents John Sparkes and Pete Baikie", "Chortle", "Chortle",
         "Siadwel’s ‘wonderfully abrupt comic verses’, and a ventriloquist with a brick.", "Penillion swta Siadwel, a thafleisydd â bricsen.", _CH),
    _src("bafta", "UK Broadcast News, 26 June 2001", "UK Broadcast News, 26 Mehefin 2001", "Winners of BAFTA Cymru Awards announced", "UK Broadcast News", "UK Broadcast News",
         "Best Light Entertainment for the second year running, for The Fishguard Film Festival.", "Yr Adloniant Ysgafn Gorau am yr ail flwyddyn yn olynol, am The Fishguard Film Festival.", _RF),
    _src("andy", "Absolutely Andy", "Absolutely Andy", "What was Absolutely?", "Absolutely Andy, the Absolutely website", "Absolutely Andy, gwefan Absolutely",
         "Bodgers, Banks and Sparkes on Radio 4 in 1986, with a Siadwel monologue every week.", "Bodgers, Banks and Sparkes ar Radio 4 yn 1986, gydag ymson gan Siadwel bob wythnos.", _AA),
    _src("rant", "Screen Rant", "Screen Rant", "Shaun the Sheep 2 voice cast and character guide", "Screen Rant", "Screen Rant",
         "Bitzer since the series began; films told with noises, not dialogue.", "Bitzer er dechrau’r gyfres; ffilmiau a adroddir â synau, nid deialog.", _SR),
    _src("brew", "Cartoon Brew, 24 June 2026", "Cartoon Brew, 24 Mehefin 2026", "Shaun the Sheep: The Beast of Mossy Bottom gets new trailer", "Jamie Lang, Cartoon Brew", "Jamie Lang, Cartoon Brew",
         "The third film, with John Sparkes among the voices.", "Y drydedd ffilm, a John Sparkes ymhlith y lleisiau.", _CB),
    _src("sky", "Sky, 2026", "Sky, 2026", "Shaun the Sheep: The Beast of Mossy Bottom", "Sky", "Sky",
         "In cinemas from 18 September; the Farmer goes missing.", "Mewn sinemâu o 18 Medi; mae’r Ffermwr yn mynd ar goll.", _SK),
])

TITLE = "John Sparkes: The Swansea Poet Who Became Peppa Pig’s Narrator"
TITLE_CY = "John Sparkes: O Siadwel y Bardd i Lais Peppa Pig"

_T = [
    ("The Gang Show was on at the Grand Theatre in Swansea, and all the Scouts and Cubs and Brownies of the district had come to sing and act. The 1st Gowerton Scouts had something that they had written for themselves. It was a set of comic sketches, and one of those who wrote it, and acted in it, was John Sparkes. He remembers that there was a choir, too, and that Catherine Zeta-Jones was in it.[[bbc]]",
     "Roedd y Gang Show yn Theatr y Grand yn Abertawe, a holl Sgowtiaid a Chybiau a Brownis yr ardal wedi dod i ganu ac actio. Roedd gan Sgowtiaid 1af Tregŵyr rywbeth o’u gwaith eu hunain. Cyfres o sgetsys digri ydoedd, ac un o’r rhai a’u hysgrifennodd, ac a actiodd ynddynt, oedd John Sparkes. Mae’n cofio bod côr yno hefyd, a bod Catherine Zeta-Jones ynddo.[[bbc]]"),
    ("That, he said long afterwards, ‘was where it all began! For both of us, I suppose.’[[bbc]] She went to Hollywood. He went into the bank.",
     "Dyna, meddai ymhen blynyddoedd, lle dechreuodd y cyfan, i’r ddau ohonynt mae’n debyg.[[bbc]] Aeth hi i Hollywood. Aeth yntau i’r banc."),
    ("!! js-grand", "!! js-grand"),
    ("-> person-catherine-zeta-jones.html | Catherine Zeta-Jones, from Swansea to Hollywood", "-> person-catherine-zeta-jones.html | Catherine Zeta-Jones, o Abertawe i Hollywood"),
    ("|| Who | John Sparkes, comedian, actor and writer", "|| Pwy | John Sparkes, digrifwr, actor ac awdur"),
    ("|| Born | 9 January 1954, in Swansea", "|| Ganed | 9 Ionawr 1954, yn Abertawe"),
    ("|| Brought up in | West Cross, on Swansea Bay", "|| Magwyd yn | West Cross, ar Fae Abertawe"),
    ("|| People he has been | Siadwel, Frank Hovis, Barry Welsh, Hugh Pugh", "|| Pobl y bu | Siadwel, Frank Hovis, Barry Welsh, Hugh Pugh"),
    ("|| Voices | The narrator of Peppa Pig, Fireman Sam, Bitzer and the Farmer in Shaun the Sheep", "|| Lleisiau | Adroddwr Peppa Pig, Fireman Sam, Bitzer a’r Ffermwr yn Shaun the Sheep"),
    ("|| Prizes | Four BAFTA Cymru awards", "|| Gwobrau | Pedair gwobr BAFTA Cymru"),
    ("## A Clerk at Mumbles", "## Clerc yn y Mwmbwls"),
    ("He was born in Swansea on 9 January 1954, and he grew up in West Cross, on the way out along the bay to Mumbles.[[bbc]] It was at Mumbles, in Lloyds Bank, that he had his first job.[[siad,bbc]] There are worse places to be a clerk. The first railway passengers in the world were carried there from Swansea, in 1807, behind a horse, and there has been a light on the outer island since 1794.[[cite:guinness-mumbles,g08-trinity-mumbles]]",
     "Ganed ef yn Abertawe ar 9 Ionawr 1954, a magwyd ef yn West Cross, ar y ffordd allan ar hyd y bae i’r Mwmbwls.[[bbc]] Yn y Mwmbwls, ym Manc Lloyds, y cafodd ei swydd gyntaf.[[siad,bbc]] Mae lleoedd gwaeth i fod yn glerc. I’r fan honno o Abertawe y cludwyd teithwyr rheilffordd cyntaf y byd, yn 1807, y tu ôl i geffyl, a bu golau ar yr ynys allanol er 1794.[[cite:guinness-mumbles,g08-trinity-mumbles]]"),
    ("!! js-mumbles", "!! js-mumbles"),
    ("-> town-mumbles.html | Mumbles, its castle, its pier and its train", "-> town-mumbles.html | Y Mwmbwls, ei gastell, ei bier a’i drên"),
    ("He did not stay at the bank. He took a degree in computer studies at Oxford Polytechnic, and having done that he became a teacher of English and drama, at a comprehensive school in Bicester.[[bbc,siad]] So he had learned to count other people’s money, and to talk to a computer, and to stand up in front of a room full of children and make them listen. The last of these turned out to be the useful one.",
     "Nid arhosodd yn y banc. Cymerodd radd mewn astudiaethau cyfrifiadurol yn Oxford Polytechnic, ac wedi gwneud hynny aeth yn athro Saesneg a drama, mewn ysgol gyfun yn Bicester.[[bbc,siad]] Felly dysgodd gyfrif arian pobl eraill, a siarad â chyfrifiadur, a sefyll o flaen llond ystafell o blant a gwneud iddynt wrando. Yr olaf o’r rhain oedd yr un a ddaeth yn ddefnyddiol."),
    ("## The Vegetarian Restaurant", "## Y Bwyty Llysieuol"),
    ("In the 1980s he took a gamble, and went to London to be a comedian.[[bbc,siad]] There was a new sort of comedy there, and they called it alternative cabaret. Alexei Sayle was doing it, and Jo Brand, and Paul Merton, and Rik Mayall.[[siad]] His first proper booking was at the Earth Exchange in Archway, which was a vegetarian restaurant. He had thought about that. ‘I thought vegetarians would be kind,’ he said. ‘It went ok, I surprised myself.’ Soon he was paying the rent with it.[[bbc]]",
     "Yn yr 1980au mentrodd, ac aeth i Lundain i fod yn ddigrifwr.[[bbc,siad]] Roedd math newydd o gomedi yno, a chabaret amgen y’i gelwid. Roedd Alexei Sayle wrthi, a Jo Brand, a Paul Merton, a Rik Mayall.[[siad]] Yn yr Earth Exchange yn Archway y cafodd ei noson iawn gyntaf, a bwyty llysieuol oedd hwnnw. Roedd wedi meddwl am hynny. Tybiai y byddai llysieuwyr yn garedig, meddai. Aeth yn iawn, a synnodd ei hun. Cyn hir roedd yn talu’r rhent ag ef.[[bbc]]"),
    ("## Siadwel", "## Siadwel"),
    ("And he had a poet with him. The poet wore an anorak, and he came from Swansea, and everything went wrong for him. His name was Siadwel. You say it ‘Shadwell’.[[bbc,shad,again]] In 1986 the BBC in Scotland began a sketch show called Naked Video, with Gregor Fisher and Elaine C. Smith, and among the Scots there was this Welshman, by himself, for two minutes at a time, reading out his verses.[[naked,again]] It was shown on BBC 2, so the whole of Britain saw him. John Sparkes was in his thirties. The poet, he thought, was probably in his teens.[[again]]",
     "Ac roedd ganddo fardd gydag ef. Gwisgai’r bardd anorac, ac o Abertawe y deuai, ac âi popeth o chwith iddo. Siadwel oedd ei enw.[[bbc,shad,again]] Yn 1986 dechreuwyd rhaglen sgetsys Albanaidd o’r enw Naked Video ar y BBC, gyda Gregor Fisher ac Elaine C. Smith, ac ymhlith yr Albanwyr dyna’r Cymro hwn, ar ei ben ei hun, am ddwy funud ar y tro, yn darllen ei benillion.[[naked,again]] Ar BBC 2 y dangosid hi, felly gwelodd Prydain gyfan ef. Roedd John Sparkes yn ei dridegau. Yn ei arddegau yr oedd y bardd, fe dybiai.[[again]]"),
    ("Siadwel lived in the real Swansea, in Mumbles and Llansamlet. He had a mam and a dad and a Nan, and a friend called Billy, and a girlfriend whose name was Gravel. ‘She’s the girl next door,’ John Sparkes explained, ‘but more next door than girl.’ He had been to a school that was so strict that even the teachers were caned. The spelling was bad there, and one boy was canned.[[again]] The poems were made with great care, and a good deal of help from other poets. Shakespeare asked, ‘Shall I compare thee to a summer’s day?’ Siadwel asked, ‘Shall I compare thee to Swansea Bay?’ He was fond of the haiku, too, which is Japanese, and very short.[[again]]",
     "Yn yr Abertawe go iawn yr oedd Siadwel yn byw, yn y Mwmbwls a Llansamlet. Roedd ganddo fam a thad a Nan, a chyfaill o’r enw Billy, a chariad o’r enw Gravel. Hi oedd y ferch drws nesaf, eglurodd John Sparkes, ond yn fwy o ddrws nesaf nag o ferch. Buasai mewn ysgol mor llym nes bod hyd yn oed yr athrawon yn cael y gansen. Gwael oedd y sillafu yno: ‘caned’ a ddylai fod wedi digwydd i un bachgen, a ‘canned’ a fu.[[again]] Lluniai’r cerddi’n ofalus iawn, a chyda chryn gymorth gan feirdd eraill. Gofynnodd Shakespeare i’w gariad a gâi ei chymharu â diwrnod o haf. Gofynnodd Siadwel a gâi ei chymharu â Bae Abertawe. Roedd yn hoff o’r haicw hefyd, sy’n dod o Japan, ac yn fyr iawn.[[again]]"),
    ("## The Scots, a Cornishwoman and a Welshman", "## Yr Albanwyr, Cernywes a Chymro"),
    ("In that same year of 1986 he was on Radio 4. Two Scottish writers, Moray Hunter and Jack Docherty, had a comedy show there with a gang called the Bodgers. They took in Morwenna Banks, who was from Cornwall, and John Sparkes, and it became Bodgers, Banks and Sparkes, with a few words from Siadwel every week.[[andy,abso]] In 1987 he was in the running for the best comedy show at the Edinburgh festival.[[guide]] And then all of them, with Pete Baikie and Gordon Kennedy, went to Channel 4.",
     "Y flwyddyn honno, 1986, roedd ar Radio 4 hefyd. Roedd gan ddau awdur o’r Alban, Moray Hunter a Jack Docherty, raglen gomedi yno gyda chriw o’r enw’r Bodgers. Daeth Morwenna Banks atynt, a hanai o Gernyw, a John Sparkes, ac aeth yn Bodgers, Banks and Sparkes, gydag ychydig eiriau gan Siadwel bob wythnos.[[andy,abso]] Yn 1987 enwebwyd ef am wobr y sioe gomedi orau yng Nghaeredin.[[guide]] Ac yna aethant i gyd, gyda Pete Baikie a Gordon Kennedy, i Channel 4."),
    ("The show was called Absolutely. It began at eleven o’clock at night on 23 May 1989, and there were four series of it, and the six of them wrote it all and acted it all. Four were Scots, and one was Cornish, and one was Welsh.[[abso]] He and Morwenna Banks were Denzil and Gwynedd, a Welsh couple who were always doing something to the house.[[abso]] He was Frank Hovis as well, the club comedian, who told the story of his life from the lavatory. A reviewer called Hovis ‘TV’s most disgusting man’, and John Sparkes did not mind that at all, so long as he was funny with it. ‘No point in just being disgusting,’ he said.[[abso,tins]] When he took Hovis to Edinburgh he put him on at eleven o’clock at night. You could not do that sort of thing at half past eight, he said, because it was still light outside.[[tins]]",
     "Absolutely oedd enw’r rhaglen. Dechreuodd am un ar ddeg o’r gloch y nos ar 23 Mai 1989, a bu pedair cyfres ohoni, a’r chwech ohonynt a’i hysgrifennodd i gyd ac a’i hactiodd i gyd. Albanwyr oedd pedwar, un o Gernyw, ac un o Gymru.[[abso]] Ef a Morwenna Banks oedd Denzil a Gwynedd, pâr o Gymru a oedd byth a hefyd yn gwneud rhywbeth i’r tŷ.[[abso]] Ef oedd Frank Hovis hefyd, y digrifwr clybiau, a adroddai hanes ei fywyd o’r tŷ bach. Galwodd un adolygydd Hovis yn ddyn ffieiddiaf y teledu, ac nid oedd John Sparkes yn malio dim am hynny, cyhyd â’i fod yn ddoniol hefyd. Nid oedd diben bod yn ffiaidd yn unig, meddai.[[abso,tins]] Pan aeth â Hovis i Gaeredin, am un ar ddeg y nos y rhoddodd ef ar y llwyfan. Ni ellid gwneud y fath beth am hanner awr wedi wyth, meddai, am ei bod yn dal yn olau y tu allan.[[tins]]"),
    ("## Barry Welsh Is Coming", "## Barry Welsh Is Coming"),
    ("Then he came home. HTV Wales gave him a show of his own, and he had to have somebody to present it, so he made up a man called Barry Welsh. The show was called Barry Welsh Is Coming, and it ran for six series, and Pete Baikie from Absolutely was the producer.[[siad,clore]] Barry was a loveable fool.[[again]] ‘Welsh’ is a surname in this case, though he was Welsh as well.",
     "Yna daeth adref. Rhoddodd HTV Cymru ei raglen ei hun iddo, a rhaid oedd cael rhywun i’w chyflwyno, felly dyfeisiodd ddyn o’r enw Barry Welsh. Barry Welsh Is Coming oedd enw’r rhaglen, a rhedodd am chwe chyfres, a Pete Baikie o Absolutely oedd y cynhyrchydd.[[siad,clore]] Ffŵl hoffus oedd Barry.[[again]] Cyfenw yw ‘Welsh’ yma, er mai Cymro oedd yntau."),
    ("One day they were in the basement of HTV, in a dusty room, and they found the films. There were loads of them, in cans, thrown in anyhow. They were the news of the 1950s and after, all in black and white, and they had been lying there for forty years. Pete Baikie and John Sparkes opened them up, and looked, and it was amazing stuff.[[tins]] A good many people would have rung up a museum. They made up a reporter to go with it.",
     "Un diwrnod daethant o hyd i’r ffilmiau, mewn ystafell lychlyd yn seler HTV. Roedd llwythi ohonynt, mewn caniau, wedi’u taflu i mewn rywsut rywsut. Newyddion yr 1950au ac wedyn oeddent, i gyd mewn du a gwyn, a buont yn gorwedd yno am ddeugain mlynedd. Agorodd Pete Baikie a John Sparkes hwy, ac edrych, a rhyfeddu.[[tins]] Byddai llawer un wedi ffonio amgueddfa. Dyfeisio gohebydd i fynd gyda hwy a wnaethant hwy."),
    ("He was Hugh Pugh, and he reported from Fishguard.[[tins,again]] Fishguard is a real town, with a harbour, and the French came ashore near it in 1797 and wished they had not.[[cite:g03-fgtc-history]] With Hugh Pugh on the spot a great deal more began to happen there. They cut the old films up and put him into them, talking to people.[[tins]] In The Fishguard Film Festival all the stars of the 1960s come to Fishguard, astonishingly, as if it were Hollywood on the night of the Oscars.[[bafta]]",
     "Hugh Pugh oedd hwnnw, ac o Abergwaun yr adroddai.[[tins,again]] Tref go iawn yw Abergwaun, a harbwr ganddi, a glaniodd y Ffrancwyr yn ei hymyl yn 1797 ac edifarhau.[[cite:g03-fgtc-history]] Gyda Hugh Pugh yn y fan dechreuodd llawer mwy ddigwydd yno. Torasant yr hen ffilmiau a’i roi ef ynddynt, yn siarad â phobl.[[tins]] Yn The Fishguard Film Festival daw holl sêr yr 1960au i Abergwaun, er syndod i bawb, fel petai’n Hollywood ar noson yr Oscars.[[bafta]]"),
    ("!! js-fishguard", "!! js-fishguard"),
    ("-> town-fishguard.html | Fishguard, the town that saw the last invasion", "-> town-fishguard.html | Abergwaun, y dref a welodd y goresgyniad olaf"),
    ("It won him the BAFTA Cymru prize for light entertainment, at St David’s Hall in Cardiff, in 2001. He had won it the year before that as well.[[bafta]] There were four of those prizes altogether, for Barry Welsh and for Hugh Pugh’s History of Wales.[[siad,clore]]",
     "Enillodd iddo wobr BAFTA Cymru am adloniant ysgafn, yn Neuadd Dewi Sant yng Nghaerdydd, yn 2001. Roedd wedi’i hennill y flwyddyn cynt hefyd.[[bafta]] Cafodd bedair o’r gwobrau hynny i gyd, am Barry Welsh ac am Hugh Pugh’s History of Wales.[[siad,clore]]"),
    ("He did other things for Wales. He went round its public houses for Great Pubs of Wales. He made Ghost Story, for which he had to spend the night in a haunted house, all alone, with a camcorder, and then go and do it again in another one.[[siad,clore]] When Calendar Girls was made in 2003 they wanted a Welsh photographer, for a small part, and he was the Welsh photographer.[[guide]]",
     "Gwnaeth bethau eraill i Gymru. Aeth o gwmpas ei thafarnau ar gyfer Great Pubs of Wales. Gwnaeth Ghost Story, a rhaid oedd iddo dreulio’r nos mewn tŷ ysbrydion, ar ei ben ei hun, gyda chamera fideo, ac yna mynd i wneud yr un peth mewn un arall.[[siad,clore]] Pan wnaed Calendar Girls yn 2003 roedd arnynt eisiau ffotograffydd o Gymro, mewn rhan fach, ac ef oedd y ffotograffydd o Gymro.[[guide]]"),
    ("## Muddy Puddles", "## Pyllau Mwdlyd"),
    ("Two young men who had learned animation at Middlesex Polytechnic used to watch Absolutely. They were Mark Baker and Neville Astley. They got in touch with him, and asked him to come and write with them for a cartoon called The Big Knights, and he went, and he has worked on everything that they have done since. One of those things was about a pig.[[bbc]]",
     "Byddai dau ddyn ifanc a ddysgasai animeiddio yn Middlesex Polytechnic yn gwylio Absolutely. Mark Baker a Neville Astley oeddent. Cysylltasant ag ef, a gofyn iddo ddod i ysgrifennu gyda hwy ar gyfer cartŵn o’r enw The Big Knights, ac aeth, ac mae wedi gweithio ar bopeth a wnaethant er hynny. Am fochyn yr oedd un o’r pethau hynny.[[bbc]]"),
    ("They wanted him to be the narrator of Peppa Pig. He was surprised to be asked. But it sounded interesting, he said, ‘and I haven’t got to write or learn the words so I would’ve been a fool to say no’.[[bbc]] It was first shown in 2004, and he was there from the first episode.[[bbc,siad]] He is the one who tells you that Peppa and George like jumping up and down in muddy puddles. By the summer of 2017 he had done 218 episodes, and there were 117 more to come, and they were showing it in 180 countries, from the United States to China.[[bbc]]",
     "Roedd arnynt eisiau ef yn adroddwr Peppa Pig. Synnodd gael ei ofyn. Ond swniai’n ddiddorol, meddai, ac nid oedd raid iddo ysgrifennu’r geiriau na’u dysgu, felly byddai wedi bod yn ffŵl i wrthod.[[bbc]] Yn 2004 y dangoswyd hi gyntaf, ac roedd ef yno o’r bennod gyntaf.[[bbc,siad]] Ef sy’n dweud wrthych fod Peppa a George yn hoffi neidio i fyny ac i lawr mewn pyllau mwdlyd. Erbyn haf 2017 roedd wedi gwneud 218 o benodau, ac roedd 117 arall i ddod, ac roeddent yn ei dangos mewn 180 o wledydd, o’r Unol Daleithiau i Tsieina.[[bbc]]"),
    ("He is a number of the animals too. He is Mr Rabbit, and Mr Pony, and Mr Fox, and Mr Mole, and Mr Potato. Mr Potato is French. Mr Rabbit, so the BBC said, sounds like a Welsh civil servant.[[bbc]] So there are children everywhere who have been hearing for years from a comedian from Swansea, and do not know it. It is like a pantomime, he says. There is a bit in it for the mothers and fathers as well.[[bbc]]",
     "Ef yw amryw o’r anifeiliaid hefyd. Ef yw Mr Rabbit, a Mr Pony, a Mr Fox, a Mr Mole, a Mr Potato. Ffrancwr yw Mr Potato. Swnia Mr Rabbit, yn ôl y BBC, fel gwas sifil o Gymro.[[bbc]] Felly mae plant ym mhobman sydd wedi bod yn clywed gan ddigrifwr o Abertawe ers blynyddoedd, heb wybod hynny. Mae fel pantomeim, meddai. Mae ychydig ynddi i’r mamau a’r tadau hefyd.[[bbc]]"),
    ("He spends half his week in a box about as big as a telephone box, talking.[[bbc]] It is not so far from the school in Bicester. The people who are listening are very small, he says, and some of them are learning to speak. So you have to speak clearly, and pay attention, and sound cheerful.[[bbc]]",
     "Mae’n treulio hanner ei wythnos mewn blwch tua maint blwch ffôn, yn siarad.[[bbc]] Nid yw mor bell â hynny o’r ysgol yn Bicester. Plant bach iawn sy’n gwrando, meddai, a rhai ohonynt yn dysgu siarad. Felly rhaid siarad yn glir, a thalu sylw, a swnio’n llon.[[bbc]]"),
    ("An old friend, another comedian, once introduced him to his little boy, who was very fond of Peppa. This, said the father, was the man who did the voices. It did not go well. The boy knew that Peppa was real. John Sparkes has asked parents ever since not to tell.[[bbc]]",
     "Unwaith cyflwynodd hen ffrind, digrifwr arall, ef i’w fachgen bach, a oedd yn hoff iawn o Peppa. Hwn, meddai’r tad, oedd y dyn a wnâi’r lleisiau. Nid aeth pethau’n dda. Gwyddai’r bachgen fod Peppa’n fyw. Mae John Sparkes wedi gofyn i rieni beidio â dweud byth er hynny.[[bbc]]"),
    ("## Everybody in Pontypandy", "## Pawb ym Mhontypandy"),
    ("Pontypandy is not on the map. Rob Lee of Cardiff made it up, for Fireman Sam to live in, and Sam put out his first fire on S4C on 1 November 1987, and did it in Cymraeg, as Sam Tân.[[cite:lr-cart-sam,lr-cart-bcc,g16-bbc-s4c40]] John Alderton did the voices when he first spoke English.[[cite:lr-cart-sam]] Later on, when more films were made with the puppets, John Sparkes did them.[[clore]] He was Sam. He was Elvis Cridlington as well, and Station Officer Steele, and Naughty Norman Price.[[bbc]]",
     "Nid yw Pontypandy ar y map. Rob Lee o Gaerdydd a’i dyfeisiodd, yn gartref i Sam Tân, a diffoddodd Sam ei dân cyntaf ar S4C ar 1 Tachwedd 1987, ac yn Gymraeg y gwnaeth hynny.[[cite:lr-cart-sam,lr-cart-bcc,g16-bbc-s4c40]] John Alderton oedd y lleisiau pan siaradodd Saesneg gyntaf.[[cite:lr-cart-sam]] Yn ddiweddarach, pan wnaed rhagor o ffilmiau â’r pypedau, John Sparkes a’u gwnâi.[[clore]] Ef oedd Fireman Sam. Ef oedd Elvis Cridlington hefyd, a Station Officer Steele, a Norman Price ddrygionus.[[bbc]]"),
    ("-> story-cartoons-made-in-wales.html | SuperTed, Sam Tân and Wil Cwac Cwac: the cartoons made in Wales", "-> story-cartoons-made-in-wales.html | SuperTed, Sam Tân a Wil Cwac Cwac: y cartwnau a wnaed yng Nghymru"),
    ("If there was trouble at Pontypandy in those days it was John Sparkes who had got into it, as Norman, and it was John Sparkes who came with the engine, as Sam, and got him out.",
     "Os oedd helynt ym Mhontypandy yn y dyddiau hynny, John Sparkes oedd ynddo, fel Norman, a John Sparkes a ddeuai gyda’r injan, fel Sam, i’w gael allan."),
    ("## Not a Word", "## Dim Gair"),
    ("In 2007 he got a part with no words in it at all. That was Shaun the Sheep, which the Aardman company makes with models. In fact he got two parts. He is the Farmer, and he is Bitzer, the farmer’s dog, who wants everything to be done properly, and cannot get the sheep to see it.[[sheep,guide]] Nobody in it talks. They make noises, and you have to be able to tell from the noise what they feel.[[rant]]",
     "Yn 2007 cafodd ran heb yr un gair ynddi. Shaun the Sheep oedd honno, a wneir â modelau gan gwmni Aardman. Yn wir cafodd ddwy ran. Ef yw’r Ffermwr, ac ef yw Bitzer, ci’r ffermwr, sydd am i bopeth gael ei wneud yn iawn, ac yn methu’n lân â chael y defaid i weld hynny.[[sheep,guide]] Nid oes neb yn siarad ynddi. Gwneud synau y maent, a rhaid gallu dweud wrth y sŵn beth y maent yn ei deimlo.[[rant]]"),
    ("So for nearly twenty years a man who made his name with verses has grunted at a dog, and has been the dog, and has growled back.[[guide]] It needs no translating. There have been seven series, and a film in 2015, in which the Farmer is carried off to the Big City by accident, and his dog and his sheep have to go and fetch him home. There was another in 2019, Farmageddon, and in 2024 he did some of the voices for Wallace and Gromit.[[sheep,guide,city]] On 18 September 2026 the third film opened, The Beast of Mossy Bottom. The Farmer spoils the pumpkins just before Halloween, and then he is lost, and there is something in the woods. John Sparkes was seventy-two, and he was still both of them.[[sky,brew,guide]]",
     "Felly am yn agos i ugain mlynedd mae dyn a wnaeth ei enw â phenillion wedi bod yn rhochian ar gi, ac ef yw’r ci, ac mae’n chwyrnu’n ôl.[[guide]] Nid oes angen ei gyfieithu. Bu saith cyfres, a ffilm yn 2015, lle cludir y Ffermwr i’r Ddinas Fawr trwy ddamwain, a rhaid i’w gi a’i ddefaid fynd i’w nôl adref. Bu un arall yn 2019, Farmageddon, ac yn 2024 gwnaeth rai o’r lleisiau i Wallace and Gromit.[[sheep,guide,city]] Ar 18 Medi 2026 agorodd y drydedd ffilm, The Beast of Mossy Bottom. Mae’r Ffermwr yn difetha’r pwmpenni ychydig cyn Calan Gaeaf, ac yna mae ar goll, ac mae rhywbeth yn y coed. Roedd John Sparkes yn ddeuddeg a thrigain, ac ef oedd y ddau o hyd.[[sky,brew,guide]]"),
    ("## This Is Siadwel", "## Siadwel yw Hwn"),
    ("He thought that he had finished with the poet. He had taken him to Edinburgh in 2005, for a show that he did with Pete Baikie, and Chortle was pleased to see the ‘wonderfully abrupt comic verses’ again. In the same show he was a ventriloquist called Owen Bongo, who had a brick for a dummy.[[chortle]] The old films from the HTV basement went to Edinburgh as well. They had been cut up again, and made into the story of variety acts that never were, among them Mr Motionless, and the Marxist Brothers, and the two of them had put themselves into the pictures, asking people what they had thought of the acts.[[tins]] And that seemed to be the end of it.",
     "Credai ei fod wedi gorffen â’r bardd. Aethai ag ef i Gaeredin yn 2005, i sioe a wnaeth gyda Pete Baikie, ac roedd Chortle yn falch o weld ei benillion swta eto. Yn yr un sioe roedd yn dafleisydd o’r enw Owen Bongo, a bricsen yn ddoli ganddo.[[chortle]] Aeth yr hen ffilmiau o seler HTV i Gaeredin hefyd. Roeddent wedi’u torri eto, a’u troi’n hanes perfformwyr na fu erioed, yn eu plith Mr Motionless a’r Marxist Brothers, ac roedd y ddau wedi’u rhoi eu hunain yn y lluniau, yn holi pobl beth oedd eu barn am y perfformwyr.[[tins]] A dyna’r diwedd, i bob golwg."),
    ("The others from Absolutely got together again in 2013, for one night on the radio. It won a prize, and it turned into three series, and Denzil and Gwynedd were back at work on the house.[[radio,guide]] About that time he was putting down some ideas for a new character. He was thinking about growing up in Wales. He looked at what he had written, ‘and I just thought … actually, this is Siadwel’.[[again]]",
     "Daeth criw Absolutely at ei gilydd eto yn 2013, am un noson ar y radio. Enillodd wobr, a throdd yn dair cyfres, ac roedd Denzil a Gwynedd wrthi ar y tŷ unwaith eto.[[radio,guide]] Tua’r adeg honno roedd yn taro syniadau ar bapur ar gyfer cymeriad newydd. Meddwl yr oedd am dyfu i fyny yng Nghymru. Edrychodd ar yr hyn a ysgrifenasai, a gweld mai Siadwel oedd hwn.[[again]]"),
    ("They recorded it in front of an audience at the BBC Club in Cardiff, on a December night and a January one, and it went out on BBC Radio Wales in March 2014.[[club,again]] Siadwel was no older. He was adopted by a family of monkeys. He tried to find out why there were dead flies in the undertaker’s window. His Nan made soup from last year’s Christmas decorations, and in the nativity play he was given an unusual part.[[again]] It was better on the radio, his maker thought, because you did not have to look at Gravel.[[again]] There were three series.[[shad]] In the second he paid his respects to Dai Horribly, the expert on health and safety, who invented the fire exit, and in the third Nan mended the hole in his balaclava, and sewed it to his head.[[horribly,nan]]",
     "Recordiwyd ef o flaen cynulleidfa yng Nghlwb y BBC yng Nghaerdydd, ar noson yn Rhagfyr ac un yn Ionawr, a darlledwyd ef ar BBC Radio Wales ym mis Mawrth 2014.[[club,again]] Nid oedd Siadwel ddim hŷn. Mabwysiadwyd ef gan deulu o fwncïod. Ceisiodd gael gwybod pam yr oedd pryfed marw yn ffenestr y trefnydd angladdau. Gwnaeth ei Nan gawl o addurniadau Nadolig y llynedd, ac yn nrama’r geni cafodd ran anarferol.[[again]] Roedd yn well ar y radio, ym marn ei greawdwr, am nad oedd raid edrych ar Gravel.[[again]] Bu tair cyfres.[[shad]] Yn yr ail talodd deyrnged i Dai Horribly, yr arbenigwr ar iechyd a diogelwch, a ddyfeisiodd yr allanfa dân, ac yn y drydedd trwsiodd Nan y twll yn ei falaclafa, a’i wnïo wrth ei ben.[[horribly,nan]]"),
    ("He gets his ideas out walking. He likes trees, and he once paid the council to plant ten more of them in his street. He says that he is only a voice for hire.[[bbc]] That may be how it looks from inside the box. But the voice has been a poet’s, and a pig’s narrator’s, and a sheepdog’s, and a whole fire station’s, and it learned to talk in West Cross. A great many children have grown up by now who were told by it, clearly and cheerfully, what was going to happen next.",
     "Wrth gerdded y daw ei syniadau. Mae’n hoff o goed, ac unwaith talodd i’r cyngor blannu deg arall ohonynt yn ei stryd. Dim ond llais i’w logi ydyw, meddai.[[bbc]] Efallai mai felly y mae pethau’n edrych o’r tu mewn i’r blwch. Ond bu’r llais yn llais bardd, ac adroddwr hanes mochyn, a chi defaid, a gorsaf dân gyfan, ac yn West Cross y dysgodd siarad. Mae llawer iawn o blant wedi tyfu bellach a glywodd ganddo, yn glir ac yn llon, beth oedd yn mynd i ddigwydd nesaf."),
]
P_EN = _own([a for a, b in _T])
P_CY = _own([b for a, b in _T])

STORY = dict(id="john-sparkes-comedian", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-fireman-sam-tan-wales.html", "Fireman Sam: how Wales gave the world Sam Tân", "Sam Tân: arwr Pontypandy"),
         ("town-swansea.html", "Swansea", "Abertawe"), ("story-cartoons-made-in-wales.html", "The cartoons made in Wales", "Y cartwnau a wnaed yng Nghymru")],
  en=TITLE, cy=TITLE_CY,
  sumEn="John Sparkes was a bank clerk at Mumbles and a teacher in Bicester before he made people laugh. He gave Wales Siadwel, Barry Welsh and Hugh Pugh of Fishguard, and he gave Peppa Pig her narrator, Fireman Sam his voice and Shaun the Sheep’s farmer his grunts.",
  sumCy="Bu John Sparkes yn glerc banc yn y Mwmbwls ac yn athro yn Bicester cyn iddo wneud i bobl chwerthin. Rhoddodd Siadwel, Barry Welsh a Hugh Pugh Abergwaun i Gymru, ac ef yw adroddwr Peppa Pig, llais Fireman Sam a’r Ffermwr sy’n rhochian yn Shaun the Sheep.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"john-sparkes-comedian": dict(cy_slug="john-sparkes-comedian", picture="c:Fishguard Harbour.JPG",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "BBC News", "Peppa Pig: Comedian John Sparkes behind cartoon voices", "BBC News, Wales, 2017",
       "His own account, from the Gang Show to Peppa Pig.", "Ei hanes yn ei eiriau ei hun, o’r Gang Show i Peppa Pig.", _BB),
      (_O, "Absolutely Productions", "Siadwel returns: an interview with John Sparkes", "19 March 2014",
       "The poet and his poems.", "Y bardd a’i gerddi.", _A14),
      (_O, "Absolutely Productions", "Interview with Pete Baikie and John Sparkes", "2005",
       "The old news films and Hugh Pugh.", "Yr hen ffilmiau newyddion a Hugh Pugh.", _A05),
      (_O, "Vivienne Clore", "John Sparkes", "agent’s page",
       "The Welsh BAFTAs and his other work.", "Gwobrau BAFTA Cymru a’i waith arall.", _VC),
      (_W, "UK Broadcast News", "Winners of BAFTA Cymru Awards announced", "26 June 2001",
       "The Fishguard Film Festival.", "The Fishguard Film Festival.", _RF),
      (_W, "British Comedy Guide", "John Sparkes", "British Comedy Guide",
       "His credits, year by year.", "Ei gredydau, flwyddyn ar ôl blwyddyn.", _BG),
      (_W, "Chortle", "Absolutely Presents John Sparkes and Pete Baikie", "Edinburgh, 2005",
       "The return of Siadwel to the stage.", "Dychweliad Siadwel i’r llwyfan.", _CH),
    ])}
