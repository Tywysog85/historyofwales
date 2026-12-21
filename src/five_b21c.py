"""Five-minute top-ups, batch b21c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


# ================================================================ places/llechwedd
ADD["place:llechwedd"] = dict(
    en=[
        "## Ffestiniog When Llechwedd Began",
        "Beneath the trampolines and the zip lines lies a much older story, and it begins in the years when Llechwedd was "
        "new. Samuel Lewis, whose Topographical Dictionary of Wales came out in 1849, the very year Greaves came so close "
        "to ruin, found five slate quarries at work in the parish of Ffestiniog. They gave work to about 1,050 men and "
        "boys, and he judged their slate equal to any in Wales.[[cite:g23-lewis-ffestiniog]]",
        "He told how the rock was split with wedges, levers and gunpowder. The blasters worked on ledges over great "
        "precipices with a rope round the waist, and the men who split and dressed the slates sorted them by size into "
        "queens, princesses, duchesses, countesses, ladies and doubles. A tramway of about thirteen miles carried the "
        "finished slate down to Port Madoc.[[cite:g23-lewis-ffestiniog]]",
        "Blaenau was a young place then. The Welsh Slate Company had opened its quarry at Blaenau Ffestiniog only in "
        "1818, yet by 1881 the parish of Ffestiniog had more than 11,000 people.[[cite:g13-mw-slatetimeline]]",
        "## Sixty Miles Under the Mountain",
        "What made Llechwedd and its neighbours different was that their slate lay deep. The slate of Ffestiniog was "
        "mostly worked underground, and in time the miners cut more than 62 miles of levels and tunnels into the "
        "mountains around the town.[[cite:g76-llechi-ffestiniog]]",
        "Those tunnels needed power. In 1890 hydro-electricity was first used at Llechwedd, and the Pant yr Afon power "
        "station that later drove its machines, opened in 1904, was one of the first of its kind. Its original "
        "machinery is still in place, and its power is now sold to the National Grid.[[cite:g13-mw-slatetimeline,g76-llechi-ffestiniog]]",
        "Visitors who go down into the caverns today see only a small part of that hidden world, but it is the same "
        "world, worked by the same company that John Whitehead Greaves founded in 1846.[[cite:g76-dp-llechhydro,fin2-pcw-llechwedd]]",
        "## Roofs Across the World",
        "The slate that came out of those tunnels travelled far. By the 1890s the slate industry of Wales employed about "
        "17,000 workers and made nearly 500,000 tonnes of slate a year. As early as 1830 half the buildings of New York "
        "had roofs of Welsh slate, and it was used on Westminster Hall in London, the Royal Exhibition Building in "
        "Melbourne and the City Hall of Copenhagen.[[cite:tx-slt-museum]]",
        "By the late nineteenth century the north-west of Wales made about a third of all the roofing slate in the "
        "world. Its skills went abroad too, carried by skilled Welsh quarrymen to the new slate industries of the United "
        "States, continental Europe and Ireland.[[cite:pd-unesco]]",
        "## The City of Slates, a World Heritage Site",
        "In July 2021 that work was honoured when UNESCO inscribed the Slate Landscape of Northwest Wales as a World "
        "Heritage Site, the fourth in Wales.[[cite:tx-slt-museum]] One of its six parts is Ffestiniog itself: its slate "
        "mines and quarries, the ‘city of slates’, and the railway to Porthmadog.[[cite:g76-llechi-ffestiniog,tx-slt-gwynedd]]",
        "The railway that carried Llechwedd’s slate has a proud story of its own. The Ffestiniog Railway, authorised by "
        "Act of Parliament in 1832, is the oldest independent railway company in the world. It closed to all traffic in "
        "1946, but enthusiasts began to reopen it in stages from the early 1950s, and in 1982 its trains reached Blaenau "
        "Ffestiniog once more.[[cite:g23-coflein-ffrly]]",
        "So the slate city keeps both a working mine and a living memory. Blue-grey slate still comes out of Llechwedd, "
        "as it has since the loyal men of 1849 found the Old Merioneth Vein, and the little trains still run down the "
        "valley to the sea at Porthmadog.[[cite:fin2-pcw-llechwedd,g76-dp-llechhydro,g23-coflein-ffrly]]",
    ],
    cy=[
        "## Ffestiniog pan ddechreuodd Llechwedd",
        "Dan y trampolinau a’r gwifrau gwib mae stori lawer hŷn, ac mae’n dechrau yn y blynyddoedd pan oedd Llechwedd yn "
        "newydd. Cafodd Samuel Lewis, y daeth ei Topographical Dictionary of Wales allan yn 1849, yr union flwyddyn y bu "
        "Greaves mor agos at fethu, bum chwarel lechi yn gweithio ym mhlwyf Ffestiniog. Roedd tua 1,050 o ddynion a "
        "bechgyn yn gweithio ynddynt, a barnai fod eu llechi cystal ag unrhyw rai yng Nghymru.[[cite:g23-lewis-ffestiniog]]",
        "Disgrifiodd sut y hollti’r graig â lletemau, trosolion a phowdr. Gweithiai’r saethwyr ar silffoedd uwch "
        "dibynnau mawr â rhaff am eu canol, a’r dynion a holltai ac a naddai’r llechi yn eu didoli yn ôl eu maint yn "
        "queens, princesses, duchesses, countesses, ladies a doubles. Cariai tramffordd o tua thair milltir ar ddeg y "
        "llechi gorffenedig i lawr i Borthmadog.[[cite:g23-lewis-ffestiniog]]",
        "Lle ifanc oedd Blaenau bryd hynny. Dim ond yn 1818 yr agorodd y Welsh Slate Company ei chwarel ym Mlaenau "
        "Ffestiniog, ac eto erbyn 1881 roedd dros 11,000 o bobl ym mhlwyf Ffestiniog.[[cite:g13-mw-slatetimeline]]",
        "## Trigain milltir dan y mynydd",
        "Yr hyn a wnâi Llechwedd a’i chymdogion yn wahanol oedd bod eu llechi yn gorwedd yn ddwfn. Dan ddaear y "
        "gweithid llechi Ffestiniog gan amlaf, a thros amser torrodd y mwynwyr fwy na 62 milltir o lefelau a thwneli i’r "
        "mynyddoedd o gwmpas y dref.[[cite:g76-llechi-ffestiniog]]",
        "Roedd angen pŵer ar y twneli hynny. Yn 1890 y defnyddiwyd trydan dŵr gyntaf yn Llechwedd, ac roedd gorsaf bŵer "
        "Pant yr Afon a yrrai ei pheiriannau yn ddiweddarach, a agorwyd yn 1904, ymhlith y cyntaf o’i bath. Mae ei "
        "pheiriannau gwreiddiol yno o hyd, a gwerthir ei phŵer bellach i’r Grid Cenedlaethol.[[cite:g13-mw-slatetimeline,g76-llechi-ffestiniog]]",
        "Dim ond rhan fach o’r byd cudd hwnnw a wêl ymwelwyr sy’n mynd i lawr i’r ceudyllau heddiw, ond yr un byd ydyw, "
        "a weithir gan yr un cwmni ag a sefydlodd John Whitehead Greaves yn 1846.[[cite:g76-dp-llechhydro,fin2-pcw-llechwedd]]",
        "## Toeau ar draws y byd",
        "Teithiodd y llechi a ddaeth o’r twneli hynny ymhell. Erbyn y 1890au roedd diwydiant llechi Cymru yn cyflogi tua "
        "17,000 o weithwyr ac yn cynhyrchu bron 500,000 tunnell o lechi’r flwyddyn. Mor gynnar ag 1830 roedd gan hanner "
        "adeiladau Efrog Newydd doeau o lechi Cymru, ac fe’u defnyddiwyd ar Neuadd San Steffan yn Llundain, Adeilad "
        "Arddangos Brenhinol Melbourne a Neuadd y Ddinas yn Copenhagen.[[cite:tx-slt-museum]]",
        "Erbyn diwedd y bedwaredd ganrif ar bymtheg roedd gogledd-orllewin Cymru yn cynhyrchu tua thraean o holl lechi "
        "toi’r byd. Aeth ei sgiliau dramor hefyd, yn nwylo chwarelwyr medrus o Gymru a aeth at ddiwydiannau llechi "
        "newydd yr Unol Daleithiau, cyfandir Ewrop ac Iwerddon.[[cite:pd-unesco]]",
        "## Dinas y llechi, safle treftadaeth y byd",
        "Ym mis Gorffennaf 2021 anrhydeddwyd y gwaith hwnnw pan restrodd UNESCO Dirwedd Llechi Gogledd-orllewin Cymru yn "
        "Safle Treftadaeth y Byd, y pedwerydd yng Nghymru.[[cite:tx-slt-museum]] Un o’i chwe rhan yw Ffestiniog ei hun: "
        "ei chloddfeydd a’i chwareli llechi, ‘dinas y llechi’, a’r rheilffordd i Borthmadog.[[cite:g76-llechi-ffestiniog,tx-slt-gwynedd]]",
        "Mae gan y rheilffordd a gariai lechi Llechwedd stori falch ei hun. Rheilffordd Ffestiniog, a awdurdodwyd gan "
        "Ddeddf Seneddol yn 1832, yw’r cwmni rheilffordd annibynnol hynaf yn y byd. Caeodd i bob traffig yn 1946, ond "
        "dechreuodd selogion ei hailagor fesul cam o ddechrau’r 1950au, ac yn 1982 cyrhaeddodd ei threnau Flaenau "
        "Ffestiniog unwaith eto.[[cite:g23-coflein-ffrly]]",
        "Felly mae dinas y llechi yn cadw cloddfa sy’n dal i weithio a chof byw. Daw llechi glaslwyd o Lechwedd o hyd, "
        "fel y daethant byth ers i ddynion ffyddlon 1849 ddod o hyd i’r Old Merioneth Vein, ac mae’r trenau bach yn dal "
        "i redeg i lawr y dyffryn at y môr ym Mhorthmadog.[[cite:fin2-pcw-llechwedd,g76-dp-llechhydro,g23-coflein-ffrly]]",
    ],
)


# ================================================================ events/bryn-cader-faner
_c("f21c-inv-mer", ("RCAHMW Inventory, Merioneth", "Rhestr CBHC, Meirionnydd"),
   "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VI: County of Merioneth, parish of Llandecwyn, nos. 210–213 (pp. 78–81)",
   ("Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire, HMSO, 1921; Internet Archive",
    "Comisiwn Brenhinol Henebion Cymru a Mynwy, HMSO, 1921; Internet Archive"),
   ("Llandecwyn has so many cairns that they are hard to group; the main group of cairns and hut circles is on the "
    "moorland of Cors Dwyfil, and none bears a name of its own. (i) At Bryn cader faner a rifled stone mound with traces "
    "of its burial chamber, about 8 feet by 5; one end stone, 2 feet high and pointed at the top like the gable of a "
    "house, is in its original place; side stones 5 feet and 4 feet 6 inches long, both disturbed; the mound about 28 "
    "feet across and 5 to 6 feet high at the centre; on its edge upright slabs averaging 3 feet high, 2 feet 6 inches "
    "apart, ring the cairn: ‘This circle of stones is in perfect preservation.’ (ii) About 200 yards south-west, and 10 "
    "yards south of the trackway leading northward to Bryn cader faner, an opened stone barrow; more ruined cairns "
    "nearby. (v) On an old track towards Llyn Eiddew bach a small round enclosure with an earth bank. (viii) A cairn "
    "about 5 feet high, ‘a true carnedd’, with no sign of disturbance; (ix) near it a rifled carnedd whose cist, 4 feet "
    "by 1 foot 9 inches, has been cleared out. No. 212: hut circles often go with the cairns, ‘so close … as to suggest a "
    "connexion between the homes of the dead and of the living’; at Cae Niog ucha, near Maes y caerau, a great "
    "earthwork of three circles, the outer 132 feet across and carefully built of long stones, with at least three huts "
    "inside, not hitherto noticed by antiquaries (visited 17 August 1914); groups on Cors Dwyfil and other farms. No. "
    "213: the parish church of St Tecwyn, almost entirely rebuilt on its old site in 1879; the churchyard circular "
    "except on the south.",
    "Mae cymaint o garneddau yn Llandecwyn fel eu bod yn anodd eu dosbarthu; mae’r prif grŵp o garneddau a chytiau "
    "crynion ar weundir Cors Dwyfil, a dim un ag enw ei hun. (i) Ym Mryn cader faner twmpath cerrig wedi’i ysbeilio, "
    "ag olion ei siambr gladdu, tua 8 troedfedd wrth 5; mae un garreg ben, 2 droedfedd o uchder a phig fel talcen tŷ, "
    "yn ei lle gwreiddiol; cerrig ochr 5 troedfedd a 4 troedfedd 6 modfedd, wedi’u symud; y twmpath tua 28 troedfedd "
    "ar draws a 5 i 6 troedfedd o uchder yn y canol; ar ei ymyl slabiau unionsyth tua 3 troedfedd o uchder, 2 "
    "droedfedd 6 modfedd ar wahân: ‘This circle of stones is in perfect preservation.’ (ii) Tua 200 llath i’r de-orllewin, "
    "a 10 llath i’r de o’r llwybr sy’n arwain tua’r gogledd i Fryn cader faner, crug cerrig wedi’i agor; rhagor o "
    "garneddau adfeiliedig gerllaw. (v) Ar hen lwybr tua Llyn Eiddew Bach lloc crwn bach â chlawdd pridd. (viii) "
    "Carnedd tua 5 troedfedd o uchder, ‘a true carnedd’, heb ei chyffwrdd; (ix) gerllaw carnedd wedi’i hysbeilio a’i "
    "chist, 4 troedfedd wrth 1 troedfedd 9 modfedd, wedi’i gwagio. Rhif 212: mae cytiau crynion yn aml gyda’r "
    "carneddau, mor agos nes awgrymu cysylltiad rhwng cartrefi’r meirw a’r byw; yng Nghae Niog Ucha, ger Maes-y-caerau, "
    "gwrthglawdd mawr o dri chylch, y cylch allanol 132 troedfedd ar draws ac wedi’i adeiladu’n ofalus o gerrig hirion, "
    "ag o leiaf dri chwt ynddo, heb ei sylwi gan hynafiaethwyr o’r blaen (ymwelwyd 17 Awst 1914); grwpiau ar Gors "
    "Dwyfil a ffermydd eraill. Rhif 213: eglwys blwyf Sant Tecwyn, wedi’i hailgodi bron yn llwyr ar ei hen safle yn "
    "1879; y fynwent yn grwn ond ar yr ochr ddeheuol."),
   "https://archive.org/details/inventoryofanci06roya")

ADD["event:Bryn Cader Faner"] = dict(
    en=[
        "## What the Commissioners Saw in 1914",
        "The road from the sea brought another kind of traveller in the summer of 1914. Officers of the Royal Commission "
        "on Ancient Monuments walked the moors of Llandecwyn that August, and their Inventory of Merioneth, printed in "
        "1921, gives the fullest early account of the crown on the hill.[[cite:f21c-inv-mer]]",
        "They found the mound rifled, but traces of the burial chamber were still there. It seemed to have measured "
        "about 8 feet by 5. One end stone, 2 feet high and pointed at the top like the gable of a house, still stood in "
        "its first place, and two side stones lay disturbed beside it. The mound was about 28 feet across and between 5 "
        "and 6 feet high at the centre.[[cite:f21c-inv-mer]]",
        "Round its edge stood the upright slabs, about 3 feet high on average and some 2 feet 6 inches apart. The "
        "Commission’s verdict was short and proud: ‘This circle of stones is in perfect preservation.’ That was a "
        "quarter of a century before the damage of 1939, and the words show how the crown looked when it was still "
        "whole.[[cite:f21c-inv-mer]]",
        "## Cairns Along the Track",
        "Bryn Cader Faner does not stand alone. The Commission found Llandecwyn so full of cairns that it could hardly "
        "sort them into groups, and noted that none of them had a name of its own.[[cite:f21c-inv-mer]]",
        "About 200 yards south-west of the crown, and only 10 yards south of the trackway leading northward to it, lay "
        "another stone barrow that had been opened, with more ruined cairns close by. On an old track towards Llyn "
        "Eiddew Bach stood a small round enclosure with a bank of earth. Further on was a cairn about 5 feet high, ‘a "
        "true carnedd’, with no sign that anyone had ever dug into it, and near it another whose stone cist, 4 feet long, "
        "had been emptied.[[cite:f21c-inv-mer]]",
        "So the old road over the Rhinogydd was lined with the graves of the dead, and Bryn Cader Faner was the finest of "
        "them, set where every traveller would see it.[[cite:f21c-inv-mer]]",
        "## The Homes of the Living",
        "The people who raised these cairns also lived on these hills. On the open moor of Cors Dwyfil and on the farms "
        "around it the Commission found the round walls of huts, singly and in groups, and it noticed that they often "
        "stood so close to the cairns ‘as to suggest a connexion between the homes of the dead and of the living’.[[cite:f21c-inv-mer]]",
        "Near the farm of Maes y Caerau, in a field called Cae Niog Ucha, it came upon something no antiquary had noticed "
        "before: three circles one inside another, the outer one 132 feet across and carefully built of long stones, "
        "with the ruins of at least three huts against the innermost wall. It was visited on 17 August 1914, and the "
        "report asked that it be carefully cleared and studied.[[cite:f21c-inv-mer]]",
        "## Llandecwyn",
        "All of this lies in the parish of Llandecwyn, named from its church of St Tecwyn above the estuary of the "
        "Dwyryd. The church was almost entirely rebuilt on its old site in 1879, but its churchyard is still round on "
        "every side but the south.[[cite:f21c-inv-mer]]",
        "Saint and cairn, church and crown of stones, they belong to the same land. Long before St Tecwyn, the people "
        "of Ardudwy honoured their dead on the hilltop, and the crown of Bryn Cader Faner still keeps their memory against "
        "the sky.[[cite:f21c-inv-mer]]",
    ],
    cy=[
        "## Yr hyn a welodd y Comisiynwyr yn 1914",
        "Daeth math arall o deithiwr ar hyd y ffordd o’r môr yn haf 1914. Cerddodd swyddogion y Comisiwn Brenhinol ar "
        "Henebion weundir Llandecwyn y mis Awst hwnnw, ac mae eu Rhestr o Feirionnydd, a argraffwyd yn 1921, yn rhoi’r "
        "hanes cynnar llawnaf o’r goron ar y bryn.[[cite:f21c-inv-mer]]",
        "Cawsant y twmpath wedi’i ysbeilio, ond roedd olion y siambr gladdu yno o hyd. Ymddangosai ei bod tua 8 "
        "troedfedd wrth 5. Safai un garreg ben, 2 droedfedd o uchder a phig fel talcen tŷ, yn ei lle cyntaf o hyd, a "
        "gorweddai dwy garreg ochr wedi’u symud wrth ei hochr. Roedd y twmpath tua 28 troedfedd ar draws a rhwng 5 a 6 "
        "troedfedd o uchder yn y canol.[[cite:f21c-inv-mer]]",
        "O gwmpas ei ymyl safai’r slabiau unionsyth, tua 3 troedfedd o uchder ar gyfartaledd a rhyw 2 droedfedd 6 "
        "modfedd ar wahân. Roedd dyfarniad y Comisiwn yn fyr ac yn falch: ‘This circle of stones is in perfect "
        "preservation.’ Roedd hynny chwarter canrif cyn difrod 1939, ac mae’r geiriau’n dangos sut olwg oedd ar y goron "
        "pan oedd yn gyfan.[[cite:f21c-inv-mer]]",
        "## Carneddau ar hyd y llwybr",
        "Nid ar ei phen ei hun y saif Bryn Cader Faner. Cafodd y Comisiwn Llandecwyn mor llawn o garneddau fel mai prin "
        "y gallai eu rhannu’n grwpiau, a nododd nad oedd gan yr un ohonynt enw ei hun.[[cite:f21c-inv-mer]]",
        "Tua 200 llath i’r de-orllewin o’r goron, a dim ond 10 llath i’r de o’r llwybr sy’n arwain tua’r gogledd ati, "
        "gorweddai crug cerrig arall a agorwyd, gyda rhagor o garneddau adfeiliedig gerllaw. Ar hen lwybr tua Llyn "
        "Eiddew Bach safai lloc crwn bach â chlawdd pridd. Ymhellach roedd carnedd tua 5 troedfedd o uchder, ‘a true "
        "carnedd’, heb unrhyw arwydd i neb erioed gloddio iddi, a gerllaw un arall a’i chist garreg, 4 troedfedd o hyd, "
        "wedi’i gwagio.[[cite:f21c-inv-mer]]",
        "Felly roedd yr hen ffordd dros y Rhinogydd yn frith o feddau’r meirw, a Bryn Cader Faner oedd y gorau ohonynt, "
        "wedi’i gosod lle byddai pob teithiwr yn ei gweld.[[cite:f21c-inv-mer]]",
        "## Cartrefi’r byw",
        "Roedd y bobl a gododd y carneddau hyn hefyd yn byw ar y bryniau hyn. Ar weundir agored Cors Dwyfil ac ar y "
        "ffermydd o’i chwmpas cafodd y Comisiwn waliau crynion cytiau, yn unigol ac yn grwpiau, a sylwodd eu bod yn aml "
        "mor agos at y carneddau nes awgrymu cysylltiad rhwng cartrefi’r meirw a’r byw.[[cite:f21c-inv-mer]]",
        "Ger fferm Maes-y-caerau, mewn cae o’r enw Cae Niog Ucha, daeth ar draws rhywbeth nas sylwodd yr un hynafiaethydd "
        "arno o’r blaen: tri chylch y naill y tu mewn i’r llall, yr allanol 132 troedfedd ar draws ac wedi’i adeiladu’n "
        "ofalus o gerrig hirion, gydag adfeilion o leiaf dri chwt yn erbyn y wal fewnol. Ymwelwyd ag ef ar 17 Awst 1914, "
        "a gofynnodd yr adroddiad am ei glirio a’i astudio’n ofalus.[[cite:f21c-inv-mer]]",
        "## Llandecwyn",
        "Mae hyn i gyd ym mhlwyf Llandecwyn, a enwyd ar ôl ei eglwys i Sant Tecwyn uwchben aber y Ddwyryd. Ailgodwyd yr "
        "eglwys bron yn llwyr ar ei hen safle yn 1879, ond mae ei mynwent yn grwn o hyd ar bob ochr ond y de.[[cite:f21c-inv-mer]]",
        "Sant a charnedd, eglwys a choron o gerrig, maent yn perthyn i’r un tir. Ymhell cyn Sant Tecwyn, roedd pobl "
        "Ardudwy yn anrhydeddu eu meirw ar ben y bryn, ac mae coron Bryn Cader Faner yn dal i gadw eu cof yn erbyn yr "
        "awyr.[[cite:f21c-inv-mer]]",
    ],
)


# ================================================================ people/mynyddog-mwynfawr
_c("f21c-wcd-myn", ("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary"),
   "A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, entries Mynyddog Mwynfawr, Catraeth, Eidyn, Gododdin and Aneirin",
   ("Peter C. Bartrum, National Library of Wales, 1993", "Peter C. Bartrum, Llyfrgell Genedlaethol Cymru, 1993"),
   ("Mynyddog: chief knowledge from Aneirin’s Gododdin; implied lord of Eidyn, made clear by a triad (TYP 31) that calls "
    "him Mynyddog Eidyn; he probably succeeded Clydno Eidyn, and the succession seems to have been regarded as legitimate "
    "since Cynon ap Clydno Eidyn was in his retinue; three hundred young warriors feasted a full year in his hall at Caer "
    "Eidyn, mead their pay; Ifor Williams, comparing stanzas 4 and 95 (‘Through the stratagem of the son of Ysgyrran "
    "their shields would be broken’ and ‘Through Mynyddog’s policy shields had gone rolling’), suggested he was the son of "
    "Ysgyrran. Catraeth: the raiders fought on horseback, fully armed, under three leaders, Cynri, Cynon and Cynrain of "
    "Aeron; besides Gododdin they came from Gwynedd (Cydywal ap Sywno in the van of the men of Gwynedd, Gorthyn Hir ab "
    "Urfai of Rhufoniog), Tudfwlch Hir from Eifionydd, Madog Elfed from Elfed, Llifieu son of Cian from beyond Bannog, "
    "and Cynrein, Cadreith and Cadlew from Aeron. Eidyn: the old Welsh name for Edinburgh, also Din Eidyn; Dineidin in the "
    "Book of Aneirin; the Annals of Ulster record the siege of Etin under 638 (corrected), probably the climax of the "
    "Bernician occupation of the British kingdom of Gododdin. Gododdin: from the Otadini of Ptolemy, from the Firth of "
    "Forth south towards the Wear, including Lothian; part of it, around the head of the Forth, was Manaw Gododdin. "
    "Aneirin: the Book of Aneirin, in Cardiff Public Library, dates from about 1250; its older parts were probably copied "
    "from a lost Old Welsh manuscript of about the ninth century; from the poem Aneirin watched the battle, was "
    "captured, and was freed by Ceneu ap Llywarch; in Gorchan Cynfelyn ‘they ransomed me with pure gold and steel and "
    "silver’; a triad calls him ‘Aneirin Gwawdrydd mechdeyrn beirdd’, Aneirin of flowing verse, prince of bards.",
    "Mynyddog: daw’r prif wybodaeth o Gododdin Aneirin; awgrymir mai ef oedd arglwydd Eidyn, a gwneir hynny’n eglur gan "
    "driawd (TYP 31) sy’n ei alw’n Mynyddog Eidyn; mae’n debyg iddo ddilyn Clydno Eidyn, ac ymddengys i’r olyniaeth gael "
    "ei hystyried yn gyfreithlon gan fod Cynon ap Clydno Eidyn yn ei osgordd; gwleddodd tri chant o ryfelwyr ifanc am "
    "flwyddyn gron yn ei neuadd yng Nghaer Eidyn, a medd oedd eu tâl; awgrymodd Ifor Williams, wrth gymharu penillion 4 a "
    "95, mai mab Ysgyrran ydoedd. Catraeth: ymladdai’r gwŷr ar gefn ceffyl, yn arfog, dan dri arweinydd, Cynri, Cynon a "
    "Chynrain o Aeron; heblaw Gododdin daethant o Wynedd (Cydywal ap Sywno ar flaen gwŷr Gwynedd, Gorthyn Hir ab Urfai o "
    "Rufoniog), Tudfwlch Hir o Eifionydd, Madog Elfed o Elfed, Llifieu fab Cian o’r tu hwnt i Fannog, a Chynrein, Cadreith "
    "a Chadlew o Aeron. Eidyn: hen enw Cymraeg Caeredin, hefyd Din Eidyn; Dineidin yn Llyfr Aneirin; cofnoda Annalau "
    "Ulster warchae Etin dan 638 (wedi’i gywiro), uchafbwynt goresgyniad Brynaich ar deyrnas Frythonig Gododdin, mae’n "
    "debyg. Gododdin: o’r Otadini a enwir gan Ptolemi, o Foryd Forth i’r de tua’r Wear, gan gynnwys Lothian; Manaw "
    "Gododdin oedd y rhan o gwmpas pen y Forth. Aneirin: mae Llyfr Aneirin, yn Llyfrgell Gyhoeddus Caerdydd, o tua 1250; "
    "copïwyd ei rannau hŷn, mae’n debyg, o lawysgrif goll mewn Hen Gymraeg o tua’r nawfed ganrif; o’r gerdd gwelir i "
    "Aneirin wylio’r frwydr, cael ei ddal, a’i ryddhau gan Ceneu ap Llywarch; geilw triawd ef yn ‘Aneirin Gwawdrydd "
    "mechdeyrn beirdd’."),
   "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000")

ADD["person:mynyddog-mwynfawr"] = dict(
    en=[
        "## Heir of Clydno Eidyn",
        "Traprain Law shows how old and rich the land of the Gododdin was, but the poem tells more of the king who "
        "ruled it in the age of Catraeth. Peter Bartrum, in his Welsh Classical Dictionary, gathers what can be known of "
        "Mynyddog himself.[[cite:f21c-wcd-myn]]",
        "The Gododdin implies that he was lord of Eidyn, and the triad that calls him Mynyddog Eidyn makes it clear. He "
        "probably followed Clydno Eidyn as lord there, and Bartrum notes that the succession seems to have been thought "
        "rightful, for Cynon, the son of Clydno Eidyn, rode in Mynyddog’s own war band.[[cite:f21c-wcd-myn]]",
        "Of his family the poem says little. The great scholar Ifor Williams, comparing two verses of the Gododdin, "
        "suggested that Mynyddog was the son of a man named Ysgyrran. One verse praises ‘the stratagem of the son of "
        "Ysgyrran’, and the other, in the same words, ‘Mynyddog’s policy’, by which the shields of the enemy were broken "
        "and sent rolling.[[cite:f21c-wcd-myn]]",
        "## The Men Who Answered His Call",
        "Mynyddog’s summons reached far. The young warriors rode on horseback and fully armed, under three leaders, "
        "Cynri, Cynon and Cynrain of Aeron. They were called the men of Gododdin, the army of Gododdin and the Britons "
        "of Gododdin, but they came from many lands of the Britons.[[cite:f21c-wcd-myn]]",
        "From Gwynedd came Cydywal ap Sywno, who led the men of Gwynedd in the van, and Gorthyn Hir ab Urfai of "
        "Rhufoniog. Tudfwlch Hir came from Eifionydd, Madog Elfed from Elfed, and Llifieu son of Cian from beyond "
        "Bannog, in the land of the Picts. From Aeron, in what is now Ayrshire, came Cynrein, Cadreith and Cadlew.[[cite:f21c-wcd-myn]]",
        "It was a gathering of the whole North and of Wales together, and it was Mynyddog’s hall that held them for their "
        "year of mead.[[cite:f21c-wcd-myn]]",
        "## Din Eidyn",
        "The hall itself stood at Eidyn, the old name of Edinburgh. The Book of Aneirin writes it Eidin, Eidyn and "
        "Dineidin, and the land around it, from the Firth of Forth south towards the Wear, was the country of the "
        "Gododdin, the people the Romans had known as the Otadini. The part of it around the head of the Forth was "
        "called Manaw Gododdin.[[cite:f21c-wcd-myn]]",
        "The hall of Eidyn did not stay in British hands for ever. The Annals of Ulster record the siege of Eidyn under "
        "the year AD 638, and Bartrum judges that this was probably the height of the Bernician conquest of the British "
        "kingdom of Gododdin.[[cite:f21c-wcd-myn]]",
        "## Aneirin, Prince of Bards",
        "That Mynyddog is remembered at all is thanks to Aneirin. The poem says that Aneirin saw the battle, that he "
        "was taken captive, and that he was freed by Ceneu ap Llywarch. In another of his poems, Gorchan Cynfelyn, he "
        "says that they ransomed him with pure gold and steel and silver.[[cite:f21c-wcd-myn]]",
        "The Book of Aneirin, now kept in Cardiff, was written about 1250, and its older parts were probably copied "
        "from a lost manuscript in Old Cymraeg of about the ninth century. A triad gives the poet his title: Aneirin "
        "Gwawdrydd, mechdeyrn beirdd, Aneirin of the flowing verse, prince of bards.[[cite:f21c-wcd-myn]]",
        "Through his verse the feast at Din Eidyn has never ended. Fourteen hundred years later, the name of Mynyddog "
        "the Wealthy is still spoken in Wales whenever the Gododdin is read.[[cite:f21c-wcd-myn]]",
    ],
    cy=[
        "## Etifedd Clydno Eidyn",
        "Mae Traprain Law yn dangos mor hen a chyfoethog oedd gwlad y Gododdin, ond mae’r gerdd yn dweud mwy "
        "am y brenin a’i rheolai yn oes Catraeth. Yn ei Welsh Classical Dictionary mae Peter Bartrum yn casglu’r hyn y "
        "gellir ei wybod am Fynyddog ei hun.[[cite:f21c-wcd-myn]]",
        "Mae’r Gododdin yn awgrymu mai ef oedd arglwydd Eidyn, ac mae’r triawd sy’n ei alw’n Mynyddog Eidyn yn gwneud "
        "hynny’n eglur. Mae’n debyg iddo ddilyn Clydno Eidyn yn arglwydd yno, a noda Bartrum fod yr olyniaeth i’w gweld "
        "yn un gyfiawn, gan fod Cynon, mab Clydno Eidyn, yn marchogaeth yn osgordd Mynyddog ei hun.[[cite:f21c-wcd-myn]]",
        "Ychydig a ddywed y gerdd am ei deulu. Awgrymodd yr ysgolhaig mawr Ifor Williams, wrth gymharu dau bennill o’r "
        "Gododdin, mai mab gŵr o’r enw Ysgyrran oedd Mynyddog. Mae un pennill yn canmol ystryw mab Ysgyrran, a’r llall, "
        "yn yr un geiriau, bolisi Mynyddog, a dorrodd darianau’r gelyn a’u gyrru i rowlio.[[cite:f21c-wcd-myn]]",
        "## Y gwŷr a atebodd ei alwad",
        "Cyrhaeddodd gwŷs Mynyddog ymhell. Marchogai’r rhyfelwyr ifanc yn llawn arfau, dan dri arweinydd, Cynri, Cynon a "
        "Chynrain o Aeron. Fe’u gelwid yn wŷr Gododdin, llu Gododdin a Brythoniaid Gododdin, ond daethant o lawer o "
        "wledydd y Brythoniaid.[[cite:f21c-wcd-myn]]",
        "O Wynedd daeth Cydywal ap Sywno, a arweiniai wŷr Gwynedd ar y blaen, a Gorthyn Hir ab Urfai o Rufoniog. Daeth "
        "Tudfwlch Hir o Eifionydd, Madog Elfed o Elfed, a Llifieu fab Cian o’r tu hwnt i Fannog, yng ngwlad y Pictiaid. O "
        "Aeron, yn swydd Ayr heddiw, daeth Cynrein, Cadreith a Chadlew.[[cite:f21c-wcd-myn]]",
        "Roedd yn gynulliad o’r holl Ogledd ac o Gymru gyda’i gilydd, a neuadd Mynyddog a’u daliodd am eu blwyddyn o "
        "fedd.[[cite:f21c-wcd-myn]]",
        "## Din Eidyn",
        "Safai’r neuadd ei hun yn Eidyn, hen enw Caeredin. Mae Llyfr Aneirin yn ei ysgrifennu’n Eidin, Eidyn a Dineidin, "
        "a’r tir o’i chwmpas, o Foryd Forth i’r de tua’r Wear, oedd gwlad y Gododdin, y bobl a adwaenai’r Rhufeiniaid "
        "fel yr Otadini. Manaw Gododdin oedd enw’r rhan o’i chwmpas ger pen y Forth.[[cite:f21c-wcd-myn]]",
        "Nid arhosodd neuadd Eidyn yn nwylo’r Brythoniaid am byth. Cofnoda Annalau Ulster warchae Eidyn dan y flwyddyn 638 OC, "
        "a barn Bartrum yw mai dyna, mae’n debyg, uchafbwynt goresgyniad Brynaich ar deyrnas Frythonig Gododdin.[[cite:f21c-wcd-myn]]",
        "## Aneirin, mechdeyrn beirdd",
        "Diolch i Aneirin y cofir Mynyddog o gwbl. Dywed y gerdd i Aneirin weld y frwydr, iddo gael ei ddal yn garcharor, "
        "ac iddo gael ei ryddhau gan Ceneu ap Llywarch. Mewn cerdd arall o’i eiddo, Gorchan Cynfelyn, dywed iddynt ei "
        "brynu’n rhydd ag aur pur a dur ac arian.[[cite:f21c-wcd-myn]]",
        "Ysgrifennwyd Llyfr Aneirin, a gedwir heddiw yng Nghaerdydd, tua 1250, a chopïwyd ei rannau hŷn, mae’n debyg, o "
        "lawysgrif goll mewn Hen Gymraeg o tua’r nawfed ganrif. Mae triawd yn rhoi ei deitl i’r bardd: Aneirin "
        "Gwawdrydd, mechdeyrn beirdd.[[cite:f21c-wcd-myn]]",
        "Drwy ei gerddi ni ddaeth y wledd yn Din Eidyn byth i ben. Bedwar can mlynedd ar ddeg yn ddiweddarach, mae enw "
        "Mynyddog Mwynfawr yn dal i gael ei glywed yng Nghymru bob tro y darllenir y Gododdin.[[cite:f21c-wcd-myn]]",
    ],
)


# ================================================================ battles/glasbury
_c("f21c-lloyd2-glas", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, chapter XI, pp. 365–369",
   ("J. E. Lloyd, Longmans, Green, 1911; Internet Archive", "J. E. Lloyd, Longmans, Green, 1911; Internet Archive"),
   ("From Domesday evidence: the whole country to the vale of Maelor, as far as Wat’s Dyke, had been cleared by "
    "Gruffydd of English settlers, who no longer tilled the fields of Prestatyn, Mertyn, Whitford, Broncoed and Hope; at "
    "Bistre he had another residence, to which his vassals of the Alun brought dues of beer, butter and the like; the "
    "fertile Maelor plain was in his hands, formally given him by Edward, perhaps in 1055; most of the hundred of Mersete "
    "round Oswestry likewise; round Chirbury, instead of fifty hides paying taxes, nothing but a great forest; all the "
    "English villages between a line from Brampton Bryan to Willersley and Radnor Forest, Knighton, Radnor, Kington, "
    "Huntington and a score of others, had been abandoned to the Welsh; Archenfield had been so devastated by Gruffydd "
    "and his successor Bleddyn as to be of no value to the crown in 1066; in Gwent he drove out the local dynasty, and "
    "Domesday speaks of Welshmen, among them Abraham, Archdeacon of Gwent, and Berddig, the king’s poet, whose lands King "
    "Gruffydd had granted them free of dues; ‘Thus Gruffydd ruled from sea to sea, king of the four realms of Gwynedd, "
    "Powys, Deheubarth and Morgannwg, and master of many a mile to the east of Offa’s Dyke.’ Ealdred of Worcester, ‘soon "
    "to become Archbishop of York’, helped make the peace of 1056.",
    "O dystiolaeth Domesday: roedd Gruffudd wedi clirio’r holl wlad hyd at ddyffryn Maelor, hyd at Glawdd Wat, o "
    "ymsefydlwyr Seisnig, nad oeddent bellach yn trin caeau Prestatyn, Mertyn, Chwitffordd, Bryncoed a’r Hob; ym Mistre "
    "roedd ganddo lys arall, lle dôi ei ddeiliaid o ardal Alun â’u dyledion o gwrw, menyn a’r cyffelyb; roedd gwastadedd "
    "ffrwythlon Maelor yn ei ddwylo, a roddwyd iddo’n ffurfiol gan Edward, efallai yn 1055; felly hefyd y rhan fwyaf o "
    "gantref Mersete o gwmpas Croesoswallt; o gwmpas Chirbury, yn lle hanner cant o hides yn talu treth, dim ond fforest "
    "fawr; roedd yr holl bentrefi Seisnig rhwng llinell o Brampton Bryan i Willersley a Fforest Clud, Trefyclo, Maesyfed, "
    "Ceintun, Huntington ac ugain arall, wedi’u gadael i’r Cymry; roedd Erging wedi’i difrodi gymaint gan Ruffudd a’i "
    "olynydd Bleddyn fel nad oedd o werth i’r goron yn 1066; yng Ngwent gyrrodd y llinach leol allan, a sonia Domesday am "
    "Gymry, yn eu plith Abraham, Archddiacon Gwent, a Berddig, bardd y brenin, y rhoddodd y Brenin Gruffudd eu tiroedd "
    "iddynt yn rhydd o ddyledion; ‘Felly teyrnasai Gruffudd o fôr i fôr, brenin pedair teyrnas Gwynedd, Powys, Deheubarth "
    "a Morgannwg, ac arglwydd llawer milltir i’r dwyrain o Glawdd Offa.’ Helpodd Ealdred o Gaerwrangon, a ddaeth yn fuan "
    "yn Archesgob Efrog, i wneud heddwch 1056."),
   "https://archive.org/details/historyofwalesfr02lloyuoft/page/366")

_c("f21c-lloyd2-paen", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, chapter XVI, p. 585",
   ("J. E. Lloyd, Longmans, Green, 1911; Internet Archive", "J. E. Lloyd, Longmans, Green, 1911; Internet Archive"),
   ("In Elfael the way was opened by the death of Einion o’r Porth in 1191; William de Breos took possession of the "
    "cantref and built two castles, one in the valley of the Colwyn for Upper Elfael, and another, styled by the Welsh "
    "Castell Paen, or ‘Payn’s Castle’, in the valley of the Machawy for Lower Elfael, known to the English as Castrum "
    "Matildis or Castle Maud; Gwenwynwyn of Powys aspired, the Chronicle of the Princes says, to restore to the Welsh "
    "their ancient and due rights, possessions and boundaries.",
    "Yn Elfael agorwyd y ffordd gan farwolaeth Einion o’r Porth yn 1191; cymerodd William de Breos y cantref a chodi dau "
    "gastell, un yn nyffryn Colwyn i Elfael Uwch Mynydd, a’r llall, a alwai’r Cymry yn Gastell Paen, yn nyffryn Machawy i "
    "Elfael Is Mynydd, a adwaenai’r Saeson fel Castrum Matildis neu Castle Maud; dyheai Gwenwynwyn o Bowys, medd Brut y "
    "Tywysogion, am adfer i’r Cymry eu hen hawliau, eu priodolder a’u terfynau."),
   "https://archive.org/details/historyofwalesfr02lloyuoft/page/585")

_c("f21c-asc-1056", ("Anglo-Saxon Chronicle", "Cronicl yr Eingl-Sacsoniaid"),
   "The Anglo-Saxon Chronicle, vol. II (translation), the year 1056",
   ("The Anglo-Saxon Chronicle, ed. and trans. Benjamin Thorpe, 1861", "The Anglo-Saxon Chronicle, gol. a chyf. Benjamin Thorpe, 1861"),
   ("Under 1056: Bishop Æthelstan died on 10 February, ‘and his body lies at Hereford town’; Leofgar, Earl Harold’s "
    "mass-priest, was appointed; ‘he forsook his chrism and his rood, his ghostly weapons, and took to his spear and to "
    "his sword, after his bishophood, and so went in the force against Griffith, the Welsh king’; he was slain with his "
    "priests and Ælfnoth the shire-reeve, ‘eight nights before Midsummer’; Earl Leofric, Earl Harold and Bishop Ealdred "
    "made peace, Griffith swearing to be to King Edward ‘a faithful and unfailing under-king’; ‘bishop Ealdred succeeded "
    "to the bishopric that Leofgar had before had for eleven weeks and four days’.",
    "Dan 1056: bu farw’r Esgob Æthelstan ar 10 Chwefror, ac mae ei gorff yn gorwedd yn nhref Henffordd; penodwyd Leofgar, "
    "offeiriad offeren yr Iarll Harold; gadawodd ei grism a’i grog, ei arfau ysbrydol, a chymryd ei waywffon a’i gleddyf "
    "wedi iddo ddod yn esgob, ac aeth gyda’r llu yn erbyn Gruffudd, brenin y Cymry; lladdwyd ef gyda’i offeiriaid ac "
    "Ælfnoth y siryf, wyth noson cyn canol haf; gwnaeth yr Iarll Leofric, yr Iarll Harold a’r Esgob Ealdred heddwch, a "
    "Gruffudd yn tyngu i fod i’r Brenin Edward yn is-frenin ffyddlon a di-feth; dilynodd yr Esgob Ealdred yn yr "
    "esgobaeth a fu gan Leofgar am un wythnos ar ddeg a phedwar diwrnod."),
   "https://archive.org/details/anglosaxonchron02thor")

ADD["battle:glasbury"] = dict(
    en=[
        "## A King from Sea to Sea",
        "Gruffudd’s safety after Glasbury rested on more than friendship with Mercia. To see why an English bishop "
        "marched so deep into Wales in 1056, it helps to see how far Gruffudd’s power reached in those years. Lloyd "
        "pieced it together from the great survey of 1086, Domesday Book, which records how the border stood in the "
        "days of King Edward.[[cite:f21c-lloyd2-glas]]",
        "In the north-east Gruffudd had cleared the whole country as far as the vale of Maelor and Wat’s Dyke of its "
        "English settlers, who no longer tilled the fields of Prestatyn, Mertyn, Whitford, Broncoed and Hope. At "
        "Bistre he had a home of his own, to which the men of the Alun valley brought their dues of beer, butter and the "
        "like. The rich plain of Maelor was his, granted to him by Edward himself, perhaps in 1055.[[cite:f21c-lloyd2-glas]]",
        "Further south, round Chirbury, where fifty hides had once paid the English king’s taxes, there was now nothing "
        "but a great forest. Along the Herefordshire border every English village between the Teme and Radnor Forest, "
        "Knighton, Radnor, Kington, Huntington and a score of others, had been given up to the Cymry.[[cite:f21c-lloyd2-glas]]",
        "## Berddig, the King’s Poet",
        "In Gwent, too, Gruffudd was master, and Domesday keeps the names of some of his own people there. It speaks of "
        "Welshmen whose lands King Gruffudd had granted them free of all dues, among them Abraham, the archdeacon of "
        "Gwent, and Berddig, the king’s poet.[[cite:f21c-lloyd2-glas]]",
        "Lloyd summed it up in one proud sentence: ‘Thus Gruffydd ruled from sea to "
        "sea, king of the four realms of Gwynedd, Powys, Deheubarth and Morgannwg, and master of many a mile to the east "
        "of Offa’s Dyke.’[[cite:f21c-lloyd2-glas]] The valley of the Machawy, where the bishop fell, lay well inside "
        "that kingdom.",
        "## The Bishop and the Peacemaker",
        "The English chronicler did not hide his disapproval of the fighting bishop. Leofgar, he wrote, ‘forsook his "
        "chrism and his rood, his ghostly weapons, and took to his spear and to his sword’, and so went against "
        "‘Griffith, the Welsh king’.[[cite:f21c-asc-1056]]",
        "The man who took his place was of another kind. Bishop Ealdred of Worcester, one of the three who made the "
        "peace with Gruffudd, was given the bishopric of Hereford that Leofgar had held for so short a time, and he "
        "became in time Archbishop of York.[[cite:f21c-asc-1056,f21c-lloyd2-glas]] It was a sign of how seriously the "
        "English court took the king of the Cymry that such men were sent to make terms with him.",
        "## The Valley of the Machawy Afterwards",
        "The Machawy valley saw castles in later days. After the death of Einion o’r Porth in 1191, William de Breos "
        "took Elfael and built a castle there for Lower Elfael. The Cymry called it Castell Paen, Payn’s Castle, and "
        "the English called it Castle Maud.[[cite:f21c-lloyd2-paen]]",
        "Soon afterwards Gwenwynwyn of Powys rose to win back the border, and the Chronicle of the Princes says that he "
        "meant ‘to restore to the Welsh their ancient and due rights, possessions, and boundaries’.[[cite:f21c-lloyd2-paen]] "
        "They were the same lands where Gruffudd ap Llywelyn had won his brilliant victory a century and a half before, "
        "and the memory of the king who ruled from sea to sea did not fade.",
    ],
    cy=[
        "## Brenin o fôr i fôr",
        "Roedd diogelwch Gruffudd wedi’r Clas yn dibynnu ar fwy na chyfeillgarwch â Mersia. I weld pam yr aeth esgob "
        "Seisnig mor bell i mewn i Gymru yn 1056, mae’n help gweld pa mor bell yr ymestynnai grym Gruffudd yn y "
        "blynyddoedd hynny. Lluniodd Lloyd y darlun o arolwg mawr 1086, Llyfr Domesday, sy’n cofnodi sut y safai’r ffin "
        "yn nyddiau’r Brenin Edward.[[cite:f21c-lloyd2-glas]]",
        "Yn y gogledd-ddwyrain roedd Gruffudd wedi clirio’r holl wlad hyd at ddyffryn Maelor a Chlawdd Wat o’i "
        "hymsefydlwyr Seisnig, nad oeddent bellach yn trin caeau Prestatyn, Mertyn, Chwitffordd, Bryncoed a’r Hob. Ym "
        "Mistre roedd ganddo lys ei hun, lle dôi gwŷr dyffryn Alun â’u dyledion o gwrw, menyn a’r cyffelyb. Ei eiddo ef "
        "oedd gwastadedd bras Maelor, a roddwyd iddo gan Edward ei hun, efallai yn 1055.[[cite:f21c-lloyd2-glas]]",
        "Ymhellach i’r de, o gwmpas Chirbury, lle bu hanner cant o hides unwaith yn talu trethi’r brenin Seisnig, nid "
        "oedd bellach ddim ond fforest fawr. Ar hyd ffin swydd Henffordd roedd pob pentref Seisnig rhwng Tefeidiad a "
        "Fforest Clud, Trefyclo, Maesyfed, Ceintun, Huntington ac ugain arall, wedi’u rhoi i fyny i’r Cymry.[[cite:f21c-lloyd2-glas]]",
        "## Berddig, bardd y brenin",
        "Yng Ngwent hefyd Gruffudd oedd y meistr, ac mae Domesday yn cadw enwau rhai o’i bobl ei hun yno. Mae’n sôn am "
        "Gymry y rhoddodd y Brenin Gruffudd eu tiroedd iddynt yn rhydd o bob dyled, yn eu plith Abraham, archddiacon "
        "Gwent, a Berddig, bardd y brenin.[[cite:f21c-lloyd2-glas]]",
        "Crynhodd Lloyd y cyfan mewn un frawddeg falch: ‘Felly teyrnasai Gruffudd o fôr i fôr, "
        "brenin pedair teyrnas Gwynedd, Powys, Deheubarth a Morgannwg, ac arglwydd llawer milltir i’r dwyrain o Glawdd "
        "Offa.’[[cite:f21c-lloyd2-glas]] Roedd dyffryn Machawy, lle syrthiodd yr esgob, ymhell y tu mewn i’r deyrnas "
        "honno.",
        "## Yr esgob a’r heddychwr",
        "Ni chuddiodd y croniclydd Seisnig ei anghymeradwyaeth o’r esgob rhyfelgar. Gadawodd Leofgar, meddai, ei grism "
        "a’i grog, ei arfau ysbrydol, a chymryd ei waywffon a’i gleddyf, ac felly mynd yn erbyn ‘Griffith, the Welsh "
        "king’.[[cite:f21c-asc-1056]]",
        "Roedd y gŵr a ddaeth yn ei le o fath arall. Rhoddwyd i’r Esgob Ealdred o Gaerwrangon, un o’r tri a wnaeth yr "
        "heddwch â Gruffudd, esgobaeth Henffordd a fu gan Leofgar am amser mor fyr, a daeth maes o law yn Archesgob "
        "Efrog.[[cite:f21c-asc-1056,f21c-lloyd2-glas]] Roedd yn arwydd o ba mor ddifrifol yr ystyriai llys Lloegr frenin "
        "y Cymry fod gwŷr o’r fath yn cael eu hanfon i wneud telerau ag ef.",
        "## Dyffryn Machawy wedi hynny",
        "Gwelodd dyffryn Machawy gestyll mewn dyddiau diweddarach. Wedi marw Einion o’r Porth yn 1191, cymerodd William de "
        "Breos Elfael a chodi castell yno i Elfael Is Mynydd. Castell Paen y galwai’r Cymry ef, a Castle Maud y Saeson.[[cite:f21c-lloyd2-paen]]",
        "Yn fuan wedyn cododd Gwenwynwyn o Bowys i ennill y ffin yn ôl, a dywed Brut y Tywysogion mai ei fwriad oedd "
        "adfer i’r Cymry eu hen hawliau, eu priodolder a’u terfynau.[[cite:f21c-lloyd2-paen]] Yr un tiroedd oeddent ag "
        "y bu Gruffudd ap Llywelyn yn ennill ei fuddugoliaeth ddisglair ynddynt ganrif a hanner ynghynt, ac ni phylodd "
        "cof y brenin a deyrnasai o fôr i fôr.",
    ],
)


# ================================================================ people/emlyn-williams
ADD["person:emlyn-williams"] = dict(
    en=[
        "## A Welsh Comedy and Two Young Actors",
        "Emlyn’s two books of memoir told of the boy who found his road out of Mostyn, and all his life he kept his eye "
        "open for others like him. The clearest sign of it came in 1944, with his comedy The Druid’s Rest.[[cite:pm-sbak-dwb]]",
        "Richard Burton, the miner’s son from Pont-rhyd-y-fen, had already been spotted by Emlyn Williams, and was cast "
        "in The Druid’s Rest. It was Burton’s first appearance on the stage.[[cite:pm-rbur-dwb]] The same play gave a "
        "first stage part to another boy of the coalfield, Stanley Baker of Ferndale. ‘That gave me "
        "the real taste for the theatrical profession,’ Baker said.[[cite:pm-sbak-dwb]]",
        "Two of the greatest Welsh actors of the century, then, took their first steps on the stage in a play by Emlyn "
        "Williams, and a few years later he wrote Burton’s first film part for him in The Last Days of Dolwyn.[[cite:pm-rbur-dwb]]",
        "It was while making that film that Burton met the young Welsh actress Sybil Williams, whom he married in 1949, "
        "and two years later, at Stratford in the summer of 1951, he excelled as Prince Hal and as King Henry V.[[cite:pm-rbur-dwb]]",
        "## Plays of the War Years and After",
        "His career on the stage had begun with acting as much as writing, and among his early London parts was a role "
        "in The Frightened Lady.[[cite:pm-emwi-nlw]] His pen did not rest after The Corn Is Green. He wrote and produced The Wind of Heaven in 1945 and Accolade in "
        "1951, and he worked on the stage in London, New York and elsewhere.[[cite:pm-emwi-nlw]]",
        "He was also a skilled translator of other men’s plays for the English stage. He adapted Turgenev’s A Month in "
        "the Country in 1957 and Ibsen’s The Master Builder in 1964.[[cite:pm-emwi-nlw]] The New York Public Library, "
        "which keeps his papers, describes him as an actor, director, novelist, essayist and playwright.[[cite:g54-nypl-emwi]]",
        "## Family and Friends",
        "In 1935, the year of Night Must Fall, Emlyn married Molly Carus-Wilson, and they had two sons, Alan and Brook. "
        "Besides Richard Burton, Noël Coward, John Gielgud and Sybil Thorndike, his friends included the great American "
        "actress Lillian Gish.[[cite:pm-emwi-nlw]]",
        "He went on writing into old age. After his two books of memoir, George and Emlyn, he published a novel, "
        "Headlong, in 1980.[[cite:pm-emwi-nlw]]",
        "## Dickens on the World’s Stages",
        "Of all his work, the one-man show as Charles Dickens carried him furthest. He first appeared in the part in "
        "1951 and toured with it from the early 1950s, alone on the stage with the words of Dickens.[[cite:g54-nypl-emwi]] "
        "In 1983 the show was filmed as Emlyn Williams as Charles "
        "Dickens.[[cite:pm-emwi-nlw]]",
        "His friends, his plays and his readings tied the theatres of London and New York together, and his papers are "
        "kept today in the New York Public Library.[[cite:g54-nypl-emwi,pm-emwi-nlw]]",
        "Yet the heart of his story stayed in Flintshire. The boy who spoke only Cymraeg when he first went to school, "
        "and whose teacher saw what he might become, gave the world The Corn Is Green, and in turn opened the stage to "
        "the young Burton and Baker. The road Miss Cooke opened for him, he opened for others.[[cite:pm-emwi-nlw,pm-rbur-dwb,pm-sbak-dwb]]",
    ],
    cy=[
        "## Comedi Gymreig a dau actor ifanc",
        "Adroddai dau lyfr atgofion Emlyn hanes y bachgen a gafodd ei ffordd allan o Fostyn, a thrwy ei oes cadwodd ei "
        "lygad yn agored am eraill tebyg iddo. Daeth yr arwydd eglurach o hynny yn 1944, gyda’i gomedi The Druid’s Rest.[[cite:pm-sbak-dwb]]",
        "Roedd Emlyn Williams eisoes wedi sylwi ar Richard Burton, mab y glöwr o Bont-rhyd-y-fen, a rhoddodd ran iddo yn "
        "The Druid’s Rest. Dyna ymddangosiad cyntaf Burton ar lwyfan.[[cite:pm-rbur-dwb]] Rhoddodd yr un ddrama ran "
        "gyntaf ar lwyfan i fachgen arall o’r maes glo, Stanley Baker o Lynrhedynog. "
        "‘That gave me the real taste for the theatrical profession,’ meddai Baker.[[cite:pm-sbak-dwb]]",
        "Cymerodd dau o actorion Cymreig mwyaf y ganrif, felly, eu camau cyntaf ar y llwyfan mewn drama gan Emlyn "
        "Williams, ac ychydig flynyddoedd yn ddiweddarach ysgrifennodd ran ffilm gyntaf Burton iddo yn The Last Days of "
        "Dolwyn.[[cite:pm-rbur-dwb]]",
        "Wrth wneud y ffilm honno y cyfarfu Burton â’r actores ifanc o Gymru Sybil Williams, a briododd yn 1949, a dwy "
        "flynedd yn ddiweddarach, yn Stratford yn haf 1951, disgleiriodd fel y Tywysog Hal ac fel y Brenin Harri V.[[cite:pm-rbur-dwb]]",
        "## Dramâu blynyddoedd y rhyfel a wedyn",
        "Dechreuodd ei yrfa ar y llwyfan gydag actio gymaint ag ysgrifennu, ac ymhlith ei rannau cynnar yn Llundain roedd "
        "rhan yn The Frightened Lady.[[cite:pm-emwi-nlw]] Ni orffwysodd ei ysgrifbin wedi The Corn Is Green. Ysgrifennodd a chynhyrchodd The Wind of Heaven yn 1945 ac "
        "Accolade yn 1951, a bu’n gweithio ar y llwyfan yn Llundain, Efrog Newydd a mannau eraill.[[cite:pm-emwi-nlw]]",
        "Roedd hefyd yn gyfieithydd medrus o ddramâu eraill i’r llwyfan Saesneg. Addasodd A Month in the Country gan "
        "Turgenev yn 1957 a The Master Builder gan Ibsen yn 1964.[[cite:pm-emwi-nlw]] Mae Llyfrgell Gyhoeddus Efrog "
        "Newydd, sy’n cadw ei bapurau, yn ei ddisgrifio’n actor, cyfarwyddwr, nofelydd, ysgrifwr a dramodydd.[[cite:g54-nypl-emwi]]",
        "## Teulu a chyfeillion",
        "Yn 1935, blwyddyn Night Must Fall, priododd Emlyn â Molly Carus-Wilson, a bu iddynt ddau fab, Alan a Brook. "
        "Heblaw Richard Burton, Noël Coward, John Gielgud a Sybil Thorndike, roedd ei gyfeillion yn cynnwys yr actores "
        "fawr Americanaidd Lillian Gish.[[cite:pm-emwi-nlw]]",
        "Daliodd ati i ysgrifennu i henaint. Wedi ei ddau lyfr atgofion, George ac Emlyn, cyhoeddodd nofel, Headlong, yn "
        "1980.[[cite:pm-emwi-nlw]]",
        "## Dickens ar lwyfannau’r byd",
        "O’i holl waith, y sioe un dyn fel Charles Dickens a’i cariodd bellaf. Ymddangosodd gyntaf yn y rhan yn 1951 a "
        "bu ar daith gyda hi o ddechrau’r 1950au, ar ei ben ei hun ar y llwyfan gyda geiriau Dickens.[[cite:g54-nypl-emwi]] "
        "Yn 1983 ffilmiwyd y sioe fel Emlyn Williams as Charles "
        "Dickens.[[cite:pm-emwi-nlw]]",
        "Clymodd ei gyfeillion, ei ddramâu a’i ddarlleniadau theatrau Llundain ac Efrog Newydd ynghyd, a chedwir ei "
        "bapurau heddiw yn Llyfrgell Gyhoeddus Efrog Newydd.[[cite:g54-nypl-emwi,pm-emwi-nlw]]",
        "Ac eto arhosodd calon ei stori yn sir y Fflint. Rhoddodd y bachgen nad oedd ganddo ond Cymraeg pan aeth i’r "
        "ysgol gyntaf, ac y gwelodd ei athrawes beth y gallai fod, The Corn Is Green i’r byd, ac yn ei dro agorodd y "
        "llwyfan i’r Burton a’r Baker ifanc. Y ffordd a agorodd Miss Cooke iddo ef, fe’i hagorodd i eraill.[[cite:pm-emwi-nlw,pm-rbur-dwb,pm-sbak-dwb]]",
    ],
)


# ================================================================ battles/cymer-castle-burned
_c("f21c-lloyd2-cymer", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 602, 622 (notes), 690, 702, 746–747",
   ("J. E. Lloyd, Longmans, Green, 1911; Internet Archive", "J. E. Lloyd, Longmans, Green, 1911; Internet Archive"),
   ("In 1198 or 1199 Cwm Hir sent out an offshoot to Meirionydd, where land was provided, probably by Maredudd ap Cynan, "
    "at that ‘cymer’ or confluence of the Mawddach and the Wnion where once had stood the castle of Uchtryd ab Edwin; "
    "Meirionydd and Ardudwy were rich in upland grazing coveted by Cistercian industry, and the liberality of Maredudd and "
    "his brother Gruffydd soon established the abbey of Cymer in possession of many a grassy vale between Trawsfynydd and "
    "Machynlleth, ‘where little but the lowing of their herds and the bleating of their flocks broke the august silence "
    "of the mountains’; soon afterwards Ystrad Marchell supplied a convent for northern Powys, and on 28 January 1201 Madog ap "
    "Gruffydd established Cistercian monks at Llyn Egwestl in Iâl, in the valley known from the ancient pillar of King "
    "Elisedd as Glyn y Groes, and so was founded Valle Crucis. ‘Gwyn filius Eduyweyn senescallus noster’ witnesses Llywelyn’s charter to Cymer of 1209; he was "
    "of Eifionydd, and the distain or steward was the chief officer of the royal household; ‘magister Strwyth’, "
    "Llywelyn’s envoy, was also a witness. Llywelyn issued to Cymer and to Aberconwy charters confirming their extensive "
    "lands in Gwynedd (p. 690). In Dafydd ap Llywelyn’s time the abbots of Cymer and Aberconwy, appointed papal "
    "commissioners, summoned Henry III to the border church of Caerwys (p. 702). The Welsh Cistercian abbots, assembled at "
    "Strata Florida, protested to the pope in defence of ‘a most just and pious ruler’, Llywelyn ap Gruffudd, and in 1274 "
    "the abbots of Whitland, Strata Florida, Cwm Hir, Ystrad Marchell, Aberconwy, Cymer and Valle Crucis assured the pope "
    "that he was a prominent and vigorous champion of their order (pp. 746–747).",
    "Yn 1198 neu 1199 anfonodd Cwm Hir gangen i Feirionnydd, lle rhoddwyd tir, gan Faredudd ap Cynan mae’n debyg, wrth y "
    "‘cymer’ lle mae Mawddach a Wnion yn cwrdd, lle safodd castell Uchtryd ab Edwin unwaith; roedd Meirionnydd ac "
    "Ardudwy yn gyfoethog mewn porfeydd mynydd a chwenychai’r Sistersiaid, a buan y rhoddodd haelioni Maredudd a’i frawd "
    "Gruffudd lawer cwm glaswelltog rhwng Trawsfynydd a Machynlleth i abaty Cymer; yn fuan wedyn rhoddodd Ystrad Marchell gwfaint i ogledd Powys, ac ar 28 Ionawr 1201 sefydlodd Madog ap Gruffudd fynaich Sistersaidd yn Llyn Egwestl yn Iâl, yn y cwm a elwid Glyn y Groes ar ôl hen golofn y Brenin Elise, a sefydlwyd Glyn y Groes. Mae ‘Gwyn filius Eduyweyn senescallus "
    "noster’ yn dyst i siarter Llywelyn i Gymer yn 1209; un o Eifionydd ydoedd, a’r distain oedd prif swyddog llys y "
    "brenin; roedd ‘magister Strwyth’, cennad Llywelyn, yn dyst hefyd. Rhoddodd Llywelyn siarteri i Gymer ac Aberconwy yn "
    "cadarnhau eu tiroedd helaeth yng Ngwynedd (t. 690). Yn amser Dafydd ap Llywelyn gwysiodd abadau Cymer ac Aberconwy, "
    "yn gomisiynwyr y pab, Harri III i eglwys Caerwys ar y ffin (t. 702). Protestiodd abadau Sistersaidd Cymru, wedi "
    "ymgynnull yn Ystrad Fflur, wrth y pab o blaid ‘a most just and pious ruler’, Llywelyn ap Gruffudd, ac yn 1274 "
    "sicrhaodd abadau Hendy-gwyn, Ystrad Fflur, Cwm Hir, Ystrad Marchell, Aberconwy, Cymer a Glyn y Groes y pab ei fod yn "
    "amddiffynnwr amlwg ac egnïol i’w hurdd (tt. 746–747)."),
   "https://archive.org/details/historyofwalesfr02lloyuoft/page/602")

ADD["battle:cymer1116"] = dict(
    en=[
        "## The Abbey at the Meeting of Waters",
        "The castle Uchtryd built at Cymer did not last, but the meeting of the waters found a new and longer life. In "
        "1198 or 1199, Lloyd writes, the abbey of Cwm Hir sent out a band of its monks to Meirionnydd, and land was given "
        "them, probably by Maredudd ap Cynan, at the very confluence of the Mawddach and the "
        "Wnion ‘where once had stood the castle of Uchtryd ab Edwin’.[[cite:f21c-lloyd2-cymer]]",
        "So the place where the princes of Powys had burned a castle became the home of the White Monks. Their abbey is "
        "the ruin that visitors see beside the river today, close to the mound where Castell Cymer once stood.[[cite:f21c-lloyd2-cymer]]",
        "Cymer was one of a family of new houses of the White Monks in Wales. Soon afterwards, on 28 January 1201, Madog "
        "ap Gruffudd of northern Powys founded Valle Crucis in Iâl, in the valley called Glyn y Groes from the ancient "
        "pillar of King Elisedd.[[cite:f21c-lloyd2-cymer]]",
        "## Grazing from Trawsfynydd to Machynlleth",
        "Meirionnydd and Ardudwy were rich in the high grazing lands that Cistercian monks prized above all. The "
        "generosity of Maredudd and his brother Gruffudd soon gave the abbey many a grassy valley between Trawsfynydd and "
        "Machynlleth, places, in Lloyd’s words, ‘where little but the lowing of their herds and the bleating of their "
        "flocks broke the august silence of the mountains’.[[cite:f21c-lloyd2-cymer]]",
        "The land that Cadwgan once gave to Uchtryd on condition of loyalty, and that Einion ap Cadwgan won back by the "
        "sword, was now held by monks under the protection of the princes of Gwynedd.[[cite:f21c-lloyd2-cymer]]",
        "## Llywelyn’s Charter of 1209",
        "The greatest of those princes took the abbey into his care. In 1209 Llywelyn ab Iorwerth granted Cymer a "
        "charter, and among its witnesses were his steward, Gwyn ab Ednywain of Eifionydd, the chief officer of the "
        "prince’s household, and Master Strwyth, who carried Llywelyn’s messages to the English court.[[cite:f21c-lloyd2-cymer]]",
        "Later Llywelyn issued charters to Cymer and to Aberconwy confirming the wide lands they held in Gwynedd, and he "
        "kept the friendliest of terms with Strata Florida and Cwm Hir.[[cite:f21c-lloyd2-cymer]]",
        "## Abbots in the Service of Wales",
        "The abbots of Cymer repaid that trust. In the years of Dafydd ap Llywelyn’s war, the abbots of Cymer and "
        "Aberconwy were appointed commissioners by the Pope, and they summoned King Henry III to answer before them at "
        "the border church of Caerwys.[[cite:f21c-lloyd2-cymer]]",
        "A generation later they stood by Llywelyn ap Gruffudd. When his good name was attacked before the Pope, the "
        "Cistercian abbots of Wales met at Strata Florida and defended ‘a most just and pious ruler’, and in 1274 the "
        "abbots of Whitland, Strata Florida, Cwm Hir, Ystrad Marchell, Aberconwy, Cymer and Valle Crucis assured the Pope "
        "that the prince was a vigorous champion of their order.[[cite:f21c-lloyd2-cymer]]",
        "From a castle burned in 1116 to an abbey that spoke for the Prince of Wales, Cymer had travelled a long way, and "
        "the two rivers still meet there as they did when Einion and Gruffudd came over the hills.[[cite:f21c-lloyd2-cymer]]",
    ],
    cy=[
        "## Yr abaty wrth gymer y dyfroedd",
        "Ni pharhaodd y castell a gododd Uchtryd yng Nghymer, ond cafodd cymer y dyfroedd fywyd newydd a hwy. Yn 1198 "
        "neu 1199, medd Lloyd, anfonodd abaty Cwm Hir griw o’i fynaich i Feirionnydd, a rhoddwyd tir iddynt, gan Faredudd "
        "ap Cynan mae’n debyg, wrth union gymer Mawddach a Wnion, lle safodd castell Uchtryd ab "
        "Edwin unwaith.[[cite:f21c-lloyd2-cymer]]",
        "Felly daeth y lle y llosgodd tywysogion Powys gastell ynddo yn gartref i’r Mynaich Gwynion. Eu habaty hwy yw’r "
        "adfail a wêl ymwelwyr wrth yr afon heddiw, yn agos at y twmpath lle safai Castell Cymer gynt.[[cite:f21c-lloyd2-cymer]]",
        "Roedd Cymer yn un o deulu o dai newydd y Mynaich Gwynion yng Nghymru. Yn fuan wedyn, ar 28 Ionawr 1201, sefydlodd "
        "Madog ap Gruffudd o ogledd Powys abaty Glyn y Groes yn Iâl, yn y cwm a enwyd ar ôl hen golofn y Brenin Elise.[[cite:f21c-lloyd2-cymer]]",
        "## Porfeydd o Drawsfynydd i Fachynlleth",
        "Roedd Meirionnydd ac Ardudwy yn gyfoethog yn y porfeydd mynydd a brisiai’r Sistersiaid uwchlaw popeth. Buan y "
        "rhoddodd haelioni Maredudd a’i frawd Gruffudd lawer cwm glaswelltog rhwng Trawsfynydd a Machynlleth i’r abaty, "
        "mannau lle mai prin, yng ngeiriau Lloyd, y torrai dim ond brefu eu gyrroedd a bref eu praidd ar dawelwch urddasol "
        "y mynyddoedd.[[cite:f21c-lloyd2-cymer]]",
        "Roedd y tir a roddodd Cadwgan unwaith i Uchtryd ar amod teyrngarwch, ac a enillodd Einion ap Cadwgan yn ôl â’r "
        "cleddyf, bellach yn nwylo mynaich dan nawdd tywysogion Gwynedd.[[cite:f21c-lloyd2-cymer]]",
        "## Siarter Llywelyn, 1209",
        "Cymerodd y mwyaf o’r tywysogion hynny’r abaty dan ei ofal. Yn 1209 rhoddodd Llywelyn ab Iorwerth siarter i "
        "Gymer, ac ymhlith ei thystion roedd ei ddistain, Gwyn ab Ednywain o Eifionydd, prif swyddog llys y tywysog, a’r "
        "Meistr Strwyth, a gariai negeseuon Llywelyn i lys Lloegr.[[cite:f21c-lloyd2-cymer]]",
        "Yn ddiweddarach rhoddodd Llywelyn siarteri i Gymer ac i Aberconwy yn cadarnhau’r tiroedd eang a ddalient yng "
        "Ngwynedd, a chadwodd y telerau gorau ag Ystrad Fflur a Chwm Hir.[[cite:f21c-lloyd2-cymer]]",
        "## Abadau yng ngwasanaeth Cymru",
        "Talodd abadau Cymer yn ôl am yr ymddiriedaeth honno. Ym mlynyddoedd rhyfel Dafydd ap Llywelyn, penodwyd abadau "
        "Cymer ac Aberconwy yn gomisiynwyr gan y Pab, a gwysiasant y Brenin Harri III i ateb ger eu bron yn eglwys "
        "Caerwys ar y ffin.[[cite:f21c-lloyd2-cymer]]",
        "Genhedlaeth yn ddiweddarach safasant gyda Llywelyn ap Gruffudd. Pan ymosodwyd ar ei enw da gerbron y Pab, "
        "cyfarfu abadau Sistersaidd Cymru yn Ystrad Fflur ac amddiffyn ‘a most just and pious ruler’, ac yn 1274 "
        "sicrhaodd abadau Hendy-gwyn, Ystrad Fflur, Cwm Hir, Ystrad Marchell, Aberconwy, Cymer a Glyn y Groes y Pab fod y "
        "tywysog yn amddiffynnwr egnïol i’w hurdd.[[cite:f21c-lloyd2-cymer]]",
        "O gastell a losgwyd yn 1116 i abaty a siaradai dros Dywysog Cymru, teithiodd Cymer yn bell, ac mae’r ddwy afon "
        "yn dal i gwrdd yno fel y gwnaent pan ddaeth Einion a Gruffudd dros y bryniau.[[cite:f21c-lloyd2-cymer]]",
    ],
)


# ================================================================ battles/cadwgan-in-dyfed
_c("f21c-gerald-pembroke", ("Gerald of Wales", "Gerallt Gymro"),
   "The Itinerary through Wales, book I, chapter 12 (Pembroke)",
   ("Giraldus Cambrensis, trans. Sir Richard Colt Hoare, Everyman’s Library, 1908; Internet Archive",
    "Gerallt Gymro, cyf. Syr Richard Colt Hoare, Everyman’s Library, 1908; Internet Archive"),
   ("Arnulph de Montgomery built a slender fortress of stakes and turf at Pembroke and left it with Gerald, his "
    "constable; ‘immediately on the death of Rhys son of Tewdwr’ the people of South Wales besieged the castle; when "
    "fifteen soldiers deserted by night in a small boat, Gerald gave their arms and estates to their armour-bearers and "
    "knighted them; the garrison being short of food, the constable had four hogs, all that remained, cut into pieces and "
    "thrown down to the besiegers; next day a letter under his seal was left, as if dropped by chance, before the house "
    "of Wilfred, bishop of St David’s, saying there would be no need to ask Earl Arnulph for help for four months; when "
    "this was known the besieging army left the siege and went home; Gerald married Nest, sister of Gruffydd, prince of "
    "South Wales.",
    "Cododd Arnulph de Montgomery gaer fain o bolion a thywyrch ym Mhenfro a’i gadael gyda Gerallt, ei gwnstabl; yn "
    "syth wedi marw Rhys ap Tewdwr gwarchaeodd gwŷr y De ar y castell; pan ffodd pymtheg milwr liw nos mewn cwch bach, "
    "rhoddodd Gerallt eu harfau a’u stadau i’w hysweiniaid a’u hurddo’n farchogion; a’r gwarchodlu’n brin o fwyd, "
    "torrodd y cwnstabl bedwar mochyn, y cwbl oedd ar ôl, yn ddarnau a’u taflu i lawr at y gwarchaewyr; drannoeth "
    "gadawyd llythyr dan ei sêl, fel pe bai wedi’i ollwng ar ddamwain, o flaen tŷ Wilfred, esgob Tyddewi, yn dweud na "
    "fyddai angen gofyn i’r Iarll Arnulph am gymorth am bedwar mis; pan wybuwyd hyn gadawodd y fyddin y gwarchae a mynd "
    "adref; priododd Gerallt â Nest, chwaer Gruffudd, tywysog y De."),
   "https://archive.org/details/itinerarythrough00giraiala")

_c("f21c-lloyd2-1098", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, chapter XII, pp. 408–412 and 416",
   ("J. E. Lloyd, Longmans, Green, 1911; Internet Archive", "J. E. Lloyd, Longmans, Green, 1911; Internet Archive"),
   ("In 1098, when the hired fleet in Anglesey turned against them, Gruffydd ap Cynan and Cadwgan went to Ireland. After the fall of Earl Hugh of Shrewsbury in Anglesey in 1098, the Normans decided the risks of campaigning in "
    "Gwynedd were too great; the next year ‘Gruffydd and Cadwgan, learning that the skies had cleared, returned to "
    "Wales’; Gruffydd recovered Môn, and Cadwgan was invested by Robert of Bellême, the new Earl of Shrewsbury, with "
    "Ceredigion and his share of the family inheritance of Powys; the years of revolt had taught the Normans that there "
    "were lands, such as Anglesey, Powys and Ceredigion, which they could not keep in their own hands without serious "
    "risk. In the first half of Henry I’s reign Powys, under the sons and grandsons of Bleddyn, enjoyed a brief "
    "predominance; the house of Bleddyn had a chronicler, the cleric of Llanbadarn Fawr who kept the record now in Brut "
    "y Tywysogion, who had a particular kindness for the family and pride in its achievements; the church of Llanbadarn "
    "honoured the dynasty supreme in its own land of Ceredigion. Uchtryd ab Edwin became Cadwgan’s vassal, receiving "
    "Meirionydd and Cyfeiliog on the purely feudal condition, ‘of which this is the first example in Welsh history’, that "
    "he would be faithful to his lord and help him against all his enemies (p. 416).",
    "Yn 1098, pan drodd y llynges gyflog ym Môn yn eu herbyn, aeth Gruffudd ap Cynan a Chadwgan i Iwerddon. Wedi cwymp yr Iarll Huw o Amwythig ym Môn yn 1098, penderfynodd y Normaniaid fod peryglon ymgyrchu yng Ngwynedd yn "
    "rhy fawr; y flwyddyn wedyn dychwelodd Gruffudd a Chadwgan i Gymru, wedi clywed bod yr awyr wedi clirio; adferodd "
    "Gruffudd Fôn, a rhoddodd Robert o Bellême, iarll newydd Amwythig, Geredigion i Gadwgan a’i gyfran o etifeddiaeth "
    "Powys; dysgodd blynyddoedd y gwrthryfel i’r Normaniaid fod tiroedd, fel Môn, Powys a Cheredigion, na allent eu cadw "
    "yn eu dwylo eu hunain heb berygl mawr. Yn hanner cyntaf teyrnasiad Harri I cafodd Powys, dan feibion ac wyrion "
    "Bleddyn, oruchafiaeth fer; roedd gan dŷ Bleddyn groniclydd, clerigwr Llanbadarn Fawr a gadwai’r cofnod sydd bellach "
    "ym Mrut y Tywysogion, a chanddo garedigrwydd arbennig at y teulu a balchder yn ei gampau; anrhydeddai eglwys "
    "Llanbadarn y llinach a oedd yn ben yn ei gwlad ei hun, Ceredigion. Daeth Uchtryd ab Edwin yn ddeiliad i Gadwgan, gan "
    "dderbyn Meirionnydd a Chyfeiliog ar amod ffiwdal pur, yr enghraifft gyntaf yn hanes Cymru, y byddai’n ffyddlon i’w "
    "arglwydd ac yn ei helpu yn erbyn ei holl elynion (t. 416)."),
   "https://archive.org/details/historyofwalesfr02lloyuoft/page/410")

ADD["battle:dyfed1093"] = dict(
    en=[
        "## Pembroke Under Siege",
        "Only two castles of the south outlasted the rising, and one of them was the stockade at Pembroke that Arnulf had "
        "left with Gerald of Windsor. Gerald of Wales tells how near it came to "
        "falling.[[cite:ki-brut-late,f21c-gerald-pembroke]]",
        "Soon after the death of Rhys ap Tewdwr, he writes, the men of the south laid siege to the castle. One night "
        "fifteen of its soldiers slipped away in a small boat, and the next morning Gerald gave their arms and lands to "
        "their own armour-bearers and made them knights in their place.[[cite:f21c-gerald-pembroke]]",
        "As the siege went on, the garrison came close to starving. Then the constable tried a trick. He had the four "
        "hogs that were left cut into pieces and thrown down from the walls to the besiegers, as if he had food to spare. "
        "The next day a letter under his own seal was found before the house of Wilfred, bishop of St Davids, as if "
        "dropped by chance, saying there would be no need to ask Earl Arnulf for help for four months to come. When the "
        "news spread through the Welsh army, it gave up the siege and the men went home.[[cite:f21c-gerald-pembroke]]",
        "Gerald of Windsor made his hold surer still by marrying Nest, the daughter of Rhys ap Tewdwr, the king whose "
        "fall had begun it all.[[cite:f21c-gerald-pembroke]]",
        "## Home from Ireland",
        "Cadwgan’s own road ran through exile. In 1098 he and Gruffudd ap Cynan were driven from Wales to Ireland, but "
        "that summer Earl Hugh of Shrewsbury fell in Anglesey, and the Normans decided that the risks of campaigning in "
        "Gwynedd were too great. The next year, Lloyd writes, ‘Gruffydd and Cadwgan, learning that the skies had cleared, "
        "returned to Wales.’[[cite:f21c-lloyd2-1098]]",
        "Gruffudd won back Môn. Cadwgan was given Ceredigion by Robert of Bellême, the new Earl of Shrewsbury, together "
        "with his share of the lands of his family in Powys. The years of rising had taught the Normans a lesson: there "
        "were lands, Anglesey, Powys and Ceredigion among them, that they could not hold in their own hands without great "
        "danger.[[cite:f21c-lloyd2-1098]]",
        "## The Years of Powys",
        "So began a short golden age for Powys. In the first years of the twelfth century, Lloyd writes, Powys under the "
        "sons and grandsons of Bleddyn ap Cynfyn stood first among the kingdoms of Wales, and the deeds of its rulers "
        "were at the centre of the history of both north and south.[[cite:f21c-lloyd2-1098]]",
        "Their story was kept close to home. The cleric of Llanbadarn Fawr who wrote the record that became Brut y "
        "Tywysogion had a special kindness for the house of Bleddyn and pride in all it did, for his church honoured the "
        "family that ruled its own land of Ceredigion.[[cite:f21c-lloyd2-1098]]",
        "Cadwgan’s lordship reached into the north as well. He gave Meirionnydd and Cyfeiliog to his kinsman Uchtryd ab "
        "Edwin on condition that he be faithful and help his lord against all enemies, the first bargain of its kind "
        "known in Welsh history.[[cite:f21c-lloyd2-1098]] The prince who had come down on Dyfed in the spring of 1093 was "
        "now lord of Ceredigion, its neighbour, and the greatest power in Wales.",
    ],
    cy=[
        "## Penfro dan warchae",
        "Dim ond dau gastell yn y de a oroesodd y gwrthryfel, ac un ohonynt oedd y gaer bren ym Mhenfro a adawodd Arnulf "
        "gyda Gerallt o Windsor. Mae Gerallt Gymro yn adrodd mor agos y daeth at "
        "syrthio.[[cite:ki-brut-late,f21c-gerald-pembroke]]",
        "Yn fuan wedi marw Rhys ap Tewdwr, meddai, gwarchaeodd gwŷr y de ar y castell. Un noson llithrodd pymtheg o’i "
        "filwyr ymaith mewn cwch bach, a bore trannoeth rhoddodd Gerallt eu harfau a’u tiroedd i’w hysweiniaid eu hunain "
        "a’u gwneud yn farchogion yn eu lle.[[cite:f21c-gerald-pembroke]]",
        "Wrth i’r gwarchae fynd yn ei flaen, daeth y gwarchodlu’n agos at newynu. Yna rhoddodd y cwnstabl gynnig ar "
        "ystryw. Torrodd y pedwar mochyn a oedd ar ôl yn ddarnau a’u taflu i lawr o’r muriau at y gwarchaewyr, fel pe bai "
        "ganddo fwyd i’w sbario. Drannoeth cafwyd llythyr dan ei sêl ei hun o flaen tŷ Wilfred, esgob Tyddewi, fel pe bai "
        "wedi’i ollwng ar ddamwain, yn dweud na fyddai angen gofyn i’r Iarll Arnulf am gymorth am bedwar mis. Pan aeth y "
        "newydd drwy’r fyddin Gymreig, rhoddodd y gorau i’r gwarchae ac aeth y gwŷr adref.[[cite:f21c-gerald-pembroke]]",
        "Gwnaeth Gerallt o Windsor ei afael yn sicrach eto drwy briodi Nest, merch Rhys ap Tewdwr, y brenin y dechreuodd "
        "y cyfan gyda’i gwymp.[[cite:f21c-gerald-pembroke]]",
        "## Adref o Iwerddon",
        "Drwy alltudiaeth yr aeth ffordd Cadwgan ei hun. Yn 1098 gyrrwyd ef a Gruffudd ap Cynan o Gymru i Iwerddon, ond "
        "yr haf hwnnw syrthiodd yr Iarll Huw o Amwythig ym Môn, a phenderfynodd y Normaniaid fod peryglon ymgyrchu yng "
        "Ngwynedd yn rhy fawr. Y flwyddyn wedyn, medd Lloyd, dychwelodd Gruffudd a Chadwgan i Gymru, wedi clywed bod yr "
        "awyr wedi clirio.[[cite:f21c-lloyd2-1098]]",
        "Enillodd Gruffudd Fôn yn ôl. Rhoddwyd Ceredigion i Gadwgan gan Robert o Bellême, iarll newydd Amwythig, ynghyd "
        "â’i gyfran o diroedd ei deulu ym Mhowys. Roedd blynyddoedd y gwrthryfel wedi dysgu gwers i’r Normaniaid: roedd "
        "tiroedd, Môn, Powys a Cheredigion yn eu plith, na allent eu dal yn eu dwylo eu hunain heb berygl mawr.[[cite:f21c-lloyd2-1098]]",
        "## Blynyddoedd Powys",
        "Felly dechreuodd oes aur fer i Bowys. Ym mlynyddoedd cyntaf y ddeuddegfed ganrif, medd Lloyd, safai Powys dan "
        "feibion ac wyrion Bleddyn ap Cynfyn yn flaenaf ymhlith teyrnasoedd Cymru, a champau ei llywodraethwyr oedd "
        "canol hanes y gogledd a’r de.[[cite:f21c-lloyd2-1098]]",
        "Cadwyd eu stori yn agos at adref. Roedd gan glerigwr Llanbadarn Fawr a ysgrifennodd y cofnod a ddaeth yn Frut y "
        "Tywysogion garedigrwydd arbennig at dŷ Bleddyn a balchder yn y cyfan a wnâi, oherwydd anrhydeddai ei eglwys y "
        "teulu a lywodraethai ei gwlad ei hun, Ceredigion.[[cite:f21c-lloyd2-1098]]",
        "Ymestynnai arglwyddiaeth Cadwgan i’r gogledd hefyd. Rhoddodd Feirionnydd a Chyfeiliog i’w gâr Uchtryd ab Edwin ar "
        "amod ei fod yn ffyddlon ac yn helpu ei arglwydd yn erbyn pob gelyn, y fargen gyntaf o’i bath y gwyddys amdani yn "
        "hanes Cymru.[[cite:f21c-lloyd2-1098]] Roedd y tywysog a ddisgynnodd ar Ddyfed yng ngwanwyn 1093 bellach yn "
        "arglwydd Ceredigion, ei chymydog, a’r grym mwyaf yng Nghymru.",
    ],
)


# ================================================================ battles/grosmont-1405
_c("f21c-brad-gethin", ("Bradley, Owen Glyndwr", "Bradley, Owen Glyndwr"),
   "Owen Glyndwr and the Last Struggle for Welsh Independence, pp. 166, 190, 233, 246–247 and 303–305",
   ("A. G. Bradley, G. P. Putnam’s Sons, 1901; Internet Archive", "A. G. Bradley, G. P. Putnam’s Sons, 1901; Internet Archive"),
   ("At Pilleth near Knighton in 1402 the Welsh were led by ‘Rhys ap Gethin, one of Owen’s most formidable captains’, "
    "and overthrew Mortimer’s army in the narrow valley of the Lugg; Mortimer was captured (p. 166). In 1403 Jankyn "
    "Hanard, constable of Dinefwr, wrote to his brother at Brecon that Glyndwr held the country round with 8240 spears, "
    "and that ‘Rhys Gethin, the victor of Pilleth’, was with him, with Henry Don, Rhys Ddu and Rhys ap Griffith ap "
    "Llewelyn (p. 190). At Harlech in 1404 Rhys Gethin, ‘the victor of Pilleth and the terror of the South Wales "
    "Marches’, was probably among those gathered round the crowned Prince (p. 233). Grosmont today: a picturesque and "
    "peaceful village crowning a high ridge, with a glorious prospect of the vale of the Monnow, the river hurrying down "
    "between lofty hills to meet the Wye (pp. 246–247). In 1415 Henry V sent a special message of pardon to Glyndwr by "
    "Sir Gilbert Talbot of Grafton, and in February 1416 renewed it, naming Talbot and Glyndwr’s own son Meredith as "
    "envoys; the most generally accepted tradition pictures Owain resting in his last years at the home of one of his "
    "married daughters in Herefordshire; Monnington and Kentchurch both claim the honour; at Kentchurch Court, where his "
    "daughter Alice Scudamore lived with her husband, and which still belongs to the family, a tower is cherished as his "
    "lodging; across the narrow valley the village and ruined castle of Grosmont stand on their ridge, the Monnow being "
    "the boundary; from the bridge over the Monnow, midway between England and Wales, the ruins of the castle crown the "
    "hill (pp. 303–305).",
    "Ym Mryn Glas ger Trefyclo yn 1402 arweiniwyd y Cymry gan Rys Gethin, un o gapteiniaid mwyaf ofnadwy Owain, a "
    "gorchfygwyd byddin Mortimer yn nyffryn cul Llugwy; daliwyd Mortimer (t. 166). Yn 1403 ysgrifennodd Jankyn Hanard, "
    "cwnstabl Dinefwr, at ei frawd yn Aberhonddu fod Glyndŵr yn dal y wlad o gwmpas â 8240 o waywffyn, a bod Rhys "
    "Gethin, buddugwr Bryn Glas, gydag ef, gyda Henry Dwn, Rhys Ddu a Rhys ap Gruffudd ap Llywelyn (t. 190). Yn Harlech "
    "yn 1404 roedd Rhys Gethin, ‘the victor of Pilleth and the terror of the South Wales Marches’, ymhlith y rhai o "
    "gwmpas y Tywysog coronog, mae’n debyg (t. 233). Y Grysmwnt heddiw: pentref tlws a thawel ar ben cefnen uchel, ag "
    "olygfa ogoneddus o ddyffryn Mynwy (tt. 246–247). Yn 1415 anfonodd Harri V neges arbennig o bardwn i Lyndŵr drwy "
    "Syr Gilbert Talbot o Grafton, ac ym mis Chwefror 1416 fe’i hadnewyddodd, gan enwi Talbot a mab Glyndŵr ei hun, "
    "Maredudd, yn genhadon; mae’r traddodiad a dderbynnir amlaf yn darlunio Owain yn gorffwys yn ei flynyddoedd olaf yng "
    "nghartref un o’i ferched priod yn swydd Henffordd; mae Monnington a Kentchurch ill dwy yn hawlio’r anrhydedd; yn "
    "Kentchurch Court, lle trigai ei ferch Alis Scudamore gyda’i gŵr, ac sy’n dal yn eiddo i’r teulu, coleddir tŵr fel "
    "ei lety; ar draws y dyffryn cul saif pentref a chastell adfeiliedig y Grysmwnt ar eu cefnen, ac afon Mynwy’n "
    "ffin (tt. 303–305)."),
   "https://archive.org/details/owenglyndwrlasts00brad")

_c("f21c-cadw-gros", ("Cadw", "Cadw"), "Grosmont Castle",
   ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
   ("Grosmont is one of the ‘Three Castles of Gwent’, with Skenfrith and White Castle, built by the Normans to control a "
    "key stretch of border country; the first earth-and-timber stronghold, built on a gros mont (French for ‘big hill’), "
    "was later replaced in stone; thirteenth-century rebuilding included the gatehouse and round towers; remodelling a "
    "century later gave it apartments fit for a noble household; in the 15th century it was besieged in the rising led "
    "by Owain Glyndŵr; free entry, in the care of Cadw.",
    "Mae’r Grysmwnt yn un o ‘Dri Chastell Gwent’, gydag Ynysgynwraidd a’r Castell Gwyn, a godwyd gan y Normaniaid i "
    "reoli darn allweddol o’r gororau; codwyd y gaer bridd a phren gyntaf ar gros mont (Ffrangeg am ‘fryn mawr’), a "
    "daeth carreg yn ei lle yn ddiweddarach; yn y drydedd ganrif ar ddeg ailadeiladwyd y porthdy a’r tyrau crwn; rhoddodd "
    "ailfodelu ganrif yn ddiweddarach fflatiau addas i deulu bonheddig; yn y 15fed ganrif bu dan warchae yng ngwrthryfel "
    "Owain Glyndŵr; mynediad am ddim, dan ofal Cadw."),
   "https://cadw.gov.wales/visit/places-to-visit/grosmont-castle")

_c("f21c-lloyd2-1233", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, chapter XVIII, pp. 678–681",
   ("J. E. Lloyd, Longmans, Green, 1911; Internet Archive", "J. E. Lloyd, Longmans, Green, 1911; Internet Archive"),
   ("In the summer of 1233 Richard Marshall, Earl of Pembroke, ‘a gallant and high-minded knight’, came to open quarrel "
    "with the foreign party at Henry III’s court; Henry besieged Usk on 6 September and failed to take it; when Richard "
    "retook Usk and his friends in Glamorgan carried Cardiff Castle by assault, Llywelyn sided with the baronial "
    "opposition and a war broke out along the March in which ‘the Welsh acted with the Marshall interest and the knights "
    "of Glamorgan’; the earl won Abergavenny, Newport and Monmouth besides his own Usk, Caerleon and Chepstow, ‘forced "
    "the king to retire from Grosmont after raiding his camp at dawn on 11th November’ (Henry was at Grosmont on the 11th, "
    "12th and 13th), and defeated John of Monmouth near that town on 26 December; Llywelyn besieged Brecon for a month "
    "and burned the town but did not take the castle; in January 1234 Richard and he laid waste the border as far as "
    "Shrewsbury. The princes of South Wales, Rhys Gryg, Owain ap Gruffydd and Maelgwn Fychan, attacked the town and "
    "castle of Carmarthen and cut it off on the seaward side by building a bridge across the Tywi; in March Henry of "
    "Turbeville was sent with a fleet from Bristol to raise the siege; he was appointed constable of Carmarthen on 17 "
    "March 1234, and ten days later the men of Bristol were ordered to supply him with corn, beans, pease, bacon, salt "
    "and wine for the castle; the bridge was broken; Rhys Gryg was mortally wounded and died at Llandeilo Fawr; he was "
    "buried in St David’s Cathedral and his elegy was sung by Dewi Mynyw or, it may be, Y Prydydd Bychan. The primate "
    "elect, Edmund Rich, sent the bishops of Lichfield and Rochester to Llywelyn; he agreed a truce on 6 March at "
    "Brockton, near Bishop’s Castle, which the king confirmed on the 28th; in June there was a general pacification.",
    "Yn haf 1233 daeth Richard Marshal, iarll Penfro, marchog dewr ac uchelfrydig, i ffrae agored â’r blaid estron yn "
    "llys Harri III; gwarchaeodd Harri ar Frynbuga ar 6 Medi a methu ei gymryd; pan adenillodd Richard Frynbuga ac y "
    "cymerodd ei gyfeillion ym Morgannwg Gastell Caerdydd drwy ymosod, ochrodd Llywelyn â’r gwrthwynebiad barwnol a "
    "thorrodd rhyfel allan ar hyd y Mers lle gweithredai’r Cymry gyda phlaid y Marshal a marchogion Morgannwg; enillodd "
    "yr iarll y Fenni, Casnewydd a Threfynwy yn ogystal â’i Frynbuga, Caerllion a Chas-gwent ei hun, gorfododd y brenin "
    "i encilio o’r Grysmwnt wedi ymosod ar ei wersyll ar doriad gwawr ar 11 Tachwedd, a threchu John o Drefynwy ger y dref "
    "honno ar 26 Rhagfyr; gwarchaeodd Llywelyn ar Aberhonddu am fis a llosgi’r dref ond heb gymryd y castell; ym mis "
    "Ionawr 1234 anrheithiodd ef a Richard y ffin cyn belled ag Amwythig. Ymosododd tywysogion y De, Rhys Gryg, Owain ap "
    "Gruffudd a Maelgwn Fychan, ar dref a chastell Caerfyrddin a’u torri i ffwrdd o’r môr drwy godi pont dros Dywi; ym "
    "mis Mawrth anfonwyd Henry de Turbeville gyda llynges o Fryste i godi’r gwarchae; fe’i penodwyd yn gwnstabl "
    "Caerfyrddin ar 17 Mawrth 1234, a deng niwrnod yn ddiweddarach gorchmynnwyd gwŷr Bryste i roi ŷd, ffa, pys, cig "
    "moch, halen a gwin iddo i’r castell; torrwyd y bont; clwyfwyd Rhys Gryg yn angheuol a bu farw yn Llandeilo Fawr; "
    "claddwyd ef yn Eglwys Gadeiriol Tyddewi a chanwyd ei farwnad gan Ddewi Mynyw neu, efallai, y Prydydd Bychan. "
    "Anfonodd yr archesgob etholedig, Edmund Rich, esgobion Lichfield a Rochester at Lywelyn; cytunodd ef ar gadoediad "
    "ar 6 Mawrth yn Brockton, ger Bishop’s Castle, a gadarnhaodd y brenin ar yr 28ain; ym mis Mehefin bu heddwch "
    "cyffredinol."),
   "https://archive.org/details/historyofwalesfr02lloyuoft/page/678")

ADD["battle:grosmont1405"] = dict(
    en=[
        "## Rhys Gethin, the Victor of Pilleth",
        "Owain’s summer of triumph lay ahead, but the spring belonged to the men who fell at Grosmont, and above all to "
        "their leader. Rhys Gethin had won his fame three years before. At Pilleth, near Knighton, in 1402, it was Rhys, "
        "‘one of Owen’s most formidable captains’, who led the Cymry against Edmund Mortimer’s army and overthrew it in "
        "the narrow valley of the Lugg, taking Mortimer himself prisoner.[[cite:f21c-brad-gethin]]",
        "His name ran ahead of him. In 1403 Jankyn Hanard, the English constable of Dinefwr, wrote to his "
        "brother at Brecon that Owain held the whole country round with 8,240 spears at his back, and that ‘Rhys Gethin, "
        "the victor of Pilleth’, was with him, together with Henry Dwn and Rhys Ddu.[[cite:f21c-brad-gethin]]",
        "When Owain was crowned Prince at Harlech in 1404, Bradley thought that Rhys Gethin, ‘the victor of Pilleth and "
        "the terror of the South Wales Marches’, was probably there among his chief men. It was this captain, then, who "
        "led eight thousand men to the Monnow in March 1405.[[cite:f21c-brad-gethin]]",
        "## The Castle on the Big Hill",
        "The castle the Cymry came against had a long story of its own. Grosmont takes its name from the French gros "
        "mont, the big hill, on which the Normans raised their first stronghold of earth and timber, later rebuilt in "
        "stone. Its gatehouse and round towers are of the thirteenth century, and a century later it was remodelled with "
        "rooms fit for a noble household.[[cite:f21c-cadw-gros]]",
        "It had seen a Welsh army before. In November 1233, when Llywelyn ab Iorwerth fought beside Richard Marshal, "
        "Earl of Pembroke, the earl’s men fell on King Henry III’s camp at Grosmont at dawn on 11 November and forced "
        "the king to retire.[[cite:f21c-lloyd2-1233]] That fight has its own page on this site.",
        "In Owain’s rising, Cadw records, the castle was in the wars again and was besieged.[[cite:f21c-cadw-gros]] "
        "Today it is in Cadw’s care, and entry is free.",
        "## Kentchurch, Across the Monnow",
        "Grosmont has one more link with Owain, gentler than the battle. Ten years after the fight, in 1415, Henry V, "
        "the same prince who had written so proudly from Hereford, sent a special message of pardon to Owain by Sir "
        "Gilbert Talbot of Grafton. In February 1416 he sent it again, this time naming Owain’s own son Maredudd as one "
        "of his envoys.[[cite:f21c-brad-gethin]]",
        "Owain was never found. The tradition Bradley thought most likely pictures him spending his last years quietly "
        "at the home of one of his married daughters in Herefordshire, and both Monnington and Kentchurch claim the "
        "honour. At Kentchurch Court, where his daughter Alice Scudamore lived with her husband, and which still "
        "belongs to the family, a tower is cherished as the place where he stayed.[[cite:f21c-brad-gethin]]",
        "Kentchurch lies just across the narrow valley from Grosmont, with the Monnow running between them as the "
        "boundary of Wales. From its woods the village and the ruined castle can be seen on their ridge.[[cite:f21c-brad-gethin]] "
        "If the tradition is true, the Prince of Wales ended his days within sight of the hill where Rhys Gethin and "
        "the men of Glamorgan and Gwent had fought for him.",
    ],
    cy=[
        "## Rhys Gethin, buddugwr Bryn Glas",
        "Roedd haf buddugoliaeth Owain eto i ddod, ond i’r gwŷr a syrthiodd yn y Grysmwnt y perthynai’r gwanwyn, ac yn "
        "anad neb i’w harweinydd. Roedd Rhys Gethin wedi ennill ei glod dair blynedd ynghynt. Ym Mryn Glas, ger Trefyclo, "
        "yn 1402, Rhys, ‘one of Owen’s most formidable captains’, a arweiniodd y Cymry yn erbyn byddin Edmund Mortimer a’i "
        "gorchfygu yn nyffryn cul Llugwy, gan gymryd Mortimer ei hun yn garcharor.[[cite:f21c-brad-gethin]]",
        "Âi ei enw o’i flaen. Yn 1403 ysgrifennodd Jankyn Hanard, cwnstabl Seisnig Dinefwr, at ei frawd yn "
        "Aberhonddu fod Owain yn dal yr holl wlad o gwmpas â 8,240 o waywffyn y tu ôl iddo, a bod ‘Rhys Gethin, the "
        "victor of Pilleth’, gydag ef, ynghyd â Henry Dwn a Rhys Ddu.[[cite:f21c-brad-gethin]]",
        "Pan goronwyd Owain yn Dywysog yn Harlech yn 1404, credai Bradley fod Rhys Gethin, ‘the victor of Pilleth and "
        "the terror of the South Wales Marches’, yno mae’n debyg ymhlith ei brif wŷr. Y capten hwn, felly, a arweiniodd "
        "wyth mil o wŷr at afon Mynwy ym mis Mawrth 1405.[[cite:f21c-brad-gethin]]",
        "## Y castell ar y bryn mawr",
        "Roedd gan y castell y daeth y Cymry yn ei erbyn stori hir ei hun. Daw enw’r Grysmwnt o’r Ffrangeg gros mont, y "
        "bryn mawr, lle cododd y Normaniaid eu caer gyntaf o bridd a phren, a ailgodwyd wedyn mewn carreg. O’r drydedd "
        "ganrif ar ddeg y daw ei borthdy a’i dyrau crwn, a chanrif yn ddiweddarach fe’i hailfodelwyd ag ystafelloedd addas "
        "i deulu bonheddig.[[cite:f21c-cadw-gros]]",
        "Roedd wedi gweld byddin Gymreig o’r blaen. Ym mis Tachwedd 1233, pan ymladdai Llywelyn ab Iorwerth ochr yn ochr â "
        "Richard Marshal, iarll Penfro, disgynnodd gwŷr yr iarll ar wersyll y Brenin Harri III yn y Grysmwnt ar doriad "
        "gwawr ar 11 Tachwedd a gorfodi’r brenin i encilio.[[cite:f21c-lloyd2-1233]] Mae gan yr ymladd hwnnw ei dudalen "
        "ei hun ar y wefan hon.",
        "Yng ngwrthryfel Owain, medd Cadw, roedd y castell yng nghanol y rhyfel eto a bu dan warchae.[[cite:f21c-cadw-gros]] "
        "Heddiw mae dan ofal Cadw, ac mae mynediad am ddim.",
        "## Kentchurch, dros afon Mynwy",
        "Mae gan y Grysmwnt un cysylltiad arall ag Owain, tynerach na’r frwydr. Ddeng mlynedd wedi’r ymladd, yn 1415, "
        "anfonodd Harri V, yr un tywysog a ysgrifennodd mor falch o Henffordd, neges arbennig o bardwn at Owain drwy Syr "
        "Gilbert Talbot o Grafton. Ym mis Chwefror 1416 fe’i hanfonodd eto, gan enwi mab Owain ei hun, Maredudd, y tro "
        "hwn yn un o’i genhadon.[[cite:f21c-brad-gethin]]",
        "Ni chafwyd hyd i Owain erioed. Mae’r traddodiad a gredai Bradley yn debycaf yn ei ddarlunio’n treulio ei "
        "flynyddoedd olaf yn dawel yng nghartref un o’i ferched priod yn swydd Henffordd, ac mae Monnington a Kentchurch "
        "ill dwy yn hawlio’r anrhydedd. Yn Kentchurch Court, lle trigai ei ferch Alis Scudamore gyda’i gŵr, ac sy’n "
        "dal yn eiddo i’r teulu, coleddir tŵr fel y man lle’r arhosai.[[cite:f21c-brad-gethin]]",
        "Mae Kentchurch dros y dyffryn cul o’r Grysmwnt, ac afon Mynwy’n rhedeg rhyngddynt yn ffin Cymru. O’i choedydd "
        "gellir gweld y pentref a’r castell adfeiliedig ar eu cefnen.[[cite:f21c-brad-gethin]] Os yw’r traddodiad yn "
        "wir, gorffennodd Tywysog Cymru ei ddyddiau o fewn golwg i’r bryn lle bu Rhys Gethin a gwŷr Morgannwg a Gwent yn "
        "ymladd drosto.",
    ],
)


# ================================================================ battles/hirbarth
_c("f21c-lloyd1-idwal", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter X, pp. 344 and 349",
   ("J. E. Lloyd, Longmans, Green, 1911; Internet Archive", "J. E. Lloyd, Longmans, Green, 1911; Internet Archive"),
   ("After the death of Hywel Dda the men of Gwynedd threw off the southern yoke under Iago (Jacob) and Idwal (Ieuaf), "
    "sons of Idwal the Bald; in 986 Maredudd ab Owain of Deheubarth invaded Gwynedd and joined north and south; the battle was fought at Nant Carno, in Arwystli, on the borders of North and South Wales, "
    "and was a victory for the sons of Idwal, who were thereby secured in Gwynedd, and it may be Powys also; in 952 Iago "
    "and Idwal led their men as far as Dyfed; in 954 the sons of Hywel marched into the Conwy valley, where they were "
    "checked not far from Llanrwst and pursued into Ceredigion; in 969 Ieuaf was taken prisoner by his brother Iago and "
    "seems to have stayed in captivity until 988; after a temporary defeat in 974 Iago was taken captive in 979 by the son "
    "of his brother, and Hywel ab Ieuaf became king of Gwynedd, holding it six years until his death in 985, when "
    "Cadwallon followed him (p. 344). Of the gathering of 973 at Chester, both Welsh and English chronicles speak of a "
    "great gathering of ships at the ‘city of the legion’ under Edgar; six (or eight) kings swore to be faithful to him "
    "by sea and land; Welsh princes were very probably among them, though only Iago ab Idwal can be named with "
    "confidence, as Florence’s ‘Jacob’; the story that eight kings rowed Edgar on the Dee Lloyd thought ‘a romantic "
    "embellishment’ of the plain fact of the submission; Edgar ‘was an active and strenuous monarch, and his possession of a "
    "fleet would make him specially formidable to the Welsh’ (p. 349); the chapter is headed ‘The Age of the Sea-Rovers’.",
    "Wedi marw Hywel Dda taflodd gwŷr Gwynedd iau’r de dan Iago ac Idwal (Ieuaf), meibion Idwal Foel; yn 986 daeth Maredudd ab Owain o’r Deheubarth i Wynedd ac uno’r gogledd a’r de; ymladdwyd y frwydr "
    "yn Nant Carno, yn Arwystli, ar ffin y Gogledd a’r De, a bu’n fuddugoliaeth i feibion Idwal, a sicrhawyd felly yng "
    "Ngwynedd, ac efallai ym Mhowys hefyd; yn 952 arweiniodd Iago ac Idwal eu gwŷr hyd Ddyfed; yn 954 gorymdeithiodd "
    "meibion Hywel i ddyffryn Conwy, lle’u hataliwyd heb fod ymhell o Lanrwst a’u hymlid i Geredigion; yn 969 daliwyd "
    "Ieuaf gan ei frawd Iago a bu’n garcharor, mae’n debyg, hyd 988; wedi colled dros dro yn 974 daliwyd Iago yn 979 gan "
    "fab ei frawd, a daeth Hywel ab Ieuaf yn frenin Gwynedd, a’i dal chwe blynedd hyd ei farw yn 985, pan ddilynodd "
    "Cadwallon ef (t. 344). Am gynulliad 973 yng Nghaer, sonia croniclau Cymru a Lloegr am gynulliad mawr o longau yn "
    "‘ninas y lleng’ dan Edgar; tyngodd chwech (neu wyth) o frenhinoedd i fod yn ffyddlon iddo ar fôr a thir; mae’n "
    "debygol iawn fod tywysogion Cymreig yn eu plith, er mai dim ond Iago ab Idwal y gellir ei enwi’n hyderus, fel "
    "‘Jacob’ Florence; credai Lloyd mai addurn rhamantus ar y ffaith blaen oedd y stori i wyth brenin rwyfo Edgar ar "
    "afon Dyfrdwy; roedd Edgar yn frenin egnïol a grymus, a gwnâi ei lynges ef yn arbennig o ofnadwy i’r Cymry (t. 349); pennawd y bennod yw ‘The Age of the Sea-Rovers’."),
   "https://archive.org/details/historyofwalesfr01lloyuoft/page/344")

ADD["battle:hirbarth"] = dict(
    en=[
        "## Carno and the Sons of Idwal",
        "The fight for Môn that began at Hirbarth had its roots a generation earlier, when the house of Idwal Foel first "
        "won back its kingdom. After the death of Hywel Dda the men of Gwynedd threw off the rule of the south under "
        "Iago and Ieuaf, the sons of Idwal Foel.[[cite:f21c-lloyd1-idwal]]",
        "They met the sons of Hywel at Nant Carno, in Arwystli, on the border of north and south, and won. Lloyd writes "
        "that the victory secured them in Gwynedd, and it may be in Powys as well.[[cite:f21c-lloyd1-idwal]]",
        "The war between the two houses did not end at once. In AD 952 Iago and Ieuaf led their men as far south as "
        "Dyfed. In AD 954 the sons of Hywel struck back into the valley of the Conwy, but they were stopped not far from "
        "Llanrwst, and the men of Gwynedd chased them back into Ceredigion.[[cite:f21c-lloyd1-idwal]]",
        "## The Brothers of Gwynedd",
        "Left to themselves, the two brothers who had won Gwynedd together could not share it. In AD 969 Ieuaf was taken "
        "prisoner by his brother Iago, and Lloyd thought he stayed a captive until AD 988.[[cite:f21c-lloyd1-idwal]]",
        "Iago held on through a setback in AD 974, but in AD 979 he was himself taken captive by Ieuaf’s son, and Hywel ab "
        "Ieuaf became king of Gwynedd.[[cite:f21c-lloyd1-idwal]]",
        "## The Kings at Chester",
        "Between these years Wales also had to deal with a powerful English king. In AD 973 Edgar gathered a great fleet "
        "at Chester, the ‘city of the legion’, and both the Welsh and the English chronicles remember it. Six kings, or "
        "eight in a fuller account, met him there and swore to be faithful to him and to stand with him by sea and by "
        "land.[[cite:f21c-lloyd1-idwal]]",
        "Lloyd thought it very likely that Welsh kings were among them, though only one can be named with confidence: "
        "the ‘Jacob’ of the English writer Florence, who is surely Iago ab Idwal, Custennin’s father.[[cite:f21c-lloyd1-idwal]] "
        "The famous picture of the eight kings rowing Edgar along the Dee he thought a romantic colouring of the plain "
        "fact that they came to Chester.[[cite:f21c-lloyd1-idwal]]",
        "Edgar, Lloyd wrote, was an active and vigorous king, and his fleet made him especially formidable to the Cymry. "
        "Lloyd called this whole part of his history ‘The Age of the Sea-Rovers’, and Hirbarth belongs to it: a fight "
        "for Gwynedd in which a Norse sea-king and his fleet came to the help of a Welsh prince, and in which the men of "
        "Gwynedd under Hywel ab Ieuaf won the day.[[cite:f21c-lloyd1-idwal]]",
        "## After Hirbarth",
        "After the battle Hywel ab Ieuaf reigned for six years, and when he died "
        "in AD 985 his brother Cadwallon followed him. Then in AD 986 Maredudd ab Owain of Deheubarth came north and "
        "joined Gwynedd to the south.[[cite:f21c-lloyd1-idwal]]",
        "So the field of Hirbarth closed the long quarrel among the heirs of Idwal Foel, which had begun when the two "
        "brothers who won at Carno fell out, and it left the kingdom in the hands of Ieuaf’s sons.[[cite:f21c-lloyd1-idwal]]",
    ],
    cy=[
        "## Carno a meibion Idwal",
        "Roedd gwreiddiau’r frwydr am Fôn a ddechreuodd yn Hirbarth genhedlaeth ynghynt, pan enillodd tŷ Idwal Foel ei "
        "deyrnas yn ôl gyntaf. Wedi marw Hywel Dda taflodd gwŷr Gwynedd reolaeth y de dan Iago ac Ieuaf, meibion Idwal "
        "Foel.[[cite:f21c-lloyd1-idwal]]",
        "Cyfarfuant â meibion Hywel yn Nant Carno, yn Arwystli, ar ffin y gogledd a’r de, ac ennill. Ysgrifenna Lloyd fod "
        "y fuddugoliaeth wedi’u sicrhau yng Ngwynedd, ac efallai ym Mhowys hefyd.[[cite:f21c-lloyd1-idwal]]",
        "Ni ddaeth y rhyfel rhwng y ddau dŷ i ben ar unwaith. Yn 952 OC arweiniodd Iago ac Ieuaf eu gwŷr cyn belled i’r de "
        "â Dyfed. Yn 954 OC tarodd meibion Hywel yn ôl i ddyffryn Conwy, ond fe’u hataliwyd heb fod ymhell o Lanrwst, ac "
        "ymlidiodd gwŷr Gwynedd hwy yn ôl i Geredigion.[[cite:f21c-lloyd1-idwal]]",
        "## Brodyr Gwynedd",
        "Wedi’u gadael iddynt eu hunain, ni allai’r ddau frawd a enillodd Wynedd gyda’i gilydd ei rhannu. Yn 969 OC "
        "daliwyd Ieuaf yn garcharor gan ei frawd Iago, a chredai Lloyd iddo aros yn gaeth hyd 988 OC.[[cite:f21c-lloyd1-idwal]]",
        "Daliodd Iago ei afael drwy golled yn 974 OC, ond yn 979 OC fe’i daliwyd yntau gan fab Ieuaf, a daeth Hywel ab "
        "Ieuaf yn frenin Gwynedd.[[cite:f21c-lloyd1-idwal]]",
        "## Y brenhinoedd yng Nghaer",
        "Yn y blynyddoedd hyn roedd yn rhaid i Gymru hefyd ymdrin â brenin Seisnig grymus. Yn 973 OC casglodd Edgar lynges "
        "fawr yng Nghaer, ‘dinas y lleng’, ac mae croniclau Cymru a Lloegr fel ei gilydd yn ei chofio. Cyfarfu chwe "
        "brenin, neu wyth mewn adroddiad llawnach, ag ef yno a thyngu i fod yn ffyddlon iddo a sefyll gydag ef ar fôr a "
        "thir.[[cite:f21c-lloyd1-idwal]]",
        "Credai Lloyd ei bod yn debygol iawn fod brenhinoedd Cymreig yn eu plith, er mai dim ond un y gellir ei enwi’n "
        "hyderus: ‘Jacob’ yr awdur Seisnig Florence, sydd yn sicr yn Iago ab Idwal, tad Custennin.[[cite:f21c-lloyd1-idwal]] "
        "Credai mai lliw rhamantus ar y ffaith blaen iddynt ddod i Gaer oedd y darlun enwog o’r wyth brenin yn rhwyfo Edgar "
        "ar hyd afon Dyfrdwy.[[cite:f21c-lloyd1-idwal]]",
        "Roedd Edgar, medd Lloyd, yn frenin egnïol a grymus, a gwnâi ei lynges ef yn arbennig o ofnadwy i’r Cymry. Rhoddodd "
        "Lloyd y teitl ‘The Age of the Sea-Rovers’ i’r rhan gyfan hon o’i hanes, ac mae Hirbarth yn perthyn iddi: brwydr dros "
        "Wynedd lle daeth brenin môr Llychlynnaidd a’i lynges i helpu tywysog Cymreig, a lle’r enillodd gwŷr Gwynedd dan "
        "Hywel ab Ieuaf y dydd.[[cite:f21c-lloyd1-idwal]]",
        "## Wedi Hirbarth",
        "Wedi’r frwydr teyrnasodd Hywel ab Ieuaf am chwe blynedd, a phan fu "
        "farw yn 985 OC dilynodd ei frawd Cadwallon ef. Yna yn 986 OC daeth Maredudd ab Owain o’r Deheubarth i’r gogledd "
        "ac uno Gwynedd â’r de.[[cite:f21c-lloyd1-idwal]]",
        "Felly caeodd maes Hirbarth yr hen gweryl ymhlith etifeddion Idwal Foel, a ddechreuodd pan aeth y ddau frawd a "
        "enillodd yng Ngharno benben, a gadawodd y deyrnas yn nwylo meibion Ieuaf.[[cite:f21c-lloyd1-idwal]]",
    ],
)


# ================================================================ battles/the-siege-of-carmarthen-and-the-bridge-on-the-tywi
ADD["battle:carmarthen1233"] = dict(
    en=[
        "## Why the War Began",
        "The siege of Carmarthen was one part of a much wider war, and its story begins far from the Tywi. In the "
        "summer of 1233 Richard Marshal, Earl of Pembroke, whom Lloyd calls ‘a gallant and high-minded knight’, came to "
        "an open quarrel with the foreign party that then ruled at the court of Henry III.[[cite:f21c-lloyd2-1233]]",
        "The king laid siege to the earl’s castle of Usk on 6 September and failed to take it. When Earl Richard won Usk "
        "back by force and his friends in Glamorgan stormed Cardiff Castle, Llywelyn ab Iorwerth took his side, and war "
        "broke out along the whole March, in which, Lloyd writes, ‘the Welsh acted with the Marshall interest and the "
        "knights of Glamorgan’.[[cite:f21c-lloyd2-1233]]",
        "## A Winter of Victories",
        "At first the war went well for the allies. The earl won Abergavenny, Newport and Monmouth as well as his own "
        "castles of Usk, Caerleon and Chepstow. At dawn on 11 November his men raided the king’s camp at Grosmont and "
        "forced Henry to retire, and on 26 December he beat John of Monmouth in a pitched battle near that town.[[cite:f21c-lloyd2-1233]]",
        "Llywelyn meanwhile besieged Brecon for a month with engines of war, burned the town, though the castle held, "
        "and in January 1234 he and the earl carried the war along the border as far as Shrewsbury.[[cite:f21c-lloyd2-1233]] "
        "It was while their allies held the east that the princes of the south turned on Carmarthen.",
        "## The Fleet from Bristol",
        "The bridge over the Tywi was meant to cut the town off from the sea, and it was from the sea that help came. In "
        "March 1234 the king sent the experienced soldier Henry de Turbeville with a fleet from Bristol to raise the "
        "siege. He was made constable of Carmarthen on 17 March, and ten days later the men of Bristol were ordered to "
        "send him corn, beans, peas, bacon, salt and wine for the castle.[[cite:f21c-lloyd2-1233]]",
        "The bridge was broken, and with the town supplied from the sea the siege of Carmarthen was over.[[cite:f21c-lloyd2-1233]]",
        "Rhys Gryg, mortally wounded at Carmarthen, died at Llandeilo Fawr and was buried in St Davids Cathedral. He "
        "did not go unsung. His elegy was made by the poet Dewi Mynyw, or it may be by Y Prydydd Bychan.[[cite:f21c-lloyd2-1233]]",
        "## The Truce of Brockton",
        "By then the whole war was drawing to its end. Edmund Rich, chosen as the new Archbishop of Canterbury, sent the bishops "
        "of Lichfield and Rochester to Llywelyn as peacemakers. On 6 March Llywelyn agreed a truce at Brockton, near "
        "Bishop’s Castle, and the king confirmed it on the 28th. In June there was a peace for all, and the way was open "
        "to the Pact of Middle.[[cite:f21c-lloyd2-1233]]",
        "For the house of Dinefwr the siege had been costly. Its princes had fought for three months beside the Tywi as "
        "part of Llywelyn’s war, and in Rhys Gryg it gave one of its bravest sons to that war.[[cite:f21c-lloyd2-1233]]",
    ],
    cy=[
        "## Pam y dechreuodd y rhyfel",
        "Un rhan o ryfel llawer ehangach oedd gwarchae Caerfyrddin, ac mae ei stori’n dechrau ymhell o Dywi. Yn haf 1233 "
        "daeth Richard Marshal, iarll Penfro, a eilw Lloyd yn farchog dewr ac uchelfrydig, i ffrae agored â’r blaid estron "
        "a reolai lys Harri III bryd hynny.[[cite:f21c-lloyd2-1233]]",
        "Gwarchaeodd y brenin ar gastell yr iarll ym Mrynbuga ar 6 Medi a methu ei gymryd. Pan adenillodd yr Iarll "
        "Richard Frynbuga drwy rym ac y cymerodd ei gyfeillion ym Morgannwg Gastell Caerdydd drwy ymosod, ochrodd Llywelyn "
        "ab Iorwerth ag ef, a thorrodd rhyfel allan ar hyd yr holl Fers, lle gweithredai’r Cymry, medd Lloyd, gyda phlaid y "
        "Marshal a marchogion Morgannwg.[[cite:f21c-lloyd2-1233]]",
        "## Gaeaf o fuddugoliaethau",
        "Ar y dechrau aeth y rhyfel yn dda i’r cynghreiriaid. Enillodd yr iarll y Fenni, Casnewydd a Threfynwy yn ogystal "
        "â’i gestyll ei hun ym Mrynbuga, Caerllion a Chas-gwent. Ar doriad gwawr ar 11 Tachwedd ymosododd ei wŷr ar wersyll "
        "y brenin yn y Grysmwnt a gorfodi Harri i encilio, ac ar 26 Rhagfyr trechodd John o Drefynwy mewn brwydr ger y dref "
        "honno.[[cite:f21c-lloyd2-1233]]",
        "Yn y cyfamser gwarchaeodd Llywelyn ar Aberhonddu am fis â pheiriannau rhyfel, llosgi’r dref, er i’r castell "
        "ddal, ac ym mis Ionawr 1234 cariodd ef a’r iarll y rhyfel ar hyd y ffin cyn belled ag Amwythig.[[cite:f21c-lloyd2-1233]] "
        "Tra daliai eu cynghreiriaid y dwyrain y trodd tywysogion y de ar Gaerfyrddin.",
        "## Y llynges o Fryste",
        "Bwriad y bont dros Dywi oedd torri’r dref i ffwrdd o’r môr, ac o’r môr y daeth cymorth. Ym mis Mawrth 1234 "
        "anfonodd y brenin y milwr profiadol Henry de Turbeville gyda llynges o Fryste i godi’r gwarchae. Fe’i gwnaed yn "
        "gwnstabl Caerfyrddin ar 17 Mawrth, a deng niwrnod yn ddiweddarach gorchmynnwyd gwŷr Bryste i anfon ŷd, ffa, pys, "
        "cig moch, halen a gwin iddo i’r castell.[[cite:f21c-lloyd2-1233]]",
        "Torrwyd y bont, a chyda’r dref wedi’i chyflenwi o’r môr roedd gwarchae Caerfyrddin ar ben.[[cite:f21c-lloyd2-1233]]",
        "Bu farw Rhys Gryg, a glwyfwyd yn angheuol yng Nghaerfyrddin, yn Llandeilo Fawr a’i gladdu yn Eglwys Gadeiriol "
        "Tyddewi. Nid aeth heb ei ganu. Gwnaed ei farwnad gan y bardd Dewi Mynyw, neu efallai gan y Prydydd Bychan.[[cite:f21c-lloyd2-1233]]",
        "## Cadoediad Brockton",
        "Erbyn hynny roedd yr holl ryfel yn tynnu at ei derfyn. Anfonodd Edmund Rich, a ddewiswyd yn archesgob newydd Caergaint, esgobion "
        "Lichfield a Rochester at Lywelyn yn heddychwyr. Ar 6 Mawrth cytunodd Llywelyn ar gadoediad yn Brockton, ger "
        "Bishop’s Castle, a chadarnhaodd y brenin ef ar yr 28ain. Ym mis Mehefin bu heddwch i bawb, ac roedd y ffordd yn "
        "agored i Gytundeb Middle.[[cite:f21c-lloyd2-1233]]",
        "I dŷ Dinefwr bu’r gwarchae’n gostus. Roedd ei dywysogion wedi ymladd am dri mis wrth Dywi yn rhan o ryfel "
        "Llywelyn, ac yn Rhys Gryg rhoddodd un o’i feibion dewraf i’r rhyfel hwnnw.[[cite:f21c-lloyd2-1233]]",
    ],
)


# ================================================================ battles/hehil-garth-maelog-and-pencon
_c("f21c-lloyd1-annals", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 159 (note to chapter V), 197–198 and 231",
   ("J. E. Lloyd, Longmans, Green, 1911; Internet Archive", "J. E. Lloyd, Longmans, Green, 1911; Internet Archive"),
   ("Harleian MS 3859, which once belonged to the abbey of Montauban in the south of France, holds a copy of the "
    "Historia Brittonum, followed by Latin annals, genealogies of Welsh and Cumbrian princes, a list of British cities and "
    "De Mirabilibus Britanniae; it is copied from an older manuscript in the Hiberno-Saxon hand which may be confidently "
    "assigned to the end of the tenth century, since the chief pedigree is that of Owain ap Hywel Dda (d. 988) and the "
    "annals end in his reign, and the Welsh names are uniformly in their Old Welsh form; it is ‘a tenth-century "
    "contribution to the history of Wales’, and its annals and genealogies are ‘of high value’; printed with scrupulous "
    "care by Phillimore in Y Cymmrodor IX; in the Rolls Series edition of 1860 it is MS A, combined with MSS B and C of the "
    "thirteenth century (p. 159); Lloyd quotes the annal for 722 from Cymmrodor IX, p. 160 (p. 197, note 15). Under Offa (757–796) the struggle with the English emerges again; a "
    "battle of Hereford between Welsh and English is recorded under 760, ‘Bellum inter brittones et saxones, id est gueith "
    "hirford’; Harleian MS 3859 couples Offa’s name with raids on Welsh territory in 778 and 784; the dyke he raised along "
    "the border at enormous cost must be looked on as a deliberate closing of the era of conquest (pp. 197–198). The "
    "successors of Cadwaladr seem to have ruled little beyond Anglesey; Aberffraw became the ‘principal seat’ of Gwynedd; "
    "Rhodri Molwynog’s death is recorded under 754, ‘Rotri rex brittonum moritur’ (p. 231).",
    "Roedd Llawysgrif Harley 3859 unwaith yn eiddo i abaty Montauban yn ne Ffrainc; mae ynddi gopi o’r Historia "
    "Brittonum, ac wedyn annalau Lladin, achau tywysogion Cymru a Chymbria, rhestr o ddinasoedd Prydain a De Mirabilibus "
    "Britanniae; fe’i copïwyd o lawysgrif hŷn yn y llaw Hiberno-Sacsonaidd y gellir ei dyddio’n hyderus i ddiwedd y "
    "ddegfed ganrif, gan mai ach Owain ap Hywel Dda (m. 988) yw’r brif ach a bod yr annalau’n gorffen yn ei deyrnasiad, "
    "ac mae’r enwau Cymraeg i gyd yn eu ffurf Hen Gymraeg; mae’n gyfraniad o’r ddegfed ganrif i hanes Cymru, a’i "
    "hannalau a’i hachau o werth uchel; argraffwyd hi’n ofalus iawn gan Phillimore yn Y Cymmrodor IX; yn argraffiad y Rolls Series yn 1860 hi yw Llawysgrif A, wedi’i chyfuno â Llawysgrifau B a C o’r drydedd ganrif ar ddeg (t. 159); dyfynna Lloyd anal 722 o Cymmrodor IX, t. 160 (t. 197, nodyn 15). Dan Offa "
    "(757–796) daw’r ymdrech â’r Saeson i’r golwg eto; cofnodir brwydr Henffordd rhwng Cymry a Saeson dan 760, ‘gueith "
    "hirford’; mae Llawysgrif Harley 3859 yn cysylltu enw Offa â chyrchoedd ar dir Cymru yn 778 a 784; rhaid ystyried y "
    "clawdd a gododd ar hyd y ffin ar gost enfawr yn gau bwriadol ar oes y goresgyn (tt. 197–198). Ymddengys na "
    "theyrnasai olynwyr Cadwaladr fawr y tu hwnt i Fôn; daeth Aberffraw yn ‘eisteddfa arbennig’ Gwynedd; cofnodir marw "
    "Rhodri Molwynog dan 754, ‘Rotri rex brittonum moritur’ (t. 231)."),
   "https://archive.org/details/historyofwalesfr01lloyuoft/page/159")

_c("f21c-wcd-rhodri", ("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary"),
   "A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, entry Rhodri Molwynog ab Idwal Iwrch",
   ("Peter C. Bartrum, National Library of Wales, 1993", "Peter C. Bartrum, Llyfrgell Genedlaethol Cymru, 1993"),
   ("Of the line of the kings and princes of Gwynedd, father of Cynan Dindaethwy; his cognomen appears as maelwynawc, "
    "molwynawc and malwynawc, and Molwynog became the standard form; Idris Foster suggested to Bartrum that it was "
    "probably for moelwynog, ‘bald and gray’; Brut y Tywysogion implies that he began to reign in 730; his death is "
    "recorded in Annales Cambriae in 754, where he is called Rotri rex Brittonum; he perhaps ruled a much reduced domain, "
    "probably not beyond Anglesey.",
    "O linach brenhinoedd a thywysogion Gwynedd, tad Cynan Dindaethwy; ceir ei epithet fel maelwynawc, molwynawc a "
    "malwynawc, a daeth Molwynog yn ffurf safonol; awgrymodd Idris Foster i Bartrum mai moelwynog, ‘moel a llwyd’, "
    "ydoedd mae’n debyg; mae Brut y Tywysogion yn awgrymu iddo ddechrau teyrnasu yn 730; cofnodir ei farw yn Annales "
    "Cambriae yn 754, lle’i gelwir yn Rotri rex Brittonum; efallai mai teyrnas fach iawn oedd ganddo, nid y tu hwnt i "
    "Fôn mae’n debyg."),
   "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000")

ADD["battle:y722"] = dict(
    en=[
        "## The Book That Kept the Annal",
        "Beli, the three victories and the North are all kept in one book, and its story is part of theirs. The "
        "oldest copy of the Welsh Annals is in Harleian Manuscript 3859, which once belonged "
        "to the abbey of Montauban in the south of France.[[cite:f21c-lloyd1-annals]]",
        "It holds a copy of the Historia Brittonum, then the Latin annals, then the pedigrees of the princes of Wales and "
        "of the North, a list of the cities of Britain, and a tract on the wonders of the island. Lloyd showed that it "
        "was copied from an older book that can be dated with confidence to the end of the tenth century, for its chief "
        "pedigree is that of Owain ap Hywel Dda, who died in AD 988, and its annals end in his reign.[[cite:f21c-lloyd1-annals]]",
        "Its Cymraeg names are all written in their Old Cymraeg forms, like the gueith and cat of the entry for AD 722. "
        "Lloyd called the whole collection ‘a tenth-century contribution to the history of Wales’, its annals and "
        "pedigrees ‘of high value’.[[cite:f21c-lloyd1-annals]]",
        "Scholars call this oldest text of the annals A, to set it apart from two later copies, B and C, written in the "
        "thirteenth century. The Harleian annals and pedigrees were printed with scrupulous care by Egerton Phillimore in "
        "the ninth volume of Y Cymmrodor, and it is from his edition that Lloyd quoted the words of AD 722.[[cite:f21c-lloyd1-annals]]",
        "## Rhodri, Bald and Grey",
        "The king whom tradition set beside the battle of Hehil has a name that has puzzled scholars. Bartrum notes "
        "that his epithet is written maelwynawc, molwynawc and malwynawc in the old pedigrees, and that Molwynog became "
        "the usual form. Idris Foster suggested that it stood for moelwynog, ‘bald and grey’.[[cite:f21c-wcd-rhodri]]",
        "Brut y Tywysogion suggests that Rhodri began to reign in AD 730, and the same Harleian annals that record the "
        "three victories call him at his death, in AD 754, Rotri rex Brittonum, Rhodri king of the Britons.[[cite:f21c-wcd-rhodri,f21c-lloyd1-annals]] "
        "By then the chief seat of his line was Aberffraw in Môn, the principal seat of Gwynedd from then on.[[cite:f21c-lloyd1-annals]]",
        "## Hereford, AD 760",
        "The Britons’ struggle on the border did not end with the victories of AD 722. Under Offa, king of Mercia from "
        "AD 757 to AD 796, it came into the light again. The same annals record under AD 760 ‘a battle between the Britons "
        "and the Saxons, that is, gueith hirford’, the battle of Hereford, once more named in Cymraeg.[[cite:f21c-lloyd1-annals]]",
        "The Harleian annals name Offa himself in raids on the lands of the Cymry in AD 778 and AD 784. Then came the "
        "great dyke he raised along the border at enormous cost, which Lloyd saw as a deliberate closing of the age of "
        "conquest.[[cite:f21c-lloyd1-annals]]",
        "The victories of AD 722 at Garth Maelog and Pencon, remembered in a few proud words of the annals, belong to the "
        "long defence of the border in the years before that dyke was raised, when the Britons of the south still "
        "fought and won.[[cite:f21c-lloyd1-annals]]",
    ],
    cy=[
        "## Y llyfr a gadwodd yr anal",
        "Cedwir Beli, y tair buddugoliaeth a’r Gogledd i gyd mewn un llyfr, ac mae ei stori’n rhan o’u stori hwy. "
        "Mae’r copi hynaf o Annales Cambriae yn Llawysgrif Harley 3859, a fu "
        "unwaith yn eiddo i abaty Montauban yn ne Ffrainc.[[cite:f21c-lloyd1-annals]]",
        "Mae ynddi gopi o’r Historia Brittonum, yna’r annalau Lladin, yna achau tywysogion Cymru a’r Gogledd, rhestr o "
        "ddinasoedd Prydain, a thraethawd ar ryfeddodau’r ynys. Dangosodd Lloyd iddi gael ei chopïo o lyfr hŷn y gellir ei "
        "ddyddio’n hyderus i ddiwedd y ddegfed ganrif, gan mai ach Owain ap Hywel Dda, a fu farw yn 988 OC, yw ei phrif "
        "ach, a bod ei hannalau’n gorffen yn ei deyrnasiad.[[cite:f21c-lloyd1-annals]]",
        "Mae ei henwau Cymraeg i gyd wedi’u hysgrifennu yn eu ffurfiau Hen Gymraeg, fel gueith a cat y cofnod am 722 OC. "
        "Galwodd Lloyd y casgliad cyfan yn gyfraniad o’r ddegfed ganrif i hanes Cymru, a’i annalau a’i achau o werth "
        "uchel.[[cite:f21c-lloyd1-annals]]",
        "Geilw ysgolheigion y testun hynaf hwn o’r annalau yn A, i’w wahaniaethu oddi wrth ddau gopi diweddarach, B a C, a "
        "ysgrifennwyd yn y drydedd ganrif ar ddeg. Argraffwyd annalau ac achau Harley yn ofalus iawn gan Egerton "
        "Phillimore yn nawfed gyfrol Y Cymmrodor, ac o’i argraffiad ef y dyfynnodd Lloyd eiriau 722 OC.[[cite:f21c-lloyd1-annals]]",
        "## Rhodri, moel a llwyd",
        "Mae gan y brenin a osododd traddodiad wrth ochr brwydr Hehil enw sydd wedi drysu ysgolheigion. Noda Bartrum fod ei "
        "epithet wedi’i ysgrifennu’n maelwynawc, molwynawc a malwynawc yn yr hen achau, ac mai Molwynog a ddaeth yn ffurf "
        "arferol. Awgrymodd Idris Foster mai moelwynog, ‘moel a llwyd’, ydoedd.[[cite:f21c-wcd-rhodri]]",
        "Mae Brut y Tywysogion yn awgrymu i Rodri ddechrau teyrnasu yn 730 OC, ac mae’r un annalau Harley sy’n cofnodi’r "
        "tair buddugoliaeth yn ei alw, adeg ei farw yn 754 OC, yn Rotri rex Brittonum, Rhodri brenin y Brythoniaid.[[cite:f21c-wcd-rhodri,f21c-lloyd1-annals]] "
        "Erbyn hynny prif eisteddfa ei linach oedd Aberffraw ym Môn, prif eisteddfa Gwynedd o hynny ymlaen.[[cite:f21c-lloyd1-annals]]",
        "## Henffordd, 760 OC",
        "Ni ddaeth ymdrech y Brythoniaid ar y ffin i ben gyda buddugoliaethau 722 OC. Dan Offa, brenin Mersia o 757 OC hyd "
        "796 OC, daeth i’r golwg eto. Cofnoda’r un annalau dan 760 OC ‘frwydr rhwng y Brythoniaid a’r Saeson, sef gueith "
        "hirford’, brwydr Henffordd, a enwir unwaith eto yn Gymraeg.[[cite:f21c-lloyd1-annals]]",
        "Mae annalau Harley yn enwi Offa ei hun mewn cyrchoedd ar diroedd y Cymry yn 778 OC a 784 OC. Yna daeth y clawdd "
        "mawr a gododd ar hyd y ffin ar gost enfawr, a welai Lloyd yn gau bwriadol ar oes y goresgyn.[[cite:f21c-lloyd1-annals]]",
        "Mae buddugoliaethau 722 OC yng Ngarth Maelog a Phencon, a gofir mewn ychydig eiriau balch yn yr annalau, yn "
        "perthyn i amddiffyn hir y ffin yn y blynyddoedd cyn codi’r clawdd hwnnw, pan oedd Brythoniaid y de yn dal i "
        "ymladd ac ennill.[[cite:f21c-lloyd1-annals]]",
    ],
)


# ================================================================ battles/fitzroy-and-the-sir-galahad
_c("f21c-merco-fitzroy", ("MercoPress", "MercoPress"),
   "Fitzroy air attack: Britain’s major loss in a single incident in the Falklands War",
   ("MercoPress, 10 June 2022", "MercoPress, 10 Mehefin 2022"),
   ("On 8 June 1982 Argentine Skyhawk jets bombed the Royal Fleet Auxiliary ships Sir Galahad and Sir Tristram near "
    "Fitzroy; Sir Galahad was preparing to land troops at Port Pleasant, near Fitzroy settlement, when she was hit and set "
    "on fire; the deadliest single incident for British forces in the conflict; on Sir Galahad 32 Welsh Guards, 11 other "
    "soldiers and 5 civilian crew died, and on Sir Tristram 2 Hong Kong Chinese crewmen, fifty lives in all; the troops, "
    "the Welsh Guards among them, were below deck; Captain Philip Roberts tried to get everyone to the upper deck and then "
    "used the ship’s broadcast to order ‘abandon ship, abandon ship’; on 8 June 2022, exactly forty years on, wreaths were "
    "laid at the Fitzroy memorial on behalf of the Falkland Islanders, and services were held in Southampton; John Hood, "
    "a purser on Sir Galahad, said it matters to veterans to ‘remember those that didn’t make it and what could have been "
    "for them’.",
    "Ar 8 Mehefin 1982 bomiodd awyrennau Skyhawk o’r Ariannin longau Sir Galahad a Sir Tristram o’r Llynges Frenhinol "
    "Gynorthwyol ger Fitzroy; roedd Sir Galahad yn paratoi i lanio milwyr ym Mhort Pleasant, ger anheddiad Fitzroy, pan "
    "gafodd ei tharo a’i rhoi ar dân; y digwyddiad unigol mwyaf marwol i luoedd Prydain yn y rhyfel; ar Sir Galahad bu "
    "farw 32 o Warchodlu Cymreig, 11 o filwyr eraill a 5 o’r criw sifil, ac ar Sir Tristram 2 o griw Tsieineaidd o Hong "
    "Kong, hanner cant i gyd; roedd y milwyr, y Gwarchodlu Cymreig yn eu plith, dan y dec; ceisiodd y Capten Philip "
    "Roberts gael pawb i’r dec uchaf ac yna defnyddio system ddarlledu’r llong i orchymyn ‘abandon ship’; ar 8 Mehefin "
    "2022, union ddeugain mlynedd wedyn, gosodwyd torchau wrth gofeb Fitzroy ar ran pobl Ynysoedd y Falklands, a "
    "chynhaliwyd gwasanaethau yn Southampton; dywedodd John Hood, pyrser ar Sir Galahad, ei bod yn bwysig i’r cyn-filwyr "
    "gofio’r rhai na ddaeth adref."),
   "https://en.mercopress.com/2022/06/10/fitzroy-air-attack-britain-s-major-loss-in-a-single-incident-in-the-falklands-war")

_c("f21c-nam-wg", ("National Army Museum", "Amgueddfa Genedlaethol y Fyddin"), "Welsh Guards",
   ("National Army Museum, London", "Amgueddfa Genedlaethol y Fyddin, Llundain"),
   ("Formed in February 1915 by order of Lord Kitchener and by Royal Warrant, the last of the five regiments of Foot "
    "Guards to come into being; on 1 March 1915, St David’s Day, it mounted guard at Buckingham Palace for the first time, "
    "then sailed for France, first in action at Loos in September 1915; in the Second World War its battalions fought at "
    "Boulogne and Arras in 1940, in North Africa and Italy, and with the Guards Armoured Division were the first troops to "
    "re-enter Brussels in September 1944; after 1945 the 1st Battalion served in Palestine, Germany, Egypt, Aden and "
    "Cyprus; in 1982 the regiment arrived in the Falklands on board RFA Sir Galahad, which was attacked at Bluff Cove on 8 "
    "June, and 32 Welsh Guardsmen were killed; the unit went on to play a full part in retaking the islands; later service "
    "in Bosnia, Iraq and Afghanistan, and in May 2010 it was the first British unit to march through Moscow, at the "
    "parade for the 65th anniversary of VE Day.",
    "Ffurfiwyd ym mis Chwefror 1915 ar orchymyn yr Arglwydd Kitchener a thrwy Warant Frenhinol, yr olaf o bum catrawd y "
    "Gwarchodlu Troed i ddod i fod; ar 1 Mawrth 1915, Dydd Gŵyl Dewi, gwarchododd Balas Buckingham am y tro cyntaf, ac "
    "yna hwylio i Ffrainc, a bu yn y frwydr gyntaf yn Loos ym mis Medi 1915; yn yr Ail Ryfel Byd ymladdodd ei bataliynau "
    "yn Boulogne ac Arras yn 1940, yng Ngogledd Affrica a’r Eidal, a chyda’r Adran Arfog Gwarchodlu hwy oedd y milwyr "
    "cyntaf i ailfynd i mewn i Frwsel ym mis Medi 1944; wedi 1945 gwasanaethodd y Bataliwn 1af ym Mhalesteina, yr Almaen, "
    "yr Aifft, Aden a Chyprus; yn 1982 cyrhaeddodd y gatrawd y Falklands ar fwrdd RFA Sir Galahad, yr ymosodwyd arni ym "
    "Mae Bluff ar 8 Mehefin, a lladdwyd 32 o Warchodwyr Cymreig; aeth yr uned ymlaen i chwarae rhan lawn yn adennill yr "
    "ynysoedd; gwasanaeth diweddarach yn Bosnia, Irac ac Affganistan, ac ym mis Mai 2010 hi oedd yr uned Brydeinig gyntaf "
    "i orymdeithio drwy Moscow, yng ngorymdaith 65 mlynedd Diwrnod VE."),
   "https://www.nam.ac.uk/explore/welsh-guards")

ADD["battle:falklands"] = dict(
    en=[
        "## The Men Below Deck",
        "Simon Weston’s story is one among many, and the others deserve to be told beside it. When the bombs struck, "
        "the Sir Galahad was preparing to land her troops at Port Pleasant, near the settlement of Fitzroy, and the "
        "soldiers, the Welsh Guards among them, were below deck.[[cite:f21c-merco-fitzroy]]",
        "Her captain, Philip Roberts, tried to get everyone up to the top deck, and then he took the microphone "
        "of the ship’s broadcast and ordered ‘abandon ship, abandon ship’.[[cite:f21c-merco-fitzroy]]",
        "On the Sir Galahad 32 Welsh Guardsmen died, with 11 other soldiers and 5 of the ship’s civilian crew. Her sister "
        "ship, the Sir Tristram, was bombed in the same attack, and two of her Hong Kong Chinese crewmen were killed. It "
        "was the greatest loss of life in a single attack suffered by the British forces in the whole war.[[cite:f21c-merco-fitzroy]]",
        "## A Regiment Born on St David’s Day",
        "The Welsh Guards who sailed south were heirs to a proud history. The regiment was formed in February 1915, the "
        "last of the five regiments of Foot Guards, and on St David’s Day, 1 March 1915, it mounted guard at Buckingham "
        "Palace for the first time before sailing for France.[[cite:f21c-nam-wg]]",
        "Its men fought at Loos that September, and in the Second World War at Boulogne and Arras, in North Africa and "
        "in Italy. In September 1944 the Welsh Guards of the Guards Armoured Division were the first troops to enter "
        "Brussels again, after an advance of a hundred miles in a single day.[[cite:f21c-nam-wg,b3m-wg-history]]",
        "## Back into the Fight",
        "The loss at Fitzroy did not end the regiment’s part in the war. The National Army Museum records that, after "
        "the attack, the Welsh Guards went on to play a full part in retaking the islands.[[cite:f21c-nam-wg]] In the years since, the "
        "regiment has served in Bosnia, Iraq and Afghanistan, and in May 2010 it became the first British unit to march "
        "through Moscow, at the parade for the 65th anniversary of VE Day.[[cite:f21c-nam-wg]]",
        "The wounded were cared for with great skill. Simon Weston was flown to Ajax Bay, and on the hospital ship "
        "Uganda the surgeons saved his sight. He came home by way of Montevideo and Ascension Island, and at RAF Lyneham "
        "his mother and grandmother were waiting for him. In the years since he has gone back to the Falklands five "
        "times.[[cite:f16a-ashcroft-weston]]",
        "## Remembered at Fitzroy",
        "A memorial to the Welsh Guards stands at Fitzroy. On 8 June 2022, forty years to the day after the attack, "
        "wreaths were laid there on behalf of the people of the Falkland Islands, and services were held at the same "
        "time in Southampton, from where the Guardsmen had sailed on the QE2.[[cite:f21c-merco-fitzroy,b3j-ashcroft-galahad]]",
        "John Hood, who had been a purser on the Sir Galahad, said that it matters to the veterans to ‘remember those "
        "that didn’t make it and what could have been for them’.[[cite:f21c-merco-fitzroy]]",
        "The Guardsmen who died off Fitzroy were young men of Wales and of its regiment, and forty years on they were still "
        "remembered with honour, in the Falklands and at home.[[cite:f21c-merco-fitzroy,f21c-nam-wg]]",
    ],
    cy=[
        "## Y gwŷr dan y dec",
        "Un stori ymhlith llawer yw stori Simon Weston, ac mae’r lleill yn haeddu cael eu hadrodd wrth ei hochr. Pan "
        "drawodd y bomiau, roedd y Sir Galahad yn paratoi i lanio ei milwyr ym Mhort Pleasant, ger anheddiad Fitzroy, ac "
        "roedd y milwyr, y Gwarchodlu Cymreig yn eu plith, dan y dec.[[cite:f21c-merco-fitzroy]]",
        "Ceisiodd ei chapten, Philip Roberts, gael pawb i fyny i’r dec uchaf, ac yna cymerodd feicroffon system "
        "ddarlledu’r llong a gorchymyn ‘abandon ship, abandon ship’.[[cite:f21c-merco-fitzroy]]",
        "Ar y Sir Galahad bu farw 32 o Warchodwyr Cymreig, gydag 11 o filwyr eraill a 5 o griw sifil y llong. Bomiwyd ei "
        "chwaer-long, y Sir Tristram, yn yr un ymosodiad, a lladdwyd dau o’i chriw Tsieineaidd o Hong Kong. Dyma’r golled "
        "fwyaf o fywydau mewn un ymosodiad a ddioddefodd lluoedd Prydain yn yr holl ryfel.[[cite:f21c-merco-fitzroy]]",
        "## Catrawd a anwyd ar Ddydd Gŵyl Dewi",
        "Roedd y Gwarchodlu Cymreig a hwyliodd i’r de yn etifeddion hanes balch. Ffurfiwyd y gatrawd ym mis Chwefror "
        "1915, yr olaf o bum catrawd y Gwarchodlu Troed, ac ar Ddydd Gŵyl Dewi, 1 Mawrth 1915, gwarchododd Balas "
        "Buckingham am y tro cyntaf cyn hwylio i Ffrainc.[[cite:f21c-nam-wg]]",
        "Ymladdodd ei gwŷr yn Loos y mis Medi hwnnw, ac yn yr Ail Ryfel Byd yn Boulogne ac Arras, yng Ngogledd Affrica ac "
        "yn yr Eidal. Ym mis Medi 1944 Gwarchodlu Cymreig yr Adran Arfog Gwarchodlu oedd y milwyr cyntaf i fynd i mewn i "
        "Frwsel eto, wedi symud ymlaen gan milltir mewn un diwrnod.[[cite:f21c-nam-wg,b3m-wg-history]]",
        "## Yn ôl i’r frwydr",
        "Ni ddaeth y golled yn Fitzroy â rhan y gatrawd yn y rhyfel i ben. Mae Amgueddfa Genedlaethol y Fyddin yn cofnodi "
        "i’r Gwarchodlu Cymreig, wedi’r ymosodiad, fynd ymlaen i chwarae rhan lawn yn adennill yr ynysoedd.[[cite:f21c-nam-wg]] Yn y blynyddoedd ers hynny mae’r "
        "gatrawd wedi gwasanaethu yn Bosnia, Irac ac Affganistan, ac ym mis Mai 2010 hi oedd yr uned Brydeinig gyntaf i "
        "orymdeithio drwy Moscow, yng ngorymdaith 65 mlynedd Diwrnod VE.[[cite:f21c-nam-wg]]",
        "Gofalwyd am y clwyfedigion yn fedrus iawn. Hedfanwyd Simon Weston i Ajax Bay, ac ar y llong ysbyty Uganda "
        "achubodd y llawfeddygon ei olwg. Daeth adref drwy Montevideo ac Ynys Ascension, ac yn RAF Lyneham roedd ei fam "
        "a’i nain yn aros amdano. Yn y blynyddoedd ers hynny mae wedi mynd yn ôl i’r Falklands bum gwaith.[[cite:f16a-ashcroft-weston]]",
        "## Cofio yn Fitzroy",
        "Saif cofeb i’r Gwarchodlu Cymreig yn Fitzroy. Ar 8 Mehefin 2022, deugain mlynedd i’r diwrnod wedi’r ymosodiad, "
        "gosodwyd torchau yno ar ran pobl Ynysoedd y Falklands, a chynhaliwyd gwasanaethau ar yr un pryd yn Southampton, "
        "lle hwyliodd y Gwarchodwyr ar y QE2.[[cite:f21c-merco-fitzroy,b3j-ashcroft-galahad]]",
        "Dywedodd John Hood, a fu’n byrser ar y Sir Galahad, ei bod yn bwysig i’r cyn-filwyr ‘remember those that didn’t "
        "make it and what could have been for them’.[[cite:f21c-merco-fitzroy]]",
        "Gwŷr ifanc Cymru a’i chatrawd oedd y Gwarchodwyr a fu farw ger Fitzroy, a deugain mlynedd wedyn roeddent yn dal i "
        "gael eu cofio ag anrhydedd, yn y Falklands a gartref.[[cite:f21c-merco-fitzroy,f21c-nam-wg]]",
    ],
)


# ================================================================ places/llanystumdwy
ADD["place:llanystumdwy"] = dict(
    en=[
        "## The Bend of the Two Rivers",
        "Jan Morris and Gŵyl Drama Wil Sam belong to the village’s newest chapter, but its name is much older. "
        "Samuel Lewis gave it as ‘the church on the windings of the river Dwy’; ystum is a bend or a curve, and another "
        "old writer read the name as the shape made by two rivers.[[cite:t3a-morgan-llanystumdwy,f13b-lewis-llanyst]]",
        "When Samuel Lewis described the parish in 1849, it held 1,241 "
        "people (from the census of 1841) on about 6,200 acres. He found the village small but very pretty, in a fine vale watered by the Dwy, "
        "the largest river in that part of the county, which was crossed by a bridge of three arches. A fair was held "
        "there every 17 April.[[cite:f13b-lewis-llanyst]]",
        "## Sir Hywel of the Axe",
        "Lewis also recorded the old houses of the parish. One was Plas Hen, the ancient home, he wrote, of Sir Hywel y "
        "Fwyall, who went with the Black Prince to Poitiers.[[cite:f13b-lewis-llanyst]]",
        "Sir Hywel was a son of Eifionydd, of the line of Collwyn. At Poitiers his axe made its mark, and the Black "
        "Prince gave it a place of honour, with food served before it every day and then given to the poor, a custom "
        "that Sir John Wynn of Gwydir said lasted until the time of Elizabeth. About 1359 Hywel became constable of "
        "Cricieth Castle, and he lived there in his last years.[[cite:g1a-dwb-hywel-fwyall]]",
        "Another house, Abercain, was once the home of the Vaughans, who traced their line to Collwyn ap Tangno, the "
        "founder of one of the fifteen tribes of Wales. Lewis named two more handsome houses, Gwynfryn and Trefan; as Plas "
        "Trefan, the second became, long afterwards, the home of the writer Jan Morris.[[cite:f13b-lewis-llanyst,pm-jmor-dwb]]",
        "## Church, Chapel and School",
        "The parish church of St John the Baptist had been almost rebuilt in 1819. Beside it the village had chapels of "
        "the Independents, the Calvinistic Methodists and the Baptists, and four Sunday schools.[[cite:f13b-lewis-llanyst]]",
        "It also had a National school, its school-house built from the funds of the rectory on land given by Sir Thomas "
        "Mostyn.[[cite:f13b-lewis-llanyst]] It was in the Llanystumdwy National School that David Lloyd George had his "
        "schooling.[[cite:pm-dlg-dwb]] When his statue by William Goscombe John was raised in Castle Square, Caernarfon, "
        "in 1921, while he was Prime Minister, one of its panels showed that village school.[[cite:g23-cadw-lg-statue]]",
        "Lewis noted one more kindness of the village: William Ellis, collector of customs at Conwy, born in "
        "Llanystumdwy, had left the interest of £1,000 to clothe twelve of its poorest people.[[cite:f13b-lewis-llanyst]]",
        "## The Earl of Dwyfor",
        "In 1888 Lloyd George married Margaret Owen, the daughter of Richard and Mary Owen of Mynydd Ednyfed, near "
        "Cricieth, and their children were Richard, Mair Eluned, Olwen, Gwilym and Megan.[[cite:pm-dlg-dwb]]",
        "In 1945 he was made Earl Lloyd-George of Dwyfor and Viscount Gwynedd.[[cite:pm-dlg-dwb]] "
        "His title named the Dwyfor, the river of his boyhood, beside which he chose to lie. The boy who had "
        "learned his letters in the village school went home to Llanystumdwy at the end, and the Dwyfor still runs below "
        "his grave.[[cite:pm-dlg-dwb]]",
    ],
    cy=[
        "## Ystum y ddwy afon",
        "Mae Jan Morris a Gŵyl Drama Wil Sam yn perthyn i bennod ddiweddaraf y pentref, ond mae ei enw yn llawer hŷn. "
        "Rhoddodd Samuel Lewis ef fel ‘yr eglwys ar droeon afon Dwy’; tro neu gromlin yw ystum, a darllenodd hen awdur "
        "arall yr enw fel y siâp a wna dwy afon.[[cite:t3a-morgan-llanystumdwy,f13b-lewis-llanyst]]",
        "Pan ddisgrifiodd Samuel Lewis y plwyf yn 1849, roedd ynddo 1,241 o "
        "bobl (yn ôl cyfrifiad 1841) ar tua 6,200 erw. Cafodd y pentref yn fach ond yn dlws iawn, mewn dyffryn hardd a ddyfrheir gan y Ddwy, "
        "afon fwyaf y rhan honno o’r sir, a phont o dri bwa drosti. Cynhelid ffair yno bob 17 Ebrill.[[cite:f13b-lewis-llanyst]]",
        "## Syr Hywel y Fwyall",
        "Cofnododd Lewis hen dai’r plwyf hefyd. Un oedd Plas Hen, hen gartref, meddai, Syr Hywel y Fwyall, a aeth gyda’r "
        "Tywysog Du i Poitiers.[[cite:f13b-lewis-llanyst]]",
        "Mab i Eifionydd oedd Syr Hywel, o linach Collwyn. Yn Poitiers gwnaeth ei fwyell ei hôl, a rhoddodd y Tywysog Du "
        "le anrhydeddus iddi, gyda bwyd yn cael ei weini o’i blaen bob dydd ac yna’i roi i’r tlodion, arfer a barhaodd, "
        "medd Syr John Wynn o Wydir, hyd amser Elisabeth. Tua 1359 daeth Hywel yn gwnstabl Castell Cricieth, a bu’n "
        "byw yno yn ei flynyddoedd olaf.[[cite:g1a-dwb-hywel-fwyall]]",
        "Roedd tŷ arall, Abercain, unwaith yn gartref i’r Fychaniaid, a olrheiniai eu llinach i Gollwyn ap Tangno, "
        "sefydlydd un o bymtheg llwyth Cymru. Enwodd Lewis ddau dŷ hardd arall, Gwynfryn a Threfan; fel Plas Trefan, daeth "
        "yr ail, ymhen hir a hwyr, yn gartref i’r awdur Jan Morris.[[cite:f13b-lewis-llanyst,pm-jmor-dwb]]",
        "## Eglwys, capel ac ysgol",
        "Roedd eglwys blwyf Sant Ioan Fedyddiwr wedi’i hailgodi bron yn llwyr yn 1819. Wrth ei hochr roedd gan y pentref "
        "gapeli’r Annibynwyr, y Methodistiaid Calfinaidd a’r Bedyddwyr, a phedair ysgol Sul.[[cite:f13b-lewis-llanyst]]",
        "Roedd ganddo hefyd ysgol Genedlaethol, a’i thŷ ysgol wedi’i godi o arian y rheithoriaeth ar dir a roddwyd gan Syr "
        "Thomas Mostyn.[[cite:f13b-lewis-llanyst]] Yn Ysgol Genedlaethol Llanystumdwy y cafodd David Lloyd George ei "
        "addysg.[[cite:pm-dlg-dwb]] Pan godwyd ei gerflun gan William Goscombe John ar y Maes yng Nghaernarfon yn 1921, tra "
        "oedd yn Brif Weinidog, dangosai un o’i baneli yr ysgol bentref honno.[[cite:g23-cadw-lg-statue]]",
        "Nododd Lewis un caredigrwydd arall yn y pentref: roedd William Ellis, casglwr tollau yng Nghonwy, a anwyd yn "
        "Llanystumdwy, wedi gadael llog £1,000 i ddilladu deuddeg o’i bobl dlotaf.[[cite:f13b-lewis-llanyst]]",
        "## Iarll Dwyfor",
        "Yn 1888 priododd Lloyd George â Margaret Owen, merch Richard a Mary Owen o Fynydd Ednyfed, ger Cricieth, a’u plant "
        "oedd Richard, Mair Eluned, Olwen, Gwilym a Megan.[[cite:pm-dlg-dwb]]",
        "Yn 1945 fe’i gwnaed yn Iarll Lloyd-George o Ddwyfor ac yn Is-iarll Gwynedd.[[cite:pm-dlg-dwb]] "
        "Enwai ei deitl y Ddwyfor, afon ei fachgendod, y dewisodd orwedd wrth ei glan. Aeth y bachgen a ddysgodd ei "
        "lythrennau yn ysgol y pentref adref i Lanystumdwy yn y diwedd, ac mae’r Ddwyfor yn dal i redeg islaw ei fedd.[[cite:pm-dlg-dwb]]",
    ],
)


# ================================================================ people/betty-campbell
_c("f21c-dwb-betty", ("DWB", "Y Bywgraffiadur"),
   "CAMPBELL, RACHEL ELIZABETH (Betty) (1934–2017), teacher and community activist",
   ("Jessey Clarke and Deleshia Clarke, Dictionary of Welsh Biography, 2022", "Jessey Clarke a Deleshia Clarke, Y Bywgraffiadur Cymreig, 2022"),
   ("She and Rupert Campbell had four children, and in time fourteen grandchildren and seventeen great-grandchildren; "
    "the headmistress’s words made her all the more determined to tackle prejudice and achieve her ambition; Butetown "
    "was one of the UK’s first multicultural communities; of her early years teaching she said, ‘They hadn’t seen a black "
    "teacher before … It was as if you could do a job, but if you are black, you were not quite as good’; she promoted "
    "the benefits of a diverse society and wanted to teach her pupils about the immigrant experience; she served as an "
    "independent councillor for Butetown; in September 2021 her statue by Eve Shepherd was unveiled outside the BBC "
    "headquarters in Central Square, Cardiff.",
    "Bu iddi hi a Rupert Campbell bedwar o blant, ac ymhen amser bedwar ar ddeg o wyrion a dau ar bymtheg o orwyrion; "
    "gwnaeth geiriau’r brifathrawes hi’n fwy penderfynol fyth i daclo rhagfarn a chyflawni ei huchelgais; roedd Tre-biwt "
    "yn un o gymunedau amlddiwylliannol cyntaf y DU; am ei blynyddoedd cynnar yn dysgu dywedodd nad oeddent wedi gweld "
    "athrawes ddu o’r blaen, ac fel petai modd gwneud swydd, ond os oeddech yn ddu nad oeddech cystal; hyrwyddai fanteision "
    "cymdeithas amrywiol a mynnai ddysgu ei disgyblion am brofiad mewnfudwyr; bu’n gynghorydd annibynnol dros Dre-biwt; ym "
    "mis Medi 2021 dadorchuddiwyd ei cherflun gan Eve Shepherd y tu allan i bencadlys y BBC yn y Sgwâr Canolog, Caerdydd."),
   "https://biography.wales/article/s14-CAMP-ELI-1934")

_c("f21c-cadw-betty", ("Cadw", "Cadw"), "Betty Campbell (1934–2017)",
   ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
   ("When she said she wanted to become a teacher she was told, ‘Oh, my dear, the problems would be insurmountable’; she "
    "said it was ‘the first time I ever cried in school. But it made me more determined; I was going to be a teacher by "
    "hook or by crook’; she was always a keen reader; one of the first six women students at Cardiff Teacher Training "
    "College; she championed multicultural education and helped to set up Black History Month; her statue is thought to "
    "be the first to a named, real woman in a public outdoor space in Wales, commissioned after a public vote from a "
    "shortlist of Welsh women; the page carries Alex Wharton’s poem ‘Black and Bronze’, a celebration of her life, which "
    "ends ‘They told me I couldn’t, but I proved them wrong. I am thinking, watching, living on’; the Betty Campbell "
    "statue won the public vote of the 2022 PSSA Marsh Award.",
    "Pan ddywedodd ei bod am fod yn athrawes dywedwyd wrthi y byddai’r problemau’n anorchfygol; dywedodd mai dyna’r tro "
    "cyntaf iddi grio yn yr ysgol, ond iddo’i gwneud yn fwy penderfynol, ac y byddai’n athrawes doed a ddelo; roedd yn "
    "ddarllenwraig frwd erioed; un o’r chwe myfyrwraig gyntaf yng Ngholeg Hyfforddi Athrawon Caerdydd; hyrwyddodd addysg "
    "amlddiwylliannol a helpu i sefydlu Mis Hanes Pobl Dduon; credir mai ei cherflun yw’r cyntaf i fenyw go iawn a enwir "
    "mewn man cyhoeddus awyr agored yng Nghymru, a gomisiynwyd wedi pleidlais gyhoeddus o restr fer o fenywod Cymru; mae’r "
    "dudalen yn cynnwys cerdd Alex Wharton ‘Black and Bronze’, dathliad o’i bywyd; enillodd cerflun Betty Campbell "
    "bleidlais gyhoeddus Gwobr Marsh PSSA 2022."),
   "https://cadw.gov.wales/betty-campbell-1934-2017")

_c("f21c-pssa-betty", ("PSSA", "PSSA"), "Betty Campbell",
   ("Public Statues and Sculpture Association", "Public Statues and Sculpture Association"),
   ("Sculptor Eve Shepherd; bronze; unveiled 29 September 2021, Central Square, Cardiff; born to a Barbadian mother and "
    "Jamaican father in Butetown, the Cardiff docklands (Tiger Bay); taught for 28 years at Mount Stuart Primary School, "
    "where she became the first black headteacher in Wales; inspired by Harriet Tubman on a trip to the US, she campaigned "
    "for the teaching of black history and helped establish Black History Month; county councillor for Butetown; sat on "
    "the Race Relations Board 1972–76 and served on the Home Office’s race advisory committee and the Commission for "
    "Racial Equality; the statue was the result of the Hidden Heroines campaign organised by the Monumental Welsh Women "
    "group; she was chosen by public vote as the subject of Cardiff’s first outdoor public statue of a named woman, "
    "thought to be the first in Wales; in this huge memorial her head is placed atop a tree of life surrounded by ten "
    "children and items from the schoolroom.",
    "Cerflunydd Eve Shepherd; efydd; dadorchuddiwyd 29 Medi 2021, y Sgwâr Canolog, Caerdydd; ganwyd i fam o Barbados a "
    "thad o Jamaica yn Nhre-biwt, dociau Caerdydd (Tiger Bay); bu’n dysgu am 28 mlynedd yn Ysgol Gynradd Mount Stuart, lle "
    "daeth y brifathrawes ddu gyntaf yng Nghymru; wedi’i hysbrydoli gan Harriet Tubman ar daith i’r UDA, ymgyrchodd dros "
    "ddysgu hanes pobl dduon a helpu i sefydlu Mis Hanes Pobl Dduon; cynghorydd sir dros Dre-biwt; bu ar y Bwrdd "
    "Cysylltiadau Hiliol 1972–76 ac ar bwyllgor cynghori’r Swyddfa Gartref ar hil a’r Comisiwn Cydraddoldeb Hiliol; "
    "deilliodd y cerflun o ymgyrch Hidden Heroines grŵp Monumental Welsh Women; fe’i dewiswyd drwy bleidlais gyhoeddus yn "
    "destun cerflun cyhoeddus awyr agored cyntaf Caerdydd i fenyw a enwir, y cyntaf yng Nghymru yn ôl pob tebyg; yn y gofeb "
    "fawr hon mae ei phen ar ben coeden bywyd gyda deg o blant a phethau o’r ystafell ddosbarth o’i chwmpas."),
   "https://pssauk.org/woman/betty-campbell/")

_c("f21c-w247-betty", ("Wales 247", "Wales 247"),
   "Monument to Wales’ first black headteacher Betty Campbell unveiled in Cardiff",
   ("Wales 247, 30 September 2021", "Wales 247, 30 Medi 2021"),
   ("The first statue of a named, real woman to be put up in an outdoor public space in Wales; sculpted by Eve Shepherd; "
    "the result of the Hidden Heroines campaign, organised by Monumental Welsh Women and broadcast on BBC Wales, in which "
    "Betty Campbell topped the public vote; Councillor Huw Thomas, leader of Cardiff Council, called it a fitting tribute "
    "to ‘such an important woman in Welsh and Cardiff history’; Councillor Saeed Ebrahim, chair of the Race Equality "
    "Taskforce and councillor for Butetown: ‘This is a very special moment for the Butetown community’, praising Monumental "
    "Welsh Women’s years of hard work.",
    "Y cerflun cyntaf i fenyw go iawn a enwir i’w godi mewn man cyhoeddus awyr agored yng Nghymru; gan Eve Shepherd; "
    "ffrwyth ymgyrch Hidden Heroines, a drefnwyd gan Monumental Welsh Women ac a ddarlledwyd ar BBC Cymru, lle daeth Betty "
    "Campbell i frig y bleidlais gyhoeddus; galwodd y Cynghorydd Huw Thomas, arweinydd Cyngor Caerdydd, ef yn deyrnged "
    "addas i fenyw mor bwysig yn hanes Cymru a Chaerdydd; dywedodd y Cynghorydd Saeed Ebrahim, cadeirydd y Tasglu "
    "Cydraddoldeb Hiliol a chynghorydd Tre-biwt, ei bod yn foment arbennig iawn i gymuned Tre-biwt, gan ganmol blynyddoedd o "
    "waith caled Monumental Welsh Women."),
   "https://www.wales247.co.uk/monument-to-wales-first-black-headteacher-betty-campbell-unveiled-in-cardiff")

ADD["person:betty-campbell"] = dict(
    en=[
        "## By Hook or by Crook",
        "The song of the Wales team carried her face to the world, but her story began with one sentence spoken to a "
        "schoolgirl. When the young Betty, always a keen reader, said she wanted to become a teacher, she was told, ‘Oh, "
        "my dear, the problems would be insurmountable.’[[cite:f21c-cadw-betty]]",
        "She remembered her answer all her life. ‘It was the first time I ever cried in school. But it made me more determined; I "
        "was going to be a teacher by hook or by crook.’[[cite:f21c-cadw-betty]]",
        "The road was not easy even when she reached the classroom. Some parents had never seen a black teacher. ‘It "
        "was as if you could do a job,’ she remembered, ‘but if you are black, you were not quite as good.’ She answered "
        "by teaching the children of Butetown, one of the first places in Britain where people of many lands had made "
        "their home together, about the good and the bad of the immigrant story.[[cite:f21c-dwb-betty]]",
        "Long before her national work, she served on the Race Relations Board from 1972 to 1976.[[cite:f21c-pssa-betty]] "
        "At home she and Rupert raised four children, and she lived to see fourteen grandchildren and seventeen "
        "great-grandchildren.[[cite:f21c-dwb-betty]]",
        "## Hidden Heroines",
        "Her statue came out of a campaign called Hidden Heroines. It was organised by the group Monumental Welsh Women "
        "and broadcast on BBC Wales, and the people of Wales were asked to choose from a shortlist of great Welsh women. "
        "Betty Campbell topped the vote.[[cite:f21c-w247-betty,f21c-cadw-betty]]",
        "When it was unveiled in Central Square on 29 September 2021, it was thought to be the first statue of a named, "
        "real woman to stand in an outdoor public place anywhere in Wales.[[cite:f21c-w247-betty,f21c-pssa-betty]] The "
        "leader of Cardiff Council, Huw Thomas, called it a fitting tribute to ‘such an important woman in Welsh and "
        "Cardiff history’. Saeed Ebrahim, councillor for Butetown, said, ‘This is a very special moment for the Butetown "
        "community.’[[cite:f21c-w247-betty]]",
        "## A Tree of Life",
        "Eve Shepherd made a monument as large as the life it honours. In bronze, Betty Campbell’s head rises at the top "
        "of a tree of life, and round it are ten children and things from the schoolroom.[[cite:f21c-pssa-betty]] The "
        "teacher who was told she could never teach now shelters a whole class in the heart of the capital.",
        "The people chose to honour it again. In 2022 the statue won the public vote of the Marsh Award of the Public "
        "Statues and Sculpture Association.[[cite:f21c-cadw-betty]]",
        "## Black and Bronze",
        "Poets have answered her too. Cadw keeps on its page about her the poem Black and Bronze by Alex Wharton, a "
        "celebration of her life, in which the statue itself speaks to the busy city and to the children it was made "
        "for.[[cite:f21c-cadw-betty]]",
        "Its last lines carry her whole story: ‘They told me I couldn’t, but I proved them wrong. I am thinking, "
        "watching, living on.’[[cite:f21c-cadw-betty]] The schoolgirl who cried at her desk in Butetown became the "
        "teacher Wales chose to stand in bronze, and her children still gather round her.",
    ],
    cy=[
        "## Doed a ddelo",
        "Cariodd cân tîm Cymru ei hwyneb i’r byd, ond dechreuodd ei stori gydag un frawddeg a ddywedwyd wrth ferch ysgol. "
        "Pan ddywedodd Betty ifanc, a fu’n ddarllenwraig frwd erioed, ei bod am fod yn athrawes, dywedwyd wrthi, ‘Oh, my "
        "dear, the problems would be insurmountable.’[[cite:f21c-cadw-betty]]",
        "Cofiodd ei hateb ar hyd ei hoes. ‘It was the first time I ever cried in school. But it made me more determined; I "
        "was going to be a teacher by hook or by crook.’[[cite:f21c-cadw-betty]]",
        "Nid oedd y ffordd yn hawdd hyd yn oed wedi iddi gyrraedd yr ystafell ddosbarth. Nid oedd rhai rhieni erioed wedi "
        "gweld athrawes ddu. Roedd fel petai modd i chi wneud swydd, meddai, ond os oeddech yn ddu nad oeddech cystal. "
        "Atebodd drwy ddysgu plant Tre-biwt, un o’r lleoedd cyntaf ym Mhrydain lle gwnaeth pobl o lawer gwlad eu cartref "
        "gyda’i gilydd, am dda a drwg stori’r mewnfudwyr.[[cite:f21c-dwb-betty]]",
        "Ymhell cyn ei gwaith cenedlaethol, bu ar y Bwrdd Cysylltiadau Hiliol o 1972 hyd 1976.[[cite:f21c-pssa-betty]] "
        "Gartref magodd hi a Rupert bedwar o blant, a bu fyw i weld pedwar ar ddeg o wyrion a dau ar bymtheg o "
        "orwyrion.[[cite:f21c-dwb-betty]]",
        "## Hidden Heroines",
        "Daeth ei cherflun o ymgyrch o’r enw Hidden Heroines. Fe’i trefnwyd gan y grŵp Monumental Welsh Women a’i "
        "darlledu ar BBC Cymru, a gofynnwyd i bobl Cymru ddewis o restr fer o fenywod mawr Cymru. Daeth Betty Campbell i "
        "frig y bleidlais.[[cite:f21c-w247-betty,f21c-cadw-betty]]",
        "Pan ddadorchuddiwyd ef yn y Sgwâr Canolog ar 29 Medi 2021, credid mai dyma’r cerflun cyntaf i fenyw go iawn a "
        "enwir i sefyll mewn man cyhoeddus awyr agored yn unman yng Nghymru.[[cite:f21c-w247-betty,f21c-pssa-betty]] "
        "Galwodd arweinydd Cyngor Caerdydd, Huw Thomas, ef yn deyrnged addas i ‘such an important woman in Welsh and "
        "Cardiff history’. Dywedodd Saeed Ebrahim, cynghorydd Tre-biwt, ‘This is a very special moment for the Butetown "
        "community.’[[cite:f21c-w247-betty]]",
        "## Coeden bywyd",
        "Gwnaeth Eve Shepherd gofeb mor fawr â’r bywyd y mae’n ei anrhydeddu. Mewn efydd, mae pen Betty Campbell yn codi ar "
        "frig coeden bywyd, ac o’i chwmpas mae deg o blant a phethau o’r ystafell ddosbarth.[[cite:f21c-pssa-betty]] Mae’r "
        "athrawes y dywedwyd wrthi na allai fyth ddysgu bellach yn cysgodi dosbarth cyfan yng nghanol y brifddinas.",
        "Dewisodd y bobl ei anrhydeddu eto. Yn 2022 enillodd y cerflun bleidlais gyhoeddus Gwobr Marsh y Public Statues "
        "and Sculpture Association.[[cite:f21c-cadw-betty]]",
        "## Black and Bronze",
        "Mae beirdd wedi’i hateb hefyd. Mae Cadw yn cadw ar ei dudalen amdani y gerdd Black and Bronze gan Alex Wharton, "
        "dathliad o’i bywyd, lle mae’r cerflun ei hun yn siarad â’r ddinas brysur ac â’r plant y’i gwnaed ar eu cyfer.[[cite:f21c-cadw-betty]]",
        "Mae ei llinellau olaf yn cario ei holl stori: ‘They told me I couldn’t, but I proved them wrong. I am thinking, "
        "watching, living on.’[[cite:f21c-cadw-betty]] Daeth y ferch ysgol a griodd wrth ei desg yn Nhre-biwt yn athrawes "
        "a ddewisodd Cymru i sefyll mewn efydd, ac mae ei phlant yn dal i ymgasglu o’i chwmpas.",
    ],
)


# ================================================================ people/meic-stephens
_c("f21c-dwb-meic", ("DWB", "Y Bywgraffiadur"),
   "STEPHENS, MICHAEL (Meic) (1938–2018), writer and literature administrator",
   ("Desmond Clifford, Dictionary of Welsh Biography, 2023", "Desmond Clifford, Y Bywgraffiadur Cymreig, 2023"),
   ("Pontypridd Boys Grammar School, then French at the University College of Wales, Aberystwyth, where he became a "
    "nationalist; he adopted the spelling ‘Meic’; a year in Brittany led to his book Linguistic Minorities in Western "
    "Europe (1976); he began learning Welsh and was taught by Islwyn Ffowc Elis during teacher training at Bangor; taught "
    "at Ebbw Vale 1962–66; met Harri Webb in Cardiff and became his life-long friend; in 1962, at Webb’s invitation, moved "
    "into Garth Newydd in Merthyr Tydfil, a large house that became a sort of commune for idealists, writers, radicals and "
    "nationalists; later edited Webb’s Collected Poems (1995); painted the original ‘Cofiwch Tryweryn’ near Llanrhystud; "
    "pictured carrying Gwynfor Evans aloft at his Carmarthen by-election victory in 1966; married Ruth Meredith of "
    "Aberystwyth in 1965, and they raised four children, Lowri, Heledd, Brengain and Huw, in their Welsh-speaking home in "
    "Whitchurch, Cardiff; his son Huw Stephens is a radio and television presenter; Poetry Wales (1965) published Harri "
    "Webb, Roland Mathias, Herbert Williams, Dannie Abse, Gillian Clarke and Anthony Conran; at the Arts Council, with T. "
    "J. Morgan, Roland Mathias, Glyn Tegai Hughes and M. Wynn Thomas, a stable publishing world was built, and an exchange "
    "programme placed Welsh writing in an international setting: Derek Walcott received a Welsh Arts Council "
    "international award and toured the universities of Wales, as did a young Margaret Atwood; taught journalism and "
    "creative writing at the University of Glamorgan from 1994, Professor of Welsh Writing in English 2000–2005; his "
    "Independent obituaries were collected as Necrologies (2008), Welsh Lives (2012) and More Welsh Lives (2018); Rhys "
    "Davies: A Writer’s Life (2014) won a Wales Book of the Year award; founder and secretary of the Rhys Davies Trust; "
    "co-edited with Gwyn Griffiths The Old Red Tongue (2017), ‘a crowning achievement’; autobiography Cofnodion (2012), in "
    "English My Shoulder to the Wheel (2015); at seventeen his grandfather gave him Idris Davies’s Selected Poems, kindling a "
    "passion ‘not unlike falling in love for the first time’; in later life he wrote poetry in Welsh and competed at the "
    "National Eisteddfod, using Gwenhwyseg, the old dialect of south-east Wales; Wilia – Cerddi 2003–2013 (2014); ‘His "
    "contribution to the nation’s literature was immense’; his funeral was at Crwys Chapel, Cardiff, on 20 July 2018.",
    "Ysgol Ramadeg y Bechgyn Pontypridd, yna Ffrangeg yng Ngholeg Prifysgol Cymru, Aberystwyth, lle daeth yn genedlaetholwr; "
    "mabwysiadodd y sillafiad ‘Meic’; arweiniodd blwyddyn yn Llydaw at ei lyfr Linguistic Minorities in Western Europe "
    "(1976); dechreuodd ddysgu Cymraeg a chael ei ddysgu gan Islwyn Ffowc Elis yn ystod ei hyfforddiant athro ym Mangor; "
    "bu’n dysgu yng Nglynebwy 1962–66; cyfarfu â Harri Webb yng Nghaerdydd a dod yn gyfaill oes iddo; yn 1962, ar wahoddiad "
    "Webb, symudodd i Garth Newydd ym Merthyr Tudful, tŷ mawr a ddaeth yn rhyw fath o gomiwn i ddelfrydwyr, awduron, "
    "radicaliaid a chenedlaetholwyr; golygodd Collected Poems Webb (1995) yn ddiweddarach; paentiodd y ‘Cofiwch Tryweryn’ "
    "gwreiddiol ger Llanrhystud; gwelir ef mewn llun yn cario Gwynfor Evans ar ei ysgwyddau wedi buddugoliaeth isetholiad "
    "Caerfyrddin yn 1966; priododd Ruth Meredith o Aberystwyth yn 1965, a magasant bedwar o blant, Lowri, Heledd, Brengain "
    "a Huw, yn eu cartref Cymraeg yn yr Eglwys Newydd, Caerdydd; mae ei fab Huw Stephens yn gyflwynydd radio a theledu; "
    "cyhoeddodd Poetry Wales (1965) Harri Webb, Roland Mathias, Herbert Williams, Dannie Abse, Gillian Clarke ac Anthony "
    "Conran; yng Nghyngor y Celfyddydau, gyda T. J. Morgan, Roland Mathias, Glyn Tegai Hughes ac M. Wynn Thomas, codwyd "
    "byd cyhoeddi sefydlog, a gosododd rhaglen gyfnewid lenyddiaeth Cymru mewn cyd-destun rhyngwladol: cafodd Derek "
    "Walcott wobr ryngwladol Cyngor Celfyddydau Cymru a theithio prifysgolion Cymru, fel y gwnaeth Margaret Atwood ifanc; "
    "bu’n dysgu newyddiaduraeth ac ysgrifennu creadigol ym Mhrifysgol Morgannwg o 1994, yn Athro Ysgrifennu Cymreig yn "
    "Saesneg 2000–2005; casglwyd ei ysgrifau coffa yn yr Independent yn Necrologies (2008), Welsh Lives (2012) a More "
    "Welsh Lives (2018); enillodd Rhys Davies: A Writer’s Life (2014) wobr Llyfr y Flwyddyn; sefydlydd ac ysgrifennydd "
    "Ymddiriedolaeth Rhys Davies; cyd-olygodd gyda Gwyn Griffiths The Old Red Tongue (2017), ‘coron ei waith’; hunangofiant "
    "Cofnodion (2012), yn Saesneg My Shoulder to the Wheel (2015); yn ddwy ar bymtheg rhoddodd ei daid Selected Poems Idris "
    "Davies iddo, gan gynnau angerdd tebyg i syrthio mewn cariad am y tro cyntaf; yn ddiweddarach yn ei oes ysgrifennodd "
    "farddoniaeth Gymraeg a chystadlu yn yr Eisteddfod Genedlaethol, gan ddefnyddio’r Wenhwyseg, hen dafodiaith y "
    "de-ddwyrain; Wilia – Cerddi 2003–2013 (2014); roedd ei gyfraniad i lenyddiaeth y genedl yn enfawr; bu ei angladd yng "
    "Nghapel y Crwys, Caerdydd, ar 20 Gorffennaf 2018."),
   "https://biography.wales/article/s14-STEP-MEI-1938")

ADD["person:meic-stephens"] = dict(
    en=[
        "## Garth Newydd and Harri Webb",
        "The wall at Llanrhystud was painted by a man who had found his Wales step by step. At Aberystwyth, where he "
        "read French, he became a nationalist and took the spelling Meic. A year in Brittany during his degree stirred an "
        "interest that led, years later, to his book Linguistic Minorities in Western Europe in 1976.[[cite:f21c-dwb-meic]]",
        "He learned Cymraeg in earnest while training as a teacher at Bangor, where his teacher was the novelist Islwyn "
        "Ffowc Elis, and from 1962 to 1966 he taught at Ebbw Vale.[[cite:f21c-dwb-meic]]",
        "In Cardiff he met the poet Harri Webb, and the two became friends for life, sharing a love of poetry, of the "
        "literature of Europe, of Wales and of the Valleys. In 1962, at Webb’s invitation, Meic moved into Garth Newydd "
        "in Merthyr Tydfil, a large house that became a home for idealists, writers, radicals and nationalists. Long "
        "afterwards he edited Webb’s Collected Poems, published in 1995.[[cite:f21c-dwb-meic]]",
        "## Carmarthen, 1966",
        "He was there on one of the great days of Plaid Cymru. When Gwynfor Evans won the Carmarthen "
        "by-election in 1966, a famous picture shows Meic Stephens carrying him aloft.[[cite:f21c-dwb-meic]]",
        "In 1965 he married Ruth Meredith of Aberystwyth, and in their Cymraeg-speaking home in Whitchurch, Cardiff, "
        "they raised four children, Lowri, Heledd, Brengain and Huw. Their son Huw Stephens became a presenter on radio "
        "and television, in English and in Cymraeg.[[cite:f21c-dwb-meic]]",
        "## Opening the Doors of Wales",
        "As editor and then at the Welsh Arts Council, he opened doors for writers. The early numbers of Poetry Wales "
        "published Harri Webb, Roland Mathias, Herbert Williams, Dannie Abse, Gillian Clarke and Anthony Conran.[[cite:f21c-dwb-meic]]",
        "With T. J. Morgan, Roland Mathias, Glyn Tegai Hughes and M. Wynn Thomas he helped to build a steady world of "
        "publishers and magazines, and an exchange programme set the writing of Wales beside that of the world. The "
        "future Nobel prize-winner Derek Walcott received a Welsh Arts Council international award and toured the "
        "universities of Wales, and so did a young Margaret Atwood.[[cite:f21c-dwb-meic]]",
        "## Welsh Lives and the Old Red Tongue",
        "He was also the faithful recorder of his generation. His obituaries of the writers and leaders of Wales in The "
        "Independent were gathered into three books, Necrologies in 2008, Welsh Lives in 2012 and More Welsh Lives in "
        "2018. His life of the novelist Rhys Davies, published in 2014, won a Wales Book of the Year award, and he founded "
        "the Rhys Davies Trust to encourage the short story in Wales.[[cite:f21c-dwb-meic]]",
        "With Gwyn Griffiths he edited The Old Red Tongue in 2017, a great anthology of literature in Cymraeg in "
        "translation, which his biographer calls a crowning achievement. In later life he wrote poems in Cymraeg "
        "himself and competed at the National Eisteddfod, writing in Gwenhwyseg, the old speech of south-east Wales, "
        "and in 2014 he published his collection Wilia, Cerddi 2003–2013.[[cite:f21c-dwb-meic]]",
        "It had all begun, he said, when his grandfather gave him Idris Davies’s Selected Poems for his seventeenth "
        "birthday, a gift that lit a passion ‘not unlike falling in love for the first time’. The Dictionary of Welsh "
        "Biography gives the last word: ‘His contribution to the nation’s literature was immense.’[[cite:f21c-dwb-meic]]",
    ],
    cy=[
        "## Garth Newydd a Harri Webb",
        "Paentiwyd y wal yn Llanrhystud gan ddyn a gafodd ei Gymru gam wrth gam. Yn Aberystwyth, lle astudiodd Ffrangeg, "
        "daeth yn genedlaetholwr a mabwysiadu’r sillafiad Meic. Cynheuodd blwyddyn yn Llydaw yn ystod ei radd ddiddordeb a "
        "arweiniodd, flynyddoedd yn ddiweddarach, at ei lyfr Linguistic Minorities in Western Europe yn 1976.[[cite:f21c-dwb-meic]]",
        "Dysgodd Gymraeg o ddifrif tra oedd yn hyfforddi’n athro ym Mangor, lle’r oedd y nofelydd Islwyn Ffowc Elis yn ei "
        "ddysgu, ac o 1962 hyd 1966 bu’n dysgu yng Nglynebwy.[[cite:f21c-dwb-meic]]",
        "Yng Nghaerdydd cyfarfu â’r bardd Harri Webb, a daeth y ddau’n gyfeillion oes, yn rhannu cariad at farddoniaeth, at "
        "lenyddiaeth Ewrop, at Gymru ac at y Cymoedd. Yn 1962, ar wahoddiad Webb, symudodd Meic i Garth Newydd ym Merthyr "
        "Tudful, tŷ mawr a ddaeth yn gartref i ddelfrydwyr, awduron, radicaliaid a chenedlaetholwyr. Ymhen blynyddoedd "
        "golygodd Collected Poems Webb, a gyhoeddwyd yn 1995.[[cite:f21c-dwb-meic]]",
        "## Caerfyrddin, 1966",
        "Roedd yno ar un o ddyddiau mawr Plaid Cymru. Pan enillodd Gwynfor Evans isetholiad Caerfyrddin yn "
        "1966, mae llun enwog yn dangos Meic Stephens yn ei gario ar ei ysgwyddau.[[cite:f21c-dwb-meic]]",
        "Yn 1965 priododd Ruth Meredith o Aberystwyth, ac yn eu cartref Cymraeg yn yr Eglwys Newydd, Caerdydd, magasant "
        "bedwar o blant, Lowri, Heledd, Brengain a Huw. Daeth eu mab Huw Stephens yn gyflwynydd ar y radio a’r teledu, yn "
        "Saesneg ac yn Gymraeg.[[cite:f21c-dwb-meic]]",
        "## Agor drysau Cymru",
        "Fel golygydd ac yna yng Nghyngor Celfyddydau Cymru, agorodd ddrysau i awduron. Cyhoeddodd rhifynnau cynnar Poetry "
        "Wales Harri Webb, Roland Mathias, Herbert Williams, Dannie Abse, Gillian Clarke ac Anthony Conran.[[cite:f21c-dwb-meic]]",
        "Gyda T. J. Morgan, Roland Mathias, Glyn Tegai Hughes ac M. Wynn Thomas helpodd i godi byd sefydlog o gyhoeddwyr a "
        "chylchgronau, a gosododd rhaglen gyfnewid lenyddiaeth Cymru wrth ochr llenyddiaeth y byd. Cafodd Derek Walcott, "
        "enillydd gwobr Nobel yn y dyfodol, wobr ryngwladol Cyngor Celfyddydau Cymru a theithio prifysgolion Cymru, a "
        "gwnaeth Margaret Atwood ifanc yr un peth.[[cite:f21c-dwb-meic]]",
        "## Welsh Lives a’r Old Red Tongue",
        "Ef hefyd oedd cofiadur ffyddlon ei genhedlaeth. Casglwyd ei ysgrifau coffa i awduron ac arweinwyr Cymru yn The "
        "Independent yn dri llyfr, Necrologies yn 2008, Welsh Lives yn 2012 a More Welsh Lives yn 2018. Enillodd ei "
        "gofiant i’r nofelydd Rhys Davies, a gyhoeddwyd yn 2014, wobr Llyfr y Flwyddyn, a sefydlodd Ymddiriedolaeth Rhys Davies "
        "i hybu’r stori fer yng Nghymru.[[cite:f21c-dwb-meic]]",
        "Gyda Gwyn Griffiths golygodd The Old Red Tongue yn 2017, blodeugerdd fawr o lenyddiaeth Gymraeg mewn cyfieithiad, "
        "a eilw ei gofiannydd yn goron ei waith. Yn ddiweddarach yn ei oes ysgrifennodd gerddi Cymraeg ei hun a chystadlu "
        "yn yr Eisteddfod Genedlaethol, gan ysgrifennu yn y Wenhwyseg, hen iaith lafar y de-ddwyrain, ac yn 2014 "
        "cyhoeddodd ei gasgliad Wilia, Cerddi 2003–2013.[[cite:f21c-dwb-meic]]",
        "Dechreuodd y cyfan, meddai, pan roddodd ei daid Selected Poems Idris Davies iddo ar ei ben-blwydd yn ddwy ar "
        "bymtheg, rhodd a gyneuodd angerdd tebyg i syrthio mewn cariad am y tro cyntaf. Y Bywgraffiadur Cymreig sy’n cael "
        "y gair olaf: roedd ei gyfraniad i lenyddiaeth y genedl yn enfawr.[[cite:f21c-dwb-meic]]",
    ],
)
