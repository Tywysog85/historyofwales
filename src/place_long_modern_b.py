"""The fuller page of the Italian chapel at Henllan Bridge (Wales at War, part 3, 19 November 2026; src/ww2.py).
src/place_long.py explains the format. Coflein, the Cadw listing (through britishlistedbuildings.co.uk), Ysgol Gyfun
Emlyn's history of the camp and the CUPARUC newsletter of March 2009 were read through web search. The painter's name is
spelled Ferlito by Coflein's camp record and Felito by its chapel record and the listing; Ferlito is used, as by the
people who knew him. Nothing negative about the figures of Welsh history; no Wikipedia.
"""
from person_long_common import src

CITES = {}
LONG = {}

CITES["hen-coflein-chapel"] = src("Coflein", "Coflein", "Capel Eidalwyr, Henllan Bridge prisoner of war camp (NPRN 301814)",
    "Royal Commission on the Ancient and Historical Monuments of Wales", "Comisiwn Brenhinol Henebion Cymru",
    "The building was put up about 1940 as a dormitory and converted by Italian prisoners of war into a Catholic chapel, formally dedicated in 1944; it holds wall paintings in an Italianate baroque style, chiefly by Mario Felito; the camp held Italian prisoners from 1943 to 1946 and German prisoners from 1946 to 1947.",
    "Codwyd yr adeilad tua 1940 yn ystafell gysgu a’i droi gan garcharorion rhyfel Eidalaidd yn gapel Catholig, a gysegrwyd yn ffurfiol yn 1944; mae ynddo furluniau yn null baróc yr Eidal, gan Mario Felito yn bennaf; bu Eidalwyr yn garcharorion yn y gwersyll o 1943 hyd 1946 ac Almaenwyr o 1946 hyd 1947.",
    url="https://coflein.gov.uk/en/site/301814/")
CITES["hen-cadw-listing"] = src("Cadw listing 17608", "Rhestriad Cadw 17608", "Former P.O.W. Chapel at Henllan Caravan Park, Llandyfriog",
    "Cadw, through British Listed Buildings", "Cadw, drwy British Listed Buildings",
    "Listed at Grade II* on 4 June 1996 for its rarity and elaboration, an exceptional, highly ornate prisoner of war chapel; built about 1940 as a dormitory and converted by the Italian prisoners with salvaged materials such as timber from crates and cement bags; among its fittings are a two-stage footpace, tiered shelves, tapering tin vases and a small wooden crucifix.",
    "Rhestrwyd yn Radd II* ar 4 Mehefin 1996 am ei brinder a’i gywreinrwydd, capel carcharorion rhyfel eithriadol ac addurnedig iawn; codwyd tua 1940 yn ystafell gysgu a’i addasu gan y carcharorion Eidalaidd â deunyddiau a achubwyd fel pren o gistiau a bagiau sment; ymhlith ei gelfi mae troedle dau gam, silffoedd haenog, fasys tun meinhau a chroes bren fach.",
    url="https://britishlistedbuildings.co.uk/300017608-former-pow-chapel-at-henllan-caravan-park-llandyfriog")
CITES["hen-emlyn"] = src("Ysgol Gyfun Emlyn", "Ysgol Gyfun Emlyn", "Henllan Prisoner of War Camp",
    "Ysgol Gyfun Emlyn, Newcastle Emlyn", "Ysgol Gyfun Emlyn, Castellnewydd Emlyn",
    "The camp was built to hold about 1,000 prisoners, who worked on the farms of mid and west Wales; in May 1943 more than 1,200 Italians captured in Libya and Tunisia arrived; they asked for a place of worship and were given an empty hut, which they made into a church without help from the authorities, with cocoa, jam and corned beef tins, cartons and packing crates, cement traded for craft work, and paints made at the camp, the workers of the nearby woollen mill giving tablets of yarn dye; Mario Ferlito was 21 when he was captured in 1943; the painted dome above the altar and the murals on the beams keep their colours.",
    "Codwyd y gwersyll i ddal tua 1,000 o garcharorion, a weithiai ar ffermydd canolbarth a gorllewin Cymru; ym mis Mai 1943 cyrhaeddodd dros 1,200 o Eidalwyr a ddaliwyd yn Libya a Thiwnisia; gofynasant am le i addoli a chawsant gwt gwag, a wnaethant yn eglwys heb gymorth yr awdurdodau, â thuniau coco, jam a chig eidion, cartonau a chistiau pacio, sment a gafwyd yn gyfnewid am waith crefft, a phaent a wnaed yn y gwersyll, gyda gweithwyr y ffatri wlân gerllaw yn rhoi tabledi lliw edafedd; roedd Mario Ferlito yn 21 oed pan ddaliwyd ef yn 1943; mae’r gromen beintiedig uwchben yr allor a’r murluniau ar y trawstiau’n cadw eu lliwiau.",
    url="https://ysgolgyfunemlyn.org.uk/news/henllan-prisoner-of-war-camp/")
CITES["hen-cuparuc"] = src("CUPARUC, 2009", "CUPARUC, 2009", "Newsletter, vol. 18, no. 1, March 2009",
    "CUPARUC, Concordia University, Montreal", "CUPARUC, Prifysgol Concordia, Montreal",
    "Mario Ferlito, a young soldier who painted scenery for the camp’s theatre before he was asked to decorate the church at Henllan, came back for the first time since the war in 1977, at the request of the pupils of Ysgol y Ferwig, to see his work again; he died in 2008, aged 86, at his home in Ornavasso on Lake Maggiore.",
    "Daeth Mario Ferlito, milwr ifanc a baentiai olygfeydd i theatr y gwersyll cyn gofyn iddo addurno’r eglwys yn Henllan, yn ôl am y tro cyntaf ers y rhyfel yn 1977, ar gais disgyblion Ysgol y Ferwig, i weld ei waith eto; bu farw yn 2008, yn 86 oed, yn ei gartref yn Ornavasso ar lan Llyn Maggiore.",
    url="https://cuparucconcordia.ca/Newsletters/v18n1_Cuparuc_090300.pdf")

LONG["henllan-chapel"] = dict(
    en=[
        "In a field beside the Teifi, in a hut that looks like any other, the Italian prisoners of the Second World War made a church. With tins, crates, cement bags and paint they mixed themselves, they turned a bare Nissen hut into a little baroque chapel, and the young soldier Mario Ferlito painted the Last Supper above its altar. It is the only church decorated by prisoners of war that survives on the mainland of Britain, and it is a treasure of Ceredigion.[[cite:ww-cadw-military,ww-coflein-henllan]]",
        "|| Camp built | About 1940–41, to hold about 1,000 prisoners[[cite:hen-coflein-chapel,hen-emlyn]]",
        "|| The Italians arrive | May 1943: more than 1,200 men captured in Libya and Tunisia[[cite:hen-emlyn,ww-coflein-henllan]]",
        "|| Chapel dedicated | 1944[[cite:hen-coflein-chapel]]",
        "|| Painter | Mario Ferlito, aged 21 when he was captured[[cite:hen-emlyn]]",
        "|| Listed | Grade II*, 4 June 1996[[cite:hen-cadw-listing]]",
        "## A camp by the Teifi",
        "The camp at Henllan Bridge, in the parish of Llandyfriog between Newcastle Emlyn and Llandysul, was built early in the war, and its huts were made to hold about a thousand prisoners. The men held there were sent out to work on the farms of mid and west Wales, where the young farmhands had gone to the forces.[[cite:hen-emlyn,hen-coflein-chapel]]",
        "In May 1943 more than 1,200 Italians arrived, soldiers captured in the fighting in Libya and Tunisia.[[cite:hen-emlyn,ww-coflein-henllan]] They were held at Henllan until 1946, and after them came German prisoners, until the camp closed in 1947.[[cite:hen-coflein-chapel]]",
        "## A church made from nothing",
        "The prisoners were Catholics, far from home, and they asked for a place where they could worship. They were given an empty hut, put up about 1940 as a dormitory, and they made it into a church themselves, without any help from the authorities.[[cite:hen-emlyn,hen-coflein-chapel]]",
        "They built it from whatever they could find. Wood came from packing cases, and cement bags, tins and roofing felt went into the altar and the walls.[[cite:ww-coflein-henllan,hen-cadw-listing]] Cocoa, jam and corned beef tins became candlesticks and vases, cartons were cut and shaped, and the men traded the things they made with their hands for the cement they needed.[[cite:hen-emlyn]] The tapering vases of tin and the small wooden crucifix are still there.[[cite:hen-cadw-listing]]",
        "Their paints they made themselves, and the people of the valley helped: the workers of the woollen mill nearby gave them tablets of the dye they used for yarn.[[cite:hen-emlyn]] It is a lovely detail, the colours of the Teifi’s wool trade on the walls of an Italian chapel.",
        "## Mario Ferlito",
        "The paintings were the work of Mario Ferlito, a young soldier who was twenty-one when he was captured in 1943.[[cite:hen-emlyn]] At the camp he painted the scenery for the prisoners’ theatre, and when the church was being made he was asked to decorate it.[[cite:hen-cuparuc]]",
        "In the apse above the altar he painted the Last Supper, and across the ceiling and the beams he painted the rich, warm colours and designs of an Italian church, in the baroque style of home.[[cite:ww-coflein-henllan,hen-coflein-chapel]] The painted dome above the altar is the glory of the chapel, and after more than eighty years its colours are still true and beautiful.[[cite:hen-emlyn]]",
        "Before the altar the prisoners built a footpace of two steps, and beside it shelves in tiers to hold candles and flowers; everything was made to be beautiful, and everything was made by hand.[[cite:hen-cadw-listing]] The records of the time spell his name in two ways, Ferlito and Felito; Coflein’s record of the camp gives Ferlito, and that is the spelling I use here.[[cite:ww-coflein-henllan,hen-coflein-chapel]]",
        "The chapel was formally dedicated in 1944.[[cite:hen-coflein-chapel]] For the men at Henllan it was a piece of Italy in Wales, a place to pray for their families and to keep their faith through the long years of the war.",
        "## The children of Ferwig",
        "When the war ended Mario Ferlito went home, and for thirty years few people in Wales knew the name of the man who had painted the chapel. In the 1970s the children of Ysgol y Ferwig, near Cardigan, visited the old camp and were taken with the church. They set out to find the painter, and wrote to him.[[cite:hen-emlyn,hen-cuparuc]]",
        "In 1977, at their invitation, Mario Ferlito came back to Henllan for the first time since the war, to see his work again.[[cite:hen-cuparuc]] It is a story that does honour to everyone in it: to the prisoners who made something beautiful out of nothing, to the Welsh children who wanted to know who had made it, and to the painter who came back across Europe to see it. He died in 2008, aged eighty-six, at his home at Ornavasso on Lake Maggiore.[[cite:hen-cuparuc]]",
        "## A treasure of Ceredigion",
        "Of all the huts of the camp, the chapel is the one that survives. Cadw listed it at Grade II* on 4 June 1996, for its rarity and elaboration, as an exceptional and highly ornate prisoner of war chapel.[[cite:hen-cadw-listing]] Cadw counts it as the only surviving example on the British mainland of a church decorated by prisoners of war.[[cite:ww-cadw-military]] The other huts have gone, and the chapel is all that is left to show that, in the years of the war, more than a thousand Italian soldiers lived and worked in this quiet corner of Ceredigion.[[cite:hen-coflein-chapel]]",
        "It stands today within the Henllan caravan park, beside the river.[[cite:hen-cadw-listing]] The story of the camp, of the Land Girls, the evacuees and the munitions women of the war, is told in my long read The Home Front in Wales, 1939–1945.",
    ],
    cy=[
        "Mewn cae ar lan Teifi, mewn cwt sy’n edrych fel unrhyw un arall, gwnaeth carcharorion Eidalaidd yr Ail Ryfel Byd eglwys. Â thuniau, cistiau, bagiau sment a phaent a gymysgwyd ganddynt eu hunain, troesant gwt Nissen moel yn gapel baróc bach, a phaentiodd y milwr ifanc Mario Ferlito y Swper Olaf uwchben ei allor. Dyma’r unig eglwys a addurnwyd gan garcharorion rhyfel sydd wedi goroesi ar dir mawr Prydain, ac mae’n un o drysorau Ceredigion.[[cite:ww-cadw-military,ww-coflein-henllan]]",
        "|| Codi’r gwersyll | Tua 1940–41, i ddal tua 1,000 o garcharorion[[cite:hen-coflein-chapel,hen-emlyn]]",
        "|| Yr Eidalwyr yn cyrraedd | Mai 1943: dros 1,200 o ddynion a ddaliwyd yn Libya a Thiwnisia[[cite:hen-emlyn,ww-coflein-henllan]]",
        "|| Cysegru’r capel | 1944[[cite:hen-coflein-chapel]]",
        "|| Yr arlunydd | Mario Ferlito, 21 oed pan ddaliwyd ef[[cite:hen-emlyn]]",
        "|| Rhestrwyd | Gradd II*, 4 Mehefin 1996[[cite:hen-cadw-listing]]",
        "## Gwersyll ar lan Teifi",
        "Codwyd y gwersyll ym Mhont Henllan, ym mhlwyf Llandyfrïog rhwng Castellnewydd Emlyn a Llandysul, yn gynnar yn y rhyfel, a gwnaed ei gytiau i ddal tua mil o garcharorion. Anfonid y dynion a gedwid yno allan i weithio ar ffermydd canolbarth a gorllewin Cymru, lle’r oedd y gweision ifainc wedi mynd i’r lluoedd.[[cite:hen-emlyn,hen-coflein-chapel]]",
        "Ym mis Mai 1943 cyrhaeddodd dros 1,200 o Eidalwyr, milwyr a ddaliwyd yn yr ymladd yn Libya a Thiwnisia.[[cite:hen-emlyn,ww-coflein-henllan]] Fe’u cadwyd yn Henllan hyd 1946, ac ar eu hôl daeth carcharorion Almaenig, nes i’r gwersyll gau yn 1947.[[cite:hen-coflein-chapel]]",
        "## Eglwys o ddim byd",
        "Catholigion oedd y carcharorion, ymhell o’u cartrefi, a gofynasant am le i addoli. Cawsant gwt gwag, a godwyd tua 1940 yn ystafell gysgu, a gwnaethant ef yn eglwys eu hunain, heb ddim cymorth gan yr awdurdodau.[[cite:hen-emlyn,hen-coflein-chapel]]",
        "Fe’i codwyd o beth bynnag y gallent ei gael. Daeth pren o gistiau pacio, ac aeth bagiau sment, tuniau a ffelt to i’r allor a’r muriau.[[cite:ww-coflein-henllan,hen-cadw-listing]] Daeth tuniau coco, jam a chig eidion yn ganwyllbrenni a fasys, torrwyd a siapiwyd cartonau, a chyfnewidiodd y dynion y pethau a wnaent â’u dwylo am y sment yr oedd ei angen arnynt.[[cite:hen-emlyn]] Mae’r fasys tun meinhau a’r groes bren fach yno o hyd.[[cite:hen-cadw-listing]]",
        "Gwnaethant eu paent eu hunain, a helpodd pobl y dyffryn: rhoddodd gweithwyr y ffatri wlân gerllaw dabledi o’r lliw a ddefnyddient i’r edafedd.[[cite:hen-emlyn]] Mae’n fanylyn hyfryd, lliwiau masnach wlân Teifi ar furiau capel Eidalaidd.",
        "## Mario Ferlito",
        "Gwaith Mario Ferlito oedd y paentiadau, milwr ifanc a oedd yn un ar hugain oed pan ddaliwyd ef yn 1943.[[cite:hen-emlyn]] Yn y gwersyll paentiai olygfeydd i theatr y carcharorion, a phan oedd yr eglwys yn cael ei gwneud gofynnwyd iddo ei haddurno.[[cite:hen-cuparuc]]",
        "Yn yr apse uwchben yr allor paentiodd y Swper Olaf, ac ar draws y nenfwd a’r trawstiau paentiodd liwiau a phatrymau cyfoethog, cynnes eglwys Eidalaidd, yn null baróc ei gartref.[[cite:ww-coflein-henllan,hen-coflein-chapel]] Y gromen beintiedig uwchben yr allor yw gogoniant y capel, ac wedi dros bedwar ugain mlynedd mae ei lliwiau’n dal yn gywir a hardd.[[cite:hen-emlyn]]",
        "O flaen yr allor cododd y carcharorion droedle dau gam, ac wrth ei ochr silffoedd haenog i ddal canhwyllau a blodau; gwnaed popeth i fod yn hardd, a gwnaed popeth â llaw.[[cite:hen-cadw-listing]] Mae cofnodion y cyfnod yn sillafu ei enw mewn dwy ffordd, Ferlito a Felito; mae cofnod Coflein o’r gwersyll yn rhoi Ferlito, a dyna’r sillafiad a ddefnyddiaf yma.[[cite:ww-coflein-henllan,hen-coflein-chapel]]",
        "Cysegrwyd y capel yn ffurfiol yn 1944.[[cite:hen-coflein-chapel]] I’r dynion yn Henllan roedd yn ddarn o’r Eidal yng Nghymru, yn lle i weddïo dros eu teuluoedd ac i gadw eu ffydd drwy flynyddoedd hir y rhyfel.",
        "## Plant y Ferwig",
        "Pan ddaeth y rhyfel i ben aeth Mario Ferlito adref, ac am ddeng mlynedd ar hugain prin oedd y bobl yng Nghymru a wyddai enw’r dyn a baentiodd y capel. Yn y 1970au ymwelodd plant Ysgol y Ferwig, ger Aberteifi, â’r hen wersyll a chawsant eu swyno gan yr eglwys. Aethant ati i ddod o hyd i’r arlunydd, ac ysgrifennu ato.[[cite:hen-emlyn,hen-cuparuc]]",
        "Yn 1977, ar eu gwahoddiad, daeth Mario Ferlito yn ôl i Henllan am y tro cyntaf ers y rhyfel, i weld ei waith eto.[[cite:hen-cuparuc]] Mae’n stori sy’n gwneud anrhydedd i bawb ynddi: i’r carcharorion a wnaeth rywbeth hardd o ddim byd, i’r plant o Gymru a fynnai wybod pwy a’i gwnaeth, ac i’r arlunydd a ddaeth yn ôl ar draws Ewrop i’w weld. Bu farw yn 2008, yn wyth deg chwech oed, yn ei gartref yn Ornavasso ar lan Llyn Maggiore.[[cite:hen-cuparuc]]",
        "## Un o drysorau Ceredigion",
        "O holl gytiau’r gwersyll, y capel yw’r un sydd wedi goroesi. Rhestrodd Cadw ef yn Radd II* ar 4 Mehefin 1996, am ei brinder a’i gywreinrwydd, yn gapel carcharorion rhyfel eithriadol ac addurnedig iawn.[[cite:hen-cadw-listing]] Mae Cadw yn ei gyfrif yn unig enghraifft sydd wedi goroesi ar dir mawr Prydain o eglwys a addurnwyd gan garcharorion rhyfel.[[cite:ww-cadw-military]] Mae’r cytiau eraill wedi mynd, a’r capel yw’r cyfan sydd ar ôl i ddangos i dros fil o filwyr Eidalaidd, ym mlynyddoedd y rhyfel, fyw a gweithio yn y gornel dawel hon o Geredigion.[[cite:hen-coflein-chapel]]",
        "Saif heddiw ym mharc carafannau Henllan, ar lan yr afon.[[cite:hen-cadw-listing]] Adroddir hanes y gwersyll, a hanes Merched y Tir, y faciwîs a menywod y gweithfeydd arfau yn y rhyfel, yn fy erthygl Y Ffrynt Cartref yng Nghymru, 1939–1945.",
    ],
)
