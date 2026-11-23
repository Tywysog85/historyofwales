"""Five-minute top-ups, batch b1a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_c("f1a-cisp-prtt1", ("Early inscribed stones database", "Cronfa ddata’r arysgrifau cynnar"),
   "PRTT1/1, the Port Talbot milestone (Margam Stones Museum no. 1)",
   ("Database of early medieval inscribed stones (University College London), recovered online copy",
    "Cronfa ddata cerrig arysgrifedig yr oesoedd canol cynnar (Coleg Prifysgol Llundain), copi ar-lein a adferwyd"),
   ("Found in 1839 at Port Talbot and now no. 1 in the Margam Stones Museum; the front bears a Roman inscription to "
    "the emperor Maximinus, ‘the Unconquered’, dated 309–313; the back bears a sixth-century inscription, ‘Here lies "
    "Cantusus, his father was Paulinus’.",
    "Fe’i cafwyd yn 1839 ym Mhort Talbot ac mae bellach yn rhif 1 yn Amgueddfa Cerrig Margam; ar ei blaen mae arysgrif "
    "Rufeinig i’r ymerawdwr Maximinus, ‘y Diorchfygol’, o 309–313; ar ei chefn mae arysgrif o’r chweched ganrif, ‘Yma y "
    "gorwedd Cantusus, Paulinus oedd ei dad’."),
   "https://linkedopenogham.github.io/cisp-recovery/cisp/database/stone/prtt1_1.html")


ADD["place:chirk"] = dict(
    en=[
        "## Sir Thomas Myddelton",
        "The Sir Thomas Myddelton who bought Chirk in 1595 was the fourth son of Richard Myddelton, governor of Denbigh Castle. Apprenticed to a London grocer, he rose to be sheriff of London, a knight in 1603 and Lord Mayor in 1613, yet he stayed in close touch with Wales and sat in Parliament for Merionethshire in 1597.[[cite:g27-dwb-myddelton]]",
        "At the end of his life he joined Rowland Heylyn in paying for the first portable Welsh Bible, of 1630, and he died on 12 August 1631.[[cite:g27-dwb-myddelton]] His family stayed for four hundred years, until so many visitors came, some 80,000 a year, that the Myddeltons at last left their private rooms in the castle.[[cite:g75-dp-chirk]]",
        "## The Black Book of Chirk",
        "The castle also gave its name to one of the treasures of Welsh law. The Black Book of Chirk, written in the 1200s, is the earliest collection of the laws of Hywel Dda; it is kept today in the National Library of Wales, and J. Gwenogvryn Evans published an edition of it in 1909.[[cite:g24-mj-chirk]]",
        "## The canal and the castle",
        "Richard Myddelton of Chirk Castle laid the foundation stone of Telford’s aqueduct in June 1797. Its iron came from William Hazeldine’s foundry at Plas Kynaston, its masonry was built by James Varley of Colne, and it cost £21,000.[[cite:g72-cadw-chirk-aq]]",
        "At Richard Myddelton’s wish, as landowner and an important shareholder, the canal runs beneath the drive to the castle in the Chirk Tunnel, 421 metres long and lined with brick. The canal reached Chirk basin in 1801, and the towpath runs right through the tunnel, a new idea at the time.[[cite:t3a-cadw-chirk-tunnel]]",
    ],
    cy=[
        "## Syr Thomas Myddelton",
        "Roedd y Syr Thomas Myddelton a brynodd y Waun yn 1595 yn bedwerydd mab i Richard Myddelton, llywodraethwr Castell Dinbych. Fe’i prentisiwyd i groser yn Llundain, a chododd i fod yn siryf Llundain, yn farchog yn 1603 ac yn Arglwydd Faer yn 1613, ond cadwodd gysylltiad agos â Chymru ac eisteddodd yn y Senedd dros Sir Feirionnydd yn 1597.[[cite:g27-dwb-myddelton]]",
        "Ar ddiwedd ei oes ymunodd â Rowland Heylyn i dalu am y Beibl Cymraeg cludadwy cyntaf, yn 1630, a bu farw ar 12 Awst 1631.[[cite:g27-dwb-myddelton]] Arhosodd ei deulu am bedwar can mlynedd, nes i gymaint o ymwelwyr ddod, rhyw 80,000 y flwyddyn, nes i’r Myddeltoniaid o’r diwedd adael eu hystafelloedd preifat yn y castell.[[cite:g75-dp-chirk]]",
        "## Llyfr Du’r Waun",
        "Rhoddodd y castell ei enw hefyd i un o drysorau cyfraith Cymru. Llyfr Du’r Waun, a ysgrifennwyd yn y 1200au, yw’r casgliad cynharaf o gyfreithiau Hywel Dda; fe’i cedwir heddiw yn Llyfrgell Genedlaethol Cymru, a chyhoeddodd J. Gwenogvryn Evans argraffiad ohono yn 1909.[[cite:g24-mj-chirk]]",
        "## Y gamlas a’r castell",
        "Gosododd Richard Myddelton o Gastell y Waun garreg sylfaen traphont ddŵr Telford ym mis Mehefin 1797. Daeth ei haearn o ffowndri William Hazeldine ym Mhlas Kynaston, codwyd ei gwaith maen gan James Varley o Colne, a chostiodd £21,000.[[cite:g72-cadw-chirk-aq]]",
        "Ar ddymuniad Richard Myddelton, y tirfeddiannwr a chyfranddaliwr pwysig, mae’r gamlas yn rhedeg o dan y dreif at y castell yn Nhwnnel y Waun, 421 metr o hyd ac wedi’i leinio â brics. Cyrhaeddodd y gamlas fasn y Waun yn 1801, ac mae llwybr y ceffylau’n rhedeg drwy’r twnnel o un pen i’r llall, syniad newydd ar y pryd.[[cite:t3a-cadw-chirk-tunnel]]",
    ],
)

ADD["town:town-gorseinon"] = dict(
    en=[
        "## The revival next door",
        "In the winter of 1904 the eyes of Wales turned to the parish next door. Evan Roberts, born at Bwlchmynydd in Loughor in 1878, had worked as a coalminer at Loughor before he trained for the ministry, and at the end of October 1904 he came home from Newcastle Emlyn to hold a mission among his own people.[[cite:g33-dwb-evanroberts]] Between November 1904 and January 1906 a powerful awakening spread from there through all Wales, and on to other parts of Britain and to the mission fields.[[cite:g33-dwb-evanroberts]]",
        "Gorseinon gave the revival one of its voices. Annie M. Rees of Gorseinon was the youngest of the revival singers and one of Evan Roberts’s first group of singers, and by December 1904 she was in Cardiff with the soprano May John, the two of them leading revival meetings themselves.[[cite:g22-dwb-mayjohn]] Evan Roberts was laid to rest in 1951 in the family grave at Moriah, Loughor, where a monument to him was unveiled in front of the chapel in 1953.[[cite:g33-dwb-evanroberts]]",
        "## Neighbours on the Llwchwr",
        "Gorseinon’s older neighbour, Loughor, guarded a low-tide ford across the estuary. The Romans built their fort of Leucarum there, and in the twelfth century an earthwork castle rose on the same site; the Welsh burned it in 1151, and in the next century it was replaced by a stone fortress whose single tower still stands.[[cite:g08-cadw-loughor]] Beside it the railway crosses the estuary on the only surviving timber viaduct designed by I. K. Brunel, built in 1852 with eighteen spans, though it has since been given new decks of iron and then steel.[[cite:g08-coflein-loughorviaduct]] John Glasbrook, who sank the Garngoch pits, was a Swansea man of many trades, with timber yards, a brick and tile works at Fforestfach and steam saw mills at the South Dock.[[cite:t3c-nmrs-garngoch]]",
        "## A composer from Gowerton Grammar School",
        "Gorseinon also raised one of the great composers of modern Wales. Alun Hoddinott was born at Bargoed in 1929, but his family moved to Gorseinon, and he went to Gowerton Grammar School, with its strong tradition of music. He began the violin young, and in 1946 he was one of the first members of the National Youth Orchestra of Wales.[[cite:pm-ahod-dwb]]",
        "He came to wide notice in 1954, when his Clarinet Concerto was played at the Cheltenham Festival by Gervase de Peyer and the Hallé under John Barbirolli. As a professor at Cardiff he founded the Cardiff Festival of twentieth-century music, which brought composers such as Benjamin Britten and Olivier Messiaen to Wales.[[cite:pm-ahod-dwb]] He wrote nearly three hundred works, among them six operas and ten symphonies, and in 1999 an opera, Tower, about the workers who bought their own colliery.[[cite:g56-guardian-hoddinott]] The new home of the BBC National Orchestra of Wales was named after him, the first major concert hall in honour of a Welsh composer.[[cite:g56-bbc-hoddinott]]",
        "## From Penyrheol to Las Vegas",
        "The boxer Colin Jones grew up in Gorseinon, one of a family of eight children; his father worked underground and later at the Felindre steelworks. He joined the Penyrheol boxing club at nine, and he won 104 of his 110 amateur fights.[[cite:bx-cj-ring]]",
        "At seventeen he boxed for Britain at the Montreal Olympics of 1976, the youngest British boxer at the Games until Amir Khan, and he was champion of the ABA in 1976 and 1977.[[cite:bx-cj-oly]] As a professional he won 23 of his 30 fights by a knockout, became champion of Britain, the Commonwealth and Europe at welterweight, and was Welsh Sports Personality of the Year in 1983.[[cite:bx-cj-wshof]] He later coached the boxers of Wales, and he was appointed MBE in 2020.[[cite:bx-cj-oly]]",
    ],
    cy=[
        "## Y diwygiad drws nesaf",
        "Yn ystod gaeaf 1904 trodd llygaid Cymru at y plwyf drws nesaf. Roedd Evan Roberts, a aned ym Mwlchmynydd, Casllwchwr, yn 1878, wedi gweithio’n löwr yng Nghasllwchwr cyn mynd i baratoi am y weinidogaeth, ac ar ddiwedd mis Hydref 1904 daeth adref o Gastellnewydd Emlyn i gynnal cenhadaeth ymhlith ei bobl ei hun.[[cite:g33-dwb-evanroberts]] Rhwng Tachwedd 1904 ac Ionawr 1906 ymledodd deffroad grymus oddi yno drwy Gymru gyfan, ac ymlaen i rannau eraill o Brydain ac i’r meysydd cenhadol.[[cite:g33-dwb-evanroberts]]",
        "Rhoddodd Gorseinon un o’i lleisiau i’r diwygiad. Annie M. Rees o Gorseinon oedd yr ieuengaf o gantorion y diwygiad ac un o grŵp cyntaf cantorion Evan Roberts, ac erbyn Rhagfyr 1904 roedd hi yng Nghaerdydd gyda’r soprano May John, a’r ddwy’n arwain cyfarfodydd diwygiad eu hunain.[[cite:g22-dwb-mayjohn]] Rhoddwyd Evan Roberts i orffwys yn 1951 ym meddrod y teulu ym Moriah, Casllwchwr, lle dadorchuddiwyd cofeb iddo o flaen y capel yn 1953.[[cite:g33-dwb-evanroberts]]",
        "## Cymdogion ar y Llwchwr",
        "Gwarchodai Casllwchwr, cymydog hŷn Gorseinon, ryd ar draws yr aber ar drai. Cododd y Rhufeiniaid eu caer, Leucarum, yno, ac yn y ddeuddegfed ganrif cododd castell pridd ar yr un safle; llosgodd y Cymry ef yn 1151, ac yn y ganrif ddilynol daeth caer garreg yn ei le, ac mae un tŵr ohoni’n dal i sefyll.[[cite:g08-cadw-loughor]] Wrth ei ymyl mae’r rheilffordd yn croesi’r aber ar yr unig draphont bren a gynlluniwyd gan I. K. Brunel sydd wedi goroesi, a godwyd yn 1852 â deunaw rhychwant, er iddi gael deciau newydd o haearn ac yna o ddur.[[cite:g08-coflein-loughorviaduct]] Roedd John Glasbrook, a suddodd byllau Garngoch, yn ddyn o Abertawe â llawer o grefftau, gydag iardiau coed, gwaith brics a theils yn Fforest-fach a melinau llifio stêm yn y Doc Deheuol.[[cite:t3c-nmrs-garngoch]]",
        "## Cyfansoddwr o Ysgol Ramadeg Tre-gŵyr",
        "Magodd Gorseinon hefyd un o gyfansoddwyr mawr y Gymru fodern. Ganed Alun Hoddinott ym Margod yn 1929, ond symudodd ei deulu i Gorseinon, ac aeth i Ysgol Ramadeg Tre-gŵyr, a’i thraddodiad cerddorol cryf. Dechreuodd ganu’r ffidil yn ifanc, ac yn 1946 roedd yn un o aelodau cyntaf Cerddorfa Genedlaethol Ieuenctid Cymru.[[cite:pm-ahod-dwb]]",
        "Daeth i sylw eang yn 1954, pan chwaraewyd ei Goncerto i’r Clarinét yng Ngŵyl Cheltenham gan Gervase de Peyer a’r Hallé dan John Barbirolli. Fel athro yng Nghaerdydd sefydlodd Ŵyl Gerddoriaeth yr Ugeinfed Ganrif Caerdydd, a ddaeth â chyfansoddwyr fel Benjamin Britten ac Olivier Messiaen i Gymru.[[cite:pm-ahod-dwb]] Ysgrifennodd bron i dri chant o weithiau, yn eu plith chwe opera a deg symffoni, ac yn 1999 opera, Tower, am y gweithwyr a brynodd eu glofa eu hunain.[[cite:g56-guardian-hoddinott]] Enwyd cartref newydd Cerddorfa Genedlaethol Gymreig y BBC ar ei ôl, y neuadd gyngerdd fawr gyntaf i anrhydeddu cyfansoddwr o Gymro.[[cite:g56-bbc-hoddinott]]",
        "## O Benyrheol i Las Vegas",
        "Magwyd y bocsiwr Colin Jones yng Ngorseinon, yn un o deulu o wyth o blant; gweithiai ei dad dan ddaear ac wedyn yng ngwaith dur Felindre. Ymunodd â chlwb bocsio Penyrheol yn naw oed, ac enillodd 104 o’i 110 o ornestau amatur.[[cite:bx-cj-ring]]",
        "Yn ddwy ar bymtheg oed bocsiodd dros Brydain yng Ngemau Olympaidd Montreal yn 1976, y bocsiwr Prydeinig ieuengaf yn y Gemau hyd Amir Khan, a bu’n bencampwr yr ABA yn 1976 a 1977.[[cite:bx-cj-oly]] Fel bocsiwr proffesiynol enillodd 23 o’i 30 gornest drwy ergyd derfynol, daeth yn bencampwr pwysau welter Prydain, y Gymanwlad ac Ewrop, a bu’n Bersonoliaeth Chwaraeon Cymru yn 1983.[[cite:bx-cj-wshof]] Wedyn bu’n hyfforddi bocswyr Cymru, ac fe’i gwnaed yn MBE yn 2020.[[cite:bx-cj-oly]]",
    ],
)

ADD["town:town-port-talbot"] = dict(
    en=[
        "## A stone for an emperor",
        "The story of the place reaches back to Rome. In 1839 a Roman milestone was found at Port Talbot, cut with an inscription to the emperor Maximinus, ‘the Unconquered’, of AD 309–313. In the sixth century a second inscription was cut on its back: ‘Here lies Cantusus, his father was Paulinus.’ It is now the first stone in the Margam Stones Museum.[[cite:f1a-cisp-prtt1]]",
        "Close by, in Margam Country Park, scans have found the largest Roman villa yet known in Wales, well kept because the land was a deer park for hundreds of years and was never ploughed; Dr Alex Langlands of Swansea University calls Margam one of the most important centres of power in Wales.[[cite:g08-bbc-margamvilla]]",
        "The milestone keeps good company. The little building beside the abbey church, one of the earliest church schools in Wales, holds nearly thirty inscribed stones and crosses, some from the first days of Christianity in sixth-century Wales, and among the later crosses of the ninth and tenth centuries is the great Cross of Cobelin with its carved hunting scene.[[cite:g76-cadw-margamcross]]",
        "## The castle of Aberafan",
        "Aberafan stood where Welsh and Norman power met. In May 1152 Maredudd and Rhys, the sons of Gruffudd ap Rhys, attacked the castle of Aberafan, burned it and carried away great spoil and riches.[[cite:ch1-brut-loughor]]",
        "## The Talbots of Margam",
        "The family that gave the town its name came to Margam by way of the old abbey. The Cistercian abbey was founded in 1147, and after it was dissolved in 1537 Sir Rice Mansel bought the estate in 1540; it passed to the Talbot family in 1750, and Margam Castle was built in the 1830s.[[cite:g76-margampark-chron]] When C. R. M. Talbot died in 1890, the castle passed to his eldest daughter, Emily Charlotte.[[cite:g76-cadw-margampark]]",
        "Of the abbey itself, most of the nave of the twelfth-century church is now the parish church, and the ruined chapter house of the early thirteenth century has twelve sides, a rare shape in Cistercian building.[[cite:g15-cadw-margamchapter]] A fern-leaved beech growing among its ruins, the Chapter House tree, was voted Wales Tree of the Year.[[cite:g15-bbc-margamtree]]",
        "## Iron, steel and the strip mill",
        "Steelmaking at Port Talbot began with Baldwins’ iron and steel works at Margam, opened in 1920 and finished in the years that followed.[[cite:g15-ulas-margam,g15-coflein-abbeyworks]] After the Second World War Baldwins became part of the Steel Company of Wales, which rebuilt the Margam furnaces and raised the Abbey Works on land reclaimed to the south, with two new blast furnaces in the 1950s.[[cite:g15-ulas-margam]]",
        "With Llanwern, the works made up to 3.5 million tonnes of hot-rolled strip a year, which went by rail to Shotton for coating, to Trostre for tinplate, to Ebbw Vale, or straight to the motor works of the Midlands. The company was nationalised in 1967 and became part of British Steel.[[cite:g15-coflein-abbeyworks]] The works drew people from all over south Wales,[[cite:g15-bbc-ptslides]] and in its heyday in the 1960s more than 18,000 people worked at the Abbey; Tata bought it in 2007.[[cite:g35-pa-portalbot2024]]",
        "## The last iron",
        "On the afternoon of 30 September 2024 Blast Furnace No. 4, built in the late 1950s, made its last iron, ending more than a hundred years of traditional steelmaking at Port Talbot; No. 5 had closed in July.[[cite:g35-tce-portalbot2024]] Nearly 2,000 jobs were to go, and steel is to be made again in the town in a new electric arc furnace costing £1.25 billion.[[cite:g35-pa-portalbot2024]]",
    ],
    cy=[
        "## Carreg i ymerawdwr",
        "Mae hanes y lle’n mynd yn ôl i Rufain. Yn 1839 cafwyd carreg filltir Rufeinig ym Mhort Talbot, ag arysgrif arni i’r ymerawdwr Maximinus, ‘y Diorchfygol’, o 309–313 OC. Yn y chweched ganrif torrwyd ail arysgrif ar ei chefn: ‘Yma y gorwedd Cantusus, Paulinus oedd ei dad.’ Hi bellach yw’r garreg gyntaf yn Amgueddfa Cerrig Margam.[[cite:f1a-cisp-prtt1]]",
        "Gerllaw, ym Mharc Gwledig Margam, mae sganiau wedi dod o hyd i’r fila Rufeinig fwyaf sy’n hysbys yng Nghymru hyd yma, wedi’i chadw’n dda am fod y tir yn barc ceirw am gannoedd o flynyddoedd ac na chafodd erioed ei aredig; dywed Dr Alex Langlands o Brifysgol Abertawe fod Margam yn un o ganolfannau grym pwysicaf Cymru.[[cite:g08-bbc-margamvilla]]",
        "Mae’r garreg filltir mewn cwmni da. Yn yr adeilad bach wrth ymyl eglwys yr abaty, un o ysgolion eglwys cynharaf Cymru, mae bron i ddeg ar hugain o gerrig arysgrifedig a chroesau, rhai o ddyddiau cyntaf Cristnogaeth yng Nghymru’r chweched ganrif, ac ymhlith croesau diweddarach y nawfed a’r ddegfed ganrif mae Croes fawr Cobelin a’i golygfa hela gerfiedig.[[cite:g76-cadw-margamcross]]",
        "## Castell Aberafan",
        "Safai Aberafan lle’r oedd grym y Cymry a’r Normaniaid yn cyfarfod. Ym mis Mai 1152 ymosododd Maredudd a Rhys, meibion Gruffudd ap Rhys, ar gastell Aberafan, ei losgi a chludo oddi yno ysbail a chyfoeth mawr.[[cite:ch1-brut-loughor]]",
        "## Teulu Talbot Margam",
        "Daeth y teulu a roddodd ei enw i’r dref i Fargam drwy’r hen abaty. Sefydlwyd yr abaty Sistersaidd yn 1147, ac wedi ei ddiddymu yn 1537 prynodd Syr Rhys Mansel yr ystad yn 1540; aeth i deulu Talbot yn 1750, a chodwyd Castell Margam yn yr 1830au.[[cite:g76-margampark-chron]] Pan fu farw C. R. M. Talbot yn 1890, aeth y castell i’w ferch hynaf, Emily Charlotte.[[cite:g76-cadw-margampark]]",
        "O’r abaty ei hun, mae’r rhan fwyaf o gorff eglwys y ddeuddegfed ganrif bellach yn eglwys y plwyf, ac mae gan adfail y cabidyldy o ddechrau’r drydedd ganrif ar ddeg ddeuddeg ochr, siâp prin mewn adeiladau Sistersaidd.[[cite:g15-cadw-margamchapter]] Pleidleisiwyd ffawydden ddail rhedyn sy’n tyfu ymhlith ei adfeilion, coeden y Cabidyldy, yn Goeden y Flwyddyn Cymru.[[cite:g15-bbc-margamtree]]",
        "## Haearn, dur a’r felin stribed",
        "Dechreuodd gwneud dur ym Mhort Talbot gyda gwaith haearn a dur Baldwins ym Margam, a agorwyd yn 1920 ac a orffennwyd yn y blynyddoedd wedyn.[[cite:g15-ulas-margam,g15-coflein-abbeyworks]] Wedi’r Ail Ryfel Byd daeth Baldwins yn rhan o Gwmni Dur Cymru, a ailgododd ffwrneisi Margam a chodi Gwaith yr Abaty ar dir a adenillwyd i’r de, gyda dwy ffwrnais chwyth newydd yn yr 1950au.[[cite:g15-ulas-margam]]",
        "Gyda Llan-wern, gwnâi’r gwaith hyd at 3.5 miliwn tunnell o stribed wedi’i rolio’n boeth y flwyddyn, a âi ar y rheilffordd i Shotton i’w orchuddio, i Drostre i wneud tunplat, i Lynebwy, neu’n syth i weithfeydd ceir canolbarth Lloegr. Gwladolwyd y cwmni yn 1967 a daeth yn rhan o British Steel.[[cite:g15-coflein-abbeyworks]] Denai’r gwaith bobl o bob rhan o dde Cymru,[[cite:g15-bbc-ptslides]] ac yn ei anterth yn yr 1960au gweithiai mwy na 18,000 o bobl yn yr Abaty; prynodd Tata ef yn 2007.[[cite:g35-pa-portalbot2024]]",
        "## Yr haearn olaf",
        "Ar brynhawn 30 Medi 2024 gwnaeth Ffwrnais Chwyth Rhif 4, a godwyd ddiwedd yr 1950au, ei haearn olaf, gan ddod â mwy na chan mlynedd o wneud dur yn y ffordd draddodiadol ym Mhort Talbot i ben; roedd Rhif 5 wedi cau ym mis Gorffennaf.[[cite:g35-tce-portalbot2024]] Roedd bron i 2,000 o swyddi i fynd, a bydd dur yn cael ei wneud eto yn y dref mewn ffwrnais arc drydan newydd a fydd yn costio £1.25 biliwn.[[cite:g35-pa-portalbot2024]]",
    ],
)

ADD["town:town-pembroke"] = dict(
    en=[
        "## Arnulf’s priory at Monkton",
        "Beside the town lies Monkton. Its priory of St Nicholas was founded in 1098 by Arnulf of Montgomery, earl of Pembroke, as a house of the abbey of St Martin at Séez in Normandy, and it was later given to St Albans.[[cite:g72-monastic-pembroke]] It was dissolved in 1539, and its church is now the parish church.[[cite:g03-coflein-monkton]]",
        "Monkton Old Hall, perhaps of the thirteenth or fourteenth century, has two halls, one above the other, the lower one vaulted and partly cut into the rock. It may have been the priory’s guesthouse, and it was rescued from ruin in the late nineteenth and early twentieth centuries.[[cite:g72-coflein-monktonhall]] Today it belongs to the Landmark Trust.[[cite:g72-monastic-pembroke]]",
        "## The great tower",
        "William Marshal’s great round tower rises to a stone vault and a double row of battlements, and it was copied across south-west Wales, at Benton, Manorbier, Tenby and Llawhaden.[[cite:lp-penfro-coflein]] Before Marshal’s day, in 1105, Gerald of Windsor had been made the king’s steward here.[[cite:g20-cadw-pembroke]]",
        "Pembroke had its own mint, and a silver penny of King Stephen struck here by the moneyer Gilpatrick still survives.[[cite:cn-bm-pembroke]] In 2013 a survey from the air found the parchmarks of a great late-medieval hall-house in the outer ward, and finds of Roman coins may show that people lived on the rock long before the Normans came.[[cite:lp-penfro-coflein]]",
        "## Jasper Tudor’s Pembroke",
        "Jasper Tudor, son of Owain Tudur and Catherine de Valois, was made earl of Pembroke, and after the death of his brother Edmund in 1456 he lived at Pembroke and took the care of his young nephew Henry.[[cite:g20-dwb-jasper]] Henry was brought up in the castle until 1471.[[cite:g03-cadw-pembroke-castle]]",
        "For a time the boy was in other Welsh hands. When Pembroke Castle submitted to the Yorkist William Herbert of Raglan, Herbert was given the care of young Henry, and in his will he planned to marry him to his daughter Maud.[[cite:g20-dwb-herbert]]",
        "That year, after the battle of Tewkesbury, Jasper took Henry out of Wales to safety in Brittany. Fourteen years later uncle and nephew landed together at Milford, in 1485, and Jasper fought beside Henry at Bosworth; afterwards he was made duke of Bedford and justiciar of South Wales.[[cite:g20-dwb-jasper]]",
        "## Mayor Poyer and the siege of 1648",
        "In the Civil War Pembroke was led by its mayor, John Poyer, a leading merchant of the town, who organised the defence of the town and castle and held out against the Royalists in 1643.[[cite:cw-dwb-poyer]]",
        "In 1647, when Parliament moved to disband its soldiers, he refused to give up the castle, and on 23 March 1648 he declared for the king at Pembroke. Cromwell himself came to besiege the castle, and Pembroke held out until 11 July 1648.[[cite:g27-bcw-1648,g20-cadw-pembroke]]",
        "## Wesley in Main Street",
        "On Main Street stands the Old Chapel, a tall stone building with a vaulted basement, probably late medieval. It takes its name from the tradition that John Wesley preached here in 1767, and he preached in the district every year from 1763 to 1789.[[cite:g72-cadw-pembrokeoldchapel]]",
        "## Pembroke Dock",
        "Two miles away, beside the fishing village of Paterchurch, the Royal Navy formally set up a dockyard in 1814, and the village grew into the town of Pembroke Dock. The first ships launched there were the twenty-gun Valorous and Ariadne, in February 1816, and in the 112 years until it closed in 1926 the yard built 268 ships for the Navy, among them five royal yachts.[[cite:g03-rmg-pdock]] To guard it the Defensible Barracks were raised, with a gatehouse dated 1844, a sliding drawbridge, and outer walls pierced with 419 loops for muskets.[[cite:t3b-cadw-pdock-barracks]]",
    ],
    cy=[
        "## Priordy Arnulf ym Monkton",
        "Wrth ymyl y dref mae Monkton. Sefydlwyd ei briordy, priordy Sant Nicolas, yn 1098 gan Arnulf de Montgomery, iarll Penfro, yn dŷ i abaty Sant Martin yn Séez yn Normandi, ac fe’i rhoddwyd wedyn i St Albans.[[cite:g72-monastic-pembroke]] Fe’i diddymwyd yn 1539, a’i eglwys bellach yw eglwys y plwyf.[[cite:g03-coflein-monkton]]",
        "Mae gan Hen Neuadd Monkton, o’r drydedd ganrif ar ddeg neu’r bedwaredd ar ddeg efallai, ddwy neuadd, y naill uwchben y llall, a’r isaf yn gromennog ac wedi’i thorri’n rhannol i’r graig. Efallai mai tŷ gwesteion y priordy ydoedd, ac fe’i hachubwyd rhag adfail ddiwedd y bedwaredd ganrif ar bymtheg a dechrau’r ugeinfed.[[cite:g72-coflein-monktonhall]] Heddiw mae’n eiddo i’r Landmark Trust.[[cite:g72-monastic-pembroke]]",
        "## Y tŵr mawr",
        "Mae tŵr crwn mawr William Marshal yn codi at gromen garreg a rhes ddwbl o fylchfuriau, ac fe’i copïwyd ar draws de-orllewin Cymru, yn Benton, Maenorbŷr, Dinbych-y-pysgod a Llawhaden.[[cite:lp-penfro-coflein]] Cyn dyddiau Marshal, yn 1105, roedd Gerallt de Windsor wedi’i wneud yn stiward y brenin yma.[[cite:g20-cadw-pembroke]]",
        "Roedd gan Benfro ei bathdy ei hun, ac mae ceiniog arian o eiddo’r Brenin Steffan a fathwyd yma gan y bathwr Gilpatrick wedi goroesi.[[cite:cn-bm-pembroke]] Yn 2013 daeth arolwg o’r awyr o hyd i olion crasu tŷ neuadd mawr o ddiwedd yr oesoedd canol yn y ward allanol, ac efallai fod darnau arian Rhufeinig yn dangos bod pobl yn byw ar y graig ymhell cyn dyfod y Normaniaid.[[cite:lp-penfro-coflein]]",
        "## Penfro Siasbar Tudur",
        "Gwnaed Siasbar Tudur, mab Owain Tudur a Chatrin de Valois, yn iarll Penfro, ac wedi marw ei frawd Edmwnd yn 1456 bu’n byw ym Mhenfro a chymryd gofal o’i nai ifanc Harri.[[cite:g20-dwb-jasper]] Magwyd Harri yn y castell hyd 1471.[[cite:g03-cadw-pembroke-castle]]",
        "Am gyfnod bu’r bachgen mewn dwylo Cymreig eraill. Pan ildiodd Castell Penfro i’r Iorcydd Wiliam Herbert o Raglan, rhoddwyd gofal Harri ifanc i Herbert, ac yn ei ewyllys bwriadai ei briodi â’i ferch Maud.[[cite:g20-dwb-herbert]]",
        "Y flwyddyn honno, wedi brwydr Tewkesbury, aeth Siasbar â Harri allan o Gymru i ddiogelwch yn Llydaw. Bedair blynedd ar ddeg yn ddiweddarach glaniodd ewythr a nai gyda’i gilydd yn Aberdaugleddau, yn 1485, ac ymladdodd Siasbar wrth ochr Harri yn Bosworth; wedyn fe’i gwnaed yn ddug Bedford ac yn ustus De Cymru.[[cite:g20-dwb-jasper]]",
        "## Y Maer Poyer a gwarchae 1648",
        "Yn y Rhyfel Cartref arweiniwyd Penfro gan ei maer, John Poyer, un o brif fasnachwyr y dref, a drefnodd amddiffyn y dref a’r castell a dal allan yn erbyn y Brenhinwyr yn 1643.[[cite:cw-dwb-poyer]]",
        "Yn 1647, pan geisiodd y Senedd ddiddymu ei milwyr, gwrthododd ildio’r castell, ac ar 23 Mawrth 1648 cyhoeddodd o blaid y brenin ym Mhenfro. Daeth Cromwell ei hun i warchae ar y castell, a daliodd Penfro allan hyd 11 Gorffennaf 1648.[[cite:g27-bcw-1648,g20-cadw-pembroke]]",
        "## Wesley yn y Stryd Fawr",
        "Ar y Stryd Fawr saif yr Hen Gapel, adeilad carreg tal â seler gromennog, o ddiwedd yr oesoedd canol mae’n debyg. Mae’n cael ei enw o’r traddodiad i John Wesley bregethu yma yn 1767, a bu’n pregethu yn yr ardal bob blwyddyn o 1763 hyd 1789.[[cite:g72-cadw-pembrokeoldchapel]]",
        "## Doc Penfro",
        "Ddwy filltir i ffwrdd, wrth ymyl pentref pysgota Paterchurch, sefydlodd y Llynges Frenhinol iard longau’n ffurfiol yn 1814, a thyfodd y pentref yn dref Doc Penfro. Y llongau cyntaf a lansiwyd yno oedd y Valorous a’r Ariadne, ag ugain gwn yr un, ym mis Chwefror 1816, ac yn y 112 o flynyddoedd hyd ei chau yn 1926 adeiladodd yr iard 268 o longau i’r Llynges, yn eu plith bum cwch hwylio brenhinol.[[cite:g03-rmg-pdock]] I’w gwarchod codwyd y Barics Amddiffynnol, â phorthdy wedi’i ddyddio 1844, pont godi lithr, a muriau allanol â 419 o dyllau i fysgedi.[[cite:t3b-cadw-pdock-barracks]]",
    ],
)

ADD["event:The Urdd is founded"] = dict(
    en=[
        "## The first aelwyd at Treuddyn",
        "The movement soon put down roots in the villages. The first Urdd aelwyd, or youth club, was held at Treuddyn in Flintshire in 1922, and the village marked the Urdd’s ninetieth birthday with a history project of its own.[[cite:g53-hlf-treuddyn]]",
        "Ifan ab Owen Edwards, son of Sir O. M. Edwards, was born at Llanuwchllyn in 1895, and he took his father’s last wish, that Wales should have better chances in education, as the guide of his life. He edited Cymru’r Plant from 1920 to 1950, and in winter he carried his magic lantern through the villages of Wales to show his own photographs of the Urdd at work.[[cite:pm-iaoe-dwb]]",
        "## Sport, cruises and a Welsh school",
        "Year by year the Urdd found new things for the young people of Wales to do: athletic meetings from 1932, pleasure cruises from 1933, a camp for learners of Welsh and a football league for the Urdd cup in 1941, and an international camp in 1948. With J. Ellis Williams, Sir Ifan made the first Welsh sound film, The Quarryman, for a travelling cinema.[[cite:pm-iaoe-dwb]]",
        "Through his efforts a Welsh school opened at Aberystwyth in 1939, and he counted it the most successful and valuable work he had ever been part of. He was knighted in 1947.[[cite:pm-iaoe-dwb]]",
        "## Llangrannog grows",
        "The camp at Llangrannog grew with the movement. In 1938 it held its first mixed camp, and a camp for grown-ups who wanted to relive their youth; a gym followed in 1939.[[cite:ma-llangrannog-urdd,mx-llangr-urdd2]] In 1967 families from Aberfan stayed there free of charge, and later they gave the camp a trampoline. In 1968 the Urdd paid £18,000 for Cefn Cwrt, the farm on which the camp stands, the highest price it had yet paid for land.[[cite:ma-llangrannog-urdd,mx-llangr-urdd2]]",
        "## Stars of the Urdd stage",
        "In 2005 the Urdd Eisteddfod was held at the Urdd’s new home in the Wales Millennium Centre in Cardiff Bay, with about 15,000 competitors, and Ioan Gruffudd, Matthew Rhys and Bryn Terfel all began their careers on its stage.[[cite:g35-bbc-urdd2005]] Sir Ifan’s son Prys Edwards served the Urdd as treasurer, chair and president, and also chaired S4C.[[cite:g53-cn-prysedwards]]",
        "## A message to the world",
        "The Urdd also carries the Message of Peace and Goodwill, first sent in 1922 by the Rev. Gwilym Davies of Cwm Rhymni. It was first broadcast by the BBC in 1924, sixty-eight countries had answered it by 1935, and it went out without fail even in the Second World War; today it is translated into more than fifty languages.[[cite:g35-urdd-peacehistory]]",
    ],
    cy=[
        "## Yr aelwyd gyntaf yn Nhreuddyn",
        "Buan y bwriodd y mudiad wreiddiau yn y pentrefi. Cynhaliwyd aelwyd gyntaf yr Urdd yn Nhreuddyn yn Sir y Fflint yn 1922, a dathlodd y pentref nawdegfed pen-blwydd yr Urdd â phrosiect hanes ei hun.[[cite:g53-hlf-treuddyn]]",
        "Ganed Ifan ab Owen Edwards, mab Syr O. M. Edwards, yn Llanuwchllyn yn 1895, a chymerodd ddymuniad olaf ei dad, y dylai Cymru gael gwell cyfleoedd addysg, yn arweiniad i’w fywyd. Golygodd Cymru’r Plant o 1920 hyd 1950, ac yn y gaeaf cariai ei lusern hud drwy bentrefi Cymru i ddangos ei luniau ei hun o waith yr Urdd.[[cite:pm-iaoe-dwb]]",
        "## Chwaraeon, mordeithiau ac ysgol Gymraeg",
        "Flwyddyn ar ôl blwyddyn cafodd yr Urdd bethau newydd i bobl ifanc Cymru eu gwneud: mabolgampau o 1932, mordeithiau pleser o 1933, gwersyll i ddysgwyr Cymraeg a chynghrair pêl-droed am gwpan yr Urdd yn 1941, a gwersyll rhyngwladol yn 1948. Gyda J. Ellis Williams gwnaeth Syr Ifan y ffilm lafar Gymraeg gyntaf, Y Chwarelwr, ar gyfer sinema deithiol.[[cite:pm-iaoe-dwb]]",
        "Drwy ei ymdrechion agorodd ysgol Gymraeg yn Aberystwyth yn 1939, a chyfrifai hi’r gwaith mwyaf llwyddiannus a gwerthfawr y bu erioed yn rhan ohono. Fe’i hurddwyd yn farchog yn 1947.[[cite:pm-iaoe-dwb]]",
        "## Llangrannog yn tyfu",
        "Tyfodd gwersyll Llangrannog gyda’r mudiad. Yn 1938 cynhaliodd ei wersyll cymysg cyntaf, a gwersyll i oedolion a fynnai ail-fyw eu hieuenctid; daeth campfa yn 1939.[[cite:ma-llangrannog-urdd,mx-llangr-urdd2]] Yn 1967 arhosodd teuluoedd o Aberfan yno yn rhad ac am ddim, ac wedyn rhoesant drampolîn i’r gwersyll. Yn 1968 talodd yr Urdd £18,000 am Gefn Cwrt, y fferm y saif y gwersyll arni, y pris uchaf a dalasai erioed am dir.[[cite:ma-llangrannog-urdd,mx-llangr-urdd2]]",
        "## Sêr llwyfan yr Urdd",
        "Yn 2005 cynhaliwyd Eisteddfod yr Urdd yng nghartref newydd yr Urdd yng Nghanolfan Mileniwm Cymru ym Mae Caerdydd, gyda thua 15,000 o gystadleuwyr, a dechreuodd Ioan Gruffudd, Matthew Rhys a Bryn Terfel i gyd eu gyrfaoedd ar ei llwyfan.[[cite:g35-bbc-urdd2005]] Gwasanaethodd Prys Edwards, mab Syr Ifan, yr Urdd fel trysorydd, cadeirydd a llywydd, a bu hefyd yn gadeirydd S4C.[[cite:g53-cn-prysedwards]]",
        "## Neges i’r byd",
        "Yr Urdd hefyd sy’n cario Neges Heddwch ac Ewyllys Da, a anfonwyd gyntaf yn 1922 gan y Parch. Gwilym Davies o Gwm Rhymni. Fe’i darlledwyd gyntaf gan y BBC yn 1924, roedd chwe deg ac wyth o wledydd wedi’i hateb erbyn 1935, ac aeth allan yn ddi-ffael hyd yn oed yn yr Ail Ryfel Byd; heddiw caiff ei chyfieithu i fwy na hanner cant o ieithoedd.[[cite:g35-urdd-peacehistory]]",
    ],
)

ADD["place:library"] = dict(
    en=[
        "## The first librarian",
        "The Library’s first librarian was John Ballinger, born at Pontnewynydd in 1860, who had made Cardiff’s public library one of the best in England and Wales. Appointed in 1908, he saw the Library open at Aberystwyth on 1 January 1909, and it flourished greatly under his care until he retired in 1930, the year he was knighted.[[cite:g22-dwb-ballinger]]",
        "Sir John Williams, its chief founder, was a minister’s son from Gwynfe in Carmarthenshire who became physician to the royal family. He was the Library’s first president from 1907, and when he died in 1926 he left it a very large sum of money and the rest of his books.[[cite:pi-sjw-dwb]]",
        "## Books for all Wales",
        "As the legal deposit library of Wales, the Library may claim a copy of every book, map, magazine and newspaper published in Britain and Ireland.[[cite:g22-walescom-nlw]] Its west and south fronts are faced in Portland stone and Cornish granite.[[cite:g22-coflein-nlw]]",
        "In 2013 the Book of Aneirin, written about 1265 and holding the Gododdin, became the last of the Four Ancient Books of Wales to be put online by the Library.[[cite:g05-bbc-aneirin2013]] In 2016 the Nanteos Cup, said to have come from Strata Florida, went on show here,[[cite:e5-nlw-nanteos]] and in October 2025 a permanent exhibition of the Welsh Women’s Peace Petition opened, with its oak chest.[[cite:pz-nlw-exhibition]]",
    ],
    cy=[
        "## Y llyfrgellydd cyntaf",
        "Llyfrgellydd cyntaf y Llyfrgell oedd John Ballinger, a aned ym Mhontnewynydd yn 1860, ac a wnaethai lyfrgell gyhoeddus Caerdydd yn un o’r goreuon yng Nghymru a Lloegr. Fe’i penodwyd yn 1908, a gwelodd y Llyfrgell yn agor yn Aberystwyth ar 1 Ionawr 1909, a ffynnodd yn fawr dan ei ofal nes iddo ymddeol yn 1930, y flwyddyn y cafodd ei urddo’n farchog.[[cite:g22-dwb-ballinger]]",
        "Roedd Syr John Williams, ei phrif sylfaenydd, yn fab i weinidog o Wynfe yn Sir Gaerfyrddin a ddaeth yn feddyg i’r teulu brenhinol. Ef oedd llywydd cyntaf y Llyfrgell o 1907, a phan fu farw yn 1926 gadawodd iddi swm mawr iawn o arian a gweddill ei lyfrau.[[cite:pi-sjw-dwb]]",
        "## Llyfrau i Gymru gyfan",
        "Fel llyfrgell adnau cyfreithiol Cymru, caiff y Llyfrgell hawlio copi o bob llyfr, map, cylchgrawn a phapur newydd a gyhoeddir ym Mhrydain ac Iwerddon.[[cite:g22-walescom-nlw]] Mae ei ffryntiau gorllewinol a deheuol wedi’u hwynebu â cherrig Portland a gwenithfaen Cernyw.[[cite:g22-coflein-nlw]]",
        "Yn 2013 Llyfr Aneirin, a ysgrifennwyd tua 1265 ac sy’n cynnwys y Gododdin, oedd yr olaf o Bedwar Llyfr Hynafol Cymru i’w roi ar-lein gan y Llyfrgell.[[cite:g05-bbc-aneirin2013]] Yn 2016 aeth Cwpan Nanteos, y dywedir iddo ddod o Ystrad Fflur, i’w arddangos yma,[[cite:e5-nlw-nanteos]] ac ym mis Hydref 2025 agorodd arddangosfa barhaol o Ddeiseb Heddwch Menywod Cymru, gyda’i chist dderw.[[cite:pz-nlw-exhibition]]",
    ],
)

ADD["place:menai"] = dict(
    en=[
        "## The battle of Porthaethwy",
        "The first written record of the town is a battle: in 1194 Llywelyn ap Iorwerth defeated his uncle Rhodri at Porthaethwy.[[cite:g23-menai-timeline]] A hundred years later, in 1294, a Crown survey valued the ferry at £2 13s 4d a year. Its main crossing ran from a pier near Ynys y Moch, where the bridge’s main pier stands now, to the rocks below Bodlondeb on the mainland.[[cite:g23-coflein-porthaethwy-ferry]]",
        "Further along the strait, at Moel-y-don, another ferry crossed the narrows from the sixteenth century; in the eighteenth century its boat carried fifteen men and ten horses, and it ran until October 1935.[[cite:t5-coflein-moelydon-ferry]]",
        "## Making and mending the chains",
        "The iron for Telford’s chains came from Hazledine’s foundry near Shrewsbury and was greased with warm linseed oil, and 150 men hauled the central chain up from its raft.[[cite:g13-pcw-menai]] Each chain was made of links of five wrought-iron bars, ten feet long, every piece was tested under strain before it was used, and the bolts that hold the chains in the rock are six inches thick.[[cite:g13-drewry-menai]] A steel road replaced the wooden one in 1893.[[cite:g13-pcw-menai]]",
        "Nearly two hundred years on, in October 2022, the bridge was closed suddenly when tests showed problems with its hangers, and after about four months it reopened to vehicles of up to 7.5 tonnes.[[cite:g13-bbc-menai-reopens]]",
        "## Under the bridge by airship",
        "To mark the Armistice of 1918 Major Thomas Elmhirst flew his Sea Scout Zero airship from RNAS Llangefni down to the strait and steered it under Telford’s bridge, with his friend Gordon Campbell VC beside him. It is still the only time an airship has been flown under a bridge.[[cite:g13-dailypost-airship]]",
        "## Ships and a poet",
        "From 1850 the ships of the Davies family of the town carried emigrants to America and Canada.[[cite:g23-menai-timeline]] The town had its own poet too: John Evans of Menai Bridge, Y Bardd Cocos, made the four lions of the Britannia Bridge famous in a rhyme, ‘Pedwar llew tew / Heb ddim blew / Dau ’ochr yma / A dau ’ochr drew’. Since the bridge was rebuilt after 1970 the lions stand too low to be seen from the road, but the two on the Anglesey side can be reached along the Anglesey Coastal Path.[[cite:tm5-dp-lions]]",
    ],
    cy=[
        "## Brwydr Porthaethwy",
        "Brwydr yw’r cofnod ysgrifenedig cyntaf o’r dref: yn 1194 trechodd Llywelyn ap Iorwerth ei ewythr Rhodri ym Mhorthaethwy.[[cite:g23-menai-timeline]] Ganrif yn ddiweddarach, yn 1294, prisiodd arolwg y Goron y fferi’n £2 13s 4c y flwyddyn. Rhedai ei phrif groesfan o bier ger Ynys y Moch, lle saif prif biler y bont heddiw, at y creigiau islaw Bodlondeb ar y tir mawr.[[cite:g23-coflein-porthaethwy-ferry]]",
        "Ymhellach ar hyd y Fenai, ym Moel-y-don, croesai fferi arall y culfor o’r unfed ganrif ar bymtheg; yn y ddeunawfed ganrif cariai ei chwch bymtheg o ddynion a deg ceffyl, a rhedodd hyd fis Hydref 1935.[[cite:t5-coflein-moelydon-ferry]]",
        "## Gwneud a thrwsio’r cadwyni",
        "Daeth yr haearn ar gyfer cadwyni Telford o ffowndri Hazledine ger Amwythig a’i iro ag olew had llin cynnes, a thynnodd 150 o ddynion y gadwyn ganol i fyny o’i rafft.[[cite:g13-pcw-menai]] Gwnaed pob cadwyn o ddolenni o bum bar o haearn gyr, deg troedfedd o hyd, profwyd pob darn dan straen cyn ei ddefnyddio, ac mae’r bolltau sy’n dal y cadwyni yn y graig yn chwe modfedd o drwch.[[cite:g13-drewry-menai]] Daeth ffordd ddur yn lle’r un bren yn 1893.[[cite:g13-pcw-menai]]",
        "Bron i ddau gan mlynedd yn ddiweddarach, ym mis Hydref 2022, caewyd y bont yn sydyn pan ddangosodd profion broblemau gyda’i chrogwyr, ac wedi tua phedwar mis ailagorodd i gerbydau hyd at 7.5 tunnell.[[cite:g13-bbc-menai-reopens]]",
        "## O dan y bont mewn llong awyr",
        "I nodi Cadoediad 1918 hedfanodd yr Uwchgapten Thomas Elmhirst ei long awyr Sea Scout Zero o RNAS Llangefni i lawr at y Fenai a’i llywio o dan bont Telford, gyda’i gyfaill Gordon Campbell VC wrth ei ochr. Dyma’r unig dro o hyd i long awyr gael ei hedfan o dan bont.[[cite:g13-dailypost-airship]]",
        "## Llongau a bardd",
        "O 1850 cariai llongau teulu Davies y dref ymfudwyr i America a Chanada.[[cite:g23-menai-timeline]] Roedd gan y dref ei bardd ei hun hefyd: gwnaeth John Evans o Borthaethwy, y Bardd Cocos, bedwar llew Pont Britannia’n enwog mewn rhigwm, ‘Pedwar llew tew / Heb ddim blew / Dau ’ochr yma / A dau ’ochr drew’. Ers ailgodi’r bont wedi 1970 mae’r llewod yn rhy isel i’w gweld o’r ffordd, ond gellir cyrraedd y ddau ar ochr Môn ar hyd Llwybr Arfordir Ynys Môn.[[cite:tm5-dp-lions]]",
    ],
)

ADD["town:town-harlech"] = dict(
    en=[
        "## Building on the rock",
        "Harlech was one of the fourteen great castles Edward I raised in and around north Wales, begun in 1283 in the same spring as Conwy and Caernarfon. In the summer of 1286 nearly 950 men were at work on it, 227 masons, 115 quarriers, 30 smiths, 22 carpenters and 546 labourers, and by the end of 1289 the castle was almost finished.[[cite:ha-tay-build]]",
        "Its builder, Master James of St George, came from Savoy. In July 1290 the king made him constable of Harlech, and for three years he lived here with his wife, Ambrosia, most likely in the great gatehouse.[[cite:ha-tay-james]]",
        "His castle still shows the marks of his homeland: spiral scaffolding, round-headed arches, an outer gate arch like the Porte du Sex at Saillon, and gatehouse windows strikingly like those of the castle of Chillon on Lake Geneva.[[cite:ha-tay-savoy]] When Owain Glyndŵr made Harlech his court, his own arms went with him: a harness decoration bearing them was found at the castle in 1923 and is kept by the National Museum of Wales.[[cite:ha-tay-glyndwr]]",
        "## Borough and assizes",
        "The town received its royal charter in 1284, and its common seal of 1549 reads SIGILLUM COMMUNE DE HARDLECH. In the rising of Madog ap Llywelyn in 1294–95 the castle was cut off by land, and it held out only because it was supplied by sea from Ireland.[[cite:ha-tay-later]]",
        "Harlech was the ancient shire town of Merioneth.[[cite:ha-lewis-harlech]] Under Elizabeth I the Merioneth assizes were held here, and because the justices and the sheriff lodged and dined in the castle while the court sat, it was kept in better repair than any other royal castle in north Wales.[[cite:ha-tay-16c]]",
        "## The last castle of the king",
        "In the Civil War the castle was held for the king from 1644 by its constable, Colonel William Owen of Brogyntyn. When its garrison, 28 common soldiers with officers, gentlemen and invalids, surrendered to Major-General Thomas Mytton on 15 March 1647, Harlech was the last royalist stronghold of all to fall, and its surrender marked the end of the Civil War.[[cite:ha-tay-civil]]",
        "## Painters, poets and the steepest street",
        "The castle drew the painters: Paul Sandby, J. M. W. Turner, John Varley and John Sell Cotman all came to draw it.[[cite:ha-tay-artists]] The poet Alfred Perceval Graves made his home at Erinfa, near the town, and his son Robert Graves spent time there as a child.[[cite:g72-coflein-erinfa]] Coleg Harlech gave a free, residential ‘second chance’ education to grown men and women from 1927 to 2017, in Wern Fawr, a house built by George Walton in 1908.[[cite:g72-planet-colegharlech]]",
        "In September 1942 an American P-38 Lightning fighter from Llanbedr came down off the coast near Harlech, and its pilot walked away safely; the plane lies under the sands, the first military aircraft crash site in the United Kingdom to be protected by law.[[cite:g72-cadw-p38]] And Guinness World Records has measured Ffordd Pen Llech at a gradient of 37.45 per cent, making it the steepest street in the world.[[cite:g72-bbc-penllech]]",
    ],
    cy=[
        "## Codi ar y graig",
        "Roedd Harlech yn un o’r pedwar castell mawr ar ddeg a gododd Edward I yng ngogledd Cymru ac o’i gwmpas, a’i ddechrau yn 1283 yn yr un gwanwyn â Chonwy a Chaernarfon. Yn haf 1286 roedd bron i 950 o ddynion wrth eu gwaith arno, 227 o seiri maen, 115 o chwarelwyr, 30 o ofaint, 22 o seiri coed a 546 o labrwyr, ac erbyn diwedd 1289 roedd y castell bron wedi’i orffen.[[cite:ha-tay-build]]",
        "Daeth ei adeiladydd, Meistr James o San Siôr, o Safwy. Ym mis Gorffennaf 1290 gwnaeth y brenin ef yn gwnstabl Harlech, ac am dair blynedd bu’n byw yma gyda’i wraig, Ambrosia, yn y porthdy mawr yn ôl pob tebyg.[[cite:ha-tay-james]]",
        "Mae ei gastell yn dal i ddangos olion ei famwlad: sgaffaldiau troellog, bwâu crwn, bwa porth allanol tebyg i’r Porte du Sex yn Saillon, a ffenestri porthdy tebyg iawn i rai castell Chillon ar Lyn Genefa.[[cite:ha-tay-savoy]] Pan wnaeth Owain Glyndŵr Harlech yn llys iddo, aeth ei arfbais gydag ef: cafwyd addurn harnais yn ei dwyn yn y castell yn 1923, ac fe’i cedwir gan Amgueddfa Genedlaethol Cymru.[[cite:ha-tay-glyndwr]]",
        "## Bwrdeistref a brawdlys",
        "Cafodd y dref ei siarter frenhinol yn 1284, ac mae ei sêl gyffredin o 1549 yn darllen SIGILLUM COMMUNE DE HARDLECH. Yng ngwrthryfel Madog ap Llywelyn yn 1294–95 torrwyd y castell i ffwrdd ar y tir, a daliodd allan dim ond am ei fod yn cael ei gyflenwi dros y môr o Iwerddon.[[cite:ha-tay-later]]",
        "Harlech oedd hen dref sirol Meirionnydd.[[cite:ha-lewis-harlech]] Dan Elisabeth I cynhelid brawdlys Meirionnydd yma, ac am fod yr ustusiaid a’r siryf yn lletya ac yn ciniawa yn y castell tra eisteddai’r llys, fe’i cedwid mewn gwell cyflwr nag unrhyw gastell brenhinol arall yng ngogledd Cymru.[[cite:ha-tay-16c]]",
        "## Castell olaf y brenin",
        "Yn y Rhyfel Cartref daliwyd y castell dros y brenin o 1644 gan ei gwnstabl, y Cyrnol William Owen o Frogyntyn. Pan ildiodd ei garsiwn, 28 o filwyr cyffredin gyda swyddogion, boneddigion a chleifion, i’r Uwchfrigadydd Thomas Mytton ar 15 Mawrth 1647, Harlech oedd yr olaf oll o gadarnleoedd y brenhinwyr i gwympo, a nododd ei ildio ddiwedd y Rhyfel Cartref.[[cite:ha-tay-civil]]",
        "## Arlunwyr, beirdd a’r stryd fwyaf serth",
        "Denodd y castell yr arlunwyr: daeth Paul Sandby, J. M. W. Turner, John Varley a John Sell Cotman i gyd i’w ddarlunio.[[cite:ha-tay-artists]] Gwnaeth y bardd Alfred Perceval Graves ei gartref yn Erinfa, ger y dref, a threuliodd ei fab Robert Graves amser yno’n blentyn.[[cite:g72-coflein-erinfa]] Rhoddodd Coleg Harlech addysg ‘ail gyfle’ breswyl a rhad ac am ddim i ddynion a menywod mewn oed o 1927 hyd 2017, yn Wern Fawr, tŷ a godwyd gan George Walton yn 1908.[[cite:g72-planet-colegharlech]]",
        "Ym mis Medi 1942 daeth awyren ymladd P-38 Lightning Americanaidd o Lanbedr i lawr ger yr arfordir yn ymyl Harlech, a cherddodd ei pheilot oddi yno’n ddiogel; mae’r awyren yn gorwedd o dan y tywod, y safle damwain awyren filwrol gyntaf yn y Deyrnas Unedig i’w diogelu drwy gyfraith.[[cite:g72-cadw-p38]] Ac mae Guinness World Records wedi mesur graddiant Ffordd Pen Llech yn 37.45 y cant, gan ei gwneud y stryd fwyaf serth yn y byd.[[cite:g72-bbc-penllech]]",
    ],
)

ADD["place:aberfan"] = dict(
    en=[
        "## The warning of 1963",
        "Three years before the disaster, on 24 July 1963, the borough engineer wrote that the slurry being tipped behind Pantglas Schools was so fluid, and the slope so steep, ‘that it could not possibly stay in position in the winter time or during periods of heavy rain’.[[cite:g30-nuff-let1963]]",
        "## The Tribunal",
        "On 26 October 1966 Cledwyn Hughes, Secretary of State for Wales, appointed a Tribunal of Inquiry under Sir Herbert Edmund Davies, a Welshman born and bred in a neighbouring valley, with Tasker Watkins as its counsel.[[cite:g30-nuff-tribunal,g16-hansard-aberfan1967,g55-nuffield-aberfan]] It sat for 76 days, heard 136 witnesses and examined 300 exhibits, the longest inquiry of its kind in Britain until then, and its report was published on 3 August 1967.[[cite:g16-gov-aberfaninquiry]]",
        "S. O. Davies, member of parliament for Merthyr Tydfil, who lived ‘in the shadow of its consequences’, fought in the House of Commons in 1968 against taking money from the village to clear the tips, calling it ‘a cruel thing to take that money from that village after that appalling disaster’.[[cite:g38-hansard-sodavies]]",
        "## A welcome at Llangrannog",
        "Wales gathered round the village. In 1967 families from Aberfan stayed at the Urdd camp at Llangrannog free of charge, and later they gave the camp a trampoline.[[cite:ma-llangrannog-urdd,mx-llangr-urdd2]]",
        "## Sixty years on",
        "For the sixtieth anniversary, on 21 October 2026, the memorial service was held at Aberfan Cemetery at 9.15 in the morning.[[cite:aberfan-merthyr-60]] The King, the Queen and the Prince of Wales came to the memorial garden, and the King spoke of ‘stories of heartbreak, but also of heroism’; at Ynysowen school stands the Memorial Tree, its clock set at 9.13.[[cite:aberfan-pa-60]]",
    ],
    cy=[
        "## Rhybudd 1963",
        "Dair blynedd cyn y trychineb, ar 24 Gorffennaf 1963, ysgrifennodd peiriannydd y fwrdeistref fod y slyri a domennid y tu ôl i Ysgolion Pantglas mor llifeiriol, a’r llethr mor serth, ‘na allai o bosibl aros yn ei le yn y gaeaf nac ar adegau o law trwm’.[[cite:g30-nuff-let1963]]",
        "## Y Tribiwnlys",
        "Ar 26 Hydref 1966 penododd Cledwyn Hughes, Ysgrifennydd Gwladol Cymru, Dribiwnlys Ymchwiliad dan Syr Herbert Edmund Davies, Cymro a aned ac a fagwyd mewn cwm cyfagos, gyda Tasker Watkins yn gwnsler iddo.[[cite:g30-nuff-tribunal,g16-hansard-aberfan1967,g55-nuffield-aberfan]] Eisteddodd am 76 diwrnod, clywodd 136 o dystion ac archwiliodd 300 o arddangosion, yr ymchwiliad hiraf o’i fath ym Mhrydain hyd hynny, a chyhoeddwyd ei adroddiad ar 3 Awst 1967.[[cite:g16-gov-aberfaninquiry]]",
        "Brwydrodd S. O. Davies, aelod seneddol Merthyr Tudful, a fyw ‘yng nghysgod ei ganlyniadau’, yn Nhŷ’r Cyffredin yn 1968 yn erbyn cymryd arian oddi ar y pentref i glirio’r tomenni, gan alw hynny’n ‘beth creulon i gymryd yr arian hwnnw oddi ar y pentref hwnnw wedi’r trychineb ofnadwy hwnnw’.[[cite:g38-hansard-sodavies]]",
        "## Croeso yn Llangrannog",
        "Ymgasglodd Cymru o gwmpas y pentref. Yn 1967 arhosodd teuluoedd o Aberfan yng ngwersyll yr Urdd yn Llangrannog yn rhad ac am ddim, ac wedyn rhoesant drampolîn i’r gwersyll.[[cite:ma-llangrannog-urdd,mx-llangr-urdd2]]",
        "## Trigain mlynedd yn ddiweddarach",
        "Ar gyfer y trigeinfed pen-blwydd, ar 21 Hydref 2026, cynhaliwyd y gwasanaeth coffa ym Mynwent Aberfan am 9.15 y bore.[[cite:aberfan-merthyr-60]] Daeth y Brenin, y Frenhines a Thywysog Cymru i’r ardd goffa, a soniodd y Brenin am ‘straeon o dorcalon, ond hefyd o arwriaeth’; yn ysgol Ynysowen saif y Goeden Goffa, a’i chloc wedi’i osod ar 9.13.[[cite:aberfan-pa-60]]",
    ],
)

ADD["town:town-merthyr-tydfil"] = dict(
    en=[
        "## The ironmasters’ town",
        "Josiah John Guest of Dowlais was elected without a contest in 1832 as the first member of parliament for the new borough of Merthyr, and he held the seat until his death in 1852. He was the chief promoter of the Taff Vale Railway and its first chairman.[[cite:g41-dwb-guest]]",
        "In 1833 he married Lady Charlotte Bertie. Within days of arriving at Dowlais she began to learn Middle Welsh, and with the help of Carnhuanawc and Tegid she translated the medieval Welsh stories of the Red Book of Hergest, published together as The Mabinogion.[[cite:pi-cguest-dwb]] After Sir John’s death the workmen of Dowlais raised £2,200 for a memorial to him, and the Guest Memorial Library and reading room opened in 1863; their gifts paid each year for scholarships for the children of the Dowlais schools.[[cite:k8-dowlais-library]]",
        "## Cyfarthfa and Ynysfach",
        "Nelson was said to favour Cyfarthfa iron for his cannon, and he visited the works in 1802; the Crawshays took a pile of cannon balls as the company’s crest.[[cite:g12-bbc-cyfarthfa]] Its sister works at Ynysfach was founded in 1801, and the engine house of 1836, which held a beam blowing engine made at Neath Abbey, is the prime example of the Crawshays’ style of building.[[cite:g12-cadw-ynysfach]]",
        "Joseph Parry was born at No. 4 Chapel Row, a short terrace of early ironworkers’ houses in Georgetown, which is now a small museum beside a stretch of the old Glamorganshire Canal.[[cite:g33-coflein-chapelrow]]",
        "## The first steam coal",
        "Merthyr also saw the beginning of the steam-coal trade. In 1828 Robert and Lucy Thomas opened a level at Waunwyllt to work the coal best suited to steamships,[[cite:g47-ggat-waunwyllt]] and about 1890 an iron fountain was raised in the town in their memory, as ‘the pioneers in 1828 of the South Wales Steam Coal Trade’.[[cite:g47-cadw-thomasfountain]]",
        "## After iron",
        "King George V and Queen Mary visited the Dowlais steelworks on 27 June 1912, and they left through a triumphal arch of steel rails and sleepers twisted into shapes by the works’ craftsmen.[[cite:g12-pcw-dowlais1912]] When the old industry had gone, the Hoover factory at Pentrebach, opened on 12 October 1948, brought new work to the valley.[[cite:g72-pcw-hoover]]",
        "Laura Ashley, born in Dowlais and Welsh through and through, opened her first shop in 1961 at Machynlleth, with a factory at Carno two years later.[[cite:g02-bbc-lauraashley]]",
        "Cyfarthfa Castle reopened in March 2026 after improvements; in 2025 it had more than 59,000 visitors, three-quarters more than the year before.[[cite:it-nation-cyfarthfa-2026]]",
    ],
    cy=[
        "## Tref y meistri haearn",
        "Etholwyd Josiah John Guest o Ddowlais yn ddiwrthwynebiad yn 1832 yn aelod seneddol cyntaf bwrdeistref newydd Merthyr, a daliodd y sedd hyd ei farw yn 1852. Ef oedd prif hyrwyddwr Rheilffordd Cwm Taf a’i chadeirydd cyntaf.[[cite:g41-dwb-guest]]",
        "Yn 1833 priododd yr Arglwyddes Charlotte Bertie. O fewn dyddiau i gyrraedd Dowlais dechreuodd ddysgu Cymraeg Canol, a gyda chymorth Carnhuanawc a Thegid cyfieithodd straeon Cymraeg canoloesol Llyfr Coch Hergest, a gyhoeddwyd gyda’i gilydd fel The Mabinogion.[[cite:pi-cguest-dwb]] Wedi marw Syr John casglodd gweithwyr Dowlais £2,200 am gofeb iddo, ac agorodd Llyfrgell ac ystafell ddarllen Goffa Guest yn 1863; talai eu rhoddion bob blwyddyn am ysgoloriaethau i blant ysgolion Dowlais.[[cite:k8-dowlais-library]]",
        "## Cyfarthfa ac Ynysfach",
        "Dywedid bod Nelson yn ffafrio haearn Cyfarthfa i’w ynnau mawr, ac ymwelodd â’r gwaith yn 1802; cymerodd teulu Crawshay bentwr o beli canon yn arwyddlun i’r cwmni.[[cite:g12-bbc-cyfarthfa]] Sefydlwyd ei chwaer-waith yn Ynysfach yn 1801, a thŷ injan 1836, a ddaliai beiriant chwythu trawst a wnaed yng Ngwaith Abaty Nedd, yw’r enghraifft orau o ddull adeiladu teulu Crawshay.[[cite:g12-cadw-ynysfach]]",
        "Ganed Joseph Parry yn Rhif 4 Chapel Row, teras byr o dai gweithwyr haearn cynnar yn Georgetown, sydd bellach yn amgueddfa fach wrth ymyl darn o hen Gamlas Morgannwg.[[cite:g33-coflein-chapelrow]]",
        "## Y glo stêm cyntaf",
        "Gwelodd Merthyr hefyd ddechrau’r fasnach glo stêm. Yn 1828 agorodd Robert a Lucy Thomas lefel yn Waunwyllt i weithio’r glo a weddai orau i longau stêm,[[cite:g47-ggat-waunwyllt]] a thua 1890 codwyd ffynnon haearn yn y dref er cof amdanynt, fel ‘arloeswyr Masnach Glo Stêm De Cymru yn 1828’.[[cite:g47-cadw-thomasfountain]]",
        "## Wedi’r haearn",
        "Ymwelodd y Brenin Siôr V a’r Frenhines Mary â gwaith dur Dowlais ar 27 Mehefin 1912, ac aethant ymaith drwy fwa buddugoliaeth o reiliau a sliperi dur wedi’u plygu’n siapiau gan grefftwyr y gwaith.[[cite:g12-pcw-dowlais1912]] Wedi i’r hen ddiwydiant fynd, daeth ffatri Hoover ym Mhentre-bach, a agorwyd ar 12 Hydref 1948, â gwaith newydd i’r cwm.[[cite:g72-pcw-hoover]]",
        "Agorodd Laura Ashley, a aned yn Nowlais ac a oedd yn Gymraes i’r carn, ei siop gyntaf yn 1961 ym Machynlleth, gyda ffatri yng Ngharno ddwy flynedd yn ddiweddarach.[[cite:g02-bbc-lauraashley]]",
        "Ailagorodd Castell Cyfarthfa ym mis Mawrth 2026 wedi gwelliannau; yn 2025 cafodd fwy na 59,000 o ymwelwyr, dri chwarter yn fwy na’r flwyddyn cynt.[[cite:it-nation-cyfarthfa-2026]]",
    ],
)
