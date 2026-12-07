"""Beaumaris: the ten-minute event page "From Llanfaes to Newborough" (1295 to 1303), part of the Beaumaris set (Ifan,
23 November 2026: every big castle gets a ten-minute main page and more on its sieges, builders and people). See
src/event_long.py for the format. A new event: its timeline entry is at the end of EVENTS_MORE in src/more.py.

All its sources are already on the site (the bm- keys are in src/place_long_castle_beaumaris.py): Pennant's Tours in
Wales on Newborough and Llanfaes, Lewis's Topographical Dictionary (1833) on Beaumaris and Newborough, J. E. Lloyd's
History of Wales, Morris's Welsh Wars of Edward I, the Gwynedd Archaeological Trust on Llanfaes, Cadw on Beaumaris, Llys
Rhosyr and St Peter's church, and the Royal Commission (Coflein) on Newborough and Cae Llys.
Left out: the exact day of the move and the number of families moved, for which no source could be opened.
"""
from refs import CADW
from refs2 import LLOYD
from event_long_castle_conwy import MORRIS
from place_long_castle_beaumaris import PENNANT, LEWIS_TOPO

C = "https://creativecommons.org/licenses/"
SA2 = ("CC BY-SA 2.0", C + "by-sa/2.0")


def fig(f, by, lic, en, cy, w, h):
    return (f, by, lic[0], lic[1], en, cy, w, h)


NEWB = fig("Chapel Street, Newborough - geograph.org.uk - 5349814.jpg", "Neil Theasby", SA2,
           "Chapel Street, Newborough: the borough Edward I made for the people of Llanfaes",
           "Stryd y Capel, Niwbwrch: y fwrdeistref a wnaeth Edward I i bobl Llan-faes", 1280, 960)
COFFIN = fig("The Sarcophagus of Siwan - geograph.org.uk - 915206.jpg", "Eric Jones", SA2,
             "The stone coffin of Siwan, brought from the friary at Llanfaes, now in the porch of Beaumaris church",
             "Arch garreg Siwan, a ddaeth o frodordy Llan-faes, sydd heddiw yng nghyntedd eglwys Biwmares", 640, 480)

CITES = {}
LONG = {}

LONG["From Llanfaes to Newborough"] = dict(
    top="g:place-beaumaris",
    figs={"newb": NEWB, "coffin": COFFIN},
    refs=[PENNANT, LEWIS_TOPO, LLOYD, MORRIS, CADW],
    dwb=["siwan", "madog-ap-llywelyn"],
    en=[
        "Before Edward I came to Môn, the busiest place on the island was Llanfaes, the royal township and port of the princes of Gwynedd, at the northern end of the Menai. When the king built Beaumaris Castle a mile away in 1295, he wanted Llanfaes’s trade for his new English borough, and the Welsh town was cleared.[[cite:g05-gat-llanfaes,g23-cadw-more-beaumaris]]",
        "Its people were moved across the island to Rhosyr, another royal township of the princes, on the far side of Môn by the sands of Malltraeth. There a new town grew up for them, and from its charter of 1303 it was called the New Borough, Niwbwrch, Newborough. This page follows the move, and the two places it joined, from the courts of the princes to the present day.[[cite:g16-coflein-newborough,g25-coflein-caellys,bm-pennant-newborough]]",
        "|| Llanfaes | Maerdref of the commote of Dindaethwy, with a port and a ferry[[cite:g05-gat-llanfaes,bm-lloyd-llanfaes]]",
        "|| Rhosyr | Maerdref and seat of justice of the commote of Menai[[cite:bm-pennant-newborough,t3d-lewis-newborough]]",
        "|| Beaumaris begun | April 1295[[cite:bm-morris-1295]]",
        "|| Newborough’s charter | 1303[[cite:g16-coflein-newborough,g25-coflein-caellys]]",
        "## The prince’s township",
        "Under the princes, every commote of Gwynedd had its maerdref, the township that worked the prince’s own land and fed his court when it came. Llanfaes was the maerdref of Dindaethwy, in the east of Môn, and its ferry was the northernmost of the crossings of the Menai, the road from the island to the coast of Gwynedd between Aber and the Conwy.[[cite:g05-gat-llanfaes,bm-pennant-newborough]]",
        "J. E. Lloyd counted Llanfaes among the royal homes of the princes, with Caernarfon, Rhosyr and Cemais. It had a port as well as a ferry, and in 1254 its parish church of St Catherine was the most valuable in its deanery.[[cite:bm-lloyd-llanfaes]] Cadw tells how the town grew in the early thirteenth century under the care of Llywelyn Fawr, close to his llys, and how by the 1280s it was a busy port trading with towns in Britain and across the sea on the Continent.[[cite:g23-cadw-more-beaumaris]]",
        "It was a place of honour as well as trade. In 1237 Llywelyn brought the body of his wife Siwan, the Lady of Wales, over the Lafan Sands from Aber and buried her on the Llanfaes shore, and over her grave he built a house of Franciscan friars.[[cite:bm-brut,g05-gat-llanfaes]] In June 1282, in the middle of the last war, Eleanor de Montfort, wife of Llywelyn ap Gruffudd, the last prince, died giving birth to their only child, Gwenllian, and was buried in the same friary.[[cite:bm-lloyd-llanfaes]]",
        "!! coffin",
        "## Rhosyr, the court of Menai",
        "At the other end of the Menai lay Rhosyr, the maerdref of the commote of Menai. The court stood on a low ridge between the estuaries of the Braint and the Cefni, on the south-west coast of the island.[[cite:g82-cadw-rhosyr]] Lewis gives its older names as Rhos Fair, from a little church of St Mary, and Rhos Hir, the long moor, from the marshy plain east of the Malltraeth sands.[[cite:t3d-lewis-newborough]]",
        "Thomas Pennant, drawing on the papers of the Anglesey antiquary Henry Rowlands, describes how the manor was ordered under the princes. One part was held by officers of the prince’s household: the maerdrefwyr, who looked after his demesne, and the garddwyr, who held small plots called gerddi. Eight more gavels belonged to freeholders, whose descendants still held them in Rowlands’s day.[[cite:bm-pennant-newborough]]",
        "Rhosyr was the seat of justice for the whole commote of Menai, and it stayed so long after it came under the English.[[cite:bm-pennant-newborough,t3d-lewis-newborough]] Llywelyn Fawr himself issued a charter there in 1237, and the court, known later only by the field name Cae Llys, the field of the court, has been found again by archaeology.[[cite:g25-cadw-sam-llysrhosyr]]",
        "## The rising of 1294",
        "After the death of Llywelyn ap Gruffudd in 1282, Edward I made Anglesey an English county with an English sheriff, Roger de Pulesdon, and began his castles at Conwy, Caernarfon and Harlech. Môn itself was left without one.[[cite:g19-morris-1294]]",
        "In the autumn of 1294 the Welsh rose all at once under Madog ap Llywelyn, of the royal house of Gwynedd. Morris judged from the records that the rising was planned: it broke out at Cardigan, Builth, Bere, Denbigh and Caernarfon together, and the war was dated from 30 September. At Caernarfon the sheriff of Anglesey was killed and the king’s new works were swept away.[[cite:g19-morris-1294]]",
        "Edward came north himself. In January 1295 the Welsh captured his whole baggage train near Bangor and shut him up in his own castle at Conwy, where, Morris records, water mixed with honey had to serve instead of wine.[[cite:g19-morris-1294,cw-morris-1295]] Only in the spring could the king turn west.[[cite:cw-morris-1295]]",
        "## A castle beside the port",
        "On 15 April 1295 Edward’s army crossed into Môn and fixed its headquarters at Llanfaes. The king at once ordered a castle to be built beside it, with William de Felton as its constable and Henry de Lathom with a small squadron of ships to keep the strait. He made 600 men of Anglesey join his army, and on 6 May he left the island, his work there begun.[[cite:bm-morris-1295]]",
        "The place chosen was a low marsh by the shore a mile from the Welsh town, which the Normans called beau mareys, the beautiful marsh. Lewis records that Edward gave the owners of the ground other lands of equal or greater value, and Pennant names three of them: Einion ap Maredudd, Gruffudd ab Ieuan and Einion ap Tegerin.[[cite:bm-lewis-beaumaris,bm-pennant-castle]]",
        "Master James of St George took charge of the work. Through the winter of 1295 it cost £250 a week, with 400 masons, 1,000 other workmen, 200 carters and thirty smiths and carpenters, while thirty boats brought stone. Its builders warned the treasurer that ‘Welshmen are Welshmen’, a plain tribute to how much the people of Gwynedd were still feared.[[cite:cw-morris-1295]]",
        "## Llanfaes cleared",
        "A castle needed a town, and the new town needed trade. Llanfaes, a mile away, had the trade. The Gwynedd Archaeological Trust records that the Welsh town had been damaged in Madog’s rising, and that Edward moved its burgesses, against their will, to Rhosyr, so that his new Beaumaris could take its trade.[[cite:g05-gat-llanfaes]]",
        "Cadw tells the same story from the castle’s side: from 1295 the king’s troops pulled Llanfaes down, and many of its people were resettled at Newborough.[[cite:g23-cadw-more-beaumaris]] The Royal Commission’s record of Newborough calls them the people whom Edward evicted from Llanfaes to build Beaumaris Castle.[[cite:g16-coflein-newborough]]",
        "Even the Welsh families close to the castle were moved. Pennant records that Henllys, near the town, the home of the descendants of Gwerydd ap Rhys Goch, one of the Fifteen Tribes of Gwynedd, was given to the new borough, and the family were sent to Bodelwyddan in Flintshire.[[cite:bm-pennant-castle]]",
        "The friary alone stayed where it was. Siwan’s grave and the friars who prayed over it remained on the Llanfaes shore, outside the walls of the new English town.[[cite:g05-gat-llanfaes]] Yet the friars too had suffered in the war. Pennant records that in Madog’s rising their church and house were destroyed and their lands laid waste, and that Edward II later excused them their taxes so that the house could recover.[[cite:bm-pennant-llanfaes]]",
        "## The English borough",
        "Beaumaris had its first royal charter in 1296. By 1305 it had 132 burgages, the plots on which burgesses built their houses, and it was the biggest borough in north Wales.[[cite:g23-cadw-more-beaumaris]] Lewis lists what the charter gave its burgesses: two bailiffs chosen every Michaelmas, a free prison, a guild merchant, and freedom from toll and custom throughout the king’s lands.[[cite:bm-lewis-beaumaris]]",
        "Those privileges were the point of the move. A borough of English settlers could prosper only if it had the trade of the district, and while Llanfaes stood, that trade would stay with the Welsh port.[[cite:g05-gat-llanfaes,g23-cadw-more-beaumaris]]",
        "## The new borough at Rhosyr",
        "The people of Llanfaes did not go to a strange place. They went to another maerdref of their own princes, with its own court and its own church, at the heart of the commote of Menai.[[cite:g25-coflein-caellys,g25-cadw-sam-llysrhosyr]] The Royal Commission dates the founding of the new borough to 1294, and its charter to 1303.[[cite:g16-coflein-newborough]]",
        "Pennant records that Edward I made the town a corporation and gave it a guild merchant and other privileges, the same kind of freedoms that he had given to Beaumaris. They were confirmed by parliament in the first year of Edward III, and from that time, he writes, the place was called Newborough.[[cite:bm-pennant-newborough]] Lewis adds that the guild was confirmed by many later charters.[[cite:t3d-lewis-newborough]]",
        "The chancel and the eastern part of the nave of St Peter’s church at Newborough are probably of the early 1300s, the years when the new burgesses arrived, and the church keeps a font of the 1100s and a pair of gravestones of the 1300s.[[cite:g25-lb-stpeter-newborough]]",
        "!! newb",
        "## Life in the new town",
        "The town grew. Pennant found from the old surveys that later in the reign of Edward III Newborough had ninety-three houses, thirteen gardens, one orchard, twelve crofts and sixty small pieces of ground enclosed for the houses. The crown kept a steward for the district at ten pounds a year.[[cite:bm-pennant-newborough]]",
        "The princes’ court still stood beside the town. An inquisition of 1329 shows that the tenants of Menai had been told to repair the palace and royal chapel, and that they argued that the repairs would be of little or no use to the king, who was asked to take a yearly payment instead.[[cite:bm-pennant-newborough]]",
        "Archaeology tells the end of the story. Digs from 1993 at Cae Llys found a hall 11 metres by 17 inside a stone-walled enclosure about 85 metres by 65. Its pottery and coins date mostly from about 1247 to 1314, and the court went out of use early in the fourteenth century.[[cite:g25-coflein-caellys]] About 1330 a great sandstorm buried it, and the blown sand kept its walls safe for more than six hundred years.[[cite:g25-bbc-llysrhosyr,g25-cadw-sam-llysrhosyr]]",
        "## The county town of Môn",
        "Newborough did not stay in the shadow of Beaumaris. Lewis records that at the conquest it was the chief town of the island, and that under Henry VII the assizes moved there from Beaumaris, so that for forty-five years it was the county town of Anglesey.[[cite:t3d-lewis-newborough]]",
        "From 1535 it sent a member to parliament. Pennant names two of them: Richard ap Rhydderch ap Myfyrion, in the third year of Henry VIII, and John ap Robert Llwyd, in the first year of Edward VI, after which the seat passed to Beaumaris.[[cite:bm-pennant-newborough,t3d-lewis-newborough]] The corporation of a mayor, a recorder and two bailiffs lasted until 1814, and fairs were held in the town on five days of the year.[[cite:t3d-lewis-newborough]]",
        "Close by, on Ynys Llanddwyn, stood the church of Dwynwen, patron saint of Welsh lovers. In the time of Henry Tudor its rector, Richard Kyffin, later Dean of Bangor, joined Sir Rhys ap Thomas and other Welsh leaders in the plan to bring Henry to the throne, sending word to him in Brittany by the fishing boats of this coast.[[cite:t3d-lewis-newborough,g44-coflein-llanddwyn]]",
        "## Marram and the sands",
        "The people of Newborough made their living from the shore. Pennant found them making mats and ropes of the sea-reed grass, the marram, and Lewis adds nets and cordage from the rushes of the marsh, with a little fishing.[[cite:bm-pennant-newborough,g25-lewis-newborough]]",
        "The marram also held the dunes together. Pennant records that Queen Elizabeth forbade its uprooting, to protect people who lived on sandy shores from having their parishes buried by storms. The Royal Commission counts Newborough Warren among the largest areas of sand dunes in Britain.[[cite:bm-pennant-newborough,g73-coflein-newborough]]",
        "When an enclosure act took away the people’s common, where horses, cows and sheep had grazed and turf was cut by the thousand loads, the families had to buy the rushes they had once gathered free.[[cite:t3d-lewis-newborough]] Newborough kept its spirit: Sir John Prichard-Jones, who was born there, gave the village its institute with a clock tower, finished in 1905.[[cite:g73-coflein-newborough]]",
        "## The two places today",
        "Of Llanfaes little is left. The friary was closed in 1538, and the next year its buildings were pulled down and boatloads of its stone were taken away, probably for building in Beaumaris. Its church, used as a barn, still stood in 1855 but was gone eleven years later, and a dig in 1991 found the lower courses of the friary’s precinct wall.[[cite:g05-gat-llanfaes]]",
        "Siwan’s stone coffin was rescued, after years as a watering trough, and now lies in the porch of Beaumaris church, in sight of the castle that ended her township.[[cite:bm-pennant-llanfaes,g05-gat-llanfaes]]",
        "At Newborough, the court of the princes has come back into the light. Llys Rhosyr was found in 1992 and dug by the Gwynedd Archaeological Trust, and it is the only court of the Welsh princes in Wales with remains open to the public. Cadw bought the site, and two of its buildings have been raised again at St Fagans as Llys Llywelyn.[[cite:g25-bbc-llysrhosyr,g25-cadw-sam-llysrhosyr]]",
        "So the people of Llanfaes, moved to make room for a king’s castle, were set down beside a court of their own princes, and the town they made there became, for a time, the chief town of Môn.[[cite:g16-coflein-newborough,t3d-lewis-newborough]]",
        "## More on this story",
        "-> place-beaumaris.html | Beaumaris Castle and Llanfaes",
        "-> llys-rhosyr.html | Llys Rhosyr, the court of Menai",
        "-> person-siwan.html | Siwan, Lady of Wales",
        "-> person-madog-ap-llywelyn.html | Madog ap Llywelyn and the rising of 1294",
        "-> person-james-of-st-george.html | Master James of St George",
        "-> town-beaumaris.html | The town of Beaumaris",
    ],
    cy=[
        "Cyn i Edward I ddod i Fôn, y lle prysuraf ar yr ynys oedd Llan-faes, maerdref a phorthladd tywysogion Gwynedd, ym mhen gogleddol y Fenai. Pan gododd y brenin Gastell Biwmares filltir i ffwrdd yn 1295, roedd am gael masnach Llan-faes i’w fwrdeistref Seisnig newydd, a chliriwyd y dref Gymreig.[[cite:g05-gat-llanfaes,g23-cadw-more-beaumaris]]",
        "Symudwyd ei phobl ar draws yr ynys i Rosyr, maerdref arall i’r tywysogion, ar ochr bellaf Môn ger traethau Malltraeth. Yno tyfodd tref newydd iddynt, ac o’i siarter yn 1303 fe’i galwyd y Fwrdeistref Newydd, Niwbwrch, Newborough. Mae’r dudalen hon yn dilyn y symud, a’r ddau le a gysylltodd, o lysoedd y tywysogion hyd heddiw.[[cite:g16-coflein-newborough,g25-coflein-caellys,bm-pennant-newborough]]",
        "|| Llan-faes | Maerdref cwmwd Dindaethwy, gyda phorthladd a fferi[[cite:g05-gat-llanfaes,bm-lloyd-llanfaes]]",
        "|| Rhosyr | Maerdref a sedd cyfiawnder cwmwd Menai[[cite:bm-pennant-newborough,t3d-lewis-newborough]]",
        "|| Dechrau Biwmares | Ebrill 1295[[cite:bm-morris-1295]]",
        "|| Siarter Niwbwrch | 1303[[cite:g16-coflein-newborough,g25-coflein-caellys]]",
        "## Maerdref y tywysog",
        "Dan y tywysogion roedd gan bob cwmwd yng Ngwynedd ei faerdref, y drefgordd a weithiai dir y tywysog ei hun ac a borthai ei lys pan ddeuai. Llan-faes oedd maerdref Dindaethwy, yn nwyrain Môn, a’i fferi oedd y fwyaf gogleddol o groesfannau’r Fenai, y ffordd o’r ynys i arfordir Gwynedd rhwng Aber a Chonwy.[[cite:g05-gat-llanfaes,bm-pennant-newborough]]",
        "Cyfrifai J. E. Lloyd Lan-faes ymhlith cartrefi brenhinol y tywysogion, gyda Chaernarfon, Rhosyr a Chemais. Roedd ganddi borthladd yn ogystal â fferi, ac yn 1254 ei heglwys blwyf, eglwys y Santes Catrin, oedd y fwyaf gwerthfawr yn ei deoniaeth.[[cite:bm-lloyd-llanfaes]] Mae Cadw yn adrodd sut y tyfodd y dref ar ddechrau’r drydedd ganrif ar ddeg dan nawdd Llywelyn Fawr, yn ymyl ei lys, a sut roedd hi erbyn yr 1280au yn borthladd prysur yn masnachu â threfi ym Mhrydain a thros y môr ar y Cyfandir.[[cite:g23-cadw-more-beaumaris]]",
        "Roedd yn lle anrhydedd yn ogystal â masnach. Yn 1237 daeth Llywelyn â chorff ei wraig Siwan, Arglwyddes Cymru, dros Draeth Lafan o Aber a’i chladdu ar lan Llan-faes, a thros ei bedd cododd dŷ o frodyr Ffransisgaidd.[[cite:bm-brut,g05-gat-llanfaes]] Ym Mehefin 1282, yng nghanol y rhyfel olaf, bu farw Elinor de Montfort, gwraig Llywelyn ap Gruffudd, y tywysog olaf, wrth eni eu hunig blentyn, Gwenllian, a chladdwyd hi yn yr un brodordy.[[cite:bm-lloyd-llanfaes]]",
        "!! coffin",
        "## Rhosyr, llys Menai",
        "Ym mhen arall y Fenai roedd Rhosyr, maerdref cwmwd Menai. Safai’r llys ar grib isel rhwng aberoedd y Braint a’r Cefni, ar arfordir de-orllewin yr ynys.[[cite:g82-cadw-rhosyr]] Rhydd Lewis ei henwau hŷn fel Rhos Fair, o eglwys fechan y Santes Fair, a Rhos Hir, o’r gwastadedd corsiog i’r dwyrain o draethau Malltraeth.[[cite:t3d-lewis-newborough]]",
        "Gan dynnu ar bapurau hynafiaethydd Môn, Henry Rowlands, mae Thomas Pennant yn disgrifio sut y trefnwyd y faenor dan y tywysogion. Daliwyd un rhan gan swyddogion llys y tywysog: y maerdrefwyr, a ofalai am ei dir, a’r garddwyr, a ddaliai leiniau bychain a elwid gerddi. Perthynai wyth gafael arall i rydd-ddeiliaid, a’u disgynyddion yn dal i’w meddiannu yn nyddiau Rowlands.[[cite:bm-pennant-newborough]]",
        "Rhosyr oedd sedd cyfiawnder cwmwd Menai i gyd, ac felly y bu ymhell wedi iddo ddod dan y Saeson.[[cite:bm-pennant-newborough,t3d-lewis-newborough]] Cyhoeddodd Llywelyn Fawr ei hun siarter yno yn 1237, ac mae’r llys, a adwaenid wedyn wrth enw’r cae yn unig, Cae Llys, wedi’i ddarganfod eto drwy archaeoleg.[[cite:g25-cadw-sam-llysrhosyr]]",
        "## Gwrthryfel 1294",
        "Wedi marw Llywelyn ap Gruffudd yn 1282, gwnaeth Edward I Fôn yn sir Seisnig â siryf o Sais, Roger de Pulesdon, a dechrau ei gestyll yng Nghonwy, Caernarfon a Harlech. Gadawyd Môn ei hun heb un.[[cite:g19-morris-1294]]",
        "Yn hydref 1294 cododd y Cymry gyda’i gilydd dan Fadog ap Llywelyn, o dŷ brenhinol Gwynedd. Barnai Morris o’r cofnodion fod y gwrthryfel wedi’i gynllunio: torrodd allan yn Aberteifi, Llanfair-ym-Muallt, y Bere, Dinbych a Chaernarfon gyda’i gilydd, a dyddiwyd y rhyfel o 30 Medi. Yng Nghaernarfon lladdwyd siryf Môn ac ysgubwyd gwaith newydd y brenin ymaith.[[cite:g19-morris-1294]]",
        "Daeth Edward i’r gogledd ei hun. Ym mis Ionawr 1295 cipiodd y Cymry ei holl fagiau a’i gyflenwadau ger Bangor a’i gau yn ei gastell ei hun yng Nghonwy, lle, medd Morris, y bu’n rhaid i ddŵr wedi’i gymysgu â mêl wneud y tro yn lle gwin.[[cite:g19-morris-1294,cw-morris-1295]] Dim ond yn y gwanwyn y gallai’r brenin droi tua’r gorllewin.[[cite:cw-morris-1295]]",
        "## Castell wrth y porthladd",
        "Ar 15 Ebrill 1295 croesodd byddin Edward i Fôn a gosod ei phencadlys yn Llan-faes. Gorchmynnodd y brenin ar unwaith godi castell yn ei hymyl, gyda William de Felton yn gwnstabl a Henry de Lathom gyda llynges fechan o longau i warchod y culfor. Gorfododd 600 o wŷr Môn i ymuno â’i fyddin, ac ar 6 Mai gadawodd yr ynys, a’i waith yno wedi dechrau.[[cite:bm-morris-1295]]",
        "Y lle a ddewiswyd oedd cors isel ar y lan filltir o’r dref Gymreig, a alwai’r Normaniaid yn beau mareys, y gors hardd. Cofnoda Lewis i Edward roi tiroedd eraill o werth cyfartal neu fwy i berchnogion y tir, ac mae Pennant yn enwi tri ohonynt: Einion ap Maredudd, Gruffudd ab Ieuan ac Einion ap Tegerin.[[cite:bm-lewis-beaumaris,bm-pennant-castle]]",
        "Meistr James o St George a ofalai am y gwaith. Drwy aeaf 1295 costiai £250 yr wythnos, gyda 400 o seiri maen, 1,000 o weithwyr eraill, 200 o gertwyr a deg ar hugain o ofaint a seiri coed, a deg ar hugain o gychod yn cludo cerrig. Rhybuddiodd ei adeiladwyr y trysorydd mai ‘Cymry yw Cymry’, teyrnged blaen i gymaint yr ofnid pobl Gwynedd o hyd.[[cite:cw-morris-1295]]",
        "## Clirio Llan-faes",
        "Roedd ar gastell angen tref, ac roedd ar y dref newydd angen masnach. Llan-faes, filltir i ffwrdd, oedd â’r fasnach. Cofnoda Ymddiriedolaeth Archaeolegol Gwynedd fod y dref Gymreig wedi’i difrodi yng ngwrthryfel Madog, ac i Edward symud ei bwrdeisiaid, yn groes i’w hewyllys, i Rosyr, er mwyn i’w Fiwmares newydd gael ei masnach.[[cite:g05-gat-llanfaes]]",
        "Mae Cadw yn adrodd yr un hanes o ochr y castell: o 1295 ymlaen tynnodd milwyr y brenin Lan-faes i lawr, ac ailgartrefwyd llawer o’i phobl yn Niwbwrch.[[cite:g23-cadw-more-beaumaris]] Mae cofnod y Comisiwn Brenhinol am Niwbwrch yn eu galw’n bobl a drowyd allan o Lan-faes gan Edward i godi Castell Biwmares.[[cite:g16-coflein-newborough]]",
        "Symudwyd hyd yn oed y teuluoedd Cymreig yn ymyl y castell. Cofnoda Pennant i Henllys, ger y dref, cartref disgynyddion Gwerydd ap Rhys Goch, un o Bymtheg Llwyth Gwynedd, gael ei roi i’r fwrdeistref newydd, ac anfonwyd y teulu i Fodelwyddan yn Sir y Fflint.[[cite:bm-pennant-castle]]",
        "Y brodordy yn unig a arhosodd lle’r oedd. Arhosodd bedd Siwan a’r brodyr a weddïai drosto ar lan Llan-faes, y tu allan i furiau’r dref Seisnig newydd.[[cite:g05-gat-llanfaes]] Eto roedd y brodyr hwythau wedi dioddef yn y rhyfel. Cofnoda Pennant i’w heglwys a’u tŷ gael eu dinistrio a’u tiroedd eu difrodi yng ngwrthryfel Madog, ac i Edward II yn ddiweddarach eu rhyddhau rhag eu trethi er mwyn i’r tŷ gael adfer.[[cite:bm-pennant-llanfaes]]",
        "## Y fwrdeistref Seisnig",
        "Cafodd Biwmares ei siarter frenhinol gyntaf yn 1296. Erbyn 1305 roedd ganddi 132 o fwrdeisiaethau, y lleiniau y codai bwrdeisiaid eu tai arnynt, a hi oedd y fwrdeistref fwyaf yng ngogledd Cymru.[[cite:g23-cadw-more-beaumaris]] Rhestra Lewis yr hyn a roddodd y siarter i’w bwrdeisiaid: dau feili a etholid bob Gŵyl Fihangel, carchar rhydd, urdd fasnach, a rhyddid rhag toll a threth drwy holl diroedd y brenin.[[cite:bm-lewis-beaumaris]]",
        "Y breintiau hynny oedd diben y symud. Dim ond os câi fasnach yr ardal y gallai bwrdeistref o ymsefydlwyr Seisnig ffynnu, a thra safai Llan-faes, gyda’r porthladd Cymreig yr arhosai’r fasnach honno.[[cite:g05-gat-llanfaes,g23-cadw-more-beaumaris]]",
        "## Y fwrdeistref newydd yn Rhosyr",
        "Nid i le dieithr yr aeth pobl Llan-faes. Aethant i faerdref arall i’w tywysogion eu hunain, gyda’i llys ei hun a’i heglwys ei hun, yng nghanol cwmwd Menai.[[cite:g25-coflein-caellys,g25-cadw-sam-llysrhosyr]] Mae’r Comisiwn Brenhinol yn dyddio sefydlu’r fwrdeistref newydd i 1294, a’i siarter i 1303.[[cite:g16-coflein-newborough]]",
        "Cofnoda Pennant i Edward I wneud y dref yn gorfforaeth a rhoi iddi urdd fasnach a breintiau eraill, yr un math o ryddid ag a roddasai i Fiwmares. Cadarnhawyd hwy gan y senedd ym mlwyddyn gyntaf Edward III, ac o’r adeg honno, medd ef, galwyd y lle yn Niwbwrch.[[cite:bm-pennant-newborough]] Ychwanega Lewis i’r urdd gael ei chadarnhau gan lawer o siarteri diweddarach.[[cite:t3d-lewis-newborough]]",
        "Mae cangell a rhan ddwyreiniol corff eglwys Sant Pedr yn Niwbwrch yn perthyn yn ôl pob tebyg i ddechrau’r 1300au, y blynyddoedd y cyrhaeddodd y bwrdeisiaid newydd, ac mae’r eglwys yn cadw bedyddfaen o’r 1100au a phâr o feddfeini o’r 1300au.[[cite:g25-lb-stpeter-newborough]]",
        "!! newb",
        "## Bywyd yn y dref newydd",
        "Tyfodd y dref. Canfu Pennant o’r hen arolygon fod gan Niwbwrch, yn ddiweddarach yn nheyrnasiad Edward III, dri thŷ a deg a phedwar ugain, tair gardd ar ddeg, un berllan, deuddeg crofft a thrigain o leiniau bychain wedi’u cau at ddefnydd y tai. Cadwai’r goron stiward i’r ardal ar ddeg punt y flwyddyn.[[cite:bm-pennant-newborough]]",
        "Safai llys y tywysogion o hyd yn ymyl y dref. Dengys ymchwiliad yn 1329 i denantiaid Menai gael gorchymyn i atgyweirio’r plas a’r capel brenhinol, a’u bod hwythau’n dadlau mai ychydig neu ddim lles a fyddai’r gwaith i’r brenin, a gofynnwyd iddo gymryd tâl blynyddol yn lle hynny.[[cite:bm-pennant-newborough]]",
        "Archaeoleg sy’n adrodd diwedd yr hanes. Yn y cloddio o 1993 ymlaen yng Nghae Llys cafwyd neuadd 11 metr wrth 17 o fewn clostir â muriau cerrig tua 85 metr wrth 65. Mae ei chrochenwaith a’i darnau arian yn dyddio’n bennaf o tua 1247 i 1314, ac aeth y llys allan o ddefnydd yn gynnar yn y bedwaredd ganrif ar ddeg.[[cite:g25-coflein-caellys]] Tua 1330 claddwyd ef gan storm dywod fawr, a chadwodd y tywod ei furiau’n ddiogel am fwy na chwe chan mlynedd.[[cite:g25-bbc-llysrhosyr,g25-cadw-sam-llysrhosyr]]",
        "## Tref sirol Môn",
        "Nid arhosodd Niwbwrch yng nghysgod Biwmares. Cofnoda Lewis mai hi oedd prif dref yr ynys adeg y goncwest, ac i’r brawdlysoedd symud yno o Fiwmares dan Harri VII, fel mai hi oedd tref sirol Môn am bedair blynedd a deugain.[[cite:t3d-lewis-newborough]]",
        "O 1535 anfonai aelod i’r senedd. Mae Pennant yn enwi dau ohonynt: Richard ap Rhydderch ap Myfyrion, yn nhrydedd flwyddyn Harri VIII, a John ap Robert Llwyd, ym mlwyddyn gyntaf Edward VI, ac wedi hynny aeth y sedd i Fiwmares.[[cite:bm-pennant-newborough,t3d-lewis-newborough]] Parhaodd y gorfforaeth o faer, cofiadur a dau feili hyd 1814, a chynhelid ffeiriau yn y dref ar bum diwrnod o’r flwyddyn.[[cite:t3d-lewis-newborough]]",
        "Gerllaw, ar Ynys Llanddwyn, safai eglwys Dwynwen, nawddsant cariadon Cymru. Yn amser Harri Tudur ymunodd ei rheithor, Richard Cyffin, Deon Bangor yn ddiweddarach, â Syr Rhys ap Thomas ac arweinwyr Cymreig eraill yn y cynllun i ddod â Harri i’r orsedd, gan anfon gair ato yn Llydaw gyda chychod pysgota’r arfordir hwn.[[cite:t3d-lewis-newborough,g44-coflein-llanddwyn]]",
        "## Moresg a’r tywod",
        "Gwnâi pobl Niwbwrch eu bywoliaeth o’r glannau. Gwelodd Pennant hwy’n gwneud matiau a rhaffau o’r hesg môr, y moresg, ac ychwanega Lewis rwydi a rhaffau o frwyn y gors, gydag ychydig o bysgota.[[cite:bm-pennant-newborough,g25-lewis-newborough]]",
        "Roedd y moresg hefyd yn dal y twyni at ei gilydd. Cofnoda Pennant i’r Frenhines Elisabeth wahardd ei ddiwreiddio, i arbed pobl a drigai ar lannau tywodlyd rhag i stormydd gladdu eu plwyfi. Mae’r Comisiwn Brenhinol yn cyfrif Cwningar Niwbwrch ymhlith yr ardaloedd mwyaf o dwyni tywod ym Mhrydain.[[cite:bm-pennant-newborough,g73-coflein-newborough]]",
        "Pan gymerodd deddf cau tiroedd gomin y bobl, lle porai ceffylau, gwartheg a defaid a lle torrid mawn wrth y miloedd o lwythi, bu’n rhaid i’r teuluoedd brynu’r brwyn a gasglent gynt am ddim.[[cite:t3d-lewis-newborough]] Cadwodd Niwbwrch ei hysbryd: rhoddodd Syr John Prichard-Jones, a aned yno, sefydliad â thŵr cloc i’r pentref, a orffennwyd yn 1905.[[cite:g73-coflein-newborough]]",
        "## Y ddau le heddiw",
        "Ychydig sydd ar ôl o Lan-faes. Caewyd y brodordy yn 1538, a’r flwyddyn wedyn tynnwyd ei adeiladau i lawr a chludwyd llwythi cychod o’i gerrig ymaith, i adeiladu ym Miwmares yn ôl pob tebyg. Roedd ei eglwys, a ddefnyddid yn ysgubor, yn sefyll o hyd yn 1855 ond wedi diflannu un mlynedd ar ddeg yn ddiweddarach, a chafodd cloddio yn 1991 hyd i gyrsiau isaf mur clostir y brodordy.[[cite:g05-gat-llanfaes]]",
        "Achubwyd arch garreg Siwan, wedi blynyddoedd yn gafn dŵr, ac mae’n gorwedd heddiw yng nghyntedd eglwys Biwmares, yng ngolwg y castell a roes ddiwedd ar ei maerdref.[[cite:bm-pennant-llanfaes,g05-gat-llanfaes]]",
        "Yn Niwbwrch mae llys y tywysogion wedi dod yn ôl i’r golau. Darganfuwyd Llys Rhosyr yn 1992 a’i gloddio gan Ymddiriedolaeth Archaeolegol Gwynedd, a dyma’r unig lys i dywysogion Cymru yng Nghymru â’i olion yn agored i’r cyhoedd. Prynodd Cadw y safle, ac mae dau o’i adeiladau wedi’u codi eto yn Sain Ffagan fel Llys Llywelyn.[[cite:g25-bbc-llysrhosyr,g25-cadw-sam-llysrhosyr]]",
        "Felly gosodwyd pobl Llan-faes, a symudwyd i wneud lle i gastell brenin, i lawr yn ymyl llys eu tywysogion eu hunain, a daeth y dref a wnaethant yno, am gyfnod, yn brif dref Môn.[[cite:g16-coflein-newborough,t3d-lewis-newborough]]",
        "## Rhagor am yr hanes hwn",
        "-> place-beaumaris.html | Castell Biwmares a Llan-faes",
        "-> llys-rhosyr.html | Llys Rhosyr, llys Menai",
        "-> person-siwan.html | Siwan, Arglwyddes Cymru",
        "-> person-madog-ap-llywelyn.html | Madog ap Llywelyn a gwrthryfel 1294",
        "-> person-james-of-st-george.html | Meistr James o St George",
        "-> town-beaumaris.html | Tref Biwmares",
    ],
)
