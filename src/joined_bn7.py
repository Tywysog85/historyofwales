"""31 Dec 2026, the last pages of the choppy list: the two old-poem pages with thin sections, and the set-apart quotes of two
rugby pages put inside the paragraph before them (QUOTE, src/joined.py), three left standing on each page."""
JOIN = {
    "text:marwnad-llywelyn": (6, [(None, [0]), (3, [1, 2, 3]), (4, [4]), (5, [5])]),
    "text:cynddelw-teulu-owain-gwynedd": (7, [(None, [0]), (1, [1, 4]), (2, [2]), (3, [3, 5]), (6, [6])]),
}
MOVE = {}
FIX = {
    "text:marwnad-llywelyn": [
        ("Where most praise poetry of the Poets of the Princes is bound by convention, this elegy is", "Where most praise poetry of the Poets of the Princes is bound by convention, Gruffudd’s elegy is"),
        ("yn gaeth i gonfensiwn, mae’r farwnad hon yn", "yn gaeth i gonfensiwn, mae marwnad Gruffudd yn"),
    ],
    "text:cynddelw-teulu-owain-gwynedd": [
        ("## The War Band of Owain Gwynedd", "## The War Band and Its Poet"),
        ("## Teulu Owain Gwynedd", "## Y teulu a’i fardd"),
        ("## Englyn Linked to Englyn", "## Englyn Linked to Englyn, and the Band Remembered"),
        ("## Englyn wrth Englyn", "## Englyn wrth englyn, a chofio’r teulu"),
        (" It begins with Owain, golden hero of the Cymry, and ends at his feast, with the mead of his horns, ‘Ar uet o uetgyrn ywein’. Between the two stand the names of the men who rode with him, and through",
         " Between Owain, golden hero of the Cymry, at its beginning and the mead of his horns, ‘Ar uet o uetgyrn ywein’, at its end stand the names of the men who rode with him, and through"),
        (" Mae’n dechrau ag Owain, eurwron y Cymry, ac yn gorffen yn ei wledd, gyda medd ei gyrn, ‘Ar uet o uetgyrn ywein’. Rhwng y ddau saif enwau’r gwŷr a farchogai gydag ef, a thrwy",
         " Rhwng Owain, eurwron y Cymry, ar ei dechrau a medd ei gyrn, ‘Ar uet o uetgyrn ywein’, ar ei diwedd saif enwau’r gwŷr a farchogai gydag ef, a thrwy"),
    ],
}
_N, _J = "person:non-evans", "person:jonathan-thomas-rugby"
QUOTE = {
    _N: [
        ("Judo was my life", "As she put it in 2015:", "Fel y dywedodd yn 2015:"),
        ("To win a silver medal in a weight", "She said in 2010:", "Dywedodd yn 2010:"),
        ("Rugby was easy for me", "She put it simply in 2015:", "Dywedodd yn syml yn 2015:"),
        ("I wasn’t going to give up the opportunity", "Looking back in 2010, she said:", "Wrth edrych yn ôl yn 2010, dywedodd:"),
        ("Probably one of the best experiences", "In 2010 she said:", "Yn 2010 dywedodd:"),
        ("I’ve been playing for Wales since 1996", "That year she said:", "Y flwyddyn honno dywedodd:"),
        ("I couldn’t have tried any harder", "In Delhi she said:", "Yn Delhi dywedodd:"),
        ("To take part in the Women’s Rugby World Cup", "", ""),
        ("This is the biggest honour", "She said of it that year:", "Dywedodd amdano y flwyddyn honno:"),
    ],
    _J: [
        ("I’ve been an Osprey since", "In 2010 he said:", "Yn 2010 dywedodd:"),
        ("When the Ospreys started in 2003", "As he put it that December:", "Fel y dywedodd y mis Rhagfyr hwnnw:"),
        ("My overriding memory", "He said:", "Dywedodd:"),
        ("But that day it blew", "In his own words:", "Yn ei eiriau ei hun:"),
        ("There were literally thousands", "", ""),
        ("It makes it all the more special", "", ""),
        ("Playing for Wales at the Millennium Stadium", "And of the match itself:", "Ac am y gêm ei hun:"),
        ("When you grow up you dream", "Jonathan Thomas said that spring:", "Dywedodd Jonathan Thomas y gwanwyn hwnnw:"),
        ("Jonathan brings over 50 caps", "Gatland gave his reason:", "Rhoddodd Gatland ei reswm:"),
        ("I’ve made friends who will stay", "He said as he left:", "Dywedodd wrth adael:"),
        ("By nature I am a glass half-full", "Of himself he said that month:", "Amdano’i hun dywedodd y mis hwnnw:"),
    ],
}
