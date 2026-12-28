"""Jack Anthony of Llandyfaelog, three Grand Nationals as an amateur, and his brothers Ivor and Owen: a long read
(story-jack-anthony-grand-national-jockey.html, /en/long-reads/jack-anthony-grand-national-jockey, /cy/erthyglau/jack-anthony-joci-grand-national).

No Wikipedia. Every source cited here was opened and read. Welsh Newspapers Online, Papers Past, Wales247, Dragon Sports, Bonhams and the
National Portrait Gallery refused and are not used.
Sources that disagree, and what the page does:
- Birthplace: Cilverthy, Kidwelly (Jockeypedia); Llandefeilog (Welsh Sports Hall of Fame). Taken as one: a farm in the parish of Llandyfaelog, by Kidwelly.
- Champion Jockey: 1914 (60) and 1922 (78) in every source read; "1928" is only on Wikipedia.
- First National: 1909 (Hall of Fame) or 1911 (Grand National Ultimate History, Jockeypedia): the page names no year for his first ride.
- The brother on Ilston in 1915: Owen (Hall of Fame) or Ivor (Grand National Ultimate History, and Jockeypedia gives Owen only 1913 and 1914): Ivor.
- Owen in 1914: fell, pulled up, or seventh: not stated.
- Gold Cups of Owen: Jockeypedia says three and lists two (1936, 1940): two.
- 1911 weather: sunshine on the film and photographs (Grand National Ultimate History), not the rain of later books.
- 1911 winning distance: 20 lengths, or more: "twenty lengths or more".
"""
from lrkit import SA2, SA3, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-jan-")

FIGS = {
    "jan-bay": fig("View to Carmarthen Bay from Llansaint - geograph.org.uk - 7426785.jpg", "Eirian Evans", SA2,
        "Carmarthen Bay from Llansaint, on the coast near Kidwelly, the country where the Anthony brothers learned to ride",
        "Bae Caerfyrddin o Lansaint, ar yr arfordir ger Cydweli, y fro lle dysgodd y brodyr Anthony farchogaeth", 1280, 960),
    "jan-kidwelly": fig("Kidwelly_castle_whole.JPG", "Iphrit", SA3,
        "Kidwelly Castle. Llandyfaelog lies between Kidwelly and Carmarthen",
        "Castell Cydweli. Saif Llandyfaelog rhwng Cydweli a Chaerfyrddin", 1280, 960),
}

_G = "https://www.grandnationalultimatehistory.com/races-%s.html"
_HF = "https://welsh-sports-hall-of-fame.wales/hall-of-fame/jack-anthony/"
_HC = "https://welsh-sports-hall-of-fame.wales/?p=1389"
_JJ = "https://sites.google.com/view/jockeypediatrial/anthony-jack"
_JI = "https://sites.google.com/view/jockeypediatrial/anthony-ivor"
_JO = "https://sites.google.com/view/jockeypediatrial/anthony-owen"
_IF = "https://theirishfield.ie/amp/racing/inside-racing/feature-cullinan-one-of-the-elite-175349"
_DP = "https://www.dailypost.co.uk/news/local-news/remarkable-point-to-point-riders-who-went-2641227"
_BJ = "https://horseracinghof.com/?p=1312"
_IB = "https://www.theirishfield.ie/amp/racing/racing-features/feature-brown-jack-the-most-popular-horse-in-british-racing-was-irish-627269"
_GE = "https://www.genuki.org.uk/big/wal/CMN/Llandefaelog"
_GN = "Chris Dowling, Grand National Ultimate History"


def _nat(y, en, cy):
    return _src("n" + y, "The Grand National, " + y, "Y Grand National, " + y, "Grand National Ultimate History: " + y, _GN, _GN, en, cy, _G % y)


CITES = dict([
    _src("hall", "Welsh Sports Hall of Fame", "Oriel Anfarwolion Chwaraeon Cymru", "Jack Anthony", "Welsh Sports Hall of Fame, inducted 1991", "Oriel Anfarwolion Chwaraeon Cymru, derbyniwyd 1991",
         "His life, his two championships, and the records of Ivor and Owen.", "Ei fywyd, ei ddwy bencampwriaeth, a chofnodion Ivor ac Owen.", _HF),
    _src("century", "Welsh Sports Hall of Fame, 2020", "Oriel Anfarwolion Chwaraeon Cymru, 2020", "100 Years Ago: A Welsh Grand National Winner", "Welsh Sports Hall of Fame, April 2020", "Oriel Anfarwolion Chwaraeon Cymru, Ebrill 2020",
         "The race of 1915, and the list of the Welsh winners.", "Ras 1915, a rhestr yr enillwyr o Gymry.", _HC),
    _src("jack", "Jockeypedia, Jack Anthony", "Jockeypedia, Jack Anthony", "Anthony, Jack (1890–1954)", "Jockeypedia", "Jockeypedia",
         "His birthday, his first winner, his twelve Nationals and his horses at Letcombe.", "Ei ben-blwydd, ei enillydd cyntaf, ei ddeuddeg National a’i geffylau yn Letcombe.", _JJ),
    _src("ivor", "Jockeypedia, Ivor Anthony", "Jockeypedia, Ivor Anthony", "Anthony, Ivor (1883–1959)", "Jockeypedia", "Jockeypedia",
         "The champion of 1912 and trainer at Wroughton.", "Pencampwr 1912 a hyfforddwr yn Wroughton.", _JI),
    _src("owen", "Jockeypedia, Owen Anthony", "Jockeypedia, Owen Anthony", "Anthony, Owen (1886–1941)", "Jockeypedia", "Jockeypedia",
         "His 110 winners, Music Hall, Golden Miller and Roman Hackle.", "Ei 110 o enillwyr, Music Hall, Golden Miller a Roman Hackle.", _JO),
    _src("seven", "The Jockey Club, Cheltenham, 2025", "Y Jockey Club, Cheltenham, 2025", "Rachael Blackmore and the Anthony Brothers Inducted into the Hall of Fame", "The Jockey Club, Cheltenham Racecourse, 13 November 2025", "Y Jockey Club, Cae Rasio Cheltenham, 13 Tachwedd 2025",
         "Seven Gold Cups for the brothers from 1927 to 1941: Thrown In, Easter Hero twice, Golden Miller, Morse Code, Roman Hackle and Poet Prince.",
         "Saith Cwpan Aur i’r brodyr rhwng 1927 a 1941: Thrown In, Easter Hero ddwywaith, Golden Miller, Morse Code, Roman Hackle a Poet Prince.",
         "https://www.thejockeyclub.co.uk/cheltenham/media/press-releases/2025/11/rachael-blackmore-and-the-anthony-brothers-inducted-into-the-hall-of-fame/"),
    _src("parish", "Samuel Lewis, on GENUKI", "Samuel Lewis, ar GENUKI", "Llandyfaelog", "Samuel Lewis, A Topographical Dictionary of Wales, on GENUKI", "Samuel Lewis, A Topographical Dictionary of Wales, ar GENUKI",
         "The parish, its river, its farms and its church.", "Y plwyf, ei afon, ei ffermydd a’i eglwys.", _GE),
    _nat("1911", "The race of 24 March 1911, fence by fence.", "Ras 24 Mawrth 1911, clawdd wrth glawdd."),
    _nat("1912", "Ivor’s third place on Axle Pin.", "Trydydd safle Ivor ar Axle Pin."),
    _nat("1913", "Owen’s second place on Irish Mail.", "Ail safle Owen ar Irish Mail."),
    _nat("1914", "The race with all three brothers in it.", "Y ras a’r tri brawd ynddi."),
    _nat("1915", "Ally Sloper’s race, and the War Office at Aintree.", "Ras Ally Sloper, a’r Swyddfa Ryfel yn Aintree."),
    _nat("1920", "Troytown in the rain.", "Troytown yn y glaw."),
    _nat("1922", "Owen as a trainer, and Music Hall.", "Owen yn hyfforddwr, a Music Hall."),
    _nat("1925", "Old Tay Bridge, caught near the post.", "Old Tay Bridge, wedi ei ddal ger y postyn."),
    _nat("1926", "Old Tay Bridge again.", "Old Tay Bridge eto."),
    _nat("1927", "Jack’s last National, on Bright’s Boy.", "National olaf Jack, ar Bright’s Boy."),
    _nat("1929", "Easter Hero and the twisted plate.", "Easter Hero a’r bedol gam."),
    _nat("1930", "Sir Lindsay and the lost stirrups.", "Sir Lindsay a’r gwartholion coll."),
    _nat("1933", "Kellsboro’ Jack and the record time.", "Kellsboro’ Jack a’r amser gorau erioed."),
    _nat("1937", "Royal Mail, and three Welshmen.", "Royal Mail, a thri Chymro."),
    _src("cullinan", "The Irish Field, Tommy Cullinan", "The Irish Field, Tommy Cullinan", "Cullinan: one of the elite", "The Irish Field", "The Irish Field",
         "Easter Hero, Brown Tony, and Jack Anthony as a trainer.", "Easter Hero, Brown Tony, a Jack Anthony yn hyfforddwr.", _IF),
    _src("points", "Brian Lee, North Wales Live, 2013", "Brian Lee, North Wales Live, 2013", "Remarkable point-to-point riders who went on to win at Aintree", "Brian Lee, North Wales Live", "Brian Lee, North Wales Live",
         "The riders of south and west Wales, and the Gold Cup of 1936.", "Marchogion y de a’r gorllewin, a Chwpan Aur 1936.", _DP),
    _src("brown", "Horse Racing Hall of Fame", "Oriel Anfarwolion Rasio Ceffylau", "Brown Jack", "British Champions Series Hall of Fame", "Oriel Anfarwolion y British Champions Series",
         "The six wins at Ascot, and the trainer who could not watch.", "Y chwe buddugoliaeth yn Ascot, a’r hyfforddwr na allai wylio.", _BJ),
    _src("popular", "The Irish Field, Brown Jack", "The Irish Field, Brown Jack", "Brown Jack: the most popular horse in British racing was Irish", "Stan McCormack, The Irish Field, 2021", "Stan McCormack, The Irish Field, 2021",
         "The cheese, the letters and the crowds.", "Y caws, y llythyrau a’r tyrfaoedd.", _IB),
])

TITLE = "Jack Anthony: The Farmer’s Son Who Won Three Grand Nationals"
TITLE_CY = "Jack Anthony: Mab Fferm a Enillodd Dri Grand National"

_T = [
    ("At the second fence of the Grand National of 1915 a horse called Ally Sloper came down on top of the fence, and his jockey went sliding down his shoulder. He was as good as off. There was another horse beside him, and the man on it put out a hand and hauled him back into the saddle.[[century,n1915]]",
     "Wrth ail glawdd Grand National 1915 glaniodd ceffyl o’r enw Ally Sloper ar ben y clawdd, a llithrodd ei joci i lawr ei ysgwydd. Roedd cystal â bod ar lawr. Roedd ceffyl arall wrth ei ochr, ac estynnodd y dyn a oedd arno ei law a’i dynnu’n ôl i’r cyfrwy.[[century,n1915]]"),
    ("The jockey was Jack Anthony, from a farm at Llandyfaelog in Carmarthenshire. The man on the other horse was his brother Ivor. Jack rode on for another four miles and won.[[century,n1915]]",
     "Jack Anthony oedd y joci, o fferm yn Llandyfaelog yn sir Gaerfyrddin. Ei frawd Ivor oedd y dyn ar y ceffyl arall. Marchogodd Jack ymlaen am bedair milltir arall ac ennill.[[century,n1915]]"),
    ("|| Who | John Randolph Anthony, always called Jack", "|| Pwy | John Randolph Anthony, Jack i bawb"),
    ("|| Born | 21 January 1890, on a farm near Kidwelly", "|| Ganed | 21 Ionawr 1890, ar fferm ger Cydweli"),
    ("|| Grand Nationals won | 1911 on Glenside, 1915 on Ally Sloper, 1920 on Troytown", "|| Enillodd y Grand National | 1911 ar Glenside, 1915 ar Ally Sloper, 1920 ar Troytown"),
    ("|| Champion Jockey | 1914 and 1922", "|| Prif Joci | 1914 ac 1922"),
    ("|| His brothers | Ivor, Champion Jockey in 1912; Owen, second in the National of 1913", "|| Ei frodyr | Ivor, Prif Joci 1912; Owen, ail yn National 1913"),
    ("|| Winners ridden | 599", "|| Enillwyr a farchogodd | 599"),

    ("## Three Boys and Their Father’s Horses", "## Tri Bachgen a Cheffylau eu Tad"),
    ("Llandyfaelog is a country parish between Carmarthen and Kidwelly. The river Towy runs along the western side of it on its way to the sea. When Samuel Lewis described it in the nineteenth century he found good land, nearly all of it farmed, and an old church of St Maelog. Many of the big houses had been given up by their owners, and farmers lived in them.[[parish]]",
     "Plwyf gwledig rhwng Caerfyrddin a Chydweli yw Llandyfaelog. Rhed afon Tywi ar hyd ei ochr orllewinol ar ei ffordd i’r môr. Pan ddisgrifiodd Samuel Lewis ef yn y bedwaredd ganrif ar bymtheg cafodd dir da, bron y cyfan ohono’n cael ei ffermio, a hen eglwys i Sant Maelog. Roedd perchnogion llawer o’r tai mawr wedi eu gadael, a ffermwyr oedd yn byw ynddynt.[[parish]]"),
    ("!! jan-kidwelly", "!! jan-kidwelly"),
    ("-> town-kidwelly.html | Kidwelly, the town of the castle and of Gwenllian", "-> town-kidwelly.html | Cydweli, tref y castell a Gwenllian"),
    ("The Anthony farm was called Cilverthy.[[jack]] The father kept horses, and his sons rode them. Ivor was born in 1883, Owen in 1886, and Jack, the youngest of the three, on 21 January 1890.[[ivor,owen,jack,hall]] They took their father’s horses to the local shows, and to the point-to-points.[[jack]] Those are races for hunters, run across farmland, and the riders are not paid. South and west Wales have been sending good jockeys out of them ever since.[[points]]",
     "Cilverthy y gelwid fferm yr Anthonys.[[jack]] Cadwai’r tad geffylau, a’i feibion a’u marchogai. Ganed Ivor yn 1883, Owen yn 1886, a Jack, yr ieuengaf o’r tri, ar 21 Ionawr 1890.[[ivor,owen,jack,hall]] Aent â cheffylau eu tad i’r sioeau lleol, ac i’r rasys pwynt-i-bwynt.[[jack]] Rasys i geffylau hela yw’r rheini, dros dir fferm, ac ni thelir y marchogion. Mae’r de a’r gorllewin wedi bod yn anfon jocis da ohonynt byth er hynny.[[points]]"),
    ("Ivor went first. In 1904 he won the National Hunt Chase on Timothy Titus, and he was the leading amateur rider of that year. In 1906 there were five races on the card at Pembroke and he won them all.[[ivor]] The same year he rode in the Grand National at Aintree and came fourth.[[hall]]",
     "Ivor aeth yn gyntaf. Yn 1904 enillodd y National Hunt Chase ar Timothy Titus, ac ef oedd prif farchog amatur y flwyddyn honno. Yn 1906 roedd pum ras ar y rhaglen ym Mhenfro ac enillodd bob un.[[ivor]] Yr un flwyddyn marchogodd yn y Grand National yn Aintree a dod yn bedwerydd.[[hall]]"),
    ("On 6 March 1906 it was Jack’s turn. He was sixteen. He rode a horse called Mar Lodge II in a farmers’ race at Ludlow and won it.[[jack]] There were 598 more to come.",
     "Ar 6 Mawrth 1906 daeth tro Jack. Un ar bymtheg oed oedd ef. Marchogodd geffyl o’r enw Mar Lodge II mewn ras i ffermwyr yn Llwydlo a’i hennill.[[jack]] Roedd 598 arall i ddod."),
    ("!! jan-bay", "!! jan-bay"),

    ("## The Horse with One Eye", "## Y Ceffyl Unllygeidiog"),
    ("In Jack’s day the Grand National was run over about four and a half miles, twice round, with thirty fences to jump. In 1911 Frank Bibby had a horse in it called Glenside, who could see nothing with his right eye. He was not good in his wind either, and he had lately had a cough. He was at 20 to 1.[[n1911]]",
     "Yn nyddiau Jack rhedid y Grand National dros ryw bedair milltir a hanner, ddwywaith o amgylch y cwrs, â thri deg o gloddiau i’w neidio. Yn 1911 roedd gan Frank Bibby geffyl ynddo o’r enw Glenside, na welai ddim â’i lygad de. Nid oedd ei wynt yn dda chwaith, a buasai’n pesychu’n ddiweddar. 20 i 1 oedd ei bris.[[n1911]]"),
    ("Tich Mason was to have ridden him, but Mason had broken a leg. So they sent for Jack Anthony, who was twenty-one.[[jack,n1911]]",
     "Tich Mason oedd i fod i’w farchogaeth, ond roedd Mason wedi torri ei goes. Felly anfonwyd am Jack Anthony, a oedd yn un ar hugain oed.[[jack,n1911]]"),
    ("It was a sunny day, 24 March, and there was a bigger crowd than ever before. Twenty-six horses started. They set off too fast, and they began to fall at the first fence, and they went on falling. The favourite got stuck on the top of the seventh.[[n1911]] Jack settled Glenside in the middle of the field and let the others go. With half the race still to run there were only eight left in front of the stands, and he was fourth.[[n1911]]",
     "Diwrnod heulog oedd hi, 24 Mawrth, ac roedd tyrfa fwy nag erioed o’r blaen. Cychwynnodd chwech ar hugain o geffylau. Aethant yn rhy gyflym, a dechreuasant syrthio wrth y clawdd cyntaf, a dal i syrthio. Aeth y ffefryn yn sownd ar ben y seithfed.[[n1911]] Cadwodd Jack Glenside yng nghanol y maes a gadael i’r lleill fynd. A hanner y ras eto i’w rhedeg dim ond wyth oedd ar ôl o flaen yr eisteddleoedd, ac ef oedd y pedwerydd.[[n1911]]"),
    ("Then a horse called Caubeen, who was leading, would not jump the twenty-third. He got in the way of Rathnally behind him, and Rathnally’s jockey went over the fence without his horse. That left Jack and one other, Shady Girl. She was four lengths ahead at the twenty-sixth when she fell.[[n1911]]",
     "Yna gwrthododd ceffyl o’r enw Caubeen, a oedd ar y blaen, neidio’r trydydd ar hugain. Aeth ar draws ffordd Rathnally y tu ôl iddo, ac aeth joci Rathnally dros y clawdd heb ei geffyl. Gadawodd hynny Jack ac un arall, Shady Girl. Roedd hi bedwar hyd o’i flaen wrth y chweched ar hugain pan syrthiodd.[[n1911]]"),
    ("So he was in front by himself, with four fences to go, on a horse that could hardly put one foot before the other. Glenside made a very bad mistake at the twenty-eighth. He stumbled at the last. But Jack did not hurry him. He nursed him all the way home, and they won by twenty lengths or more. The other three that finished had all fallen or lost their riders on the way, and been mounted again.[[n1911,hall,jack]]",
     "Felly roedd ar y blaen ar ei ben ei hun, a phedwar clawdd i fynd, ar geffyl na allai ond prin roi un droed o flaen y llall. Gwnaeth Glenside gamgymeriad drwg iawn wrth yr wythfed ar hugain. Baglodd wrth yr olaf. Ond ni frysiodd Jack ef. Bu’n ofalus ohono’r holl ffordd adref, ac enillasant o ugain hyd neu fwy. Roedd y tri arall a orffennodd wedi syrthio neu golli eu marchogion ar y ffordd, ac wedi cael eu marchogaeth drachefn.[[n1911,hall,jack]]"),
    ("The man who has written the history of the race says that Jack was known to be strong, tough and fearless. That day, he says, he showed tenderness as well.[[n1911]]",
     "Dywed y gŵr a ysgrifennodd hanes y ras fod Jack yn adnabyddus am fod yn gryf, yn wydn ac yn ddi-ofn. Y diwrnod hwnnw, meddai, dangosodd dynerwch hefyd.[[n1911]]"),

    ("## Three Brothers in One Race", "## Tri Brawd mewn Un Ras"),
    ("In 1912 it was Ivor’s year. He was third in the National on Axle Pin, and by the end of the year he had ridden more winners over jumps than anybody and was Champion Jockey.[[n1912,ivor,hall]] The next year Owen rode Irish Mail at Aintree at 25 to 1. The horse made a very bad mistake at the twenty-seventh and was very tired, but Owen kept him going and came second.[[n1913]]",
     "Blwyddyn Ivor oedd 1912. Daeth yn drydydd yn y National ar Axle Pin, ac erbyn diwedd y flwyddyn roedd wedi marchogaeth mwy o enillwyr dros gloddiau na neb ac ef oedd y Prif Joci.[[n1912,ivor,hall]] Y flwyddyn wedyn marchogodd Owen Irish Mail yn Aintree am 25 i 1. Gwnaeth y ceffyl gamgymeriad drwg iawn wrth y seithfed ar hugain ac roedd wedi blino’n lân, ond cadwodd Owen ef i fynd a dod yn ail.[[n1913]]"),
    ("On 27 March 1914 all three of them were in the race at once: Jack on Couvrefeu, Owen on Great Cross and Ivor on Ilston. Ilston landed on the top of the fence at the Canal Turn and was out of it. Jack came sixth.[[n1914]] He rode sixty winners that year, and it was his turn to be Champion Jockey. The title had come to one farm in Carmarthenshire twice in three years.[[jack,hall]]",
     "Ar 27 Mawrth 1914 roedd y tri yn y ras ar unwaith: Jack ar Couvrefeu, Owen ar Great Cross ac Ivor ar Ilston. Glaniodd Ilston ar ben y clawdd wrth Dro’r Gamlas a dyna ddiwedd ei ras. Daeth Jack yn chweched.[[n1914]] Marchogodd drigain o enillwyr y flwyddyn honno, a’i dro ef oedd bod yn Brif Joci. Roedd y teitl wedi dod i un fferm yn sir Gaerfyrddin ddwywaith mewn tair blynedd.[[jack,hall]]"),

    ("## Ally Sloper, 1915", "## Ally Sloper, 1915"),
    ("When they ran the National again, on 26 March 1915, the country was at war. The stands were half empty, and many of the people there were in uniform.[[century,n1915]] Jack was on Ally Sloper, who was only six years old and had been named after a lazy fellow in a comic paper. The horse belonged to Lady Nelson, and Aubrey Hastings trained him at Wroughton in Wiltshire.[[century,ivor]]",
     "Pan redwyd y National eto, ar 26 Mawrth 1915, roedd y wlad mewn rhyfel. Roedd yr eisteddleoedd yn hanner gwag, a llawer o’r bobl yno mewn lifrai.[[century,n1915]] Roedd Jack ar Ally Sloper, nad oedd ond chwe blwydd oed ac a enwyd ar ôl dyn diog mewn papur comig. Eiddo’r Arglwyddes Nelson oedd y ceffyl, ac Aubrey Hastings a’i hyfforddai yn Wroughton yn swydd Wiltshire.[[century,ivor]]"),
    ("Ally Sloper had won three races over those fences already. This time he made a mess of the second, and that was when Ivor put out his hand. Ivor’s own horse fell at the very next fence.[[n1915]] Further on Ally Sloper blundered again at the Canal Turn, and Jack stayed on by himself.[[century,n1915]]",
     "Roedd Ally Sloper wedi ennill tair ras dros y cloddiau hynny eisoes. Y tro hwn gwnaeth smonach o’r ail, a dyna pryd yr estynnodd Ivor ei law. Syrthiodd ceffyl Ivor ei hun wrth y clawdd nesaf un.[[n1915]] Ymhellach ymlaen baglodd Ally Sloper eto wrth Dro’r Gamlas, ac arhosodd Jack arno heb gymorth neb.[[century,n1915]]"),
    ("They were a long way back by then, and it may have saved them. The leaders were going too fast and could not keep it up. The second time round Ally Sloper began to jump properly, and he passed them one after another. He was second at the last fence but one. He came to the last beside Jacobus, jumped it better, and won by two lengths.[[n1915]]",
     "Roeddent ymhell yn ôl erbyn hynny, ac efallai mai hynny a’u hachubodd. Roedd y rhai ar y blaen yn mynd yn rhy gyflym ac ni allent ddal ati. Yr ail dro o amgylch dechreuodd Ally Sloper neidio’n iawn, ac aeth heibio iddynt o un i un. Roedd yn ail wrth yr olaf ond un. Daeth at yr olaf wrth ochr Jacobus, ei neidio’n well, ac ennill o ddau hyd.[[n1915]]"),
    ("No woman had ever owned a Grand National winner before. Lady Nelson won £3,515, and she gave a quarter of the prize to the funds for soldiers and sailors.[[century,n1915]]",
     "Ni bu gwraig erioed o’r blaen yn berchen ar enillydd y Grand National. Enillodd yr Arglwyddes Nelson £3,515, a rhoddodd chwarter y wobr i’r cronfeydd ar gyfer milwyr a morwyr.[[century,n1915]]"),
    ("After that the War Office took Aintree over, and there was no National there until 1919.[[n1915]] Ivor came third in 1917 and third again in 1918, in the races that were run in its place.[[hall]]",
     "Wedi hynny cymerodd y Swyddfa Ryfel Aintree drosodd, ac ni bu National yno tan 1919.[[n1915]] Daeth Ivor yn drydydd yn 1917 ac yn drydydd eto yn 1918, yn y rasys a redwyd yn ei le.[[hall]]"),

    ("## Troytown in the Rain", "## Troytown yn y Glaw"),
    ("On 26 March 1920 King George V came to Aintree. It poured with rain, with a high wind behind it, and the course was sodden.[[n1920]] Jack was thirty years old now. He was on Troytown, an Irish horse, big and very strong, who had won the great steeplechase in Paris the year before. The trainer’s name was Algy Anthony, but he was no relation.[[n1920]]",
     "Ar 26 Mawrth 1920 daeth y Brenin Siôr V i Aintree. Roedd hi’n arllwys y glaw, a gwynt cryf yn ei yrru, a’r cwrs yn wlyb domen.[[n1920]] Deg ar hugain oed oedd Jack bellach. Roedd ar Troytown, ceffyl o Iwerddon, mawr a chryf iawn, a enillasai’r ras fawr dros gloddiau ym Mharis y flwyddyn cynt. Algy Anthony oedd enw’r hyfforddwr, ond nid oedd yn perthyn.[[n1920]]"),
    ("Poethlyn had won in 1919, and he was the favourite. He fell at the first fence, and three others fell there with him. Troytown was in front as they landed, and he meant to stay there.[[n1920]] He slipped on landing at the Water. He went through the nineteenth, and he went through the twenty-seventh, and each time something passed him. At the twenty-eighth he jumped back into the lead. Then he galloped away from them through the mud and won by twelve lengths.[[n1920]] Jack had trouble stopping him when it was over.[[n1920]]",
     "Roedd Poethlyn wedi ennill yn 1919, ac ef oedd y ffefryn. Syrthiodd wrth y clawdd cyntaf, a syrthiodd tri arall yno gydag ef. Roedd Troytown ar y blaen wrth iddynt lanio, ac yno y mynnai aros.[[n1920]] Llithrodd wrth lanio dros y Dŵr. Aeth drwy’r pedwerydd ar bymtheg, ac aeth drwy’r seithfed ar hugain, a phob tro aeth rhywbeth heibio iddo. Wrth yr wythfed ar hugain neidiodd yn ôl i’r blaen. Yna carlamodd oddi wrthynt drwy’r llaid ac ennill o ddeuddeg hyd.[[n1920]] Cafodd Jack drafferth i’w atal pan oedd y cyfan drosodd.[[n1920]]"),
    ("That was three. A one-eyed horse that had to be coaxed, a young one that could not keep his feet, and a giant that would not be held: he had won on each of them. And he had never been paid to ride. All three of his Nationals were won as an amateur, and he only became a professional in 1921.[[jack,hall,cullinan]]",
     "Dyna dri. Ceffyl unllygeidiog yr oedd yn rhaid ei ddenu ymlaen, un ifanc na allai gadw ar ei draed, a chawr na ellid ei ddal: roedd wedi ennill ar bob un ohonynt. Ac ni chawsai erioed ei dalu am farchogaeth. Yn amatur yr enillodd y tri National, ac yn 1921 yn unig y daeth yn joci proffesiynol.[[jack,hall,cullinan]]"),

    ("## The Welsh Years at Aintree", "## Blynyddoedd y Cymry yn Aintree"),
    ("Jack’s win was the first of three in a row for Wales. In 1921 the winner was ridden by Fred Rees, whom everybody called Dick, and in 1922 by his brother Lewis.[[century,points]] Lewis Rees was on Music Hall, and the man who had trained Music Hall was Owen Anthony. The horse had been hurt, and Owen had nursed him back to health. He had been a trainer for less than a year.[[n1922]]",
     "Buddugoliaeth Jack oedd y gyntaf o dair yn olynol i Gymru. Yn 1921 Fred Rees a farchogodd yr enillydd, Dick i bawb a’i hadwaenai, ac yn 1922 ei frawd Lewis.[[century,points]] Ar Music Hall yr oedd Lewis Rees, a’r dyn a hyfforddodd Music Hall oedd Owen Anthony. Roedd y ceffyl wedi cael anaf, ac Owen a’i hadferodd i iechyd. Buasai’n hyfforddwr ers llai na blwyddyn.[[n1922]]"),
    ("That same year Jack rode 78 winners and was Champion Jockey for the second time.[[jack,hall]] He went on looking for a fourth National, and he came very near it. In 1925 he was on the favourite, Old Tay Bridge. He led over the last fence and all up the long run to the finish, until Double Chance caught him forty yards from the post.[[n1925]] He won the Scottish Grand National that same year, on Gerald L.[[jack]] In 1926 he was second again at Aintree on Old Tay Bridge, and in front after the last.[[n1926]] In 1927 he had to carry twelve stone seven on Bright’s Boy, through mud, and he was in the lead with one fence to go. He finished third.[[n1927]]",
     "Yr un flwyddyn marchogodd Jack 78 o enillwyr ac ef oedd y Prif Joci am yr ail dro.[[jack,hall]] Daliodd i geisio pedwerydd National, a daeth yn agos iawn ato. Yn 1925 roedd ar y ffefryn, Old Tay Bridge. Ef oedd ar y blaen dros y clawdd olaf ac ar hyd y rhediad hir at y terfyn, nes i Double Chance ei ddal ddeugain llath o’r postyn.[[n1925]] Enillodd Grand National yr Alban yr un flwyddyn, ar Gerald L.[[jack]] Yn 1926 daeth yn ail eto yn Aintree ar Old Tay Bridge, ac ar y blaen wedi’r olaf.[[n1926]] Yn 1927 rhaid oedd i Bright’s Boy gario deuddeg stôn saith, drwy’r llaid, ac roedd ef a Jack ar y blaen ag un clawdd i fynd. Trydydd oeddent.[[n1927]]"),
    ("That was the end of his riding.[[jack]] He had been in twelve Grand Nationals. In six of them he had come home in the first three.[[jack,hall]]",
     "Dyna ddiwedd ei farchogaeth.[[jack]] Bu mewn deuddeg Grand National. Mewn chwech ohonynt daeth adref ymhlith y tri cyntaf.[[jack,hall]]"),

    ("## Easter Hero", "## Easter Hero"),
    ("He set up as a trainer at Letcombe Regis, near Wantage. The American Jock Whitney sent him horses, and one of them was Easter Hero.[[jack]] In the spring of 1929 Easter Hero won the Cheltenham Gold Cup by twenty lengths, with Dick Rees riding him.[[cullinan,n1929]] Then he went to Aintree.",
     "Dechreuodd hyfforddi yn Letcombe Regis, ger Wantage. Anfonai’r Americanwr Jock Whitney geffylau ato, ac un ohonynt oedd Easter Hero.[[jack]] Yng ngwanwyn 1929 enillodd Easter Hero Gwpan Aur Cheltenham o ugain hyd, a Dick Rees yn ei farchogaeth.[[cullinan,n1929]] Yna aeth i Aintree."),
    ("Sixty-six horses ran in the National that year, more than ever before. Easter Hero had the most to carry of all of them, and he led nearly the whole way.[[n1929,cullinan]] Late in the second round one of his racing shoes was twisted out of shape. He went on galloping on it and jumping on it. Only one horse got past him, and that was Gregalach, who was at 100 to 1.[[n1929,cullinan]]",
     "Rhedodd chwech a thrigain o geffylau yn y National y flwyddyn honno, mwy nag erioed o’r blaen. Easter Hero oedd â’r pwysau trymaf ohonynt i gyd, ac ef a arweiniodd bron yr holl ffordd.[[n1929,cullinan]] Yn hwyr yn yr ail gylch plygwyd un o’i bedolau rasio o’i siâp. Daliodd i garlamu arni ac i neidio arni. Un ceffyl yn unig a aeth heibio iddo, a Gregalach oedd hwnnw, a oedd yn 100 i 1.[[n1929,cullinan]]"),
    ("In 1930 Jack won the Champion Hurdle at Cheltenham with Brown Tony and the Gold Cup with Easter Hero again.[[jack,cullinan]] Easter Hero was hurt, and could not run in the National. That left Sir Lindsay to run for the stable, with Dudley Williams of Carmarthen on him. They were level with the best of them at the last fence. Sir Lindsay hit it, and Dudley Williams lost both his stirrups and could not get them back. He was third, by less than two lengths.[[points,n1930,cullinan]]",
     "Yn 1930 enillodd Jack y Champion Hurdle yn Cheltenham gyda Brown Tony a’r Cwpan Aur gydag Easter Hero eto.[[jack,cullinan]] Cafodd Easter Hero anaf, ac ni allai redeg yn y National. Sir Lindsay felly a redodd dros y stabl, a Dudley Williams o Gaerfyrddin ar ei gefn. Roeddent gyda’r goreuon wrth y clawdd olaf. Trawodd Sir Lindsay ef, a chollodd Dudley Williams ei ddwy warthol a methu â’u cael yn ôl. Trydydd oedd ef, o lai na dau hyd.[[points,n1930,cullinan]]"),
    ("-> town-carmarthen.html | Carmarthen, the oldest town in Wales", "-> town-carmarthen.html | Caerfyrddin, tref hynaf Cymru"),

    ("## Ivor at Wroughton", "## Ivor yn Wroughton"),
    ("Ivor had fallen badly at Ludlow in 1924, and he had to stop riding. He went to Wroughton to help Aubrey Hastings. When Hastings died in May 1929 Ivor took over the stable, and among the horses there was Brown Jack.[[ivor]]",
     "Cawsai Ivor gwymp drwg yn Llwydlo yn 1924, a bu’n rhaid iddo roi’r gorau i farchogaeth. Aeth i Wroughton i helpu Aubrey Hastings. Pan fu Hastings farw ym mis Mai 1929 cymerodd Ivor y stabl drosodd, ac ymhlith y ceffylau yno roedd Brown Jack.[[ivor]]"),
    ("Brown Jack won the Queen Alexandra Stakes at Ascot that summer. It is the longest flat race in Britain. He won it again for Ivor every year for five years, which made six. People sent him parcels of cheese, which he was very fond of.[[ivor,brown,popular]] In 1934 he was ten years old, and it was to be his last race. Ivor could not bear to look. He sat by himself on a seat in the paddock until he heard the cheering, and then he knew.[[brown]]",
     "Enillodd Brown Jack y Queen Alexandra Stakes yn Ascot yr haf hwnnw. Honno yw’r ras hwyaf ar y gwastad ym Mhrydain. Enillodd hi eto i Ivor bob blwyddyn am bum mlynedd, a dyna chwech. Anfonai pobl barseli o gaws ato, ac yntau’n hoff iawn ohono.[[ivor,brown,popular]] Yn 1934 roedd yn ddeg oed, a hon oedd i fod ei ras olaf. Ni allai Ivor oddef edrych. Eisteddodd ar ei ben ei hun ar sedd yn y padog nes clywed y bloeddio, ac yna fe wyddai.[[brown]]"),
    ("At Aintree things went his way. In 1933 he sent Kellsboro’ Jack there with Dudley Williams, and they won the National in a faster time than it had ever been won.[[n1933,points]] Ivor always said that Kellsboro’ Jack was the greatest jumper of the Aintree fences that he had known. The horse was buried in America, in the Adirondack Hills, and when Ivor went to the races at Saratoga after the war he would go to see the grave.[[ivor]] In 1937 he sent Royal Mail with Evan Williams of Cowbridge. The owner was a Welshman too, Hugh Lloyd Thomas, and so a Welsh owner, a Welsh trainer and a Welsh jockey won the Grand National together.[[n1937,points]]",
     "Aeth pethau o’i blaid yn Aintree. Yn 1933 anfonodd Kellsboro’ Jack yno gyda Dudley Williams, ac enillasant y National mewn amser cyflymach nag erioed.[[n1933,points]] Barnai Ivor bob amser mai Kellsboro’ Jack oedd y neidiwr gorau a welsai dros gloddiau Aintree. Yn America y claddwyd y ceffyl, ym mryniau’r Adirondack, a phan âi Ivor i’r rasys yn Saratoga wedi’r rhyfel âi i weld y bedd.[[ivor]] Yn 1937 anfonodd Royal Mail gydag Evan Williams o’r Bont-faen. Cymro oedd y perchennog hefyd, Hugh Lloyd Thomas, ac felly enillodd perchennog o Gymro, hyfforddwr o Gymro a joci o Gymro y Grand National gyda’i gilydd.[[n1937,points]]"),
    ("He trained the winner of the Welsh Grand National three times as well. He had ridden the winner of it himself in 1911, and the winner of the Scottish National in 1908.[[ivor,hall]]",
     "Hyfforddodd enillydd Grand National Cymru deirgwaith hefyd. Roedd wedi marchogaeth yr enillydd ei hun yn 1911, ac enillydd Grand National yr Alban yn 1908.[[ivor,hall]]"),
    ("-> town-chepstow.html | Chepstow, home of the Welsh Grand National since 1949", "-> town-chepstow.html | Cas-gwent, cartref Grand National Cymru er 1949"),

    ("## Owen and Golden Miller", "## Owen a Golden Miller"),
    ("Owen had a stable of his own by then. He said what he thought, and he liked to be in bed by ten. Dorothy Paget, one of the owners he trained for, used to telephone her trainers in the middle of the night. Owen told her not to telephone him.[[owen]]",
     "Roedd gan Owen ei stabl ei hun erbyn hynny. Dywedai ei feddwl yn blaen, a hoffai fod yn ei wely erbyn deg. Arferai Dorothy Paget, un o’r perchnogion yr hyfforddai drostynt, ffonio ei hyfforddwyr ganol nos. Dywedodd Owen wrthi am beidio â’i ffonio ef.[[owen]]"),
    ("Owen had already won the Cheltenham Gold Cup in 1927 with Thrown In.[[seven]] Dorothy Paget sent him Golden Miller. In 1936 he won the Gold Cup with him, with Evan Williams in the saddle, and the horse that they beat was Royal Mail.[[owen,points]] In 1940 he won the Gold Cup and the Champion Hurdle at the same meeting, with Roman Hackle and Solford. He died suddenly at Letcombe on 11 September 1941.[[owen]]",
     "Roedd Owen eisoes wedi ennill Cwpan Aur Cheltenham yn 1927 gyda Thrown In.[[seven]] Anfonodd Dorothy Paget Golden Miller ato. Yn 1936 enillodd y Cwpan Aur gydag ef, ac Evan Williams yn y cyfrwy, a’r ceffyl a gurwyd ganddynt oedd Royal Mail.[[owen,points]] Yn 1940 enillodd y Cwpan Aur a’r Champion Hurdle yn yr un cyfarfod, gyda Roman Hackle a Solford. Bu farw’n sydyn yn Letcombe ar 11 Medi 1941.[[owen]]"),

    ("## What the Brothers Won", "## Yr Hyn a Enillodd y Brodyr"),
    ("Ivor won the Gold Cup in 1938 with Morse Code and in 1941 with Poet Prince. That made seven for the three brothers from 1927 to 1941, two each for Ivor and Jack and three for Owen.[[seven,jack,ivor,owen]] They had won the Grand National six times as well: Jack three times in the saddle, Ivor twice as a trainer and Owen once.[[hall,ivor,owen]]",
     "Enillodd Ivor y Cwpan Aur yn 1938 gyda Morse Code ac yn 1941 gyda Poet Prince. Gwnâi hynny saith i’r tri brawd rhwng 1927 a 1941, dau yr un i Ivor a Jack a thri i Owen.[[seven,jack,ivor,owen]] Roeddent wedi ennill y Grand National chwe gwaith hefyd: Jack deirgwaith yn y cyfrwy, Ivor ddwywaith yn hyfforddwr ac Owen unwaith.[[hall,ivor,owen]]"),
    ("Jack died at Letcombe Regis on 10 July 1954, aged 64.[[jack,hall]] Ivor went on training at Wroughton until 1953, and died there in August 1959.[[ivor]] In 1991 Jack was one of the early names to go into the Welsh Sports Hall of Fame, number 11 on the roll.[[hall]] The Irish Field says that he was described as the Fred Winter of his generation, a man who proved his worth first as a jockey and then as a trainer.[[cullinan]]",
     "Bu farw Jack yn Letcombe Regis ar 10 Gorffennaf 1954, yn 64 oed.[[jack,hall]] Daliodd Ivor i hyfforddi yn Wroughton hyd 1953, a bu farw yno ym mis Awst 1959.[[ivor]] Yn 1991 roedd Jack yn un o’r enwau cynnar i’w derbyn i Oriel Anfarwolion Chwaraeon Cymru, rhif 11 ar y rhestr.[[hall]] Yn ôl papur The Irish Field disgrifiwyd ef fel Fred Winter ei genhedlaeth, gŵr a brofodd ei werth yn joci yn gyntaf ac yna’n hyfforddwr.[[cullinan]]"),
    ("Jack Anthony’s name is not heard as often now as it once was. But three boys who learned to ride on one farm at Llandyfaelog, on their father’s horses, had a hand in winning six Grand Nationals. In one of them it was Ivor’s hand, held out at the second fence.[[n1915,jack,hall]]",
     "Ni chlywir enw Jack Anthony mor aml heddiw ag y bu. Ond roedd gan dri bachgen a ddysgodd farchogaeth ar un fferm yn Llandyfaelog, ar geffylau eu tad, ran mewn ennill chwe Grand National. Mewn un ohonynt llaw Ivor oedd honno, wedi ei hestyn wrth yr ail glawdd.[[n1915,jack,hall]]"),
]
P_EN = _own([a for a, b in _T])
P_CY = _own([b for a, b in _T])

STORY = dict(id="jack-anthony-grand-national-jockey", era="modern", art="horse", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-kidwelly.html", "Kidwelly", "Cydweli"), ("town-carmarthen.html", "Carmarthen", "Caerfyrddin"), ("town-chepstow.html", "Chepstow", "Cas-gwent")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Jack Anthony of Llandyfaelog won the Grand National three times, on Glenside, Ally Sloper and Troytown, and he was an amateur every time. His brothers Ivor and Owen rode in it beside him, and afterwards they trained three more winners.",
  sumCy="Enillodd Jack Anthony o Landyfaelog y Grand National deirgwaith, ar Glenside, Ally Sloper a Troytown, ac amatur ydoedd bob tro. Marchogai ei frodyr Ivor ac Owen ynddo wrth ei ochr, ac wedyn hyfforddasant dri enillydd arall.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"jack-anthony-grand-national-jockey": dict(cy_slug="jack-anthony-joci-grand-national", picture="c:View to Carmarthen Bay from Llansaint - geograph.org.uk - 7426785.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_W, "Welsh Sports Hall of Fame", "Jack Anthony", "Inducted 1991", "His life and his brothers’ records.", "Ei fywyd a chofnodion ei frodyr.", _HF),
      (_W, "Welsh Sports Hall of Fame", "100 Years Ago: A Welsh Grand National Winner", "April 2020", "The race of 1915, and the Welsh winners.", "Ras 1915, a’r enillwyr o Gymry.", _HC),
      (_W, "Chris Dowling", "Grand National Ultimate History: 1911", "Grand National Ultimate History", "Glenside’s race.", "Ras Glenside.", _G % "1911"),
      (_W, "Chris Dowling", "Grand National Ultimate History: 1915", "Grand National Ultimate History", "Ally Sloper’s race.", "Ras Ally Sloper.", _G % "1915"),
      (_W, "Chris Dowling", "Grand National Ultimate History: 1920", "Grand National Ultimate History", "Troytown’s race.", "Ras Troytown.", _G % "1920"),
      (_W, "Jockeypedia", "Anthony, Jack (1890–1954)", "Jockeypedia", "His life and his horses.", "Ei fywyd a’i geffylau.", _JJ),
      (_W, "Jockeypedia", "Anthony, Ivor (1883–1959)", "Jockeypedia", "Champion Jockey and trainer.", "Prif Joci a hyfforddwr.", _JI),
      (_W, "Jockeypedia", "Anthony, Owen (1886–1941)", "Jockeypedia", "Trainer of Music Hall and Golden Miller.", "Hyfforddwr Music Hall a Golden Miller.", _JO),
      (_W, "The Irish Field", "Cullinan: one of the elite", "The Irish Field", "Easter Hero and Brown Tony.", "Easter Hero a Brown Tony.", _IF),
      (_W, "British Champions Series Hall of Fame", "Brown Jack", "Horse Racing Hall of Fame", "The six wins at Ascot.", "Y chwe buddugoliaeth yn Ascot.", _BJ),
      (_W, "Brian Lee", "Remarkable point-to-point riders who went on to win at Aintree", "North Wales Live, 2013", "The riders of south and west Wales.", "Marchogion y de a’r gorllewin.", _DP),
    ])}
