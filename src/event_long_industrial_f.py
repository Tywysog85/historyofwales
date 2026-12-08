"""More fuller event pages of the Industrial age: the three timeline events of the long read Wool, flannel and the looms of
Wales (src/wool.py, 19 November 2026): the Llanidloes rising (30 April 1839), the mills of the west (the 1890s) and the
founding of the National Wool Museum (1976). See src/event_long.py for the format. Every source was read before it went in
(EDITORIAL.md, "Sources beside the claims"); the wl-* chips are in src/wool.py, the g02-*, te-*, t3b-* and pi-* chips are the
site's. Nothing negative about the figures of Welsh history; no Wikipedia.
"""
from refs import JOHN_DAVIES
from refs2 import ENCYC

CITES = {}
LONG = {}

_JGJ = ("b", "J. Geraint Jenkins", "The Welsh Woollen Industry", "National Museum of Wales, Welsh Folk Museum, Cardiff, 1969",
        "The great study of the woollen mills of Wales.", "Yr astudiaeth fawr o felinau gwlân Cymru.")
_SPEC = ("p", "The Spectator", "At Llanidloes, in Montgomeryshire", "The Spectator, 4 May 1839, page 7",
         "The report of the week from London.", "Adroddiad yr wythnos o Lundain.",
         "https://archive.spectator.co.uk/article/4th-may-1839/7/at-llanidloes-in-montgomeryshire-several-persons-c")
_DREF = ("w", "Amgueddfa Cymru – Museum Wales", "Dre-fach Felindre and the Woollen Industry", "museum.wales",
         "The mill village, its people and its history.", "Pentref y melinau, ei bobl a’i hanes.",
         "https://museum.wales/blog/2126/Dre-fach-Felindre-and-the-Woollen-Industry-/")

LONG["The Llanidloes rising"] = dict(
    top="great-oak",  # the page picture (Great Oak Street) is set in src/pictures.py PAGE; these two are in the text
    figs={
        "ll-hall": ("Old Market Hall, Llanidloes, Powys.jpg", "Rosser1954", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
                    "The Old Market Hall at the crossroads of Llanidloes, at the heart of the town the Chartists held in 1839",
                    "Yr Hen Neuadd Farchnad ar groesffordd Llanidloes, yng nghanol y dref a ddaliodd y Siartwyr yn 1839", 1280, 719),
    },
    en=[
        "In the spring of 1839 the flannel town of Llanidloes, on the upper Severn, rose for the People’s Charter. A crowd broke open the Trewythen Arms to free men held there by policemen sent from London, and for about a week the town was in the hands of the Chartists. It came months before the march on Newport.",
        "|| When | The last days of April 1839; Thomas Powell came to the town on 30 April[[cite:wl-spectator-1839,t3b-dwb-tpowell]]",
        "|| Where | Llanidloes, Montgomeryshire, at the Trewythen Arms[[cite:wl-spectator-1839]]",
        "|| Why | The People’s Charter, and the hard times of the flannel weavers[[cite:g02-coflein-newtown]]",
        "|| How long | The town was held for about a week[[cite:wl-hwb-chartism]]",
        "## A town of weavers",
        "Llanidloes, like Newtown down the river, lived by flannel in the early nineteenth century. Its weavers worked at hand looms in their homes and in weaving shops, and their trade rose and fell with markets far away. The handloom weavers of the upper Severn had to compete with the factory towns of the north of England, such as Rochdale, and when trade was bad their pay fell and there was unrest among them.[[cite:g02-coflein-newtown]]",
        "## The Charter",
        "The People’s Charter asked for a vote for every man, a secret ballot and a Parliament that working people could sit in. Mid Wales took it up early: the first Chartist meeting in Wales was held at Newtown in 1838.[[cite:g02-coflein-newtown]] Thomas Powell of Newtown, an ironmonger of Welshpool, was among the first to spread its ideas, and he always spoke against the use of force.[[cite:t3b-dwb-tpowell]]",
        "## The rescue at the Trewythen Arms",
        "In the spring of 1839 the magistrates of Llanidloes asked the Home Secretary for help, and policemen were sent from London. They arrested several men of the town, and the arrests caused great anger. A large crowd, armed with pikes and guns, marched to the Trewythen Arms, the inn where the prisoners had been taken. They broke open the doors and windows, beat the London policemen and set the prisoners free. A magistrate, Mr Marsh, had a pike thrust through his hat.[[cite:wl-spectator-1839]]",
        "Thomas Powell hurried to the town on 30 April and begged the crowd to keep from violence. He himself rescued Armishaw, a policeman from Welshpool who had been badly hurt, and helped him home.[[cite:t3b-dwb-tpowell]]",
        "## The town in the people’s hands",
        "For about a week Llanidloes was in the hands of the Chartists.[[cite:wl-hwb-chartism]] A messenger rode to Lord Clive, the Lord Lieutenant, who was with the South Shropshire Yeomanry at Shrewsbury, and he sent a party of yeomanry to the town, while the Montgomeryshire Yeomanry were told to stand ready.[[cite:wl-spectator-1839]] When the soldiers came, the rising was over.",
        "## What it meant",
        "The men of Llanidloes had stood up for the vote at a time when working people had none. After the first Chartist meeting at Newtown, soldiers stayed in that town for several years.[[cite:g02-coflein-newtown]] In November of the same year the Chartists of the south marched on Newport. The vote for every man came in the end, and the weavers of the upper Severn were among the first in Wales to ask for it. Their story, and the story of the flannel trade they lived by, is told in my long read Wool, flannel and the looms of Wales.",
    ],
    cy=[
        "Yng ngwanwyn 1839 cododd tref wlanen Llanidloes, ar Hafren uchaf, dros Siarter y Bobl. Torrodd tyrfa i mewn i’r Trewythen Arms i ryddhau dynion a gedwid yno gan blismyn a anfonwyd o Lundain, ac am ryw wythnos bu’r dref yn nwylo’r Siartwyr. Digwyddodd fisoedd cyn yr orymdaith ar Gasnewydd.",
        "|| Pryd | Dyddiau olaf Ebrill 1839; daeth Thomas Powell i’r dref ar 30 Ebrill[[cite:wl-spectator-1839,t3b-dwb-tpowell]]",
        "|| Ble | Llanidloes, Sir Drefaldwyn, yn y Trewythen Arms[[cite:wl-spectator-1839]]",
        "|| Pam | Siarter y Bobl, ac amseroedd caled y gwehyddion gwlanen[[cite:g02-coflein-newtown]]",
        "|| Am ba hyd | Daliwyd y dref am ryw wythnos[[cite:wl-hwb-chartism]]",
        "## Tref y gwehyddion",
        "Roedd Llanidloes, fel y Drenewydd i lawr yr afon, yn byw ar wlanen ar ddechrau’r bedwaredd ganrif ar bymtheg. Gweithiai ei gwehyddion ar wyddiau llaw yn eu cartrefi ac mewn gweithdai gwehyddu, a chodai a gostyngai eu masnach gyda marchnadoedd ymhell i ffwrdd. Bu’n rhaid i wehyddion llaw blaenau Hafren gystadlu â threfi ffatri gogledd Lloegr, fel Rochdale, a phan oedd masnach yn wael syrthiai eu cyflog a bu anniddigrwydd yn eu plith.[[cite:g02-coflein-newtown]]",
        "## Y Siarter",
        "Gofynnai Siarter y Bobl am bleidlais i bob dyn, pleidlais gudd a Senedd y gallai pobl gyffredin eistedd ynddi. Cofleidiodd y canolbarth hi’n gynnar: cynhaliwyd y cyfarfod Siartaidd cyntaf yng Nghymru yn y Drenewydd yn 1838.[[cite:g02-coflein-newtown]] Roedd Thomas Powell o’r Drenewydd, haearnwerthwr yn y Trallwng, ymhlith y cyntaf i ledu ei syniadau, a siaradai bob amser yn erbyn defnyddio grym.[[cite:t3b-dwb-tpowell]]",
        "## Yr achub yn y Trewythen Arms",
        "Yng ngwanwyn 1839 gofynnodd ynadon Llanidloes i’r Ysgrifennydd Cartref am help, ac anfonwyd plismyn o Lundain. Arestiwyd sawl dyn o’r dref, a chododd yr arestio ddicter mawr. Gorymdeithiodd tyrfa fawr, â phicellau a gynnau, at y Trewythen Arms, y dafarn lle cedwid y carcharorion. Torasant y drysau a’r ffenestri, curo plismyn Llundain a rhyddhau’r carcharorion. Aeth picell drwy het un o’r ynadon, Mr Marsh.[[cite:wl-spectator-1839]]",
        "Brysiodd Thomas Powell i’r dref ar 30 Ebrill ac erfyn ar y dyrfa i ymatal rhag trais. Achubodd ei hun Armishaw, plismon o’r Trallwng a anafwyd yn ddrwg, a’i helpu adref.[[cite:t3b-dwb-tpowell]]",
        "## Y dref yn nwylo’r bobl",
        "Am ryw wythnos bu Llanidloes yn nwylo’r Siartwyr.[[cite:wl-hwb-chartism]] Marchogodd negesydd at yr Arglwydd Clive, yr Arglwydd Raglaw, a oedd gydag Iwmyn De Swydd Amwythig yn yr Amwythig, ac anfonodd fintai o iwmyn i’r dref, tra dywedwyd wrth Iwmyn Sir Drefaldwyn am fod yn barod.[[cite:wl-spectator-1839]] Pan ddaeth y milwyr, roedd y gwrthryfel ar ben.",
        "## Ei ystyr",
        "Roedd dynion Llanidloes wedi sefyll dros y bleidlais mewn oes pan nad oedd gan bobl gyffredin yr un. Wedi’r cyfarfod Siartaidd cyntaf yn y Drenewydd, arhosodd milwyr yn y dref honno am rai blynyddoedd.[[cite:g02-coflein-newtown]] Ym mis Tachwedd yr un flwyddyn gorymdeithiodd Siartwyr y de ar Gasnewydd. Daeth y bleidlais i bob dyn yn y diwedd, ac roedd gwehyddion blaenau Hafren ymhlith y cyntaf yng Nghymru i ofyn amdani. Adroddir eu hanes, a hanes y fasnach wlanen y bywient arni, yn fy stori hir Gwlân, gwlanen a gwyddiau Cymru.",
    ],
    refs=[_SPEC,
          ("w", "People’s Collection Wales", "The Newport Uprising", "People’s Collection Wales", "Primary sources on the Newport Rising of 1839.", "Ffynonellau gwreiddiol ar Wrthryfel Casnewydd 1839.",
           "https://www.peoplescollection.wales/collections/1549941"),
          JOHN_DAVIES, ENCYC],
)

LONG["The mills of the west"] = dict(
    en=[
        "By the 1890s the valleys of west Wales were full of the sound of looms. More than 250 woollen factories worked there, and 23 of them stood in and around one village, Dre-fach Felindre in the Teifi valley, which came to be called ‘the Huddersfield of Wales’. Their flannel clothed the miners of the south.",
        "|| When | The 1890s[[cite:wl-mw-drefach]]",
        "|| Where | West Wales, above all the Teifi valley[[cite:wl-mw-drefach,wl-mw-wool]]",
        "|| How many | Over 250 woollen factories, 23 in and around Dre-fach Felindre[[cite:wl-mw-drefach]]",
        "|| What they made | Flannel shirts, underwear, shawls, blankets and bedcovers, stockings and socks[[cite:wl-mw-drefach,wl-mw-wool]]",
        "## Water and wool",
        "West Wales had all that a woollen mill needed: sheep on the hills, fast streams to turn the waterwheels, and families who had spun and woven for generations. As the old cottage weaving gave way to the mill, small factories grew up along the streams, many with a single wheel and a family crew, buying the fleeces of the farms around them and selling cloth back to the countryside.[[cite:wl-mw-esgair,wl-mw-drefach]]",
        "## Flannel for the coalfield",
        "Then the coalfield of the south opened a vast new market. The miners wanted flannel, because it did not turn cold and clammy in the wet of the pits, and the shirts, underwear and blankets of the west Wales mills became great favourites with the workers of the south Wales valleys.[[cite:wl-mw-esgair,wl-mw-drefach]] By the 1890s there were over 250 woollen factories in west Wales, and 23 of them were in Dre-fach Felindre and the surrounding area.[[cite:wl-mw-drefach]]",
        "## The Huddersfield of Wales",
        "Dre-fach Felindre became the heart of the trade, ‘the Huddersfield of Wales’. Its people lived by the mills, not by the land, and their outlook, J. Geraint Jenkins wrote, became more like that of the industrial valleys they traded with than that of their farming neighbours.[[cite:wl-mw-wool,wl-mw-drefach]] The village had its choirs and bands, its chapels, its reading room and its shops, and in 1889 its weavers struck for seventeen weeks over pay; in 1900 some 520 weavers of Llangeler and Penboyr formed a union.[[cite:wl-mw-drefach]]",
        "## The years after",
        "The mills were at their busiest in the First World War, when they worked twenty-four hours a day to make flannel for the army. When the war orders ended, many closed and families had to leave to find work, but the woollen mills stayed the largest employer around Dre-fach Felindre until the 1980s.[[cite:wl-mw-drefach]] In 1976 the National Wool Museum was founded in the village to keep the story.[[cite:wl-indep-jenkins]]",
        "## Visiting",
        "The National Wool Museum fills the old Cambrian Mills at Dre-fach Felindre, and at St Fagans the Esgair Moel mill, brought from Llanwrtyd, still weaves blankets and shawls. The story of the mills is told in my long read Wool, flannel and the looms of Wales.[[cite:wl-mw-research,wl-mw-esgair]]",
    ],
    cy=[
        "Erbyn y 1890au roedd cymoedd gorllewin Cymru’n llawn sŵn gwyddiau. Gweithiai dros 250 o ffatrïoedd gwlân yno, a safai 23 ohonynt mewn un pentref a’r cylch, Dre-fach Felindre yn nyffryn Teifi, a ddaeth i’w alw’n ‘Huddersfield Cymru’. Dilladai eu gwlanen lowyr y de.",
        "|| Pryd | Y 1890au[[cite:wl-mw-drefach]]",
        "|| Ble | Gorllewin Cymru, yn enwedig dyffryn Teifi[[cite:wl-mw-drefach,wl-mw-wool]]",
        "|| Faint | Dros 250 o ffatrïoedd gwlân, 23 yn Nre-fach Felindre a’r cylch[[cite:wl-mw-drefach]]",
        "|| Beth a wnaent | Crysau gwlanen, dillad isaf, siolau, blancedi a chwrlidau, hosanau a sanau[[cite:wl-mw-drefach,wl-mw-wool]]",
        "## Dŵr a gwlân",
        "Roedd gan orllewin Cymru bopeth yr oedd ei angen ar felin wlân: defaid ar y bryniau, nentydd cyflym i droi’r olwynion dŵr, a theuluoedd a fu’n nyddu a gwehyddu ers cenedlaethau. Wrth i’r hen wehyddu yn y bythynnod ildio i’r felin, tyfodd ffatrïoedd bach ar hyd y nentydd, llawer ag un olwyn a chriw teulu, yn prynu cnu’r ffermydd o’u cwmpas ac yn gwerthu brethyn yn ôl i gefn gwlad.[[cite:wl-mw-esgair,wl-mw-drefach]]",
        "## Gwlanen i’r maes glo",
        "Yna agorodd maes glo’r de farchnad newydd enfawr. Roedd y glowyr am gael gwlanen, am nad âi’n oer a llaith yng ngwlybaniaeth y pyllau, a daeth crysau, dillad isaf a blancedi melinau gorllewin Cymru yn ffefrynnau mawr gyda gweithwyr cymoedd y de.[[cite:wl-mw-esgair,wl-mw-drefach]] Erbyn y 1890au roedd dros 250 o ffatrïoedd gwlân yng ngorllewin Cymru, ac roedd 23 ohonynt yn Nre-fach Felindre a’r cylch.[[cite:wl-mw-drefach]]",
        "## Huddersfield Cymru",
        "Daeth Dre-fach Felindre yn galon y fasnach, ‘Huddersfield Cymru’. Byw wrth y melinau a wnâi ei phobl, nid wrth y tir, a daeth eu golwg ar y byd, ysgrifennodd J. Geraint Jenkins, yn debycach i olwg y cymoedd diwydiannol y masnachent â hwy nag i olwg eu cymdogion ffermio.[[cite:wl-mw-wool,wl-mw-drefach]] Roedd gan y pentref ei gorau a’i fandiau, ei gapeli, ei ystafell ddarllen a’i siopau, ac yn 1889 aeth ei wehyddion ar streic am ddwy wythnos ar bymtheg dros gyflog; yn 1900 ffurfiodd tua 520 o wehyddion Llangeler a Phenboyr undeb.[[cite:wl-mw-drefach]]",
        "## Y blynyddoedd wedyn",
        "Roedd y melinau ar eu prysuraf yn y Rhyfel Byd Cyntaf, pan weithient bedair awr ar hugain y dydd i wneud gwlanen i’r fyddin. Pan ddaeth archebion y rhyfel i ben, caeodd llawer a bu’n rhaid i deuluoedd adael i chwilio am waith, ond y melinau gwlân oedd prif gyflogwr bro Dre-fach Felindre hyd y 1980au.[[cite:wl-mw-drefach]] Yn 1976 sefydlwyd Amgueddfa Wlân Cymru yn y pentref i gadw’r hanes.[[cite:wl-indep-jenkins]]",
        "## Ymweld",
        "Mae Amgueddfa Wlân Cymru yn llenwi hen Felinau Cambrian yn Nre-fach Felindre, ac yn Sain Ffagan mae melin Esgair Moel, a ddaeth o Lanwrtyd, yn dal i wehyddu blancedi a siolau. Adroddir hanes y melinau yn fy stori hir Gwlân, gwlanen a gwyddiau Cymru.[[cite:wl-mw-research,wl-mw-esgair]]",
    ],
    refs=[_JGJ, _DREF, JOHN_DAVIES, ENCYC],
)

LONG["The National Wool Museum is founded"] = dict(
    en=[
        "In 1976 a museum of the Welsh woollen industry was founded at Dre-fach Felindre in the Teifi valley, the village that had been the heart of the trade. It grew out of the research of J. Geraint Jenkins of the Welsh Folk Museum at St Fagans, and today, as Amgueddfa Wlân Cymru, the National Wool Museum, it fills the old Cambrian Mills.",
        "|| When | 1976[[cite:wl-indep-jenkins]]",
        "|| Where | Dre-fach Felindre, near Newcastle Emlyn, Carmarthenshire[[cite:wl-indep-jenkins,wl-mw-research]]",
        "|| Whose work | J. Geraint Jenkins of St Fagans[[cite:wl-indep-jenkins]]",
        "|| Today | Amgueddfa Wlân Cymru, in the old Cambrian Mills, part of Amgueddfa Cymru[[cite:wl-mw-wool,wl-mw-research]]",
        "## A trade worth keeping",
        "Wool was the most important and widespread of the industries of Wales.[[cite:wl-mw-wool]] For centuries it was spun and woven at the fireside, then in the weaving shops of Newtown and in hundreds of small water-driven mills in the west. By the 1890s there were more than 250 woollen factories in west Wales, 23 of them in and around Dre-fach Felindre.[[cite:wl-mw-drefach]] But after the First World War the mills began to close one by one, and families had to leave to find work.[[cite:wl-mw-drefach]]",
        "## The scholar of the mills",
        "J. Geraint Jenkins, a son of a seafaring family from Llangrannog, had joined the Welsh Folk Museum at St Fagans in 1960. He went from mill to mill across west Wales, and in 1969 published The Welsh Woollen Industry, still the main source on the subject.[[cite:wl-indep-jenkins,wl-mw-research]] His interest in the woollen mills, Meic Stephens wrote, led in 1976 to the establishment of the National Wool Museum at Dre-fach Felindre.[[cite:wl-indep-jenkins]]",
        "## The Cambrian Mills",
        "The museum now fills the old Cambrian Mills, where the Lewis family made shirts and shawls, blankets and bedcovers, stockings and socks for the countryside and for the world. Its four mill buildings are listed Grade II.[[cite:wl-mw-wool,wl-mw-research,wl-mw-drefach]] Nesta Morgan, who worked in the mill from 1927 to 1965, remembered how her father, its first manager, worked there for fifty-eight years.[[cite:wl-mw-drefach]]",
        "## What it keeps",
        "Today the museum keeps the historic machines of the trade, a textile collection of Welsh blankets and shawls that helps people to name and date their own, and an archive of papers and photographs of the mills of the lower Teifi. Visitors follow the wool from fleece to fabric, and craftspeople show the old skills; beside the museum the working mill of Melin Teifi still makes cloth.[[cite:wl-mw-research,wl-mw-wool]]",
        "## Visiting",
        "Amgueddfa Wlân Cymru is at Dre-fach Felindre, SA44 5UP, and entry is free. Its sister mill, Esgair Moel, works at St Fagans. The whole story of Welsh wool, from the border markets to mail order, is told in my long read Wool, flannel and the looms of Wales.[[cite:wl-mw-esgair]]",
    ],
    cy=[
        "Yn 1976 sefydlwyd amgueddfa i ddiwydiant gwlân Cymru yn Nre-fach Felindre yn nyffryn Teifi, y pentref a fu’n galon y fasnach. Tyfodd o ymchwil J. Geraint Jenkins o Amgueddfa Werin Cymru yn Sain Ffagan, a heddiw, fel Amgueddfa Wlân Cymru, mae’n llenwi hen Felinau Cambrian.",
        "|| Pryd | 1976[[cite:wl-indep-jenkins]]",
        "|| Ble | Dre-fach Felindre, ger Castellnewydd Emlyn, Sir Gaerfyrddin[[cite:wl-indep-jenkins,wl-mw-research]]",
        "|| Gwaith pwy | J. Geraint Jenkins o Sain Ffagan[[cite:wl-indep-jenkins]]",
        "|| Heddiw | Amgueddfa Wlân Cymru, yn hen Felinau Cambrian, rhan o Amgueddfa Cymru[[cite:wl-mw-wool,wl-mw-research]]",
        "## Masnach gwerth ei chadw",
        "Gwlân oedd y pwysicaf a’r mwyaf eang o ddiwydiannau Cymru.[[cite:wl-mw-wool]] Am ganrifoedd fe’i nyddwyd a’i wehyddu wrth y tân, yna yng ngweithdai gwehyddu’r Drenewydd ac mewn cannoedd o felinau bach a yrrid gan ddŵr yn y gorllewin. Erbyn y 1890au roedd dros 250 o ffatrïoedd gwlân yng ngorllewin Cymru, 23 ohonynt yn Nre-fach Felindre a’r cylch.[[cite:wl-mw-drefach]] Ond wedi’r Rhyfel Byd Cyntaf dechreuodd y melinau gau fesul un, a bu’n rhaid i deuluoedd adael i chwilio am waith.[[cite:wl-mw-drefach]]",
        "## Ysgolhaig y melinau",
        "Roedd J. Geraint Jenkins, mab i deulu morwrol o Langrannog, wedi ymuno ag Amgueddfa Werin Cymru yn Sain Ffagan yn 1960. Aeth o felin i felin ar draws gorllewin Cymru, ac yn 1969 cyhoeddodd The Welsh Woollen Industry, y brif ffynhonnell ar y pwnc o hyd.[[cite:wl-indep-jenkins,wl-mw-research]] Arweiniodd ei ddiddordeb yn y melinau gwlân, ysgrifennodd Meic Stephens, yn 1976 at sefydlu Amgueddfa Wlân Cymru yn Nre-fach Felindre.[[cite:wl-indep-jenkins]]",
        "## Melinau Cambrian",
        "Mae’r amgueddfa bellach yn llenwi hen Felinau Cambrian, lle gwnâi teulu Lewis grysau a siolau, blancedi a chwrlidau, hosanau a sanau i gefn gwlad ac i’r byd. Mae ei phedwar adeilad melin yn rhestredig Gradd II.[[cite:wl-mw-wool,wl-mw-research,wl-mw-drefach]] Cofiai Nesta Morgan, a weithiodd yn y felin o 1927 hyd 1965, sut y bu ei thad, ei rheolwr cyntaf, yn gweithio yno am 58 mlynedd.[[cite:wl-mw-drefach]]",
        "## Beth a geidw",
        "Heddiw mae’r amgueddfa yn cadw peiriannau hanesyddol y fasnach, casgliad tecstilau o flancedi a siolau Cymreig sy’n helpu pobl i enwi a dyddio eu rhai eu hunain, ac archif o bapurau a lluniau melinau Teifi isaf. Mae ymwelwyr yn dilyn y gwlân o’r cnu i’r brethyn, a chrefftwyr yn dangos yr hen sgiliau; wrth ymyl yr amgueddfa mae melin weithio Melin Teifi yn dal i wneud brethyn.[[cite:wl-mw-research,wl-mw-wool]]",
        "## Ymweld",
        "Mae Amgueddfa Wlân Cymru yn Nre-fach Felindre, SA44 5UP, ac mae mynediad am ddim. Mae ei chwaer-felin, Esgair Moel, yn gweithio yn Sain Ffagan. Adroddir holl hanes gwlân Cymru, o farchnadoedd y ffin i archebu drwy’r post, yn fy stori hir Gwlân, gwlanen a gwyddiau Cymru.[[cite:wl-mw-esgair]]",
    ],
    refs=[_JGJ, _DREF,
          ("w", "Meic Stephens", "J. Geraint Jenkins: Maritime historian and authority on rural crafts", "The Independent, 24 September 2009",
           "The life of the man whose work led to the museum.", "Bywyd y dyn a arweiniodd ei waith at yr amgueddfa.",
           "https://www.independent.co.uk/news/obituaries/j-geraint-jenkins-maritime-historian-and-authority-on-rural-crafts-1792723.html"),
          ENCYC],
)
