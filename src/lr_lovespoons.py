"""The Welsh Lovespoon: a ten-minute long read (story-lovespoons.html, /en/long-reads/lovespoons,
/cy/erthyglau/llwyau-caru). One of the new 10-minute long reads, 3 December 2026 (src/kings_before_rome.py reads lr_*.py).

Read for this page: Amgueddfa Cymru's article "Welsh love spoons" (the oldest dated spoon of 1667, the woods, the pocket
knife, the long winter months, the symbols and what they are taken to mean, the gift today); the museum's catalogue
record for the 1667 spoon (35.62, inscribed LR and later IW, 22 cm, given in 1935); People's Collection Wales on the
spoons at St Fagans; Fflur Morse, "Tokens of Love" (Amgueddfa Cymru, 2024: knitting sheaths, staybusks, the 1758 horn);
the museum's history of St Fagans (opened 1 July 1948, Iorwerth Peate); the Dictionary of Welsh Biography on Peate;
David Western's books on lovespoons (Fox Chapel), named only.
House rules (EDITORIAL.md): proud; voice "I"; the Cymry and Cymraeg; customs are tradition, never myth; no "knotwork"
called by the banned word; miles not km.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_MW = "https://museum.wales/blog/1033/Welsh-love-spoons/"
_OBJ = "https://museum.wales/collections/online/object/f4abd0cc-fa6b-3267-ad6c-2502fd012fc8"
_PCW = "https://www.peoplescollection.wales/collections/434821/"
_TOK = "https://museum.wales/blog/2297/Tokens-of-Love-/"
_SFH = "https://museum.wales/stfagans/stfagans-history/"
_PEATE = "https://biography.wales/article/s6-PEAT-CYF-1901"
_WEST = "https://foxchapelpublishing.com/products/history-of-lovespoons"

_K = "lr-spoon-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


CITES = dict([
    _src("mw", "Amgueddfa Cymru, Welsh love spoons", "Amgueddfa Cymru, Llwyau caru",
         "Welsh love spoons", "Amgueddfa Cymru – Museum Wales, St Fagans curators", "Amgueddfa Cymru, curaduron Sain Ffagan",
         "Each spoon was a unique love token, shaped with great care from a single piece of wood, often in the long winter months when work on the farm was slow; simple tools such as small pocket knives were used, and close-grained woods such as sycamore, box and fruit woods were favoured; the museum’s oldest dated spoon is of 1667, and its 18th- and 19th-century spoons are the heart of the collection; the article gives what the symbols are taken to mean: hearts for love, chain links for loyalty, balls in a cage for the children hoped for, keys and keyholes for security, the wheel for a vow to work and guide, diamonds for prosperity, double bowls for two souls as one; today lovespoons are given for weddings, birthdays, anniversaries and christenings, and the craft carries on through a new generation of carvers.",
         "Roedd pob llwy yn rhodd serch unigryw, wedi’i siapio’n ofalus o un darn o bren, yn aml yn ystod misoedd hir y gaeaf pan oedd gwaith y fferm yn llac; defnyddid offer syml fel cyllyll poced bach, a ffefrid coed clos eu graen fel sycamorwydden, pren bocs a choed ffrwythau; llwy ddyddiedig hynaf yr amgueddfa yw un 1667, a llwyau’r 18fed a’r 19eg ganrif yw calon y casgliad; rhydd yr erthygl ystyr y symbolau: calonnau am gariad, dolennau cadwyn am ffyddlondeb, peli mewn cawell am y plant y gobeithid amdanynt, allweddi a thyllau clo am ddiogelwch, yr olwyn am addewid i weithio ac arwain, diemwntau am lwyddiant, dwy fowlen am ddau enaid yn un; heddiw rhoddir llwyau caru ar gyfer priodasau, penblwyddi, dathliadau a bedyddiadau, ac mae’r grefft yn parhau drwy genhedlaeth newydd o gerfwyr.",
         _MW),
    _src("obj", "Amgueddfa Cymru, lovespoon dated 1667", "Amgueddfa Cymru, llwy garu 1667",
         "Lovespoon (35.62), Collections Online", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "A lovespoon dated 1667, inscribed LR and later IW, 22 cm long, given to the museum in 1935; the oldest dated spoon in the national collection.",
         "Llwy garu ddyddiedig 1667, ac arni’r llythrennau LR ac yn ddiweddarach IW, 22 cm o hyd, a roddwyd i’r amgueddfa yn 1935; y llwy ddyddiedig hynaf yn y casgliad cenedlaethol.",
         _OBJ),
    _src("pcw", "People’s Collection Wales, lovespoons", "Casgliad y Werin, llwyau caru",
         "Lovespoons at St Fagans", "People’s Collection Wales", "Casgliad y Werin Cymru",
         "Lovespoons are the best-known Welsh love tokens, given by suitors to their sweethearts since at least the mid to late 17th century; the oldest at St Fagans National Museum of History is dated 1667; a new generation of carvers keeps the custom going, and some of their spoons have been given to the museum.",
         "Llwyau caru yw rhoddion serch Cymreig mwyaf adnabyddus, a roddwyd gan gariadon i’w cariadferched ers o leiaf canol neu ddiwedd yr 17eg ganrif; mae’r hynaf yn Amgueddfa Werin Sain Ffagan wedi’i dyddio 1667; mae cenhedlaeth newydd o gerfwyr yn cadw’r arfer i fynd, a rhoddwyd rhai o’u llwyau i’r amgueddfa.",
         _PCW),
    _src("tok", "Fflur Morse, Tokens of Love", "Fflur Morse, Rhoddion Serch",
         "Tokens of Love", "Fflur Morse, Senior Curator of Cultural Life, Amgueddfa Cymru, 2024",
         "Fflur Morse, Uwch Guradur Bywyd Diwylliannol, Amgueddfa Cymru, 2024",
         "Love tokens were made by people of every class from cheap, easily found materials, each one unique; carved knitting sheaths, one of 1802 with a flower, a heart and a fish, another of 1754; staybusks given because they sat close to the heart, one from Llanwrtyd carved with a wheel and the initials RM and IM; a cow’s horn carved in the Aberystwyth area in 1758 by Edward Davis for his sweetheart Mary; balls carved in a cage taken to mean the children hoped for.",
         "Gwnaed rhoddion serch gan bobl o bob dosbarth o ddefnyddiau rhad a hawdd eu cael, pob un yn unigryw; gweinellau gwau cerfiedig, un o 1802 â blodyn, calon a physgodyn, un arall o 1754; staesfyrddau a roddid am eu bod yn gorwedd yn agos at y galon, un o Lanwrtyd ag olwyn a’r llythrennau RM ac IM; corn buwch a gerfiwyd yn ardal Aberystwyth yn 1758 gan Edward Davis i’w gariad Mary; peli wedi’u cerfio mewn cawell yn arwydd o’r plant y gobeithid amdanynt.",
         _TOK),
    _src("sfh", "Amgueddfa Cymru, history of St Fagans", "Amgueddfa Cymru, hanes Sain Ffagan",
         "A Brief History of St Fagans", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "St Fagans first opened its gates to the public on 1 July 1948, in the grounds of St Fagans Castle; its head from 1948 to 1971 was Dr Iorwerth C. Peate.",
         "Agorodd Sain Ffagan ei gatiau i’r cyhoedd gyntaf ar 1 Gorffennaf 1948, ar dir Castell Sain Ffagan; ei bennaeth o 1948 hyd 1971 oedd Dr Iorwerth C. Peate.",
         _SFH),
    _src("peate", "Dictionary of Welsh Biography, Iorwerth Peate", "Y Bywgraffiadur, Iorwerth Peate",
         "PEATE, IORWERTH CYFEILIOG (1901–1982), Curator of the Welsh Folk Museum, 1948–1971, scholar and poet",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Peate was appointed in 1948 as Keeper-in-Charge, later Curator, of the new Folk Museum in the grounds of St Fagans Castle.",
         "Penodwyd Peate yn 1948 yn Geidwad â Gofal, ac yn ddiweddarach yn Guradur, yr Amgueddfa Werin newydd ar dir Castell Sain Ffagan.",
         _PEATE),
    _src("west", "David Western, History of Lovespoons", "David Western, History of Lovespoons",
         "History of Lovespoons: The Art and Traditions of a Romantic Craft", "David Western, Fox Chapel Publishing, 2012",
         "David Western, Fox Chapel Publishing, 2012",
         "A Cardiff-born carver who makes lovespoons to order in Victoria, British Columbia, tells the history of the lovespoon, its symbols and how to read them, with a gallery of spoons by carvers of today.",
         "Cerfiwr a aned yng Nghaerdydd ac sy’n gwneud llwyau caru ar archeb yn Victoria, British Columbia, yn adrodd hanes y llwy garu, ei symbolau a sut i’w darllen, gydag oriel o lwyau gan gerfwyr heddiw.",
         _WEST),
    _src("mwobj", "Amgueddfa Cymru, Collections Online, lovespoons", "Amgueddfa Cymru, Casgliadau Ar-lein, llwyau caru",
         "Lovespoon records, Collections Online", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "The catalogue records of the museum’s lovespoons, among them spoons of sycamore, a spoon with a single ball running free in its cage under a carved heart, and spoons made today by woodcarvers as gifts for family events; a lovespoon was a love token made by a young man for his sweetheart.",
         "Cofnodion catalog llwyau caru’r amgueddfa, yn eu plith llwyau sycamorwydden, llwy ag un bêl yn rhedeg yn rhydd yn ei chawell dan galon gerfiedig, a llwyau a wneir heddiw gan gerfwyr pren yn rhoddion i ddathliadau teulu; rhodd serch oedd llwy garu a wnaed gan ŵr ifanc i’w gariad.",
         "https://museum.wales/collections/online/object/bf4e14ae-4941-393d-93f9-6a196f828e50"),
])

TITLE = "The Welsh Lovespoon: A Heart Carved in Wood"
TITLE_CY = "Y Llwy Garu: Calon Wedi’i Cherfio mewn Pren"

P_EN = [
    "On a winter night in a Welsh farmhouse, long ago, a young man sat by the fire with a piece of sycamore on his knee and a small knife in his hand. He was carving a spoon, but not a spoon for the porridge pot. Every link of its chain, every heart and every little ball turning in its cage was a message to one young woman. When it was done he would give it to her, and if she took it, the two of them would know where they stood. This was the llwy garu, the lovespoon, and it is one of the loveliest things the Cymry (the Welsh) ever made.",
    "This is the story of that spoon: the oldest dated one, carved in 1667 and kept today in the national collection at St Fagans; the long evenings when spoons were made; the language of the carving, which every girl in the parish could read; the other love tokens that went with it; and the way the lovespoon has come down to the present day, still carved, still given, still treasured in homes in Wales and far beyond.",
    "|| What | A spoon carved by hand from a single piece of wood, given as a token of love",
    "|| In Cymraeg | Llwy garu, plural llwyau caru",
    "|| Oldest dated | 1667, inscribed LR, in the collection of Amgueddfa Cymru",
    "|| Wood | Sycamore above all, with box and fruit woods",
    "|| Tool | A small pocket knife, worked through the winter months",
    "|| Where to see them | St Fagans National Museum of History, near Cardiff",
    "|| Today | Given for weddings, anniversaries, birthdays and christenings",
    "## A Spoon Made for One Person",
    "A lovespoon is not a thing bought at a fair. In the Welsh tradition it was made by the giver himself, for one person only, and that is what gave it its worth. Amgueddfa Cymru, the national museum, puts it simply: each spoon was a unique love token, shaped with great care and devotion, and the best of them were carved from a single piece of wood.[[cite:" + _K + "mw]] There were no joints and no glue. If a carver wanted a chain hanging from the handle, he cut the links out of the solid wood, one inside the other, so that they swung free and yet had never been apart.",
    "That was the whole point. A chain made from one piece of wood cannot be broken without breaking the spoon. A ball carved inside a little cage cannot be taken out, and yet it rolls freely. Every one of these clever pieces of work showed the young woman two things at once: how much patience the carver had, and how much he was thinking of her while he worked. A spoon like that took weeks, and every hour of it was a gift.",
    "Spoons were a natural thing to carve in old Wales. In a farmhouse or a cottage most of the everyday things on the table and the dresser were made of wood, and many a man could turn his hand to a spoon or a ladle for the house. The museum notes that the love token grew out of that everyday skill.[[cite:" + _K + "mwobj]] What changed was the purpose. A spoon for the house had to be strong and plain; a spoon for a sweetheart could be as fine and as fanciful as the carver dared, with a handle so pierced and carved that it could never be used to eat with at all.",
    "## The Oldest Dated Spoon, 1667",
    "How far back does the custom go? The best answer is a spoon. In the store of Amgueddfa Cymru at St Fagans lies a lovespoon carved with a date, 1667. It is about 22 centimetres long, a little under nine inches, and it bears the initials LR, with the letters IW added later by another hand. It was given to the museum in 1935.[[cite:" + _K + "obj]] It is the oldest dated lovespoon in the national collection, and People’s Collection Wales describes the lovespoon as the best-known of all Welsh love tokens, given by suitors to their sweethearts since at least the middle or end of the 17th century.[[cite:" + _K + "pcw]]",
    "Those letters tell their own story. LR was surely the person the spoon was made for, or the one who made it, in the years after the Civil War, when Charles II had not long been back on the throne. Then, some time later, someone carved IW beside them. Perhaps the spoon was handed down, mother to daughter, and a new owner added her own mark. Perhaps it was given a second time, by a second young man. The spoon does not tell, and I would not invent a story for it. But it shows that a lovespoon was a thing to be kept, valued and passed on, not thrown away when the courting was over.",
    "Most of the spoons in the collection are younger: the museum says that spoons of the 18th and 19th centuries form the heart of it.[[cite:" + _K + "mw]] Those were the great years of the lovespoon, when the custom was alive in farmhouses and cottages from one end of Wales to the other, and the carving grew bolder and more inventive with every generation.",
    "## Long Winter Nights by the Fire",
    "The lovespoon belongs to the winter. On a Welsh farm the year was full of hard outdoor work, from the lambing to the hay and the harvest, and there was little time to sit. But when the days drew in and the work on the land slowed down, there were long evenings by the fire. The museum says that spoons were often carved in those winter months.[[cite:" + _K + "mw]] A young man could sit in the light of the hearth with his knife while the family talked, sang or told stories around him.",
    "The tools were simple. A small pocket knife did most of the work, the same knife a farm lad carried every day.[[cite:" + _K + "mw]] Some carvers had a gouge or a small drill as well, but the marvel of the old spoons is how much was done with so little. The wood mattered too. A carver wanted a close-grained wood that would take fine detail without splitting, and the favourites were sycamore, box and the woods of fruit trees.[[cite:" + _K + "mw]] Sycamore grew around many Welsh farms, its wood pale and even, and a great many of the spoons at St Fagans are made of it.[[cite:" + _K + "mwobj]]",
    "I can picture the work going on through a whole winter: the blank cut from a log and left to season, the shape drawn out, the bowl hollowed, then the long, careful job of the handle, a little at a time, so that one slip would not ruin weeks of work. The finished spoon was rubbed smooth and polished with handling until it glowed. Nobody in the house could have missed what the young man was making, or for whom, and that was part of the fun of it.",
    "## Reading the Carving",
    "Every lovespoon spoke. The carver did not write a letter, and in many a Welsh home in those days few could have read one, but he did not need to. The shapes on the handle had meanings that both of them knew, and a young woman holding the spoon could read his feelings in the wood.",
    "!! trea-lovespoon",
    "The heart is the plainest of all: love itself, and two hearts side by side meant a love returned. Chain links stood for loyalty and faithfulness, a couple bound together. Balls carved loose inside a cage were taken to mean the number of children the carver hoped for, or else a young man held captive by his love. A key or a keyhole spoke of security, a home that would be kept safe, or the key to the carver’s heart. A wheel carried the carver’s promise to work hard and to guide his loved one through life. Diamonds wished for good fortune and promised that he would provide well. A spoon with two bowls side by side stood for two people joined as one.[[cite:" + _K + "mw]]",
    "Some spoons carry bells, which many carvers today read as the wedding bells rung at the church door, and later spoons carry the emblems of Wales itself, the daffodil and the red dragon, so that a gift of love is a gift of home as well.[[cite:" + _K + "mw," + _K + "west]] The museum’s own records show how freely the old carvers worked with these signs: one spoon has a single ball running loose in its cage beneath a carved heart, a whole proposal of marriage in two shapes.[[cite:" + _K + "mwobj]]",
    "An old spoon can be read this way. A long chain and a cage with four balls might say: I am yours for good, and I hope for a full house of children. A wheel and a keyhole might say: I will work for the two of us, and I will keep the home safe. These were not words a shy young man found easy to say aloud by the farmyard gate. With a spoon he could say them all at once, and say them beautifully.",
    "## The Language of Courtship",
    "Welsh tradition says that the spoon was given by a young man to the young woman he was courting. If she accepted it, it was a sign that she welcomed him; if she gave it back, he had his answer too, without a word said in front of the neighbours. A spoon was a thing to keep, and many were kept for a lifetime and handed down in the family, which is how so many old spoons came at last to the national museum.[[cite:" + _K + "pcw," + _K + "mwobj]]",
    "The lovespoon was not the only token of its kind. Fflur Morse, Senior Curator of Cultural Life at Amgueddfa Cymru, has written about the other love tokens in the national collection, and they show a whole culture of carved gifts.[[cite:" + _K + "tok]] There are knitting sheaths, the small carved holders that a woman tucked into her waistband to hold one needle steady while she knitted, which left her other hand free for the yarn. Young men carved them for their sweethearts, and the museum has one dated 1754 and another of 1802, carved with a flower, a heart and a fish, and with the same balls in a cage that appear on lovespoons.[[cite:" + _K + "tok]]",
    "There are staybusks too, the flat strips of wood that stiffened the front of a woman’s stays. A suitor gave one because, as the curator puts it, it would sit close to the heart. One from Llanwrtyd is carved with the initials RM and IM and with a wheel, the same promise to work and to guide that appears on the spoons.[[cite:" + _K + "tok]] And there is a cow’s horn carved in the Aberystwyth area in 1758 by Edward Davis for his sweetheart, Mary, with their names and a heart.[[cite:" + _K + "tok]]",
    "What matters most about all of these is who made them. They were not the gifts of the rich. The curator stresses that love tokens were made by people of every class, from cheap, easily found materials, and that each one was unique.[[cite:" + _K + "tok]] They are a record of the hearts of ordinary people, farm lads and servant girls, shepherds and knitters, whose names seldom appear in any history book. Edward Davis and Mary of 1758 are in the national museum because a young man spent his evenings carving a horn for the girl he loved.",
    "## A Craft Kept at St Fagans",
    "The great home of the Welsh lovespoon today is St Fagans National Museum of History, on the edge of Cardiff. It opened its gates on 1 July 1948 in the grounds of St Fagans Castle, as the Welsh Folk Museum, and its first head, from 1948 to 1971, was Iorwerth Peate.[[cite:" + _K + "sfh," + _K + "peate]] Peate and the curators who followed him set out to gather the everyday things of Welsh life before they were lost: the tools, the furniture, the clothes, the farmhouses and cottages themselves, carried stone by stone and rebuilt in the park.",
    "!! place-stfagans",
    "The lovespoons came to St Fagans with that great gathering. Families across Wales gave the museum spoons that had hung on their walls for generations, and today the national collection holds a great many, from the spoon of 1667 to the work of the finest carvers now living.[[cite:" + _K + "mw," + _K + "pcw]] To walk around St Fagans is to see the lovespoon in its own home. The old farmhouses there, with their open hearths and their dressers, are just the kind of rooms where the spoons were carved and where they hung when the carving was done.",
    "The museum has not treated the lovespoon as a thing of the past only. It has gone on collecting new spoons by carvers working today, and some carvers have given their own work to the national collection.[[cite:" + _K + "pcw]] So the story of the craft in the museum runs unbroken, from a spoon carved in the reign of Charles II to spoons carved in the reign of Charles III.",
    "## From Courtship Gift to Every Happy Day",
    "Over the years the lovespoon has grown into something more than a courting gift. The museum notes that while the spoons were once given in romance, today they are given to mark weddings, birthdays, anniversaries and christenings.[[cite:" + _K + "mw]] A couple receive one as a wedding present, carved with their names and the date; a new baby is given one with a cradle or a little heart; a friend leaving Wales is given one to take the old country with them. In many homes a lovespoon hangs by the door, and it is one of the gifts most often chosen to show love for Wales itself.",
    "From the middle of the 20th century, spoons began to be made in numbers for visitors, and the museum notes that this changed what many of them were for.[[cite:" + _K + "mw]] But the true craft never died. The museum says plainly that lovespoon carving has survived intact, kept alive by a new generation of carvers who still make spoons on commission or for their own family and friends.[[cite:" + _K + "mw]] Those carvers work just as the old ones did, from a single piece of wood, and many of them are as skilled as any carver of the past.",
    "The craft has travelled with the Cymry too. One of the best-known lovespoon carvers of today, David Western, was born in Cardiff and carves spoons to order in Victoria, British Columbia, on the far side of the world; his books tell the history of the lovespoon and teach its symbols and its making to carvers everywhere.[[cite:" + _K + "west]] Wherever Welsh people have settled, from Patagonia to Pennsylvania, a lovespoon on the wall is a small piece of home.",
    "The new spoons have new signs as well as old ones. The museum notes that carvers today add the emblems of Wales, the daffodil and the dragon, to the hearts and chains and wheels, to say not only I love you but also I am Welsh, and proud of it.[[cite:" + _K + "mw]] It is fitting. The old lovespoon said that a young man would work, guide and keep faith. The new lovespoon says the same of a whole people.",  # feelings-ok (quotation)
    "## Reading More",
    "The best place to begin is Amgueddfa Cymru’s own article, Welsh love spoons, and its Collections Online, where the spoon of 1667 and hundreds of others can be seen. Fflur Morse’s Tokens of Love, on the museum’s blog, shows the knitting sheaths, staybusks and the horn of 1758. Trefor M. Owen’s Welsh Folk Customs, written at the museum, sets the lovespoon among the other old customs of Welsh life, and David Western’s History of Lovespoons tells the story for carvers.",
    "The lovespoon is Wales at its gentlest and its best. It is patience, skill and love together in one piece of wood, made by an ordinary young man for an ordinary young woman, with no thought of fame. Three and a half centuries after LR’s spoon was carved in 1667, Welsh hands are still carving spoons, and Welsh hearts are still giving them. Long may the chain stay unbroken.",
]

P_CY = [
    "Ar noson o aeaf mewn ffermdy yng Nghymru, amser maith yn ôl, eisteddai llanc wrth y tân â darn o sycamorwydden ar ei lin a chyllell fach yn ei law. Roedd yn cerfio llwy, ond nid llwy i’r crochan uwd. Neges i un ferch ifanc oedd pob dolen yn ei chadwyn, pob calon a phob pelen fach yn troi yn ei chawell. Wedi gorffen, byddai’n ei rhoi iddi, ac os derbyniai hi’r llwy, byddai’r ddau’n gwybod ble roeddent yn sefyll. Hon oedd y llwy garu, ac mae hi’n un o’r pethau harddaf a wnaeth y Cymry erioed.",
    "Dyma hanes y llwy honno: yr hynaf â dyddiad arni, a gerfiwyd yn 1667 ac a gedwir heddiw yn y casgliad cenedlaethol yn Sain Ffagan; y nosweithiau hir pan wneid llwyau; iaith y cerfio, y gallai pob merch yn y plwyf ei darllen; y rhoddion serch eraill a âi gyda hi; a’r ffordd y daeth y llwy garu i lawr hyd ein dyddiau ni, yn dal i gael ei cherfio, ei rhoi a’i thrysori mewn cartrefi yng Nghymru a thu hwnt.",
    "|| Beth | Llwy a gerfiwyd â llaw o un darn o bren, a roddid yn arwydd o gariad",
    "|| Yn Saesneg | Lovespoon",
    "|| Hynaf â dyddiad | 1667, ac arni LR, yng nghasgliad Amgueddfa Cymru",
    "|| Pren | Sycamorwydden yn anad dim, gyda phren bocs a choed ffrwythau",
    "|| Arf | Cyllell boced fach, a’r gwaith yn mynd rhagddo drwy fisoedd y gaeaf",
    "|| Ble i’w gweld | Amgueddfa Werin Cymru, Sain Ffagan, ger Caerdydd",
    "|| Heddiw | Fe’u rhoddir ar gyfer priodasau, dathliadau, penblwyddi a bedyddiadau",
    "## Llwy i Un Person",
    "Nid peth a brynid mewn ffair yw llwy garu. Yn nhraddodiad Cymru fe’i gwnaed gan y rhoddwr ei hun, i un person yn unig, a dyna a roddai ei gwerth iddi. Dywed Amgueddfa Cymru, yr amgueddfa genedlaethol, yn syml fod pob llwy yn rhodd serch unigryw, wedi’i siapio â gofal a defosiwn mawr, a bod y goreuon wedi’u cerfio o un darn o bren.[[cite:" + _K + "mw]] Nid oedd uniad na glud. Os mynnai’r cerfiwr gadwyn yn hongian o’r goes, torrai’r dolennau o’r pren solet, y naill o fewn y llall, fel eu bod yn siglo’n rhydd ac eto heb fod ar wahân erioed.",
    "Dyna’r holl bwynt. Ni ellir torri cadwyn a wnaed o un darn o bren heb dorri’r llwy. Ni ellir tynnu pelen a gerfiwyd y tu mewn i gawell fach allan ohoni, ac eto mae’n rholio’n rhydd. Dangosai pob darn clyfar o’r fath ddau beth i’r ferch ifanc ar unwaith: faint o amynedd oedd gan y cerfiwr, a chymaint y meddyliai amdani wrth weithio. Cymerai llwy felly wythnosau, ac roedd pob awr ohoni’n rhodd.",
    "Roedd llwyau yn beth naturiol i’w cerfio yn yr hen Gymru. Mewn ffermdy neu fwthyn roedd y rhan fwyaf o bethau bob dydd ar y bwrdd a’r dreser wedi’u gwneud o bren, a gallai llawer dyn droi ei law at lwy neu letwad i’r tŷ. Noda’r amgueddfa i’r rhodd serch dyfu o’r ddawn bob dydd honno.[[cite:" + _K + "mwobj]] Y diben a newidiodd. Rhaid oedd i lwy’r tŷ fod yn gryf a phlaen; gallai llwy i gariad fod mor gain a ffansïol ag y meiddiai’r cerfiwr, â choes mor dyllog a cherfiedig fel na ellid byth fwyta â hi o gwbl.",
    "## Y Llwy Hynaf â Dyddiad Arni, 1667",
    "Pa mor bell yn ôl yr â’r arfer? Llwy yw’r ateb gorau. Yn stordy Amgueddfa Cymru yn Sain Ffagan gorwedd llwy garu â dyddiad wedi’i gerfio arni, 1667. Mae tua 22 centimetr o hyd, ychydig dan naw modfedd, ac arni mae’r llythrennau LR, gyda’r llythrennau IW wedi’u hychwanegu’n ddiweddarach gan law arall. Fe’i rhoddwyd i’r amgueddfa yn 1935.[[cite:" + _K + "obj]] Hon yw’r llwy garu hynaf â dyddiad arni yn y casgliad cenedlaethol, a disgrifia Casgliad y Werin y llwy garu fel y fwyaf adnabyddus o holl roddion serch Cymru, a roddid gan gariadon i’w cariadferched ers o leiaf canol neu ddiwedd yr 17eg ganrif.[[cite:" + _K + "pcw]]",
    "Mae gan y llythrennau hynny eu stori eu hunain. LR, mae’n siŵr, oedd y sawl y gwnaed y llwy iddi, neu’r sawl a’i gwnaeth, yn y blynyddoedd wedi’r Rhyfel Cartref, pan nad oedd Siarl II ond newydd ddod yn ôl i’r orsedd. Yna, beth amser yn ddiweddarach, cerfiodd rhywun IW wrth eu hymyl. Efallai i’r llwy gael ei throsglwyddo, o fam i ferch, ac i berchennog newydd ychwanegu ei nod ei hun. Efallai iddi gael ei rhoi eilwaith, gan ail lanc. Nid yw’r llwy yn dweud, ac ni fynnwn ddyfeisio stori iddi. Ond mae’n dangos fod llwy garu yn beth i’w gadw, ei werthfawrogi a’i drosglwyddo, nid ei daflu ymaith pan ddaeth y caru i ben.",
    "Mae’r rhan fwyaf o’r llwyau yn y casgliad yn iau: dywed yr amgueddfa mai llwyau’r 18fed a’r 19eg ganrif yw ei galon.[[cite:" + _K + "mw]] Dyna flynyddoedd mawr y llwy garu, pan oedd yr arfer yn fyw mewn ffermdai a bythynnod o un pen i Gymru i’r llall, a’r cerfio’n tyfu’n fwy beiddgar a dyfeisgar gyda phob cenhedlaeth.",
    "## Nosweithiau Hir y Gaeaf wrth y Tân",
    "I’r gaeaf y perthyn y llwy garu. Ar fferm yng Nghymru roedd y flwyddyn yn llawn gwaith caled yn yr awyr agored, o’r wyna i’r gwair a’r cynhaeaf, ac ychydig o amser i eistedd. Ond pan fyrhâi’r dydd ac y llaciai’r gwaith ar y tir, deuai nosweithiau hir wrth y tân. Dywed yr amgueddfa y cerfid llwyau’n aml yn y misoedd gaeaf hynny.[[cite:" + _K + "mw]] Gallai llanc eistedd yng ngolau’r aelwyd â’i gyllell tra siaradai, canai neu adroddai’r teulu straeon o’i gwmpas.",
    "Roedd yr offer yn syml. Gwnâi cyllell boced fach y rhan fwyaf o’r gwaith, yr un gyllell a gariai gwas fferm bob dydd.[[cite:" + _K + "mw]] Roedd gan rai cerfwyr gŷn crwm neu ddril bach hefyd, ond rhyfeddod yr hen lwyau yw cymaint a wnaed â chyn lleied. Roedd y pren yn bwysig hefyd. Mynnai cerfiwr bren clos ei graen a dderbyniai fanylion cain heb hollti, a’r ffefrynnau oedd sycamorwydden, pren bocs a phren coed ffrwythau.[[cite:" + _K + "mw]] Tyfai’r sycamorwydden o amgylch llawer fferm yng Nghymru, ei phren yn olau a gwastad, ac mae llu o’r llwyau yn Sain Ffagan wedi’u gwneud ohoni.[[cite:" + _K + "mwobj]]",
    "Gallaf weld y gwaith yn mynd rhagddo drwy aeaf cyfan: y darn yn cael ei dorri o foncyff a’i adael i sychu, y siâp yn cael ei dynnu, y fowlen yn cael ei chafnu, yna’r gwaith hir a gofalus ar y goes, fesul tipyn, rhag i un llithriad ddifetha wythnosau o waith. Rhwbid y llwy orffenedig yn llyfn a’i sgleinio wrth ei thrafod nes ei bod yn disgleirio. Ni allai neb yn y tŷ fod wedi methu gweld beth roedd y llanc yn ei wneud, nac i bwy, a dyna ran o’r hwyl.",
    "## Darllen y Cerfio",
    "Siaradai pob llwy garu. Nid ysgrifennai’r cerfiwr lythyr, ac mewn llawer cartref yng Nghymru yn y dyddiau hynny ychydig a fyddai wedi gallu ei ddarllen, ond nid oedd angen iddo. Roedd ystyr i’r siapiau ar y goes y gwyddai’r ddau amdano, a gallai merch ifanc a ddaliai’r llwy ddarllen ei deimladau yn y pren.",
    "!! trea-lovespoon",
    "Y galon yw’r plaenaf oll: cariad ei hun, a dwy galon ochr yn ochr yn golygu cariad a ddychwelwyd. Safai dolennau cadwyn am ffyddlondeb a theyrngarwch, dau wedi’u rhwymo ynghyd. Credid bod peli wedi’u cerfio’n rhydd mewn cawell yn dangos nifer y plant y gobeithiai’r cerfiwr amdanynt, neu ynteu lanc wedi’i gaethiwo gan ei gariad. Soniai allwedd neu dwll clo am ddiogelwch, cartref a gedwid yn saff, neu allwedd calon y cerfiwr. Cariai olwyn addewid y cerfiwr i weithio’n galed ac i arwain ei anwylyd drwy fywyd. Dymunai diemwntau lwc dda gan addo y byddai’n darparu’n dda. Safai llwy â dwy fowlen ochr yn ochr am ddau berson wedi’u huno’n un.[[cite:" + _K + "mw]]",
    "Mae clychau ar rai llwyau, a ddarllenir gan lawer cerfiwr heddiw fel clychau priodas yn canu wrth ddrws yr eglwys, ac mae llwyau diweddarach yn dwyn arwyddluniau Cymru ei hun, y genhinen Bedr a’r ddraig goch, fel bod rhodd o gariad yn rhodd o gartref hefyd.[[cite:" + _K + "mw," + _K + "west]] Dengys cofnodion yr amgueddfa ei hun mor rhydd y gweithiai’r hen gerfwyr â’r arwyddion hyn: mae gan un llwy un bêl yn rhedeg yn rhydd yn ei chawell dan galon gerfiedig, cynnig priodas cyfan mewn dau siâp.[[cite:" + _K + "mwobj]]",
    "Gellir darllen hen lwy fel hyn. Gallai cadwyn hir a chawell â phedair pêl ddweud: rwy’n eiddo i ti am byth, ac rwy’n gobeithio am dŷ llawn plant. Gallai olwyn a thwll clo ddweud: fe weithiaf i ni, ac fe gadwaf ein cartref yn ddiogel. Nid geiriau hawdd i lanc swil eu dweud yn uchel wrth glwyd y buarth oedd y rhain. Â llwy gallai eu dweud i gyd ar unwaith, a’u dweud yn hardd.",  # feelings-ok (quotation)
    "## Iaith y Caru",
    "Yn ôl traddodiad Cymru rhoddid y llwy gan lanc i’r ferch ifanc a garai. Os derbyniai hi’r llwy, roedd yn arwydd ei bod yn ei groesawu; os rhoddai hi’n ôl, roedd ganddo’i ateb hefyd, heb air o flaen y cymdogion. Peth i’w gadw oedd llwy, a chadwyd llawer am oes a’u trosglwyddo yn y teulu, a dyna sut y daeth cynifer o hen lwyau o’r diwedd i’r amgueddfa genedlaethol.[[cite:" + _K + "pcw," + _K + "mwobj]]",
    "Nid y llwy garu oedd yr unig rodd o’i bath. Ysgrifennodd Fflur Morse, Uwch Guradur Bywyd Diwylliannol yn Amgueddfa Cymru, am y rhoddion serch eraill yn y casgliad cenedlaethol, ac maent yn dangos diwylliant cyfan o roddion cerfiedig.[[cite:" + _K + "tok]] Mae yno weinellau gwau, y daliwyr bach cerfiedig a wthiai merch i’w gwregys i ddal un gweill yn llonydd wrth wau, gan adael ei llaw arall yn rhydd i’r edafedd. Cerfiai llanciau hwy i’w cariadon, ac mae gan yr amgueddfa un a ddyddiwyd 1754 ac un arall o 1802, â blodyn, calon a physgodyn arni, a’r un peli mewn cawell ag a geir ar lwyau caru.[[cite:" + _K + "tok]]",
    "Mae yno staesfyrddau hefyd, y stribedi gwastad o bren a gryfhâi flaen staes merch. Rhoddai cariad un am y byddai, fel y dywed y curadur, yn gorwedd yn agos at y galon. Mae un o Lanwrtyd wedi’i gerfio â’r llythrennau RM ac IM ac ag olwyn, yr un addewid i weithio ac i arwain ag a welir ar y llwyau.[[cite:" + _K + "tok]] Ac mae yno gorn buwch a gerfiwyd yn ardal Aberystwyth yn 1758 gan Edward Davis i’w gariad, Mary, â’u henwau a chalon arno.[[cite:" + _K + "tok]]",
    "Yr hyn sy’n bwysicaf ynglŷn â’r rhain i gyd yw pwy a’u gwnaeth. Nid rhoddion y cyfoethogion oeddent. Pwysleisia’r curadur i roddion serch gael eu gwneud gan bobl o bob dosbarth, o ddefnyddiau rhad a hawdd eu cael, a bod pob un yn unigryw.[[cite:" + _K + "tok]] Maent yn gofnod o galonnau pobl gyffredin, gweision fferm a morynion, bugeiliaid a gwewyr, nad yw eu henwau’n ymddangos ond anaml mewn unrhyw lyfr hanes. Mae Edward Davis a Mary 1758 yn yr amgueddfa genedlaethol am i lanc dreulio’i nosweithiau’n cerfio corn i’r ferch a garai.",
    "## Crefft a Gedwir yn Sain Ffagan",
    "Cartref mawr y llwy garu heddiw yw Amgueddfa Werin Cymru, Sain Ffagan, ar gyrion Caerdydd. Agorodd ei gatiau ar 1 Gorffennaf 1948 ar dir Castell Sain Ffagan, fel yr Amgueddfa Werin, a’i phennaeth cyntaf, o 1948 hyd 1971, oedd Iorwerth Peate.[[cite:" + _K + "sfh," + _K + "peate]] Aeth Peate a’r curaduron a’i dilynodd ati i gasglu pethau bob dydd bywyd Cymru cyn eu colli: yr offer, y dodrefn, y dillad, a’r ffermdai a’r bythynnod eu hunain, a gariwyd fesul carreg a’u hailgodi yn y parc.",
    "!! place-stfagans",
    "Daeth y llwyau caru i Sain Ffagan gyda’r casglu mawr hwnnw. Rhoddodd teuluoedd ledled Cymru i’r amgueddfa lwyau a fu’n hongian ar eu muriau ers cenedlaethau, a heddiw mae’r casgliad cenedlaethol yn dal llu ohonynt, o lwy 1667 hyd at waith y cerfwyr gorau sy’n fyw heddiw.[[cite:" + _K + "mw," + _K + "pcw]] Cerdded o gwmpas Sain Ffagan yw gweld y llwy garu yn ei chartref ei hun. Yr hen ffermdai yno, â’u haelwydydd agored a’u dreseri, yw’r union fath o ystafelloedd lle cerfid y llwyau a lle hongient wedi i’r cerfio ddod i ben.",
    "Nid yw’r amgueddfa wedi trin y llwy garu fel peth o’r gorffennol yn unig. Mae wedi dal ati i gasglu llwyau newydd gan gerfwyr sy’n gweithio heddiw, ac mae rhai cerfwyr wedi rhoi eu gwaith eu hunain i’r casgliad cenedlaethol.[[cite:" + _K + "pcw]] Felly mae hanes y grefft yn yr amgueddfa yn rhedeg yn ddi-dor, o lwy a gerfiwyd yn nheyrnasiad Siarl II hyd at lwyau a gerfiwyd yn nheyrnasiad Siarl III.",
    "## O Rodd Caru i Bob Dydd Llawen",
    "Dros y blynyddoedd mae’r llwy garu wedi tyfu’n fwy na rhodd caru. Noda’r amgueddfa, er mai rhoddion serch oedd y llwyau gynt, eu bod heddiw yn cael eu rhoi i nodi priodasau, penblwyddi, dathliadau priodas a bedyddiadau.[[cite:" + _K + "mw]] Caiff pâr un yn anrheg priodas, â’u henwau a’r dyddiad wedi’u cerfio arni; rhoddir un i faban newydd â chrud neu galon fach arni; rhoddir un i gyfaill sy’n gadael Cymru i fynd â’r hen wlad gydag ef. Mewn llawer cartref mae llwy garu yn hongian wrth y drws, ac mae’n un o’r rhoddion a ddewisir amlaf i ddangos cariad at Gymru ei hun.",
    "O ganol yr ugeinfed ganrif dechreuwyd gwneud llwyau wrth y cannoedd i ymwelwyr, a noda’r amgueddfa i hyn newid diben llawer ohonynt.[[cite:" + _K + "mw]] Ond ni bu farw’r wir grefft erioed. Dywed yr amgueddfa’n blaen fod cerfio llwyau caru wedi goroesi’n gyfan, wedi’i gadw’n fyw gan genhedlaeth newydd o gerfwyr sy’n dal i wneud llwyau ar archeb neu i’w teulu a’u cyfeillion.[[cite:" + _K + "mw]] Mae’r cerfwyr hynny’n gweithio yn union fel yr hen rai, o un darn o bren, ac mae llawer ohonynt mor fedrus ag unrhyw gerfiwr yn y gorffennol.",
    "Mae’r grefft wedi teithio gyda’r Cymry hefyd. Ganed un o gerfwyr llwyau caru mwyaf adnabyddus ein dyddiau, David Western, yng Nghaerdydd, ac mae’n cerfio llwyau ar archeb yn Victoria, British Columbia, ar ochr draw’r byd; mae ei lyfrau’n adrodd hanes y llwy garu ac yn dysgu ei symbolau a’i gwneuthuriad i gerfwyr ym mhobman.[[cite:" + _K + "west]] Lle bynnag yr ymgartrefodd Cymry, o Batagonia i Bensylfania, mae llwy garu ar y mur yn ddarn bach o gartref.",
    "Mae gan y llwyau newydd arwyddion newydd yn ogystal â’r hen rai. Noda’r amgueddfa fod cerfwyr heddiw yn ychwanegu arwyddluniau Cymru, y genhinen Bedr a’r ddraig, at y calonnau, y cadwyni a’r olwynion, i ddweud nid yn unig rwy’n dy garu ond hefyd rwy’n Gymro, ac yn falch o hynny.[[cite:" + _K + "mw]] Mae hynny’n gweddu. Dywedai’r hen lwy garu y byddai llanc yn gweithio, yn arwain ac yn cadw’r ffydd. Dywed y llwy garu newydd yr un peth am genedl gyfan.",
    "## Darllen Rhagor",
    "Y lle gorau i ddechrau yw erthygl Amgueddfa Cymru ei hun, Llwyau caru, a’i Chasgliadau Ar-lein, lle gellir gweld llwy 1667 a channoedd eraill. Dengys Rhoddion Serch Fflur Morse, ar flog yr amgueddfa, y gweinellau gwau, y staesfyrddau a chorn 1758. Gesyd Welsh Folk Customs Trefor M. Owen, a ysgrifennwyd yn yr amgueddfa, y llwy garu ymhlith hen arferion eraill bywyd Cymru, ac adrodda History of Lovespoons David Western yr hanes i gerfwyr.",
    "Y llwy garu yw Cymru ar ei thyneraf a’i gorau. Amynedd, dawn a chariad ydyw ynghyd mewn un darn o bren, wedi’i gwneud gan lanc cyffredin i ferch gyffredin, heb feddwl am enwogrwydd. Dair canrif a hanner wedi cerfio llwy LR yn 1667, mae dwylo Cymreig yn dal i gerfio llwyau, a chalonnau Cymreig yn dal i’w rhoi. Hir y parhao’r gadwyn heb ei thorri.",
]

STORY = dict(id="lovespoons", era="revival", art="book", mins=11, figs={},
  people=[], places=["stfagans"],
  links=[("place-stfagans.html", "St Fagans National Museum of History", "Amgueddfa Werin Cymru, Sain Ffagan"),
         ("story-welsh-longhouse.html", "The Welsh longhouse", "Y tŷ hir Cymreig"),
         ("story-cottages.html", "Cottages of Wales", "Bythynnod Cymru"),
         ("story-wool-and-the-looms.html", "Wool, flannel and the looms of Wales", "Gwlân, gwlanen a gwyddiau Cymru"),
         ("symbols.html", "Symbols of Wales", "Symbolau Cymru")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The Welsh lovespoon, carved by young men from a single piece of wood on long winter nights, its chains, hearts, wheels and caged balls each carrying a message of love, from the oldest dated spoon of 1667 at St Fagans to the carvers of today.",
  sumCy="Y llwy garu Gymreig, a gerfid gan lanciau o un darn o bren ar nosweithiau hir y gaeaf, a neges o gariad ym mhob cadwyn, calon, olwyn a phelen mewn cawell, o’r llwy hynaf â dyddiad arni, 1667, yn Sain Ffagan hyd at gerfwyr heddiw.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "lovespoons": dict(cy_slug="llwyau-caru", picture="g:trea-lovespoon",
        related=["welsh-longhouse", "cottages", "wool-and-the-looms"],
        subjects=[], dwb=[],
        refs=[(_W, "Amgueddfa Cymru – Museum Wales", "Welsh love spoons", "online",
               "The national museum’s own account of the lovespoon: the oldest dated spoon of 1667, the woods, the tools and the symbols.",
               "Hanes yr amgueddfa genedlaethol ei hun am y llwy garu: llwy hynaf 1667, y coed, yr offer a’r symbolau.", _MW),
              (_W, "Fflur Morse", "Tokens of Love", "Amgueddfa Cymru, 2024",
               "Knitting sheaths, staybusks and a carved horn of 1758: the other love tokens of Wales.",
               "Gweinellau gwau, staesfyrddau a chorn cerfiedig o 1758: rhoddion serch eraill Cymru.", _TOK),
              (_W, "People’s Collection Wales", "Lovespoons at St Fagans", "online",
               "The spoons of St Fagans, from 1667 to the carvers of today.",
               "Llwyau Sain Ffagan, o 1667 hyd at gerfwyr heddiw.", _PCW),
              (_B, "Trefor M. Owen", "Welsh Folk Customs", "National Museum of Wales, 1959",
               "The old customs of the Welsh year and of Welsh life, written at the Welsh Folk Museum.",
               "Hen arferion blwyddyn a bywyd Cymru, a ysgrifennwyd yn yr Amgueddfa Werin.", ""),
              (_B, "David Western", "History of Lovespoons: The Art and Traditions of a Romantic Craft", "Fox Chapel Publishing, 2012",
               "A Cardiff-born carver tells the history of the lovespoon and how to read its symbols.",
               "Cerfiwr a aned yng Nghaerdydd yn adrodd hanes y llwy garu a sut i ddarllen ei symbolau.", _WEST)]),
}
