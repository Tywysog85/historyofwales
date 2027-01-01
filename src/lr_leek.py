"""The Leek: How Wales Came to Wear Its Green Emblem, a ten-minute long read
(story-the-leek.html, /en/long-reads/the-leek, /cy/erthyglau/y-genhinen).
One of the new long reads for the symbols whose cards had no page (src/kings_before_rome.py reads lr_*.py), 3 December 2026.

Read for this page: Amgueddfa Cymru, National emblems (FAQ) (St David and the leek, Crécy, Henry VIII's leek of
1 March, the Tudor green and white); Frederick Madden, Privy Purse Expenses of the Princess Mary (1831), the three
entries for a leek brought by the yeomen of the king's guard on St David's Day (1537, 1538, 1544), quoted; Excerpta
Historica (1831), Henry VII's privy purse (the Welshmen on St David's Day, 1492 and 1503), quoted; Shakespeare,
Henry V IV.7 and V.1, quoted; Marie Trevelyan, Folk-Lore and Folk-Stories of Wales (1909), quoted; Trefor M. Owen,
Welsh Folk Customs (1959; facts only, in my own words); gov.uk and royal.uk on the Welsh Guards (raised 26 February
1915, first ceremonial leeks on the Somme, 1916) and on the Queen's Dragoon Guards in Helmand; Amgueddfa Cymru,
Welsh Foods (cawl).
House rules (EDITORIAL.md): proud; voice "I"; the St David story is told as tradition; longbowmen; nothing unkind.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_MUS = "https://museum.wales/articles/1182/National-emblems-FAQ"
_MARY = "https://archive.org/details/privypurseexpens00mary"
_H7 = "https://archive.org/details/excerptahistori00bentgoog"
_SHAK = "https://shakespeare.mit.edu/henryv/full.html"
_TREV = "https://archive.org/details/afl2317.0001.001.umich.edu"
_OWEN = "https://archive.org/details/welshfolkcustoms00owen"
_WG = "https://www.gov.uk/government/news/prince-charles-presents-leeks-to-welsh-guards--2"
_ROY = "https://www.royal.uk/speech-delivered-prince-wales-during-st-davids-day-parade-welsh-guards"
_QDG = "https://www.gov.uk/government/news/welsh-soldiers-celebrate-st-davids-day-in-helmand--2"
_CAWL = "https://museum.wales/collections/welsh-foods/?id=1"

_K = "lr-leek-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


CITES = dict([
    _src("mus", "Amgueddfa Cymru, National emblems", "Amgueddfa Cymru, Arwyddluniau cenedlaethol",
         "National emblems (FAQ)", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "Tradition holds that St David told his soldiers to wear leeks in a battle against the Saxons in the sixth century; the Welsh longbowmen at Crécy in 1346 are said to have fought in a field of leeks; by 1536 the leek already belonged to St David’s Day, when Henry VIII gave one to his daughter on 1 March; the Tudor green and white may come from the leek; the daffodil rose in the 19th century, and Lloyd George wore it and used it at the 1911 investiture at Caernarfon.",
         "Mae traddodiad yn dal i Dewi Sant orchymyn i’w filwyr wisgo cennin mewn brwydr yn erbyn y Saeson yn y chweched ganrif; dywedir i’r saethwyr bwa hir Cymreig ymladd yng Nghrécy yn 1346 mewn cae o gennin; erbyn 1536 roedd y genhinen eisoes yn perthyn i Ddydd Gŵyl Dewi, pan roddodd Harri VIII un i’w ferch ar 1 Mawrth; efallai mai o’r genhinen y daeth gwyrdd a gwyn y Tuduriaid; cododd y genhinen Bedr yn y 19eg ganrif, a gwisgodd Lloyd George hi a’i defnyddio yn arwisgiad 1911 yng Nghaernarfon.",
         _MUS),
    _src("mary", "Privy Purse Expenses of the Princess Mary", "Cyfrifon Pwrs Preifat y Dywysoges Mari",
         "Privy Purse Expenses of the Princess Mary, Daughter of King Henry the Eighth, December 1536 to December 1544",
         "ed. Frederick Madden, London, 1831", "gol. Frederick Madden, Llundain, 1831",
         "Mary’s own accounts pay fifteen shillings to the yeomen of the king’s guard for presenting her with a leek in March 1537, again ‘on saynt Dauid Daye’ in March 1538, and to a yeoman of the guard ‘for bringing a Leeke on saint Davys day’ in 1544.",
         "Mae cyfrifon Mari ei hun yn talu pymtheg swllt i iwmyn gard y brenin am gyflwyno cenhinen iddi ym Mawrth 1537, eto ‘on saynt Dauid Daye’ ym Mawrth 1538, ac i un o iwmyn y gard ‘for bringing a Leeke on saint Davys day’ yn 1544.",
         _MARY),
    _src("h7", "Henry VII’s privy purse, Excerpta Historica", "Pwrs preifat Harri VII, Excerpta Historica",
         "Extracts from the Privy Purse Expenses of King Henry the Seventh, in Excerpta Historica",
         "ed. Samuel Bentley, London, 1831", "gol. Samuel Bentley, Llundain, 1831",
         "Henry VII paid ‘the Walshmen on Saint David day’ £2 on 1 March 1492, and ‘the Walshemen for Saint David’ £2 again in 1503; his accounts also reward a Welsh harper and Welsh rhymers.",
         "Talodd Harri VII £2 i ‘the Walshmen on Saint David day’ ar 1 Mawrth 1492, a £2 eto i ‘the Walshemen for Saint David’ yn 1503; mae ei gyfrifon hefyd yn gwobrwyo telynor Cymreig a beirdd Cymreig.",
         _H7),
    _src("shak", "Shakespeare, Henry V", "Shakespeare, Henry V",
         "The Life of King Henry the Fifth, Act IV scene 7 and Act V scene 1", "William Shakespeare, about 1599", "William Shakespeare, tua 1599",
         "Fluellen tells the king that the Welshmen did good service in a garden where leeks grew, wearing leeks in their Monmouth caps, an honourable badge worn on Saint Tavy’s day; the king answers that he wears it for a memorable honour, for he is Welsh; Gower calls the leek an ancient tradition and a memorable trophy of predeceased valour.",
         "Dywed Fluellen wrth y brenin i’r Cymry wneud gwasanaeth da mewn gardd lle tyfai cennin, gan wisgo cennin yn eu capiau Mynwy, bathodyn anrhydeddus a wisgir ar ddydd Dewi; etyb y brenin ei fod yn ei gwisgo er anrhydedd cofiadwy, gan ei fod yn Gymro; geilw Gower y genhinen yn hen draddodiad ac yn dlws cofiadwy o ddewrder a fu.",
         _SHAK),
    _src("trev", "Trevelyan, Folk-Lore and Folk-Stories of Wales", "Trevelyan, Folk-Lore and Folk-Stories of Wales",
         "Folk-Lore and Folk-Stories of Wales", "Marie Trevelyan, London, Elliot Stock, 1909", "Marie Trevelyan, Llundain, Elliot Stock, 1909",
         "Leeks are linked with victory by the Welsh; fighters wore the leek in their caps and rubbed themselves with leeks before a contest; a leek was thrown into the loving cup at the Courts Leet of Glamorgan as late as 1850; a bed of leeks in the garden was lucky; the daffodil is called the leek of St Peter and ‘Croeso’r Gwanwyn’.",
         "Mae’r Cymry’n cysylltu cennin â buddugoliaeth; gwisgai ymladdwyr y genhinen yn eu capiau a rhwbio eu cyrff â chennin cyn ymryson; teflid cenhinen i’r cwpan cariad yn Llysoedd Lît Morgannwg mor ddiweddar ag 1850; roedd gwely cennin yn yr ardd yn lwcus; gelwir y genhinen Bedr yn genhinen Pedr ac yn ‘Croeso’r Gwanwyn’.",
         _TREV),
    _src("owen", "Owen, Welsh Folk Customs", "Owen, Welsh Folk Customs",
         "Welsh Folk Customs", "Trefor M. Owen, National Museum of Wales, Cardiff, 1959 (in my own words)",
         "Trefor M. Owen, Amgueddfa Genedlaethol Cymru, Caerdydd, 1959 (yn fy ngeiriau fy hun)",
         "On the winter’s eve in Carmarthenshire a girl would walk round the leek bed in the garden, lift a leek with her teeth and lay it under her pillow to see her sweetheart.",
         "Ar nos Galan Gaeaf yn Sir Gaerfyrddin cerddai merch o gwmpas gwely cennin yr ardd, codi cenhinen â’i dannedd a’i rhoi dan ei gobennydd i weld ei chariad.",
         _OWEN),
    _src("roy", "royal.uk, Welsh Guards St David’s Day Parade", "royal.uk, Gorymdaith Gŵyl Dewi y Gwarchodlu Cymreig",
         "The Prince and Princess of Wales attend the Welsh Guards St David’s Day Parade", "The Royal Household, 2023", "Yr Aelwyd Frenhinol, 2023",
         "The Welsh Guards were raised on 26 February 1915 by order of King George V; the presentation of leeks to the officers and guardsmen is a traditional part of the St David’s Day Parade.",
         "Codwyd y Gwarchodlu Cymreig ar 26 Chwefror 1915 ar orchymyn y Brenin Siôr V; mae cyflwyno cennin i’r swyddogion a’r gwarchodwyr yn rhan draddodiadol o Orymdaith Gŵyl Dewi.",
         _ROY),
    _src("wg", "gov.uk, leeks for the Welsh Guards", "gov.uk, cennin i’r Gwarchodlu Cymreig",
         "Prince Charles presents leeks to Welsh Guards", "Ministry of Defence, gov.uk", "Y Weinyddiaeth Amddiffyn, gov.uk",
         "The first ceremonial leeks were presented to the Welsh Guards on the Somme on St David’s Day 1916, and the ceremony has been held every year since; company commanders also hand out leek emblems as fabric badges.",
         "Cyflwynwyd y cennin seremonïol cyntaf i’r Gwarchodlu Cymreig ar y Somme ar Ddydd Gŵyl Dewi 1916, a chynhaliwyd y seremoni bob blwyddyn ers hynny; mae penaethiaid y cwmnïau hefyd yn rhannu arwyddluniau cennin yn fathodynnau brethyn.",
         _WG),
    _src("qdg", "gov.uk, St David’s Day in Helmand", "gov.uk, Gŵyl Dewi yn Helmand",
         "Welsh soldiers celebrate St David’s Day in Helmand", "Ministry of Defence, gov.uk", "Y Weinyddiaeth Amddiffyn, gov.uk",
         "Soldiers of B Squadron, 1st The Queen’s Dragoon Guards, each tried to eat a whole raw leek on St David’s Day in Helmand; the winner was Trooper Andrew Williams, aged 19; Major Patrick Bond said St David’s Day had always held a special place in the regiment’s calendar.",
         "Ceisiodd milwyr Sgwadron B, 1st The Queen’s Dragoon Guards, fwyta cenhinen amrwd gyfan bob un ar Ddydd Gŵyl Dewi yn Helmand; yr enillydd oedd y Milwr Andrew Williams, 19 oed; dywedodd yr Uwchgapten Patrick Bond fod gan Ŵyl Dewi le arbennig erioed yng nghalendr y gatrawd.",
         _QDG),
    _src("cawl", "Amgueddfa Cymru, Welsh Foods: cawl", "Amgueddfa Cymru, Bwydydd Cymru: cawl",
         "Welsh Foods: cawl", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "Cawl from Pren-gwyn, Cardiganshire: bacon and beef with carrots, swede, cabbage and potatoes, and finely chopped leeks and parsley added shortly before serving; eaten from wooden bowls with wooden spoons; cawl Awst for the sailors’ feast at New Quay; cawl twymo, the broth warmed up the next day.",
         "Cawl o Bren-gwyn, Ceredigion: cig moch a chig eidion gyda moron, rwdins, bresych a thatws, a chennin a phersli wedi’u torri’n fân yn cael eu hychwanegu ychydig cyn gweini; ei fwyta o bowlenni pren â llwyau pren; cawl Awst i wledd y morwyr yng Ngheinewydd; cawl twymo, y cawl wedi’i aildwymo drannoeth.",
         _CAWL),
])

TITLE = "The Leek: How Wales Came to Wear Its Green Emblem"
TITLE_CY = "Y Genhinen: Sut y Daeth Cymru i Wisgo’i Harwyddlun Gwyrdd"

P_EN = [
    "On the first day of March, all over Wales and wherever the Cymry (the Welsh) have made their homes, a small green and white plant is pinned to coats, held in children’s hands and carried on parade. The leek is the oldest emblem of the nation. Soldiers have worn it into battle, kings and princesses have been given it at court, and a Welsh captain in a play by Shakespeare made an English braggart eat one raw.",
    "This is the story of how a humble kitchen vegetable became the green badge of Wales. I tell it from the tradition of St David, from the account books of the Tudor court, from Shakespeare’s Henry V, from the folk customs gathered by Marie Trevelyan and Trefor M. Owen, and from the Welsh Guards, who still receive their leeks every St David’s Day.",
    "|| What | The leek, cenhinen in Cymraeg (Welsh), the oldest emblem of Wales",
    "|| When it is worn | 1 March, Dydd Gŵyl Dewi, St David’s Day",
    "|| The tradition | St David bade the Britons wear leeks in battle against the Saxons",
    "|| In battle | Said to have been worn by the Welsh longbowmen at Crécy, 1346",
    "|| First written record | Henry VII pays the Welshmen on St David’s Day, 1 March 1492",
    "|| At court | Leeks brought to Princess Mary on St David’s Day, 1537, 1538 and 1544",
    "|| Worn today | By the Welsh Guards since the Somme, 1916, and by Wales on 1 March",
    "|| How we know | Recorded: royal accounts, Shakespeare, folk collections, regimental records",
    "## A Green Badge for a Nation",
    "Every nation has its sign. Some chose a lion or an eagle, some a rose or a thistle. Wales chose, or was given by its own history, the leek: a plant that any family could grow in the corner of a garden, that kept through the hard months of winter, and that went into the pot that fed the household. There is something fitting in that. The emblem of the Cymry is not a rare flower kept for the rich. It is the plant of the cottage garden and the farmhouse kitchen, worn with pride by princes and ploughmen alike.",
    "In Cymraeg the leek is cenhinen, and leeks in the plural are cennin. The plant is green and white, the colours that would one day fly on the flag of Wales behind the red dragon. Amgueddfa Cymru, the national museum, notes that the green and white of the Tudors, the Welsh family who took the throne of England in 1485, may have come from their fondness for the leek.[[cite:" + _K + "mus]] Whether the colours came first or the leek, the two have stood together for more than five hundred years.",
    "## Dewi Sant and the Field of Battle",
    "The oldest story of the leek belongs to St David himself, Dewi Sant, the patron saint of Wales, who died on 1 March in the sixth century. Welsh tradition holds that in his day the Britons went out to fight the Saxons, and that David told the warriors to wear leeks on their helmets, so that each man could tell friend from foe in the press of battle. The Britons won the day, and the leek was remembered ever after as the sign of that victory.[[cite:" + _K + "mus]]",
    "!! person-dewi-sant",
    "That is why the leek is worn on David’s day and not on any other. It joins the saint who taught the Cymry to ‘do the little things’ with the courage of the men who stood their ground. It also tells us something about the way the people of Wales remembered their past. They did not keep the memory of their saint only in books. They kept it in the garden and in the hat band, in something that every child could hold.",
    "The folk customs of Wales show how deeply the leek and victory were bound together. Marie Trevelyan, who gathered the old beliefs of Glamorgan and the rest of Wales and published them in 1909, wrote it plainly:",
    "> Leeks are associated with victory by the Welsh. | Marie Trevelyan, Folk-Lore and Folk-Stories of Wales, 1909",
    "She found that it was once believed that a man who carried a leek on his body in a fight would win without a wound. Men known as fighters in Wales wore the leek in their caps, and rubbed themselves with leeks or wild garlic before a contest. A leek was dropped into the loving cup, the great shared cup passed round at a feast, and at the Courts Leet of Glamorgan this was still done as late as 1850. To have a good bed of leeks growing in the garden was counted lucky.[[cite:" + _K + "trev]]",
    "## The Longbowmen of Crécy",
    "Eight hundred years after David, the leek went to war again. In 1346 Edward III of England crossed into France, and with him went the Welsh. The longbowmen and spearmen of Wales were among the finest soldiers of the age, and they fought under the young Edward, Prince of Wales, the Black Prince. At Crécy, on 26 August 1346, the French cavalry charged again and again into the arrows of the longbowmen and broke against them.",
    "The tradition of Wales holds that the Welsh at Crécy fought in a field of leeks, and that they wore the plant in their caps to know one another, as the Britons had done in David’s day.[[cite:" + _K + "mus]] Whether the field was the one at Crécy or at Poitiers ten years later, where the Black Prince won again with Welsh soldiers in his army, the leek came home with the victors. When Shakespeare came to write of the Welsh in France, it was exactly this memory that he put into the mouth of his Welsh captain.",
    "## The Tudor Court Keeps St David’s Day",
    "The first written record of the Welsh keeping St David’s Day at the English court comes from the reign of a Welshman. Henry Tudor, Harri Tudur, grandson of Owain Tudur of Penmynydd in Anglesey, was born at Pembroke Castle and landed at Dale in 1485 to win the crown at Bosworth under the red dragon banner. As Henry VII, he kept the Welsh about him and did not forget their saint.",
    "!! place-penfro",
    "His privy purse accounts, the record of the money he gave away by his own hand, survive, and they were printed in 1831. On 1 March 1492 they read:",
    "> To the Walshmen on Saint David day, £2. | Henry VII’s privy purse, 1 March 1492",
    "In 1503 the gift of £2 to ‘the Walshemen for Saint David’ appears again, and the same accounts pay rewards to a Welsh harper and to Welsh rhymers who came to court.[[cite:" + _K + "h7]] Two pounds was a large sum, enough for a fine feast. The king of England was paying for the Welsh at his court to keep their national day.",
    "His son Henry VIII kept the custom. Amgueddfa Cymru records that by 1536 the leek already belonged to St David’s Day, for on 1 March that year Henry gave a leek to his daughter.[[cite:" + _K + "mus]] The daughter was Mary, the future queen, and her own account book, kept by her household and signed by her own hand, tells the story from her side. In the year of these accounts the year still began in March, so the St David’s Day that some books call 1536 is 1 March 1537 by the reckoning of today. In that month her treasurer paid fifteen shillings to the yeomen of the king’s guard for presenting her with a leek.",
    "The next year the entry is fuller:",
    "> Item geuen amongs the yeomen of the kings gard bringing a Leke to my ladys grace on saynt Dauid Daye, xv s. | Privy Purse Expenses of the Princess Mary, March 1538",
    "And in 1544 she paid fifteen shillings once more to a yeoman of the guard ‘for bringing a Leeke on saint Davys day’.[[cite:" + _K + "mary]] Year after year, then, the yeomen of the guard, the king’s own bodyguard in their red coats, carried a leek to the princess on the first of March, and year after year she rewarded them well. Fifteen shillings was more than a labourer earned in a month. A leek at the Tudor court was no joke. It was an honour, given and received as one.",
    "## Fluellen and the King",
    "About 1599 William Shakespeare wrote Henry V, his play about the victory at Agincourt. Among the king’s captains he placed a Welshman, Fluellen, whose name is the English ear’s way of hearing Llywelyn. Fluellen is brave, learned in the old wars, loyal to the death and proud of his country, and it is he who reminds the king of the leek. After the battle he speaks to Henry of the Black Prince and the Welsh:",
    "> Your majesty says very true: if your majesties is remembered of it, the Welshmen did good service in a garden where leeks did grow, wearing leeks in their Monmouth caps; which, your majesty know, to this hour is an honourable badge of the service; and I do believe your majesty takes no scorn to wear the leek upon Saint Tavy’s day. | Fluellen, Henry V, Act IV scene 7",
    "And the king, who was born at Monmouth, answers him at once:",
    "> I wear it for a memorable honour; For I am Welsh, you know, good countryman. | King Henry, Henry V, Act IV scene 7",
    "So on the London stage, before the crowds of the Globe, the king of England declared himself a Welshman and the leek a badge of honour.[[cite:" + _K + "shak]] Later in the play a loud braggart called Pistol mocks Fluellen for wearing his leek after St David’s Day. Fluellen answers him with a cudgel and makes him eat the leek, every bite, while the English captain Gower tells Pistol what he has done wrong. He had mocked, Gower says,",
    "> an ancient tradition, begun upon an honourable respect, and worn as a memorable trophy of predeceased valour | Gower, Henry V, Act V scene 1",
    "There could be no better description of the leek than that, and it was written by an Englishman four hundred years ago: an ancient tradition, an honourable respect, a trophy of the courage of those who went before.[[cite:" + _K + "shak]]",
    "## The Leek in the Garden and the Home",
    "Away from courts and stages, the leek was a part of daily life in Wales. It grew in nearly every cottage garden, and the old people gave it powers beyond the kitchen. Trevelyan found that it was used for telling fortunes, and that when worn it was believed to drive away evil spirits and enemies alike.[[cite:" + _K + "trev]]",
    "Trefor M. Owen, the historian of Welsh folk customs at St Fagans, recorded one of the leek’s gentlest uses. On the winter’s eve, Calan Gaeaf, when young people in Wales tried to learn whom they would marry, a girl in Carmarthenshire would walk round the leek bed in the garden, lift a leek with her teeth and lay it under her pillow, so that she might see her sweetheart in her dreams.[[cite:" + _K + "owen]] So the plant that went into battle on the hat of a soldier went also under the pillow of a girl in love.",
    "And above all the leek went into the pot. Cawl, the broth that many people in Wales call the national dish, was the winter dinner of the farms. Amgueddfa Cymru keeps a recipe from Pren-gwyn in Cardiganshire: bacon and beef boiled for an hour or more, then carrots, swede, cabbage and potatoes, and, shortly before serving, leeks and parsley chopped fine, with oatmeal to thicken the broth. It was eaten from wooden bowls with wooden spoons, the clear broth first with bread and the meat and vegetables after.[[cite:" + _K + "cawl]]",
    "Every district had its own cawl. At New Quay in Cardiganshire the best broth of the year, cawl Awst, was made in a great cauldron for a feast for the sailors on the first of August. Cawl twymo was the broth warmed up again for supper or for the next day, and many people in Wales will tell you it is better the second time.[[cite:" + _K + "cawl]] Through all its changes the leek was there, giving the broth its sweetness and its green.",
    "## The Welsh Guards and the Leek of the Somme",
    "In the First World War the leek gained a new and lasting home. On 26 February 1915, by order of King George V, a new regiment of foot guards was raised: the Welsh Guards, to stand beside the Grenadier, Coldstream, Scots and Irish Guards.[[cite:" + _K + "roy]] Within days of its founding it had come to St David’s Day, and from the start the leek was its emblem.",
    "The next year the battalion was in France, in the long, hard fighting on the Somme. There, on St David’s Day 1916, the first ceremonial leeks were presented to the Welsh Guards, in the middle of the war. The ceremony has been held every year since, wherever the battalion has been.[[cite:" + _K + "wg]] At the St David’s Day parade the Prince of Wales gives leeks to the officers and guardsmen, and they are passed along the ranks; company commanders hand out leek emblems as cloth badges to every man.[[cite:" + _K + "roy," + _K + "wg]]",
    "Other Welsh regiments keep a sterner custom: eating the leek raw. On St David’s Day in Helmand, in Afghanistan, the soldiers of B Squadron, 1st The Queen’s Dragoon Guards, each tried to eat a whole raw leek, washed down with a soft drink, and the winner was a nineteen-year-old trooper, Andrew Williams. Their commander, Major Patrick Bond, said that St David’s Day had always held a special place in the regiment’s calendar.[[cite:" + _K + "qdg]] So Fluellen’s leek is still eaten, not now as a punishment, but as a test of courage and a toast to Wales.",
    "## The Leek Today",
    "On the first of March today, the leek is everywhere in Wales. Children go to school in Welsh costume or in the shirts of the national teams, with a leek or a daffodil pinned to them. Concerts and eisteddfodau are held in schools and chapels, and in towns and cities there are parades with dragons and flags. Cawl is served in kitchens, cafés and schools, with its leeks chopped fine, as it was at Pren-gwyn.",
    "The leek has outlived every fashion. It was there before the daffodil came to stand beside it in the nineteenth century, and it is still there. It came down from the tradition of David to the longbowmen of Crécy, from the Welshmen at Henry VII’s court to the yeomen who brought it to Princess Mary, from Fluellen on the stage of the Globe to the guardsmen on the Somme. Few nations can show an emblem with so long and so unbroken a line.",
    "!! place-stdavids",
    "The leek says something true about Wales. It is not grand, and it does not pretend to be. It grows in ordinary soil, it lasts the winter, it feeds a family, and when it is worn it is worn with a kind of quiet defiance. Shakespeare’s king said he wore it for a memorable honour, because he was Welsh. On the first of March I wear mine for the same reason.",
    "## Reading More",
    "The leek at the court of Henry VII is in the privy purse accounts printed in Excerpta Historica (1831), and the leeks brought to Princess Mary are in Frederick Madden’s edition of her Privy Purse Expenses (1831); both are free to read online. Fluellen’s leek is in Shakespeare’s Henry V, Act IV scene 7 and Act V scene 1. Marie Trevelyan’s Folk-Lore and Folk-Stories of Wales (1909) and Trefor M. Owen’s Welsh Folk Customs (1959) gather the beliefs of the Welsh countryside, and Amgueddfa Cymru’s pages on the national emblems and on Welsh foods tell the story of the leek and of cawl.",
]

P_CY = [
    "Ar y dydd cyntaf o Fawrth, ledled Cymru a lle bynnag y mae’r Cymry wedi gwneud eu cartrefi, caiff planhigyn bach gwyrdd a gwyn ei binio ar gotiau, ei ddal yn nwylo plant a’i gario mewn gorymdeithiau. Y genhinen yw arwyddlun hynaf y genedl. Gwisgodd milwyr hi i frwydr, rhoddwyd hi i frenhinoedd a thywysogesau yn y llys, a gwnaeth capten Cymreig mewn drama gan Shakespeare i ymffrostiwr o Sais ei bwyta’n amrwd.",
    "Dyma hanes sut y daeth llysieuyn cyffredin o’r gegin yn fathodyn gwyrdd Cymru. Rwy’n ei adrodd o draddodiad Dewi Sant, o lyfrau cyfrifon llys y Tuduriaid, o Henry V Shakespeare, o’r arferion gwerin a gasglwyd gan Marie Trevelyan a Trefor M. Owen, ac o’r Gwarchodlu Cymreig, sy’n dal i dderbyn eu cennin bob Dydd Gŵyl Dewi.",
    "|| Beth | Y genhinen, arwyddlun hynaf Cymru",
    "|| Pryd y’i gwisgir | 1 Mawrth, Dydd Gŵyl Dewi",
    "|| Y traddodiad | Gorchmynnodd Dewi Sant i’r Brythoniaid wisgo cennin mewn brwydr yn erbyn y Saeson",
    "|| Mewn brwydr | Dywedir i’r saethwyr bwa hir Cymreig ei gwisgo yng Nghrécy, 1346",
    "|| Y cofnod ysgrifenedig cyntaf | Harri VII yn talu’r Cymry ar Ddydd Gŵyl Dewi, 1 Mawrth 1492",
    "|| Yn y llys | Cennin a ddygwyd i’r Dywysoges Mari ar Ddydd Gŵyl Dewi, 1537, 1538 a 1544",
    "|| Fe’i gwisgir heddiw | Gan y Gwarchodlu Cymreig er y Somme, 1916, a chan Gymru ar 1 Mawrth",
    "|| Sut y gwyddom | Wedi’i gofnodi: cyfrifon brenhinol, Shakespeare, casgliadau gwerin, cofnodion catrodol",
    "## Bathodyn Gwyrdd i Genedl",
    "Mae gan bob cenedl ei harwydd. Dewisodd rhai lew neu eryr, eraill rosyn neu ysgallen. Dewisodd Cymru, neu cafodd gan ei hanes ei hun, y genhinen: planhigyn y gallai unrhyw deulu ei dyfu yng nghornel yr ardd, a gadwai drwy fisoedd caled y gaeaf, ac a âi i’r crochan a fwydai’r aelwyd. Mae rhywbeth addas yn hynny. Nid blodyn prin a gedwir i’r cyfoethog yw arwyddlun y Cymry. Planhigyn gardd y bwthyn a chegin y ffermdy ydyw, a wisgir yn falch gan dywysogion a chan arddwyr fel ei gilydd.",
    "Yn Gymraeg cenhinen yw’r planhigyn, a cennin yw’r lluosog. Gwyrdd a gwyn yw ei liwiau, y lliwiau a fyddai un dydd yn chwifio ar faner Cymru y tu ôl i’r ddraig goch. Noda Amgueddfa Cymru y gallai gwyrdd a gwyn y Tuduriaid, y teulu Cymreig a gipiodd orsedd Lloegr yn 1485, fod wedi dod o’u hoffter o’r genhinen.[[cite:" + _K + "mus]] Pa un bynnag a ddaeth gyntaf, y lliwiau neu’r genhinen, maent wedi sefyll gyda’i gilydd am fwy na phum can mlynedd.",
    "## Dewi Sant a Maes y Gad",
    "Mae stori hynaf y genhinen yn perthyn i Ddewi Sant ei hun, nawddsant Cymru, a fu farw ar 1 Mawrth yn y chweched ganrif. Mae traddodiad Cymreig yn dal i’r Brythoniaid yn ei ddydd ef fynd allan i ymladd yn erbyn y Saeson, ac i Ddewi ddweud wrth y rhyfelwyr am wisgo cennin ar eu helmau, fel y gallai pob gŵr adnabod cyfaill a gelyn yng ngwasgfa’r frwydr. Enillodd y Brythoniaid y dydd, a chofiwyd y genhinen byth wedyn fel arwydd y fuddugoliaeth honno.[[cite:" + _K + "mus]]",
    "!! person-dewi-sant",
    "Dyna pam y gwisgir y genhinen ar ddydd Dewi ac nid ar unrhyw ddydd arall. Mae’n uno’r sant a ddysgodd i’r Cymry ‘wneud y pethau bychain’ â dewrder y gwŷr a safodd eu tir. Mae hefyd yn dweud rhywbeth wrthym am y modd y cofiai pobl Cymru eu gorffennol. Ni chadwent gof am eu sant mewn llyfrau yn unig. Cadwent ef yn yr ardd ac ym mand yr het, mewn rhywbeth y gallai pob plentyn ei ddal.",
    "Mae arferion gwerin Cymru yn dangos mor dynn y clymwyd y genhinen a buddugoliaeth ynghyd. Ysgrifennodd Marie Trevelyan, a gasglodd hen goelion Morgannwg a gweddill Cymru a’u cyhoeddi yn 1909, yn blaen:",
    "> Leeks are associated with victory by the Welsh. | Marie Trevelyan, Folk-Lore and Folk-Stories of Wales, 1909",
    "Canfu y credid unwaith y byddai gŵr a gariai genhinen ar ei gorff mewn ymladdfa yn ennill heb glwyf. Gwisgai gwŷr a oedd yn adnabyddus fel ymladdwyr yng Nghymru y genhinen yn eu capiau, a rhwbient eu hunain â chennin neu â garlleg gwyllt cyn ymryson. Gollyngid cenhinen i’r cwpan cariad, y cwpan mawr a âi o law i law mewn gwledd, ac yn Llysoedd Lît Morgannwg gwneid hyn o hyd mor ddiweddar ag 1850. Cyfrifid bod gwely da o gennin yn tyfu yn yr ardd yn lwcus.[[cite:" + _K + "trev]]",
    "## Saethwyr Bwa Hir Crécy",
    "Wyth gan mlynedd ar ôl Dewi aeth y genhinen i ryfel eto. Yn 1346 croesodd Edward III o Loegr i Ffrainc, a chydag ef aeth y Cymry. Roedd saethwyr bwa hir a gwaywffonwyr Cymru ymhlith milwyr gorau’r oes, ac ymladdasant dan yr Edward ifanc, Tywysog Cymru, y Tywysog Du. Yng Nghrécy, ar 26 Awst 1346, rhuthrodd marchogion Ffrainc dro ar ôl tro i saethau’r saethwyr bwa hir a thorri yn eu herbyn.",
    "Mae traddodiad Cymru yn dal i’r Cymry yng Nghrécy ymladd mewn cae o gennin, ac iddynt wisgo’r planhigyn yn eu capiau i adnabod ei gilydd, fel y gwnaethai’r Brythoniaid yn nydd Dewi.[[cite:" + _K + "mus]] Pa un ai maes Crécy ydoedd ai maes Poitiers ddeng mlynedd yn ddiweddarach, lle enillodd y Tywysog Du eto gyda milwyr Cymreig yn ei fyddin, daeth y genhinen adref gyda’r buddugwyr. Pan ddaeth Shakespeare i ysgrifennu am y Cymry yn Ffrainc, yr union gof hwn a roddodd yng ngenau ei gapten Cymreig.",
    "## Llys y Tuduriaid yn Cadw Gŵyl Dewi",
    "Daw’r cofnod ysgrifenedig cyntaf o’r Cymry’n cadw Gŵyl Dewi yn llys Lloegr o deyrnasiad Cymro. Ganed Harri Tudur, ŵyr Owain Tudur o Benmynydd ym Môn, yng Nghastell Penfro, a glaniodd yn Dale yn 1485 i ennill y goron ym Mosworth dan faner y ddraig goch. Fel Harri VII cadwodd y Cymry o’i gwmpas, ac nid anghofiodd eu sant.",
    "!! place-penfro",
    "Mae cyfrifon ei bwrs preifat, cofnod yr arian a roddai â’i law ei hun, wedi goroesi, ac fe’u hargraffwyd yn 1831. Ar 1 Mawrth 1492 maent yn darllen:",
    "> To the Walshmen on Saint David day, £2. | Pwrs preifat Harri VII, 1 Mawrth 1492",
    "Yn 1503 mae’r rhodd o £2 i ‘the Walshemen for Saint David’ yn ymddangos eto, ac mae’r un cyfrifon yn talu gwobrau i delynor Cymreig ac i feirdd Cymreig a ddaeth i’r llys.[[cite:" + _K + "h7]] Roedd dwybunt yn swm mawr, digon i wledd wych. Roedd brenin Lloegr yn talu i’r Cymry yn ei lys gadw eu gŵyl genedlaethol.",
    "Cadwodd ei fab Harri VIII yr arfer. Cofnoda Amgueddfa Cymru fod y genhinen erbyn 1536 eisoes yn perthyn i Ddydd Gŵyl Dewi, oherwydd ar 1 Mawrth y flwyddyn honno rhoddodd Harri genhinen i’w ferch.[[cite:" + _K + "mus]] Mari oedd y ferch, y frenhines a fyddai, ac mae ei llyfr cyfrifon ei hun, a gadwyd gan ei theulu ac a lofnodwyd â’i llaw ei hun, yn adrodd yr hanes o’i hochr hi. Ym mlynyddoedd y cyfrifon hyn dechreuai’r flwyddyn ym mis Mawrth o hyd, felly 1 Mawrth 1537 yn ôl cyfrif heddiw yw’r Dydd Gŵyl Dewi a eilw rhai llyfrau yn 1536. Yn y mis hwnnw talodd ei thrysorydd bymtheg swllt i iwmyn gard y brenin am gyflwyno cenhinen iddi.",
    "Y flwyddyn ganlynol mae’r cofnod yn llawnach:",
    "> Item geuen amongs the yeomen of the kings gard bringing a Leke to my ladys grace on saynt Dauid Daye, xv s. | Cyfrifon Pwrs Preifat y Dywysoges Mari, Mawrth 1538",
    "Ac yn 1544 talodd bymtheg swllt unwaith eto i un o iwmyn y gard ‘for bringing a Leeke on saint Davys day’.[[cite:" + _K + "mary]] Flwyddyn ar ôl blwyddyn, felly, cariai iwmyn y gard, gwarchodlu personol y brenin yn eu cotiau cochion, genhinen at y dywysoges ar y cyntaf o Fawrth, a blwyddyn ar ôl blwyddyn gwobrwyai hi hwy’n hael. Roedd pymtheg swllt yn fwy nag a enillai gweithiwr mewn mis. Nid jôc oedd cenhinen yn llys y Tuduriaid. Anrhydedd ydoedd, a roddid ac a dderbynid fel anrhydedd.",
    "## Fluellen a’r Brenin",
    "Tua 1599 ysgrifennodd William Shakespeare Henry V, ei ddrama am y fuddugoliaeth yn Agincourt. Ymhlith capteiniaid y brenin gosododd Gymro, Fluellen, a’i enw yn ffordd y glust Saesneg o glywed Llywelyn. Mae Fluellen yn ddewr, yn hyddysg yn yr hen ryfeloedd, yn ffyddlon hyd angau ac yn falch o’i wlad, ac ef sy’n atgoffa’r brenin am y genhinen. Wedi’r frwydr mae’n sôn wrth Harri am y Tywysog Du a’r Cymry:",
    "> Your majesty says very true: if your majesties is remembered of it, the Welshmen did good service in a garden where leeks did grow, wearing leeks in their Monmouth caps; which, your majesty know, to this hour is an honourable badge of the service; and I do believe your majesty takes no scorn to wear the leek upon Saint Tavy’s day. | Fluellen, Henry V, Act IV golygfa 7",
    "Ac mae’r brenin, a aned yn Nhrefynwy, yn ei ateb ar unwaith:",
    "> I wear it for a memorable honour; For I am Welsh, you know, good countryman. | Y Brenin Harri, Henry V, Act IV golygfa 7",
    "Felly ar lwyfan Llundain, gerbron tyrfaoedd y Globe, cyhoeddodd brenin Lloegr ei fod yn Gymro a bod y genhinen yn fathodyn anrhydedd.[[cite:" + _K + "shak]] Yn nes ymlaen yn y ddrama mae ymffrostiwr swnllyd o’r enw Pistol yn gwawdio Fluellen am wisgo’i genhinen wedi Dydd Gŵyl Dewi. Etyb Fluellen ef â phastwn a gwneud iddo fwyta’r genhinen, bob tamaid, tra dywed y capten Seisnig Gower wrth Pistol beth a wnaeth o’i le. Roedd wedi gwawdio, medd Gower,",
    "> an ancient tradition, begun upon an honourable respect, and worn as a memorable trophy of predeceased valour | Gower, Henry V, Act V golygfa 1",
    "Ni allai fod gwell disgrifiad o’r genhinen na hwnnw, a Sais a’i hysgrifennodd bedwar can mlynedd yn ôl: hen draddodiad, parch anrhydeddus, tlws o ddewrder y rhai a aeth o’r blaen.[[cite:" + _K + "shak]]",
    "## Y Genhinen yn yr Ardd ac ar yr Aelwyd",
    "Ymhell o’r llysoedd a’r llwyfannau, roedd y genhinen yn rhan o fywyd beunyddiol Cymru. Tyfai ym mron pob gardd bwthyn, a rhoddai’r hen bobl iddi rymoedd y tu hwnt i’r gegin. Canfu Trevelyan y’i defnyddid i ddweud ffortiwn, ac y credid, o’i gwisgo, ei bod yn gyrru ysbrydion drwg a gelynion ymaith fel ei gilydd.[[cite:" + _K + "trev]]",
    "Cofnododd Trefor M. Owen, hanesydd arferion gwerin Cymru yn Sain Ffagan, un o ddefnyddiau tyneraf y genhinen. Ar nos Galan Gaeaf, pan geisiai pobl ifanc Cymru wybod pwy a briodent, cerddai merch yn Sir Gaerfyrddin o gwmpas gwely cennin yr ardd, codi cenhinen â’i dannedd a’i rhoi dan ei gobennydd, er mwyn gweld ei chariad yn ei breuddwydion.[[cite:" + _K + "owen]] Felly âi’r planhigyn a aeth i frwydr ar het milwr hefyd dan obennydd merch mewn cariad.",
    "Ac yn anad dim âi’r genhinen i’r crochan. Cawl, y cawl y mae llawer yng Nghymru yn ei alw’n saig genedlaethol, oedd cinio gaeaf y ffermydd. Ceidw Amgueddfa Cymru rysáit o Bren-gwyn yng Ngheredigion: cig moch a chig eidion wedi’u berwi am awr neu ragor, yna moron, rwdins, bresych a thatws, ac, ychydig cyn gweini, cennin a phersli wedi’u torri’n fân, gyda blawd ceirch i dewychu’r cawl. Fe’i bwyteid o bowlenni pren â llwyau pren, y cawl clir yn gyntaf gyda bara a’r cig a’r llysiau wedyn.[[cite:" + _K + "cawl]]",
    "Roedd gan bob ardal ei chawl ei hun. Yng Ngheinewydd yng Ngheredigion gwneid cawl gorau’r flwyddyn, cawl Awst, mewn crochan mawr i wledd i’r morwyr ar y cyntaf o Awst. Cawl twymo oedd y cawl wedi’i aildwymo i swper neu at drannoeth, a dywed llawer yng Nghymru wrthych ei fod yn well yr ail dro.[[cite:" + _K + "cawl]] Drwy ei holl newidiadau roedd y genhinen yno, yn rhoi i’r cawl ei felyster a’i wyrddni.",
    "## Y Gwarchodlu Cymreig a Chenhinen y Somme",
    "Yn y Rhyfel Byd Cyntaf cafodd y genhinen gartref newydd a pharhaol. Ar 26 Chwefror 1915, ar orchymyn y Brenin Siôr V, codwyd catrawd newydd o wŷr traed y gwarchodlu: y Gwarchodlu Cymreig, i sefyll wrth ochr y Grenadiers, y Coldstream, yr Albanwyr a’r Gwyddelod.[[cite:" + _K + "roy]] O fewn dyddiau i’w sefydlu roedd wedi cyrraedd Dydd Gŵyl Dewi, ac o’r dechrau y genhinen oedd ei harwyddlun.",
    "Y flwyddyn ganlynol roedd y fataliwn yn Ffrainc, yn ymladd hir a chaled y Somme. Yno, ar Ddydd Gŵyl Dewi 1916, cyflwynwyd y cennin seremonïol cyntaf i’r Gwarchodlu Cymreig, yng nghanol y rhyfel. Cynhaliwyd y seremoni bob blwyddyn ers hynny, lle bynnag y bu’r fataliwn.[[cite:" + _K + "wg]] Yng ngorymdaith Gŵyl Dewi mae Tywysog Cymru yn rhoi cennin i’r swyddogion a’r gwarchodwyr, ac fe’u pasir ar hyd y rhengoedd; mae penaethiaid y cwmnïau yn rhannu arwyddluniau cennin yn fathodynnau brethyn i bob dyn.[[cite:" + _K + "roy," + _K + "wg]]",
    "Ceidw catrodau Cymreig eraill arfer llymach: bwyta’r genhinen yn amrwd. Ar Ddydd Gŵyl Dewi yn Helmand, yn Affganistan, ceisiodd milwyr Sgwadron B, 1st The Queen’s Dragoon Guards, fwyta cenhinen amrwd gyfan bob un, wedi’i golchi i lawr â diod ysgafn, a’r enillydd oedd milwr pedair ar bymtheg oed, Andrew Williams. Dywedodd eu pennaeth, yr Uwchgapten Patrick Bond, fod gan Ŵyl Dewi le arbennig erioed yng nghalendr y gatrawd.[[cite:" + _K + "qdg]] Felly mae cenhinen Fluellen yn dal i gael ei bwyta, nid yn gosb bellach, ond yn brawf o ddewrder ac yn llwncdestun i Gymru.",
    "## Y Genhinen Heddiw",
    "Ar y cyntaf o Fawrth heddiw mae’r genhinen ym mhobman yng Nghymru. Â plant i’r ysgol mewn gwisg Gymreig neu yng nghrysau’r timau cenedlaethol, gyda chenhinen neu genhinen Bedr wedi’i phinio arnynt. Cynhelir cyngherddau ac eisteddfodau mewn ysgolion a chapeli, ac yn y trefi a’r dinasoedd ceir gorymdeithiau gyda dreigiau a baneri. Gweinir cawl mewn ceginau, caffis ac ysgolion, a’i gennin wedi’u torri’n fân, fel ym Mhren-gwyn.",
    "Mae’r genhinen wedi goroesi pob ffasiwn. Roedd yno cyn i’r genhinen Bedr ddod i sefyll wrth ei hochr yn y bedwaredd ganrif ar bymtheg, ac mae yno o hyd. Daeth i lawr o draddodiad Dewi i saethwyr bwa hir Crécy, o’r Cymry yn llys Harri VII i’r iwmyn a’i dug at y Dywysoges Mari, o Fluellen ar lwyfan y Globe i’r gwarchodwyr ar y Somme. Prin yw’r cenhedloedd a all ddangos arwyddlun ag iddo linach mor hir a di-dor.",
    "!! place-stdavids",
    "Mae’r genhinen yn dweud rhywbeth gwir am Gymru. Nid yw’n fawreddog, ac nid yw’n honni bod. Mae’n tyfu mewn pridd cyffredin, mae’n para drwy’r gaeaf, mae’n bwydo teulu, a phan wisgir hi fe’i gwisgir gyda rhyw herfeiddiwch tawel. Dywedodd brenin Shakespeare ei fod yn ei gwisgo er anrhydedd cofiadwy, am ei fod yn Gymro. Ar y cyntaf o Fawrth rwy’n gwisgo fy un i am yr un rheswm.",
    "## Darllen Rhagor",
    "Mae’r genhinen yn llys Harri VII yng nghyfrifon y pwrs preifat a argraffwyd yn Excerpta Historica (1831), ac mae’r cennin a ddygwyd i’r Dywysoges Mari yn argraffiad Frederick Madden o’i Privy Purse Expenses (1831); mae’r ddau i’w darllen am ddim ar-lein. Mae cenhinen Fluellen yn Henry V Shakespeare, Act IV golygfa 7 ac Act V golygfa 1. Casgla Folk-Lore and Folk-Stories of Wales Marie Trevelyan (1909) a Welsh Folk Customs Trefor M. Owen (1959) goelion cefn gwlad Cymru, ac mae tudalennau Amgueddfa Cymru ar yr arwyddluniau cenedlaethol ac ar fwydydd Cymru yn adrodd hanes y genhinen a’r cawl.",
]

STORY = dict(id="the-leek", era="tudor", art="book", mins=11, figs={},
  people=["dewi-sant"],
  places=["stdavids", "penfro"],
  links=[("story-flag-of-st-david.html", "The flag of St David", "Baner Dewi Sant"),
         ("person-dewi-sant.html", "St David", "Dewi Sant"),
         ("symbols.html", "The symbols of Wales", "Symbolau Cymru"),
         ("story-longbow.html", "The longbow", "Y bwa hir"),
         ("legend-dragons.html", "The red dragon", "Y ddraig goch"),
         ("place-stdavids.html", "St Davids", "Tyddewi")],
  en=TITLE, cy=TITLE_CY,
  sumEn="How the leek became the green badge of Wales: from the tradition of St David and the longbowmen of Crécy to the Tudor court, Fluellen in Henry V, the Welsh Guards on the Somme and the cawl pot.",
  sumCy="Sut y daeth y genhinen yn fathodyn gwyrdd Cymru: o draddodiad Dewi Sant a saethwyr bwa hir Crécy i lys y Tuduriaid, Fluellen yn Henry V, y Gwarchodlu Cymreig ar y Somme a’r crochan cawl.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "the-leek": dict(cy_slug="y-genhinen", picture="c:Leek (Allium ampeloprasum var. porrum) ready for harvesting - geograph.org.uk - 584750.jpg",
        related=["the-daffodil", "longbow", "the-welsh-harp"],
        subjects=[], dwb=[],
        refs=[(_O, "Frederick Madden (ed.)", "Privy Purse Expenses of the Princess Mary", "London, 1831",
               "Mary’s own accounts, with the leeks brought by the yeomen of the guard on St David’s Day. Free to read.",
               "Cyfrifon Mari ei hun, gyda’r cennin a ddygwyd gan iwmyn y gard ar Ddydd Gŵyl Dewi. I’w ddarllen am ddim.", _MARY),
              (_O, "Samuel Bentley (ed.)", "Excerpta Historica", "London, 1831",
               "Henry VII’s privy purse, paying the Welshmen on St David’s Day. Free to read.",
               "Pwrs preifat Harri VII, yn talu’r Cymry ar Ddydd Gŵyl Dewi. I’w ddarllen am ddim.", _H7),
              (_O, "William Shakespeare", "Henry V", "about 1599",
               "Fluellen, the king and the leek, Act IV scene 7 and Act V scene 1. Free to read.",
               "Fluellen, y brenin a’r genhinen, Act IV golygfa 7 ac Act V golygfa 1. I’w ddarllen am ddim.", _SHAK),
              (_B, "Marie Trevelyan", "Folk-Lore and Folk-Stories of Wales", "Elliot Stock, 1909",
               "The leek and victory, the loving cup and the leek bed. Free to read.",
               "Y genhinen a buddugoliaeth, y cwpan cariad a’r gwely cennin. I’w ddarllen am ddim.", _TREV),
              (_B, "Trefor M. Owen", "Welsh Folk Customs", "National Museum of Wales, 1959",
               "The standard account of the customs of the Welsh year.",
               "Yr hanes safonol am arferion blwyddyn y Cymry.", _OWEN),
              (_W, "Amgueddfa Cymru", "National emblems (FAQ)", "online",
               "The leek, the daffodil and the dragon.", "Y genhinen, y genhinen Bedr a’r ddraig.", _MUS)]),
}
