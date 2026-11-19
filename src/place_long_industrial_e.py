"""More fuller place pages of the Industrial age (src/place_long.py explains the format): the two places of the long read
Wool, flannel and the looms of Wales (src/wool.py, 19 November 2026): the National Wool Museum in the old Cambrian
Mills at Dre-fach Felindre, and the Newtown Textile Museum on Commercial Street.
House rules (EDITORIAL.md): nothing negative about the figures of Welsh history; no Wikipedia. Sources read November 2026
through the PC: Amgueddfa Cymru's pages, Visit Wales, Coflein, Cadw, the Newtown heritage trail and Meic Stephens's
obituary of J. Geraint Jenkins. The wl-* chips are in src/wool.py; g02-* and te-* are the site's.
"""
from refs import JOHN_DAVIES
from refs2 import ENCYC

CITES = {}
LONG = {}

_JGJ = ("b", "J. Geraint Jenkins", "The Welsh Woollen Industry", "National Museum of Wales, Welsh Folk Museum, Cardiff, 1969",
        "The great study of the woollen mills of Wales.", "Yr astudiaeth fawr o felinau gwlân Cymru.")

# ---------------------------------------------------------------- the National Wool Museum
LONG["wool-museum"] = dict(
    en=[
        "Amgueddfa Wlân Cymru, the National Wool Museum, stands in the village of Dre-fach Felindre in the Teifi valley, a few miles from Newcastle Emlyn. It fills the old Cambrian Mills, in the place that was once the busiest centre of the woollen trade in Wales, and it keeps the story of the industry that Amgueddfa Cymru calls the most important and widespread in the history of Wales.",
        "|| Where | Dre-fach Felindre, near Newcastle Emlyn, Carmarthenshire, SA44 5UP[[cite:wl-mw-research]]",
        "|| Founded | 1976[[cite:wl-indep-jenkins]]",
        "|| Buildings | The old Cambrian Mills: four mill buildings listed Grade II[[cite:wl-mw-research]]",
        "|| Nickname of the village | ‘The Huddersfield of Wales’[[cite:wl-mw-wool]]",
        "|| Part of | Amgueddfa Cymru – Museum Wales[[cite:wl-mw-wool]]",
        "## The Huddersfield of Wales",
        "The streams that run down to the Teifi here, the Bargod and its neighbours, were fast and full, and they turned the waterwheels of mill after mill. By the 1890s there were more than 250 woollen factories in west Wales, and 23 of them were in Dre-fach Felindre and the country around it. The village earned the name ‘the Huddersfield of Wales’.[[cite:wl-mw-drefach,wl-mw-wool]]",
        "The mills made shirts and shawls, blankets and bedcovers, stockings and socks, and sold them through the countryside and far beyond.[[cite:wl-mw-wool]] Their flannel shirts, underwear and blankets were great favourites with the workers of the south Wales coalfield, and the people of the village, who lived by the mills and not by the land, came to have more in common with the mining valleys than with their farming neighbours.[[cite:wl-mw-drefach]]",
        "## A village of choirs and chapels",
        "As the mills grew, so did the village. The workers formed choirs and bands; the Silver Band led by Albert Evans won many titles, and the Bargoed Teifi Mixed Choral Society took first prize at the National Eisteddfod in Carmarthen in 1911 and came home to a hero’s welcome. Bethel chapel at Dre-fach was enlarged in 1840 for the growing congregation, and the Lewis family of Cambrian Mills were its deacons; the mill’s gas engine even made the electricity for the chapel.[[cite:wl-mw-drefach]]",
        "The weavers stood up for themselves too. In 1889 the factory workers struck for seventeen weeks over their pay, and in 1900 some 520 men and women weavers of the parishes of Llangeler and Penboyr formed a union. A reading room was built for the workers in 1890.[[cite:wl-mw-drefach]]",
        "## War and peace",
        "In the First World War the soldiers’ uniforms were made of flannel, and the mills of Dre-fach Felindre worked day and night to keep up with the orders of the War Office. Cambrian Mills itself burned down in 1919 and was built again. When the war orders ended many mills closed, but the woollen mills remained the largest employer in the district until the 1980s.[[cite:wl-mw-drefach]]",
        "## The museum",
        "The story of the mills was gathered by J. Geraint Jenkins of the Welsh Folk Museum at St Fagans, whose book The Welsh Woollen Industry appeared in 1969, and his work led in 1976 to the founding of the museum at Dre-fach Felindre.[[cite:wl-indep-jenkins]] Today it holds the historic machines of the trade, a textile collection that helps people to name and date the patterns of their own Welsh blankets, and an archive of papers and photographs of the mills of the lower Teifi.[[cite:wl-mw-research]]",
        "Visitors can follow the wool from fleece to fabric, watch the craftspeople at work and walk in the Natural Dye Garden, where the plants that once coloured Welsh cloth are grown again. Beside the museum, the working mill of Melin Teifi still makes woollen cloth.[[cite:wl-mw-wool,wl-mw-research]]",
        "## Visiting",
        "The museum is in Dre-fach Felindre, off the A484 between Newcastle Emlyn and Carmarthen, and entry is free, as at every national museum in Wales. Its story is told in my long read Wool, flannel and the looms of Wales, and its twin in Newtown, where the flannel trade of the north began, is the Newtown Textile Museum.",
    ],
    cy=[
        "Saif Amgueddfa Wlân Cymru ym mhentref Dre-fach Felindre yn nyffryn Teifi, ychydig filltiroedd o Gastellnewydd Emlyn. Mae’n llenwi hen Felinau Cambrian, yn y lle a fu unwaith yn ganolfan brysuraf y fasnach wlân yng Nghymru, ac mae’n cadw hanes y diwydiant a eilw Amgueddfa Cymru y pwysicaf a’r mwyaf eang yn hanes Cymru.",
        "|| Ble | Dre-fach Felindre, ger Castellnewydd Emlyn, Sir Gaerfyrddin, SA44 5UP[[cite:wl-mw-research]]",
        "|| Sefydlwyd | 1976[[cite:wl-indep-jenkins]]",
        "|| Adeiladau | Hen Felinau Cambrian: pedwar adeilad melin rhestredig Gradd II[[cite:wl-mw-research]]",
        "|| Llysenw’r pentref | ‘Huddersfield Cymru’[[cite:wl-mw-wool]]",
        "|| Rhan o | Amgueddfa Cymru[[cite:wl-mw-wool]]",
        "## Huddersfield Cymru",
        "Roedd y nentydd sy’n rhedeg i lawr i Deifi yma, y Bargod a’i chymdogion, yn gyflym a llawn, a throent olwynion dŵr melin ar ôl melin. Erbyn y 1890au roedd dros 250 o ffatrïoedd gwlân yng ngorllewin Cymru, ac roedd 23 ohonynt yn Nre-fach Felindre a’r wlad o’i chwmpas. Enillodd y pentref yr enw ‘Huddersfield Cymru’.[[cite:wl-mw-drefach,wl-mw-wool]]",
        "Gwnâi’r melinau grysau a siolau, blancedi a chwrlidau, hosanau a sanau, a’u gwerthu drwy gefn gwlad a thu hwnt.[[cite:wl-mw-wool]] Roedd eu crysau gwlanen, eu dillad isaf a’u blancedi yn ffefrynnau mawr gyda gweithwyr maes glo’r de, a daeth pobl y pentref, a fyw wrth y melinau ac nid wrth y tir, i fod â mwy yn gyffredin â chymoedd y glo nag â’u cymdogion ffermio.[[cite:wl-mw-drefach]]",
        "## Pentref y corau a’r capeli",
        "Wrth i’r melinau dyfu, tyfodd y pentref. Ffurfiodd y gweithwyr gorau a bandiau; enillodd y Band Arian dan arweiniad Albert Evans lawer o deitlau, a chipiodd Cymdeithas Gorawl Gymysg Bargod Teifi’r wobr gyntaf yn Eisteddfod Genedlaethol Caerfyrddin yn 1911 a chael croeso arwyr adref. Helaethwyd capel Bethel yn Nre-fach yn 1840 i’r gynulleidfa gynyddol, a theulu Lewis Melinau Cambrian oedd ei diaconiaid; injan nwy’r felin hyd yn oed a wnâi drydan y capel.[[cite:wl-mw-drefach]]",
        "Safodd y gwehyddion drostynt eu hunain hefyd. Yn 1889 aeth gweithwyr y ffatrïoedd ar streic am ddwy wythnos ar bymtheg dros eu cyflog, ac yn 1900 ffurfiodd tua 520 o wehyddion, yn ddynion a menywod, o blwyfi Llangeler a Phenboyr undeb. Codwyd ystafell ddarllen i’r gweithwyr yn 1890.[[cite:wl-mw-drefach]]",
        "## Rhyfel a heddwch",
        "Yn y Rhyfel Byd Cyntaf gwnaed lifrai’r milwyr o wlanen, a gweithiai melinau Dre-fach Felindre ddydd a nos i gadw i fyny ag archebion y Swyddfa Ryfel. Llosgodd Melinau Cambrian ei hun yn 1919 a chodwyd hi eto. Pan ddaeth archebion y rhyfel i ben caeodd llawer o felinau, ond y melinau gwlân oedd prif gyflogwr y fro hyd y 1980au.[[cite:wl-mw-drefach]]",
        "## Yr amgueddfa",
        "Casglwyd hanes y melinau gan J. Geraint Jenkins o Amgueddfa Werin Cymru yn Sain Ffagan, yr ymddangosodd ei lyfr The Welsh Woollen Industry yn 1969, ac arweiniodd ei waith yn 1976 at sefydlu’r amgueddfa yn Nre-fach Felindre.[[cite:wl-indep-jenkins]] Heddiw mae’n cadw peiriannau hanesyddol y fasnach, casgliad tecstilau sy’n helpu pobl i enwi a dyddio patrymau eu blancedi Cymreig eu hunain, ac archif o bapurau a lluniau melinau Teifi isaf.[[cite:wl-mw-research]]",
        "Gall ymwelwyr ddilyn y gwlân o’r cnu i’r brethyn, gwylio’r crefftwyr wrth eu gwaith a cherdded yn yr Ardd Lliwiau Naturiol, lle tyfir eto’r planhigion a liwiai frethyn Cymru gynt. Wrth ymyl yr amgueddfa, mae melin weithio Melin Teifi yn dal i wneud brethyn gwlân.[[cite:wl-mw-wool,wl-mw-research]]",
        "## Ymweld",
        "Mae’r amgueddfa yn Nre-fach Felindre, oddi ar yr A484 rhwng Castellnewydd Emlyn a Chaerfyrddin, ac mae mynediad am ddim, fel ym mhob amgueddfa genedlaethol yng Nghymru. Adroddir ei hanes yn fy stori hir Gwlân, gwlanen a gwyddiau Cymru, a’i gefeilles yn y Drenewydd, lle dechreuodd masnach wlanen y gogledd, yw Amgueddfa Decstilau’r Drenewydd.",
    ],
    refs=[_JGJ,
          ("w", "Amgueddfa Cymru – Museum Wales", "Dre-fach Felindre and the Woollen Industry", "museum.wales",
           "The mill village, its people and its history.", "Pentref y melinau, ei bobl a’i hanes.",
           "https://museum.wales/blog/2126/Dre-fach-Felindre-and-the-Woollen-Industry-/"),
          ("w", "Amgueddfa Cymru – Museum Wales", "National Wool Museum", "museum.wales",
           "Visiting the museum: what’s here and what’s on.", "Ymweld â’r amgueddfa: beth sydd yma a beth sy’n digwydd.",
           "https://museum.wales/wool/about/"),
          JOHN_DAVIES, ENCYC],
)

# ---------------------------------------------------------------- the Newtown Textile Museum
LONG["newtown-textile-museum"] = dict(
    en=[
        "On Commercial Street in Newtown, across the Severn from the town centre, stands a tall, plain building with long rows of windows on its upper floors. It was built as a weaving shop in the early nineteenth century, when Newtown was the great handloom weaving town of Wales, and it is now the Newtown Textile Museum.",
        "|| Where | 5–7 Commercial Street, Newtown, Powys, SY16 2BL[[cite:wl-ntm]]",
        "|| Built | Early nineteenth century, as a weaving shop[[cite:wl-ntm,wl-mw-research]]",
        "|| Below | Six back-to-back cottages, each the home of a family[[cite:wl-ntm]]",
        "|| Above | Two loom floors running the length of the building[[cite:wl-ntm]]",
        "|| Open | In the summer season; closed in winter[[cite:wl-ntm]]",
        "## The Leeds of Wales",
        "Newtown had been a market town since Edward I’s charter of 1279, but for centuries it stayed small. In the nineteenth century it became a major centre of handloom weaving. The Long Bridge was finished in 1827, and new streets of weavers’ houses spread across the river into Penygloddfa, where this building stands. The people of the town more than quadrupled in number, and a Flannel Exchange and Assembly Rooms were built.[[cite:g02-coflein-newtown]] By 1835 the town was called ‘the Leeds of Wales’.[[cite:te-cadw-housing]]",
        "## Homes below, looms above",
        "The building shows how Newtown worked. Instead of one great mill, the town built blocks like this one, with families living on the lower floors and the looms above them, where the long windows gave the weavers the light they needed. Here there were six back-to-back cottages on the two lower floors, each the home of a family, and two loom floors running the whole length of the building above. Over the years many of the families who lived below worked in the weaving shop above, at the looms or in the work that went with them.[[cite:wl-ntm,te-cadw-housing]]",
        "## Hard times and the Charter",
        "Newtown’s handloom weavers had to compete with the factory towns of the north of England, such as Rochdale, and when trade was bad their pay fell. Out of that hardship came the demand for a fair vote, and the first Chartist meeting in Wales was held in Newtown in 1838.[[cite:g02-coflein-newtown]] The next spring the flannel town of Llanidloes rose for the Charter.[[cite:wl-spectator-1839]]",
        "## Pryce Jones",
        "In 1859 a young draper of the town, Pryce Jones, opened his own shop in Broad Street and on 3 October posted his first flannel patterns to customers. From that beginning grew the first great mail-order business in the world, and in 1879 he opened the Royal Welsh Warehouse beside the railway station.[[cite:wl-ntc-ppj,pi-ppj-dwb]] His story is told on the top floor of the museum.[[cite:wl-ntm]]",
        "## What you can see",
        "One floor of the museum shows looms, spinning wheels and every step in turning fleece into flannel. The top floor tells of the businesses of the town, Pryce Jones among them, and the lower floors have rooms made up as they were when the weavers’ families lived in them, with the history of the town and its people. The museum also tells of the trades that grew beside the flannel, such as tanning and clog-making.[[cite:wl-ntm]]",
        "## Visiting",
        "The museum is at 5–7 Commercial Street, on the north side of the Long Bridge; it opens in the summer season and is closed in winter. In Newtown you can also see the Royal Welsh Warehouse by the station and the Robert Owen Museum. The flannel trade of Newtown is told in full in my long read Wool, flannel and the looms of Wales.",
    ],
    cy=[
        "Ar Commercial Street yn y Drenewydd, dros Hafren o ganol y dref, saif adeilad tal, plaen â rhesi hir o ffenestri ar ei loriau uchaf. Fe’i codwyd yn weithdy gwehyddu ar ddechrau’r bedwaredd ganrif ar bymtheg, pan oedd y Drenewydd yn brif dref gwehyddu ar wŷdd llaw yng Nghymru, a heddiw dyma Amgueddfa Decstilau’r Drenewydd.",
        "|| Ble | 5–7 Commercial Street, y Drenewydd, Powys, SY16 2BL[[cite:wl-ntm]]",
        "|| Codwyd | Dechrau’r bedwaredd ganrif ar bymtheg, yn weithdy gwehyddu[[cite:wl-ntm,wl-mw-research]]",
        "|| Islaw | Chwe bwthyn cefn-wrth-gefn, pob un yn gartref i deulu[[cite:wl-ntm]]",
        "|| Uwchben | Dau lawr gwŷdd yn rhedeg ar hyd yr adeilad[[cite:wl-ntm]]",
        "|| Ar agor | Yn nhymor yr haf; ar gau yn y gaeaf[[cite:wl-ntm]]",
        "## Leeds Cymru",
        "Bu’r Drenewydd yn dref farchnad ers siarter Edward I yn 1279, ond am ganrifoedd arhosodd yn fach. Yn y bedwaredd ganrif ar bymtheg daeth yn ganolfan bwysig gwehyddu ar wŷdd llaw. Gorffennwyd y Bont Hir yn 1827, ac ymledodd strydoedd newydd o dai gwehyddion dros yr afon i Benygloddfa, lle saif yr adeilad hwn. Cynyddodd pobl y dref fwy na phedair gwaith, a chodwyd Cyfnewidfa Wlanen ac Ystafelloedd Cynnull.[[cite:g02-coflein-newtown]] Erbyn 1835 gelwid y dref yn ‘Leeds Cymru’.[[cite:te-cadw-housing]]",
        "## Cartrefi islaw, gwyddiau uwchben",
        "Mae’r adeilad yn dangos sut y gweithiai’r Drenewydd. Yn lle un felin fawr, cododd y dref flociau fel hwn, â theuluoedd yn byw ar y lloriau isaf a’r gwyddiau uwch eu pennau, lle rhoddai’r ffenestri hir y golau yr oedd ei angen ar y gwehyddion. Yma roedd chwe bwthyn cefn-wrth-gefn ar y ddau lawr isaf, pob un yn gartref i deulu, a dau lawr gwŷdd yn rhedeg ar hyd yr adeilad cyfan uwchben. Dros y blynyddoedd gweithiai llawer o’r teuluoedd a drigai islaw yn y gweithdy gwehyddu uwchben, wrth y gwyddiau neu yn y gwaith a âi gyda hwy.[[cite:wl-ntm,te-cadw-housing]]",
        "## Amseroedd caled a’r Siarter",
        "Bu’n rhaid i wehyddion llaw y Drenewydd gystadlu â threfi ffatri gogledd Lloegr, fel Rochdale, a phan oedd masnach yn wael syrthiai eu cyflog. O’r caledi hwnnw y daeth y galw am bleidlais deg, a chynhaliwyd y cyfarfod Siartaidd cyntaf yng Nghymru yn y Drenewydd yn 1838.[[cite:g02-coflein-newtown]] Y gwanwyn wedyn cododd tref wlanen Llanidloes dros y Siarter.[[cite:wl-spectator-1839]]",
        "## Pryce Jones",
        "Yn 1859 agorodd dilledydd ifanc o’r dref, Pryce Jones, ei siop ei hun yn Broad Street ac ar 3 Hydref postiodd ei batrymau gwlanen cyntaf at gwsmeriaid. O’r dechrau hwnnw y tyfodd y busnes archebu drwy’r post mawr cyntaf yn y byd, ac yn 1879 agorodd Warws Brenhinol Cymru ger yr orsaf reilffordd.[[cite:wl-ntc-ppj,pi-ppj-dwb]] Adroddir ei hanes ar lawr uchaf yr amgueddfa.[[cite:wl-ntm]]",
        "## Beth sydd i’w weld",
        "Mae un llawr o’r amgueddfa yn dangos gwyddiau, troellau nyddu a phob cam wrth droi cnu yn wlanen. Mae’r llawr uchaf yn sôn am fusnesau’r dref, Pryce Jones yn eu plith, ac mae gan y lloriau isaf ystafelloedd wedi’u gosod fel yr oeddent pan drigai teuluoedd y gwehyddion ynddynt, gyda hanes y dref a’i phobl. Mae’r amgueddfa hefyd yn sôn am y crefftau a dyfodd wrth ochr y wlanen, fel trin crwyn a gwneud clocsiau.[[cite:wl-ntm]]",
        "## Ymweld",
        "Mae’r amgueddfa yn 5–7 Commercial Street, ar ochr ogleddol y Bont Hir; mae ar agor yn nhymor yr haf ac ar gau yn y gaeaf. Yn y Drenewydd gallwch weld hefyd Warws Brenhinol Cymru ger yr orsaf ac Amgueddfa Robert Owen. Adroddir hanes llawn masnach wlanen y Drenewydd yn fy stori hir Gwlân, gwlanen a gwyddiau Cymru.",
    ],
    refs=[_JGJ,
          ("w", "Coflein", "Newtown (NPRN 33188)", "Royal Commission on the Ancient and Historical Monuments of Wales",
           "The town of the handloom weavers.", "Tref y gwehyddion llaw.", "https://coflein.gov.uk/en/site/33188"),
          ("w", "Visit Wales", "Newtown Textile Museum", "visitwales.com", "Opening times and what to see.", "Oriau agor a beth i’w weld.",
           "https://www.visitwales.com/attraction/museum/newtown-textile-museum-551661"),
          JOHN_DAVIES, ENCYC],
)
