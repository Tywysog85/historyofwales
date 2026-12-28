"""Three-minute battle write-ups, batch m (Ifan, 18 November 2026: every page at least a 3-minute read). See src/battle_long.py.

The Welsh Guards at Boulogne (1940) and Brussels (1944), the 53rd (Welsh) Division in the Reichswald (1945), the Welch
Regiment in Korea (1951–52) and the Welsh Guards in Helmand (2009). Sources: the official histories (Ellis; Stacey),
the Imperial War Museums, the BBC, the Welsh Guards' own history, Nation.Cymru, the Ministry of Defence notices,
the North Wales Daily Post, People's Collection Wales and the Korean War Memorials interviews at Maindy Barracks.
"""
from battle_long_chron1 import REFS

CITES = {}
LONG = {}

# ---------------------------------------------------------------- sources
CITES["b3m-ellis-boulogne"] = dict(
    short=("Ellis, 1953", "Ellis, 1953"),
    t="The War in France and Flanders 1939–1940, chapter X: Defence of the Channel Ports, Boulogne",
    by=("L. F. Ellis, History of the Second World War, HMSO, 1953", "L. F. Ellis, History of the Second World War, HMSO, 1953"),
    note=("After the German armour reached the coast at Abbeville on 20 May 1940, Boulogne and Calais were, apart from Dunkirk, the only "
          "ports supplying the British Army; the 20th Guards Brigade, training at Camberley on 21 May, landed at Boulogne less than 24 hours "
          "later with the 2nd Irish Guards and 2nd Welsh Guards under Brigadier Fox-Pitt; the Welsh Guards held the town north-east of the "
          "Liane, the western slopes of Mont Lambert and St Martin Boulogne, on a six-mile perimeter; German tanks attacked them at about "
          "8 p.m. and at dusk on 22 May and were driven off; on 23 May attacks came from all sides and the battalions were drawn back to the "
          "town; destroyers shelled German guns and took off the wounded; the XIX Corps war diary said the defenders fought ‘tenaciously for "
          "every inch of ground’; the brigade was ordered home that evening and destroyers took the men off under fire, the Vimiera last with "
          "1,400; about 300 Welsh Guards were left, and under Major J. C. Windsor Lewis a party held the seaward end of the mole for 36 more "
          "hours until food and ammunition ran out; the German armour was held at Boulogne by British and French troops together.",
          "Wedi i arfau’r Almaen gyrraedd yr arfordir yn Abbeville ar 20 Mai 1940, Boulogne a Calais, ar wahân i Dunkirk, oedd yr unig "
          "borthladdoedd i gyflenwi’r Fyddin Brydeinig; roedd 20fed Brigâd y Gwarchodlu yn hyfforddi yn Camberley ar 21 Mai a glaniodd yn "
          "Boulogne lai na 24 awr wedyn gyda’r 2il Warchodlu Gwyddelig a’r 2il Warchodlu Cymreig dan y Brigadydd Fox-Pitt; daliodd y "
          "Gwarchodlu Cymreig y dref i’r gogledd-ddwyrain o’r Liane, llethrau gorllewinol Mont Lambert a St Martin Boulogne, ar gylch chwe "
          "milltir; ymosododd tanciau’r Almaen arnynt tua 8 yr hwyr ac wrth iddi nosi ar 22 Mai a’u gyrru’n ôl; ar 23 Mai daeth ymosodiadau "
          "o bob tu a thynnwyd y bataliynau’n ôl i’r dref; taniodd y llongau distryw at ynnau’r Almaen a chludo’r clwyfedigion; dywedodd "
          "dyddiadur rhyfel XIX Corps fod yr amddiffynwyr yn ymladd yn ddygn am bob modfedd; gorchmynnwyd y frigâd adref y noson honno a "
          "chludodd y llongau distryw y dynion dan dân, y Vimiera yn olaf gyda 1,400; gadawyd tua 300 o’r Gwarchodlu Cymreig, a than yr "
          "Uwchgapten J. C. Windsor Lewis daliodd mintai ben y morglawdd am 36 awr arall nes i’r bwyd a’r bwledi ddarfod; daliwyd arfau’r "
          "Almaen yn Boulogne gan filwyr Prydain a Ffrainc ynghyd."),
    url="https://ibiblio.org/hyperwar/UN/UK/UK-NWE-Flanders/UK-NWE-Flanders-10.html", lang="en")

CITES["b3m-bbc-boulogne"] = dict(
    short=("BBC, WW2 People’s War", "BBC, WW2 People’s War"),
    t="Fact File: Battle for Calais and Boulogne, 22 to 26 May 1940",
    by=("BBC History, WW2 People’s War timeline, 2003–2005", "BBC History, llinell amser WW2 People’s War, 2003–2005"),
    note=("The 2nd Welsh Guards were among the defenders of Boulogne; parts of the 20th Guards Brigade arrived from training camps in "
          "Surrey on 22 May and held off the 2nd Panzer Division until the order to evacuate the next evening; around 300 Welsh Guards "
          "remained, held out for another 36 hours until their ammunition ran out, and surrendered; the defence of the two ports slowed "
          "the German advance towards Dunkirk and helped the evacuation.",
          "Roedd 2il Fataliwn y Gwarchodlu Cymreig ymhlith amddiffynwyr Boulogne; cyrhaeddodd rhannau o 20fed Brigâd y Gwarchodlu o "
          "wersylloedd hyfforddi yn Surrey ar 22 Mai a dal yr 2il Adran Panzer yn ôl hyd y gorchymyn i adael y noson wedyn; arhosodd tua "
          "300 o’r Gwarchodlu Cymreig, gan ddal eu tir am 36 awr arall nes i’w bwledi ddarfod, ac ildio; arafodd amddiffyn y ddau "
          "borthladd ymdaith yr Almaen tua Dunkirk a helpu’r ymgilio."),
    url="https://www.bbc.co.uk/history/ww2peopleswar/timeline/factfiles/nonflash/a1120898.shtml", lang="en")

CITES["b3m-wg-history"] = dict(
    short=("Welsh Guards, regimental history", "Y Gwarchodlu Cymreig, hanes y gatrawd"),
    t="A Brief Look at Our History",
    by=("Welsh Guards Charity (the regiment’s own site)", "Elusen y Gwarchodlu Cymreig (gwefan y gatrawd ei hun)"),
    note=("The Welsh Guards were raised on 26 February 1915 and mounted their first King’s Guard on St David’s Day 1915; the 2nd "
          "Battalion was formed in 1939 and fought at Boulogne in 1940; the 1st Battalion (infantry) and 2nd Battalion (armoured) of the "
          "Guards Armoured Division were the first troops to re-enter Brussels on 3 September 1944 after an advance of 100 miles in one "
          "day, ‘an armoured dash unequalled for speed in this or any other war’; the 2009 tour in Afghanistan, Operation Herrick 10, saw "
          "some of the regiment’s most intense fighting since the Second World War and the loss of its commanding officer, Lieutenant Colonel "
          "Rupert Thorneloe, the first British Army battalion commander killed in action since 1982.",
          "Codwyd y Gwarchodlu Cymreig ar 26 Chwefror 1915 a buont ar Warchodlu’r Brenin am y tro cyntaf ar Ddydd Gŵyl Dewi 1915; ffurfiwyd "
          "yr 2il Fataliwn ym 1939 a bu’n ymladd yn Boulogne ym 1940; y Bataliwn 1af (troedfilwyr) a’r 2il Fataliwn (arfog) yn Adran Arfog "
          "y Gwarchodlu oedd y milwyr cyntaf i ailfynd i mewn i Frwsel ar 3 Medi 1944 wedi ymdaith o 100 milltir mewn diwrnod, ‘rhuthr arfog "
          "heb ei ail am gyflymder yn y rhyfel hwn nac unrhyw ryfel arall’; gwelodd taith 2009 yn Affganistan, Ymgyrch Herrick 10, yr ymladd "
          "ffyrnicaf ers yr Ail Ryfel Byd a cholli’r prif swyddog, yr Is-gyrnol Rupert Thorneloe, y cadlywydd bataliwn cyntaf o’r Fyddin "
          "Brydeinig i’w ladd mewn brwydr ers 1982."),
    url="https://www.welshguards.charity/regimental-history", lang="en")

CITES["b3m-nation-brussels"] = dict(
    short=("Nation.Cymru, 2024", "Nation.Cymru, 2024"),
    t="Belgium marks 80th anniversary of the liberation of Brussels by Welsh soldiers",
    by=("Luke James, Nation.Cymru, 1 September 2024", "Luke James, Nation.Cymru, 1 Medi 2024"),
    note=("At 7 p.m. on Sunday 3 September 1944 a Welsh Guards tank with a crew of five reached the Boulevard Anspach after an almost "
          "100-mile advance in one day, ending more than four years of occupation; after freeing Arras on 1 September the Guards had "
          "expected a rest, but were sent on to Brussels with the Grenadier Guards on another road; their Cromwell tanks could reach 31 miles "
          "an hour; the first tank was commanded by Lieutenant John Dent, aged 22; the resistance guided them into the city; they fought "
          "twice, near the Parc du Cinquantenaire and at the Place du Trône, and took about 700 prisoners; the crowds poured out within "
          "minutes; Lieutenant Colonel J. C. Windsor Lewis wrote of being kissed and hugged while trying to give orders over the wireless; "
          "the Welsh Guards paraded through Brussels on the first anniversary, Manneken Pis was dressed in their uniform, and in 2024 "
          "their band led the parade again.",
          "Am 7 yr hwyr nos Sul 3 Medi 1944 cyrhaeddodd tanc o’r Gwarchodlu Cymreig gyda chriw o bump y Boulevard Anspach wedi ymdaith o "
          "bron 100 milltir mewn diwrnod, gan roi terfyn ar fwy na phedair blynedd o feddiannaeth; wedi rhyddhau Arras ar 1 Medi roedd y "
          "Gwarchodlu’n disgwyl seibiant, ond fe’u hanfonwyd ymlaen i Frwsel gyda’r Gwarchodlu Grenadier ar ffordd arall; gallai eu tanciau "
          "Cromwell gyrraedd 31 milltir yr awr; yr Is-gapten John Dent, 22 oed, oedd yn arwain y tanc cyntaf; tywysodd y gwrthsafiad hwy i’r "
          "ddinas; buont yn ymladd ddwywaith, ger y Parc du Cinquantenaire ac yn y Place du Trône, a chymryd tua 700 o garcharorion; "
          "llifodd y tyrfaoedd allan o fewn munudau; ysgrifennodd yr Is-gyrnol J. C. Windsor Lewis am gael ei gusanu a’i gofleidio wrth "
          "geisio rhoi gorchmynion dros y radio; gorymdeithiodd y Gwarchodlu Cymreig drwy Frwsel ar y pen-blwydd cyntaf, gwisgwyd Manneken "
          "Pis yn eu lifrai, ac yn 2024 arweiniodd eu band yr orymdaith eto."),
    url="https://nation.cymru/feature/belgium-marks-80th-anniversary-of-the-liberation-of-brussels-by-welsh-soldiers", lang="en")

CITES["b3m-iwm-brussels"] = dict(
    short=("Imperial War Museums, film A70 150-7", "Amgueddfeydd Rhyfel Imperialaidd, ffilm A70 150-7"),
    t="The Guards Armoured Division charges into Brussels (film, 3 September 1944)",
    by=("Army Film and Photographic Unit, 1944; Imperial War Museums", "Uned Ffilm a Ffotograffau’r Fyddin, 1944; Amgueddfeydd Rhyfel Imperialaidd"),
    note=("Film shot on 3 September 1944: a jeep from the 1st Welsh Guards’ headquarters passes wrecked German transport on the road to "
          "Brussels, a 2-inch mortar team fires on Germans holding out near the highway, and in Brussels the tank crews of the 2nd "
          "(Armoured) Battalion Welsh Guards, the first Allied soldiers to enter the city, are given an enthusiastic welcome; Cromwell tanks.",
          "Ffilm a saethwyd ar 3 Medi 1944: jîp o bencadlys Bataliwn 1af y Gwarchodlu Cymreig yn mynd heibio i gerbydau Almaenig drylliedig "
          "ar y ffordd i Frwsel, tîm morter 2 fodfedd yn tanio at Almaenwyr ger y briffordd, ac ym Mrwsel criwiau tanciau 2il Fataliwn "
          "(Arfog) y Gwarchodlu Cymreig, y milwyr cyntaf o’r Cynghreiriaid i fynd i mewn i’r ddinas, yn cael croeso brwd; tanciau Cromwell."),
    url="https://www.iwm.org.uk/collections/item/object/1060024100", lang="en")

# ---------------------------------------------------------------- Boulogne, May 1940
E, BB, WG = "b3m-ellis-boulogne", "b3m-bbc-boulogne", "b3m-wg-history"
LONG["boulogne1940"] = dict(
    refs=REFS,
    en=[
        f"On 20 May 1940 the German armour broke through to the Channel coast at Abbeville. From then on Boulogne and Calais were, apart from Dunkirk, the only ports through which the British Army in France could be supplied, and there were no spare troops to hold them. The War Office sent the 20th Guards Brigade to Boulogne, and with it went the 2nd Battalion of the Welsh Guards.[[cite:{E}]]",
        "## From Camberley to the Channel",
        f"The brigade was training at Camberley on the morning of 21 May when the order came to go at once to Dover. Less than twenty-four hours later it was landing at Boulogne, escorted across by the destroyers Whitshed and Vimiera. Only two battalions had been sent, the 2nd Irish Guards and the 2nd Welsh Guards, with the brigade’s anti-tank company and a battery of the 69th Anti-Tank Regiment, under Brigadier W. A. F. L. Fox-Pitt.[[cite:{E},{BB}]] The 2nd Battalion of the Welsh Guards had been raised only in 1939.[[cite:{WG}]]",
        f"No British garrison had ever been stationed at Boulogne. The town was crowded with refugees, with young French and Belgian recruits not yet trained for battle, and with about 1,500 men of the Auxiliary Military Pioneer Corps, none of them equipped as fighting soldiers. The French commander, General Lanquetot, organised what defence he could with the men he had.[[cite:{E}]]",
        "## The line on the hills",
        f"Boulogne lies at the mouth of the River Liane, in a valley among high, rolling hills, and whoever holds those hills holds the town. The Irish Guards took the ground south-west of the river. The Welsh Guards covered the part of the town north-east of it, holding the western slopes of the Mont Lambert ridge, which looks down on most of the town and harbour, and the high ground through St Martin Boulogne. Together the two battalions were spread over a six-mile perimeter, thin on the ground.[[cite:{E}]] About fifty men of the 7th Royal West Kent and a hundred Royal Engineers took post on the right of the Welsh Guards after blowing up a road bridge across the river.[[cite:{E}]]",
        f"The German 2nd Armoured Division reached the outskirts in the afternoon of 22 May. After a first attack on the Irish Guards, its tanks came at the Welsh Guards at about eight in the evening and again as darkness fell, and each time they were driven off.[[cite:{E},{BB}]]",
        "## The fight for the town",
        f"At daybreak on 23 May the attack was renewed, and from about half past seven it came from all sides: tanks and infantry, with artillery and mortar fire. The infantry and the anti-tank gunners suffered heavily, some companies were forced to give ground, and by the end of a long morning the battalions were drawn back to the edge of the town.[[cite:{E}]] All morning destroyers of the Royal Navy came and went under close-range fire, shelling German guns and machine-gun posts in support of the Guards, while the wounded were taken off.[[cite:{E}]]",
        "> In and around Boulogne the enemy is fighting tenaciously for every inch of ground in order to prevent the important harbour falling into German hands. | German XIX Corps war diary, 23 May 1940, quoted by L. F. Ellis",
        f"That was how the German corps headquarters saw the Guards that afternoon, and so, its diary admits, the attack of the 2nd Armoured Division ‘only progresses slowly’.[[cite:{E}]]",
        "## Off by sea, and the stand on the mole",
        f"At about half past six that evening the War Office ordered the brigade home. With the whole harbour under fire, the destroyers Whitshed and Vimiera went in first, then Wild Swan, Venomous and Venetia, firing over open sights at tanks and guns a few hundred yards away while the Guards came aboard. Last of all, at about 1.40 in the morning of 24 May, the Vimiera came back for a second trip and carried 1,400 men to England.[[cite:{E}]]",
        f"About 300 Welsh Guards were still ashore when no more ships could come. Under Major J. C. Windsor Lewis, the rest of his company, with men of other regiments and a party of French infantry, held the seaward end of the harbour mole for a further thirty-six hours, surrounded and under fire from tanks, artillery and mortars. Only when it was clear that no ship could get in, and their food and ammunition were giving out, did they surrender.[[cite:{E},{BB}]]",
        f"The defence of Boulogne and Calais slowed the German advance towards Dunkirk and helped the evacuation of the armies there.[[cite:{BB}]] In the words of the official historian, the German armoured division was held at Boulogne by the joint action of British and French troops.[[cite:{E}]] Four years later J. C. Windsor Lewis, by then a lieutenant colonel, was with the Welsh Guards when they drove into Brussels.[[cite:b3m-nation-brussels]]",
    ],
    cy=[
        f"Ar 20 Mai 1940 torrodd arfau’r Almaen drwodd i arfordir y Sianel yn Abbeville. O hynny ymlaen Boulogne a Calais, ar wahân i Dunkirk, oedd yr unig borthladdoedd i gyflenwi’r Fyddin Brydeinig yn Ffrainc, ac nid oedd milwyr wrth gefn i’w dal. Anfonodd y Swyddfa Ryfel 20fed Brigâd y Gwarchodlu i Boulogne, a chyda hi aeth 2il Fataliwn y Gwarchodlu Cymreig.[[cite:{E}]]",
        "## O Camberley i’r Sianel",
        f"Roedd y frigâd yn hyfforddi yn Camberley fore 21 Mai pan ddaeth y gorchymyn i fynd ar unwaith i Dover. Lai na phedair awr ar hugain wedyn roedd yn glanio yn Boulogne, wedi’i hebrwng drosodd gan y llongau distryw Whitshed a Vimiera. Dim ond dau fataliwn a anfonwyd, yr 2il Warchodlu Gwyddelig a’r 2il Warchodlu Cymreig, gyda chwmni gwrth-danciau’r frigâd a batri o’r 69ain Gatrawd Gwrth-Danciau, dan y Brigadydd W. A. F. L. Fox-Pitt.[[cite:{E},{BB}]] Dim ond ym 1939 y codwyd 2il Fataliwn y Gwarchodlu Cymreig.[[cite:{WG}]]",
        f"Ni fu garsiwn Prydeinig erioed yn Boulogne. Roedd y dref yn llawn ffoaduriaid, recriwtiaid ifanc o Ffrainc a Gwlad Belg heb eu hyfforddi i ymladd, a thua 1,500 o ddynion y Corfflu Arloeswyr Milwrol Cynorthwyol, heb yr un ohonynt wedi’i arfogi fel milwr. Trefnodd y cadfridog Ffrengig, y Cadfridog Lanquetot, ba amddiffyn bynnag a allai gyda’r dynion oedd ganddo.[[cite:{E}]]",
        "## Y llinell ar y bryniau",
        f"Saif Boulogne ar aber afon Liane, mewn dyffryn ymhlith bryniau uchel, tonnog, a phwy bynnag sy’n dal y bryniau hynny sy’n dal y dref. Cymerodd y Gwarchodlu Gwyddelig y tir i’r de-orllewin o’r afon. Gwarchododd y Gwarchodlu Cymreig ran y dref i’r gogledd-ddwyrain ohoni, gan ddal llethrau gorllewinol crib Mont Lambert, sy’n edrych i lawr ar y rhan fwyaf o’r dref a’r harbwr, a’r tir uchel drwy St Martin Boulogne. Gyda’i gilydd roedd y ddau fataliwn wedi’u taenu ar gylch chwe milltir, yn denau ar y tir.[[cite:{E}]] Cymerodd tua hanner cant o ddynion 7fed Bataliwn y Royal West Kent a chant o Beirianwyr Brenhinol eu lle ar dde’r Gwarchodlu Cymreig wedi chwythu pont ffordd dros yr afon.[[cite:{E}]]",
        f"Cyrhaeddodd 2il Adran Arfog yr Almaen gyrion y dref brynhawn 22 Mai. Wedi ymosodiad cyntaf ar y Gwarchodlu Gwyddelig, daeth ei thanciau yn erbyn y Gwarchodlu Cymreig tua wyth yr hwyr ac eto wrth iddi nosi, a phob tro fe’u gyrrwyd yn ôl.[[cite:{E},{BB}]]",
        "## Y frwydr am y dref",
        f"Gyda’r wawr ar 23 Mai ailddechreuodd yr ymosod, ac o tua hanner awr wedi saith daeth o bob cyfeiriad: tanciau a throedfilwyr, gyda thân magnelau a morterau. Dioddefodd y troedfilwyr a’r gynwyr gwrth-danciau yn drwm, bu’n rhaid i rai cwmnïau ildio tir, ac erbyn diwedd bore hir tynnwyd y bataliynau’n ôl i gyrion y dref.[[cite:{E}]] Drwy’r bore daeth llongau distryw y Llynges Frenhinol i mewn ac allan dan dân agos, gan danio at ynnau a nythod gynnau peiriant yr Almaen i gynnal y Gwarchodlu, tra cludid y clwyfedigion ymaith.[[cite:{E}]]",
        "> In and around Boulogne the enemy is fighting tenaciously for every inch of ground in order to prevent the important harbour falling into German hands. | Dyddiadur rhyfel XIX Corps yr Almaen, 23 Mai 1940, fel y’i dyfynnir gan L. F. Ellis",
        f"Felly y gwelai pencadlys y corfflu Almaenig y Gwarchodlu y prynhawn hwnnw: roeddent yn ymladd yn ddygn am bob modfedd o dir i gadw’r harbwr pwysig, ac felly, yn ôl y dyddiadur ei hun, ‘dim ond yn araf’ y symudai ymosodiad yr 2il Adran Arfog.[[cite:{E}]]",
        "## Ymaith dros y môr, a’r safiad ar y morglawdd",
        f"Tua hanner awr wedi chwech y noson honno gorchmynnodd y Swyddfa Ryfel y frigâd adref. Gyda’r harbwr i gyd dan dân, aeth y llongau distryw Whitshed a Vimiera i mewn yn gyntaf, yna Wild Swan, Venomous a Venetia, gan danio’n syth at danciau a gynnau ychydig gannoedd o lathenni i ffwrdd tra dôi’r Gwarchodlu ar fwrdd. Yn olaf oll, tua 1.40 fore 24 Mai, daeth y Vimiera yn ôl am ail daith a chludo 1,400 o ddynion i Loegr.[[cite:{E}]]",
        f"Roedd tua 300 o’r Gwarchodlu Cymreig yn dal ar y lan pan na allai rhagor o longau ddod. Dan yr Uwchgapten J. C. Windsor Lewis, daliodd gweddill ei gwmni, gyda dynion o gatrodau eraill a mintai o droedfilwyr Ffrengig, ben môr morglawdd yr harbwr am dri deg chwe awr arall, wedi’u hamgylchynu a than dân tanciau, magnelau a morterau. Dim ond pan oedd yn amlwg na allai’r un llong ddod i mewn, a’u bwyd a’u bwledi’n darfod, yr ildiasant.[[cite:{E},{BB}]]",
        f"Arafodd amddiffyn Boulogne a Calais ymdaith yr Almaen tua Dunkirk a helpu i gludo’r byddinoedd oddi yno.[[cite:{BB}]] Yng ngeiriau’r hanesydd swyddogol, daliwyd adran arfog yr Almaen yn Boulogne drwy waith milwyr Prydain a Ffrainc ynghyd.[[cite:{E}]] Bedair blynedd yn ddiweddarach roedd J. C. Windsor Lewis, yn is-gyrnol erbyn hynny, gyda’r Gwarchodlu Cymreig pan yrron nhw i mewn i Frwsel.[[cite:b3m-nation-brussels]]",
    ],
)

# ---------------------------------------------------------------- Brussels, 3 September 1944
N, I = "b3m-nation-brussels", "b3m-iwm-brussels"
LONG["brussels1944"] = dict(
    refs=REFS,
    en=[
        f"At exactly seven o’clock in the evening of Sunday 3 September 1944 a tank appeared on the Boulevard Anspach, the main street of Brussels. Its crew of five were Welsh Guardsmen. They had just come almost a hundred miles in a single day, under attack along the way, and their arrival ended four years, three months and sixteen days of German occupation of the Belgian capital.[[cite:{N}]]",
        "## Two battalions, one regiment",
        f"The Welsh Guards had two battalions in the Guards Armoured Division. The 1st Battalion fought as infantry and the 2nd Battalion as an armoured battalion, and the two worked together.[[cite:{WG}]] The 2nd was the battalion that had held Boulogne in 1940.[[cite:{WG}]] By the summer of 1944 it was driving Cromwell tanks, newer and faster than the Shermans of the Grenadier Guards, able to reach about thirty miles an hour.[[cite:{N},{I}]]",
        f"On Friday 1 September the Welsh Guards freed the town of Arras in northern France. They hoped for a weekend to see to their ‘long-suffering vehicles’ and to rest, as Lieutenant Colonel J. C. Windsor Lewis wrote in his diary. Instead the order came to push on for Brussels. Bad weather stopped a planned air landing, so the task fell to the Welsh Guards and the Grenadier Guards, who took two separate roads.[[cite:{N}]]",
        "## The race",
        f"It became something of a race. Squadrons of the Household Cavalry went ahead of both columns in their armoured cars, and every time they met resistance the Guards had to stop and clear it before going on.[[cite:{N}]] A film shot that day by the Army Film and Photographic Unit shows a jeep from the 1st Welsh Guards’ headquarters passing German transport wrecked by the leading tanks and armoured cars, burning vehicles pushed to the side of the road, and a two-inch mortar team firing on Germans holding out near the highway.[[cite:{I}]]",
        f"The first tank into the city was commanded by Lieutenant John Dent, aged twenty-two, who was serving alongside his cousins. His son remembered that he always spoke of the speed: a moving tank is hard to hit, and the Guards went so fast that they reached Brussels with the Germans still there.[[cite:{N}]] On the edge of the city members of the Belgian resistance met them and guided Lieutenant Dent and his crew quickly towards the centre.[[cite:{N}]]",
        "## Into Brussels",
        f"The streets were empty at first, because the BBC’s French service had asked the people of Brussels to stay indoors and leave the way clear. On the way in the Guards fought twice, near the Parc du Cinquantenaire and at the Place du Trône beside the Royal Palace, and they ended the day with about seven hundred prisoners. The speed of their coming caught the last German forces by surprise.[[cite:{N}]]",
        f"Within five minutes of the first tank’s arrival, hundreds of people poured out onto the boulevard, pressing flowers, fruit and drink on their liberators. The Imperial War Museums’ catalogue records the tank crews of the 2nd Armoured Battalion Welsh Guards, the first Allied soldiers to enter the city, receiving an enthusiastic welcome.[[cite:{N},{I}]] Windsor Lewis wrote that he could not tell which was worse: to be kissed and hugged by the crowd while trying to give orders over the wireless and steer his tank, or to be clear of the crowd and shot at by Germans ‘who did not shoot straight’.[[cite:{N}]]",
        f"The regiment’s own history remembers it as ‘an armoured dash unequalled for speed in this or any other war’: the 1st and 2nd Battalions were the first troops to re-enter Brussels, after an advance of a hundred miles in one day.[[cite:{WG}]]",
        "## Belgium remembers Wales",
        f"Back home the South Wales Evening Post reported that Welsh soldiers had been first into Brussels: ‘It was a moving moment for two small nations who have always had much in common. Belgium will never forget Wales.’ A Belgian newspaper asked photographers to send in their pictures so that ‘nos premiers libérateurs les soldats gallois’, our first liberators the Welsh soldiers, could keep a memento of the day.[[cite:{N}]]",
        f"Belgium kept its word. The Welsh Guards were invited back to parade through Brussels on the first anniversary of the liberation, and the city’s famous little statue, the Manneken Pis, was dressed in their uniform. On the eightieth anniversary, in September 2024, the band of the Welsh Guards again led a parade through the city, past a uniformed Manneken Pis, to the Grand Place.[[cite:{N}]]",
    ],
    cy=[
        f"Am saith o’r gloch union nos Sul 3 Medi 1944 ymddangosodd tanc ar y Boulevard Anspach, prif stryd Brwsel. Gwarchodlu Cymreig oedd ei griw o bump. Roeddent newydd ddod bron gan milltir mewn un diwrnod, dan ymosodiad ar hyd y ffordd, a rhoddodd eu dyfodiad derfyn ar bedair blynedd, tri mis ac un diwrnod ar bymtheg o feddiannaeth Almaenig ar brifddinas Gwlad Belg.[[cite:{N}]]",
        "## Dau fataliwn, un gatrawd",
        f"Roedd gan y Gwarchodlu Cymreig ddau fataliwn yn Adran Arfog y Gwarchodlu. Ymladdai’r Bataliwn 1af fel troedfilwyr a’r 2il Fataliwn fel bataliwn arfog, a gweithiai’r ddau gyda’i gilydd.[[cite:{WG}]] Yr 2il oedd y bataliwn a fu’n dal Boulogne ym 1940.[[cite:{WG}]] Erbyn haf 1944 roedd yn gyrru tanciau Cromwell, yn fwy newydd ac yn gyflymach na thanciau Sherman y Gwarchodlu Grenadier, ac yn gallu cyrraedd tua 30 milltir yr awr.[[cite:{N},{I}]]",
        f"Ddydd Gwener 1 Medi rhyddhaodd y Gwarchodlu Cymreig dref Arras yng ngogledd Ffrainc. Roeddent yn gobeithio cael penwythnos i drin eu ‘cerbydau hirddioddefus’ a gorffwys, fel yr ysgrifennodd yr Is-gyrnol J. C. Windsor Lewis yn ei ddyddiadur. Yn hytrach daeth y gorchymyn i bwyso ymlaen am Frwsel. Rhwystrodd tywydd garw laniad o’r awyr a fwriadwyd, felly syrthiodd y gwaith ar y Gwarchodlu Cymreig a’r Gwarchodlu Grenadier, a gymerodd ddwy ffordd ar wahân.[[cite:{N}]]",
        "## Y ras",
        f"Trodd yn dipyn o ras. Aeth sgwadronau’r Household Cavalry o flaen y ddwy golofn yn eu ceir arfog, a phob tro y deuent ar draws gwrthwynebiad bu’n rhaid i’r Gwarchodlu aros a’i glirio cyn mynd ymlaen.[[cite:{N}]] Mae ffilm a saethwyd y diwrnod hwnnw gan Uned Ffilm a Ffotograffau’r Fyddin yn dangos jîp o bencadlys Bataliwn 1af y Gwarchodlu Cymreig yn mynd heibio i gerbydau Almaenig a ddrylliwyd gan y tanciau a’r ceir arfog blaen, cerbydau ar dân wedi’u gwthio i ochr y ffordd, a thîm morter dwy fodfedd yn tanio at Almaenwyr a ddaliai eu tir ger y briffordd.[[cite:{I}]]",
        f"Yr Is-gapten John Dent, dwy ar hugain oed, a oedd yn gwasanaethu ochr yn ochr â’i gefndryd, oedd yn arwain y tanc cyntaf i’r ddinas. Cofiai ei fab ei fod bob amser yn sôn am y cyflymder: anodd taro tanc sy’n symud, ac aeth y Gwarchodlu mor gyflym nes cyrraedd Brwsel a’r Almaenwyr yno o hyd.[[cite:{N}]] Ar gyrion y ddinas daeth aelodau o wrthsafiad Gwlad Belg i’w cyfarfod a thywys yr Is-gapten Dent a’i griw yn gyflym tua’r canol.[[cite:{N}]]",
        "## I mewn i Frwsel",
        f"Roedd y strydoedd yn wag ar y dechrau, gan fod gwasanaeth Ffrangeg y BBC wedi gofyn i bobl Brwsel aros yn eu tai a gadael y ffordd yn glir. Ar y ffordd i mewn bu’r Gwarchodlu’n ymladd ddwywaith, ger y Parc du Cinquantenaire ac yn y Place du Trône wrth y Palas Brenhinol, a gorffen y diwrnod gyda thua saith cant o garcharorion. Daliodd cyflymder eu dyfodiad weddill lluoedd yr Almaen yn ddiarwybod.[[cite:{N}]]",
        f"O fewn pum munud i’r tanc cyntaf gyrraedd, llifodd cannoedd o bobl allan i’r boulevard, gan bwyso blodau, ffrwythau a diod ar eu rhyddhawyr. Mae catalog yr Amgueddfeydd Rhyfel Imperialaidd yn cofnodi criwiau tanciau 2il Fataliwn Arfog y Gwarchodlu Cymreig, y milwyr cyntaf o’r Cynghreiriaid i fynd i mewn i’r ddinas, yn cael croeso brwd.[[cite:{N},{I}]] Ysgrifennodd Windsor Lewis na wyddai p’un oedd waethaf: cael ei gusanu a’i gofleidio gan y dyrfa wrth geisio rhoi gorchmynion dros y radio a llywio’i danc, neu fod yn rhydd o’r dyrfa a chael ei saethu gan Almaenwyr ‘nad oeddent yn saethu’n syth’.[[cite:{N}]]",
        f"Mae hanes y gatrawd ei hun yn ei gofio fel ‘rhuthr arfog heb ei ail am gyflymder yn y rhyfel hwn nac unrhyw ryfel arall’: y Bataliynau 1af a 2il oedd y milwyr cyntaf i ailfynd i mewn i Frwsel, wedi ymdaith o gan milltir mewn un diwrnod.[[cite:{WG}]]",
        "## Gwlad Belg yn cofio Cymru",
        f"Gartref adroddodd y South Wales Evening Post mai milwyr o Gymru oedd y cyntaf i mewn i Frwsel: ‘Roedd yn foment deimladwy i ddwy genedl fach a fu erioed â llawer yn gyffredin. Nid anghofia Gwlad Belg Gymru byth.’ Gofynnodd papur newydd o Wlad Belg i ffotograffwyr anfon eu lluniau fel y gallai ‘nos premiers libérateurs les soldats gallois’, ein rhyddhawyr cyntaf, y milwyr Cymreig, gadw cofrodd o’r dydd.[[cite:{N}]]",
        f"Cadwodd Gwlad Belg ei gair. Gwahoddwyd y Gwarchodlu Cymreig yn ôl i orymdeithio drwy Frwsel ar ben-blwydd cyntaf y rhyddhau, a gwisgwyd cerflun bach enwog y ddinas, y Manneken Pis, yn eu lifrai. Ar yr wythdegfed pen-blwydd, ym Medi 2024, arweiniodd band y Gwarchodlu Cymreig orymdaith drwy’r ddinas eto, heibio i Manneken Pis yn ei lifrai, i’r Grand Place.[[cite:{N}]]",
    ],
)

# ---------------------------------------------------------------- The Reichswald, February 1945
CITES["b3m-stacey-veritable"] = dict(
    short=("Stacey, 1960", "Stacey, 1960"),
    t="The Victory Campaign, chapter XVIII: The Battle of the Rhineland, Part I, Operation Veritable",
    by=("C. P. Stacey, Official History of the Canadian Army in the Second World War, vol. III, Queen’s Printer, Ottawa, 1960",
        "C. P. Stacey, hanes swyddogol Byddin Canada yn yr Ail Ryfel Byd, cyf. III, Queen’s Printer, Ottawa, 1960"),
    note=("Five divisions, from right to left the 51st (Highland), 53rd (Welsh), 15th (Scottish), 2nd and 3rd Canadian, attacked "
          "between the Maas and the Waal on 8 February 1945; Horrocks had ‘no room for manoeuvre and no scope for cleverness’; guns opened "
          "at 5 a.m., H Hour 10.30; in the 53rd Division’s sector mud bogged the Flails, Churchill tanks carried the 71st Brigade to the "
          "Branden Berg and the north-west angle of the forest by 2 p.m., and two battalions of the 160th Brigade went on through rain and "
          "artificial moonlight across the Kranenburg–Hekkens road onto the Siegfried defences; on 9 February two Welsh battalions of the "
          "160th Brigade with the 9th Royal Tanks pushed two miles to the Stoppel-Berg, the highest point of the Reichswald, taken by the "
          "2nd Monmouthshires after sharp fighting, and the 6th Royal Welch Fusiliers reached the north-eastern edge of the forest above "
          "Materborn; the worst opposition came from self-propelled guns firing down the rides; on 12 February ‘the Welshmen’ fought off "
          "the counter-attacks of the 15th Panzer Grenadier Division, the main blow of the 47th Panzer Corps.",
          "Ymosododd pum adran, o’r dde i’r chwith yr 51ain (Ucheldiroedd), yr 53ain (Gymreig), y 15fed (Albanaidd), a’r 2il a’r 3edd o "
          "Ganada, rhwng y Maas a’r Waal ar 8 Chwefror 1945; nid oedd gan Horrocks ‘le i symud na chyfle i fod yn glyfar’; taniodd y gynnau "
          "am 5 y bore, awr yr ymosod 10.30; yn sector yr 53ain Adran suddodd y tanciau ffustio yn y mwd, cariodd tanciau Churchill y 71ain "
          "Frigâd i’r Branden Berg a chornel ogledd-orllewinol y goedwig erbyn 2 y prynhawn, ac aeth dau fataliwn o’r 160fed Frigâd ymlaen "
          "drwy law a golau lleuad gwneud dros ffordd Kranenburg–Hekkens at amddiffynfeydd Siegfried; ar 9 Chwefror gwthiodd dau fataliwn "
          "Cymreig o’r 160fed Frigâd gyda’r 9fed Tanciau Brenhinol ddwy filltir at y Stoppel-Berg, man uchaf y Reichswald, a gipiwyd gan 2il "
          "Fataliwn Catrawd Sir Fynwy wedi ymladd caled, a chyrhaeddodd 6ed Bataliwn y Ffiwsilwyr Brenhinol Cymreig ymyl ogledd-ddwyreiniol y "
          "goedwig uwchben Materborn; daeth y gwrthwynebiad gwaethaf o ynnau hunanyrru’n tanio i lawr y llwybrau; ar 12 Chwefror gyrrodd ‘y "
          "Cymry’ ymosodiadau’r 15fed Adran Panzer Grenadier yn ôl, prif ergyd 47ain Corfflu Panzer yr Almaen."),
    url="https://ibiblio.org/hyperwar/UN/Canada/CA/Victory/Victory-18.html", lang="en")

S = "b3m-stacey-veritable"
LONG["reichswald1945"] = dict(
    people=["tasker-watkins"],
    refs=REFS,
    en=[
        f"On 8 February 1945 the Allied armies opened the battle of the Rhineland on the German border south-east of Nijmegen. Five infantry divisions attacked on a seven-mile front between the Maas and the Waal: from right to left the 51st (Highland), the 53rd (Welsh), the 15th (Scottish) and the 2nd and 3rd Canadian. Facing the 53rd (Welsh) Division was the great forest of the Reichswald.[[cite:{S}]]",
        "## The Welsh Division",
        f"The 53rd (Welsh) Division had fought through Normandy the summer before. There, on 16 August 1944, Tasker Watkins of Nelson, the only officer left in his company of the 1st/5th Welch, led his men across open cornfields under heavy fire and broke a counter-attack with a bayonet charge, and won the Victoria Cross.[[cite:pm-tasw-dwb]] In the Reichswald the division’s Welsh battalions included the 2nd Battalion of the Monmouthshire Regiment, a Territorial part of the South Wales Borderers, and the 6th Battalion of the Royal Welch Fusiliers.[[cite:{S}]]",
        "## No room for cleverness",
        f"The corps commander, General Horrocks, had to break three strong German defence lines. ‘There was’, he said later, ‘no room for manoeuvre and no scope for cleverness.’ The Germans had flooded the low ground on his left, and on his right the road from Mook to Goch lay under the southern edge of the Reichswald. The key was the Materborn Gap, the narrow neck of high ground between the forest and the town of Cleve.[[cite:{S}]] For surprise, the guns were to stay silent until the morning of the attack.[[cite:{S}]]",
        f"Through the night the waiting soldiers heard the heavy bombers pass over towards Cleve and Goch, and from their assembly areas west of the Reichswald they could see the flashes of the bombs and the fires. At five in the morning the artillery opened. At 10.29, as yellow smoke-shells marked the last minute, infantry and tanks moved forward behind a barrage five hundred yards deep into Germany.[[cite:{S}]]",
        "## Into the forest",
        f"In the 53rd Division’s sector the mud bogged down the flail tanks meant to clear the mines at the start line. The commander of the 34th Armoured Brigade had already decided to spend up to a squadron of tanks, if he had to, to get the infantry to the edge of the forest; the minefields proved far smaller than feared, and the Churchill tanks mastered going that defeated others. By two o’clock the 1st Oxfordshire and Buckinghamshire Light Infantry had taken the Branden Berg, and the 71st Brigade held the north-west corner of the Reichswald.[[cite:{S}]]",
        f"From there the 160th Brigade sent two battalions on through soaking rain under artificial moonlight. Only one squadron of tanks had got through the sodden tracks to support them, yet the infantry worked steadily through the northern edge of the woods, and soon after midnight both battalions had crossed the Kranenburg–Hekkens road and were astride the Siegfried defences.[[cite:{S}]]",
        "## The Stoppel-Berg",
        f"On 9 February low cloud and heavy rain stopped all air support. At half past eight that morning two Welsh battalions of the 160th Brigade, with the 9th Royal Tanks, pushed two miles east to the Stoppel-Berg, a round hill three hundred feet above the sea and the highest point in the Reichswald. The 2nd Monmouthshires took it after sharp fighting.[[cite:{S}]] Before the day ended the 6th Royal Welch Fusiliers had pressed on beyond it to the north-eastern edge of the forest, looking down on Materborn, and their tanks fired on German traffic on the Cleve–Hekkens road, the enemy’s main road through the forest.[[cite:{S}]]",
        "## Holding the Reichswald",
        f"For days after, the division cleared the forest of pockets of resistance. The worst danger came from German self-propelled guns firing straight down the long open rides between the trees, where no tank could reach them.[[cite:{S}]] Then the German 47th Panzer Corps, short of tanks, chose to strike west into the Reichswald itself, where Allied armour and artillery would count for less. On 12 February, in the words of the Canadian official history, ‘the Welshmen successfully fought off the vigorous counter-attacks’ of the 15th Panzer Grenadier Division, the main blow of that corps.[[cite:{S}]]",
        f"By the middle of February the Welsh Division had fought its way through the Reichswald and held it against the German counter-blow.[[cite:{S}]]",
    ],
    cy=[
        f"Ar 8 Chwefror 1945 agorodd byddinoedd y Cynghreiriaid frwydr y Rheinland ar ffin yr Almaen i’r de-ddwyrain o Nijmegen. Ymosododd pum adran o droedfilwyr ar ffrynt saith milltir rhwng y Maas a’r Waal: o’r dde i’r chwith yr 51ain (Ucheldiroedd), yr 53ain (Gymreig), y 15fed (Albanaidd), a’r 2il a’r 3edd o Ganada. O flaen yr 53ain Adran (Gymreig) roedd coedwig fawr y Reichswald.[[cite:{S}]]",
        "## Yr Adran Gymreig",
        f"Roedd yr 53ain Adran (Gymreig) wedi ymladd drwy Normandi yr haf cynt. Yno, ar 16 Awst 1944, arweiniodd Tasker Watkins o Nelson, yr unig swyddog a oedd ar ôl yn ei gwmni o’r 1af/5ed Gatrawd Gymreig, ei ddynion ar draws caeau ŷd agored dan dân trwm a thorri gwrthymosodiad â chyrch bidog, ac enillodd Groes Victoria.[[cite:pm-tasw-dwb]] Yn y Reichswald roedd bataliynau Cymreig yr adran yn cynnwys 2il Fataliwn Catrawd Sir Fynwy, rhan Diriogaethol o Gyffinwyr De Cymru, a 6ed Bataliwn y Ffiwsilwyr Brenhinol Cymreig.[[cite:{S}]]",
        "## Dim lle i fod yn glyfar",
        f"Roedd yn rhaid i bennaeth y corfflu, y Cadfridog Horrocks, dorri drwy dair llinell amddiffyn gref. ‘Nid oedd’, meddai wedyn, ‘le i symud na chyfle i fod yn glyfar.’ Roedd yr Almaenwyr wedi boddi’r tir isel ar ei chwith, ac ar ei dde gorweddai’r ffordd o Mook i Goch dan ymyl ddeheuol y Reichswald. Yr allwedd oedd Bwlch Materborn, gwddf cul o dir uchel rhwng y goedwig a thref Kleve.[[cite:{S}]] Er mwyn synnu’r gelyn, roedd y gynnau i aros yn dawel tan fore’r ymosod.[[cite:{S}]]",
        f"Drwy’r nos clywai’r milwyr a oedd yn aros yr awyrennau bomio trwm yn mynd drosodd tua Kleve a Goch, ac o’u mannau ymgynnull i’r gorllewin o’r Reichswald gallent weld fflachiadau’r bomiau a’r tanau. Am bump y bore agorodd y magnelau. Am 10.29, wrth i sieliau mwg melyn nodi’r funud olaf, symudodd y troedfilwyr a’r tanciau ymlaen y tu ôl i len o dân bum can llath o ddyfnder i mewn i’r Almaen.[[cite:{S}]]",
        "## I mewn i’r goedwig",
        f"Yn sector yr 53ain Adran suddodd y tanciau ffustio, a oedd i fod i glirio’r ffrwydron tir, yn y mwd wrth y llinell gychwyn. Roedd pennaeth y 34ain Frigâd Arfog eisoes wedi penderfynu gwario hyd at sgwadron o danciau, pe bai raid, i gael y troedfilwyr at ymyl y goedwig; roedd y meysydd ffrwydron yn llawer llai na’r ofn, a meistrolodd y tanciau Churchill dir a drechodd eraill. Erbyn dau o’r gloch roedd y 1af Oxfordshire and Buckinghamshire Light Infantry wedi cipio’r Branden Berg, a’r 71ain Frigâd yn dal cornel ogledd-orllewinol y Reichswald.[[cite:{S}]]",
        f"Oddi yno anfonodd y 160fed Frigâd ddau fataliwn ymlaen drwy law trwm dan olau lleuad gwneud. Dim ond un sgwadron o danciau a ddaeth drwy’r llwybrau gwlyb i’w cynnal, ac eto gweithiodd y troedfilwyr yn gyson drwy ymyl ogleddol y coed, ac yn fuan wedi hanner nos roedd y ddau fataliwn wedi croesi ffordd Kranenburg–Hekkens ac yn sefyll ar draws amddiffynfeydd Siegfried.[[cite:{S}]]",
        "## Y Stoppel-Berg",
        f"Ar 9 Chwefror rhwystrodd cymylau isel a glaw trwm bob cymorth o’r awyr. Am hanner awr wedi wyth y bore hwnnw gwthiodd dau fataliwn Cymreig o’r 160fed Frigâd, gyda’r 9fed Tanciau Brenhinol, ddwy filltir tua’r dwyrain i’r Stoppel-Berg, bryn crwn dri chan troedfedd uwchlaw’r môr a man uchaf y Reichswald. Cipiodd 2il Fataliwn Sir Fynwy ef wedi ymladd caled.[[cite:{S}]] Cyn diwedd y dydd roedd 6ed Bataliwn y Ffiwsilwyr Brenhinol Cymreig wedi pwyso heibio iddo i ymyl ogledd-ddwyreiniol y goedwig, gan edrych i lawr ar Materborn, a thaniodd eu tanciau at draffig yr Almaen ar ffordd Kleve–Hekkens, prif ffordd y gelyn drwy’r goedwig.[[cite:{S}]]",
        "## Dal y Reichswald",
        f"Am ddyddiau wedyn bu’r adran yn clirio’r goedwig o bocedi o wrthwynebiad. Daeth y perygl gwaethaf o ynnau hunanyrru’r Almaen yn tanio’n syth i lawr y llwybrau hir agored rhwng y coed, lle na allai’r un tanc eu cyrraedd.[[cite:{S}]] Yna dewisodd 47ain Corfflu Panzer yr Almaen, yn brin o danciau, daro tua’r gorllewin i mewn i’r Reichswald ei hun, lle byddai arfau a magnelau’r Cynghreiriaid yn cyfrif yn llai. Ar 12 Chwefror, yng ngeiriau hanes swyddogol Canada, ‘gyrrodd y Cymry yn ôl yn llwyddiannus wrthymosodiadau egnïol’ y 15fed Adran Panzer Grenadier, prif ergyd y corfflu hwnnw.[[cite:{S}]]",
        f"Erbyn canol Chwefror roedd yr Adran Gymreig wedi ymladd ei ffordd drwy’r Reichswald a’i dal yn erbyn gwrthergyd yr Almaen.[[cite:{S}]]",
    ],
)

# ---------------------------------------------------------------- Korea, 1951–52
CITES["b3m-kwm-maindy"] = dict(
    short=("Korean War Memorials, Maindy Barracks", "Korean War Memorials, Barics Maindy"),
    t="Wales: Cardiff, Maindy Barracks (memorial page with recorded interviews of Welch Regiment veterans)",
    by=("Korean War Memorials, interviews recorded at Maindy Barracks, Cardiff, about 2018–19", "Korean War Memorials, cyfweliadau a recordiwyd ym Marics Maindy, Caerdydd, tua 2018–19"),
    note=("The Welch Regiment served in Korea from September 1951 to November 1952, with a company of the Royal Welch Fusiliers and a "
          "platoon of the South Wales Borderers, in the 29th Brigade of the 1st Commonwealth Division; 32 were killed; the Maindy Barracks "
          "memorial has a Korean War inscription. Veterans’ accounts: Sergeant (later Major) Tudor Price joined in January 1952 facing Hill "
          "169, heard of the King’s death after a 12-hour patrol in deep snow on 6 February 1952, describes static lines like 1914–15, "
          "patrols in no-man’s-land, B Company’s attack on Hill 270 from Hill 355, the handover to the Duke of Wellington’s and a service at "
          "the Commonwealth war cemetery in Busan; Emerest Moore trained at Brecon, sailed on the Empire Windrush, joined the 1st Battalion "
          "in July 1952 and recalls ambush and reconnaissance patrols, a B Company patrol that lost three dead and seven wounded, and his "
          "friend John Hawkins who fell; a wireless operator recalls J. S. Williams, about 19, buried when a bunker collapsed on him.",
          "Bu’r Gatrawd Gymreig yng Nghorea o Fedi 1951 hyd Dachwedd 1952, gyda chwmni o’r Ffiwsilwyr Brenhinol Cymreig a phlatŵn o "
          "Gyffinwyr De Cymru, yn 29ain Brigâd Adran 1af y Gymanwlad; lladdwyd 32; mae arysgrif Rhyfel Corea ar gofeb Barics Maindy. Atgofion "
          "y cyn-filwyr: ymunodd y Rhingyll (yr Uwchgapten wedyn) Tudor Price ym mis Ionawr 1952 gyferbyn â Bryn 169, clywodd am farw’r Brenin "
          "wedi patrôl 12 awr mewn eira dwfn ar 6 Chwefror 1952, mae’n disgrifio llinellau llonydd fel 1914–15, patrolau yn nhir neb, "
          "ymosodiad Cwmni B ar Fryn 270 o Fryn 355, trosglwyddo i’r Duke of Wellington’s a gwasanaeth ym mynwent ryfel y Gymanwlad yn Busan; "
          "hyfforddodd Emerest Moore yn Aberhonddu, hwyliodd ar yr Empire Windrush, ymunodd â’r Bataliwn 1af yng Ngorffennaf 1952 ac mae’n "
          "cofio patrolau cudd-ymosod a rhagchwilio, patrôl o Gwmni B a gollodd dri yn farw a saith wedi’u clwyfo, a’i gyfaill John Hawkins a "
          "syrthiodd; mae gweithredwr radio yn cofio J. S. Williams, tua 19 oed, a gladdwyd pan gwympodd byncer arno."),
    url="https://koreanwarmemorials.com/memorial/wales-cardiff-maindy-barracks/", lang="en")

CITES["b3m-pcw-hill355"] = dict(
    short=("People’s Collection Wales", "Casgliad y Werin Cymru"),
    t="Welch Regiment soldiers in Korea 1950s (photograph, 1952)",
    by=("West Wales Veterans’ Archive, Bernard Phillips collection, People’s Collection Wales", "Archif Cyn-filwyr Gorllewin Cymru, casgliad Bernard Phillips, Casgliad y Werin Cymru"),
    note=("A photograph of Welch Regiment soldiers in a trench system on Hill 355 in Korea in 1952; Bernard Phillips of Llanelli, a "
          "national serviceman of 1951–53, is on the far right; his collection describes the conditions.",
          "Ffotograff o filwyr y Gatrawd Gymreig mewn system o ffosydd ar Fryn 355 yng Nghorea ym 1952; mae Bernard Phillips o Lanelli, "
          "gwas milwrol cenedlaethol 1951–53, ar y dde eithaf; mae ei gasgliad yn disgrifio’r amodau."),
    url="https://www.peoplescollection.wales/items/2299436", lang="en")

K, P = "b3m-kwm-maindy", "b3m-pcw-hill355"
LONG["korea1951"] = dict(
    refs=REFS,
    en=[
        f"From September 1951 to November 1952 the 1st Battalion of the Welch Regiment served in the Korean War. With it went a company of the Royal Welch Fusiliers and a platoon of the South Wales Borderers, so that all three of the old Welsh infantry regiments had a share. They fought in the 29th British Infantry Brigade, part of the 1st Commonwealth Division.[[cite:{K}]]",
        "## Young men from Wales",
        f"Most of the soldiers were young national servicemen. Because of the war, national service had been lengthened from eighteen months to two years. One of them, Emerest Moore, trained for three months with the Welch Regiment at Brecon, sailed east on the troopship Empire Windrush, trained again in Hong Kong and at a battle school in Japan, and joined the 1st Battalion in Korea in July 1952.[[cite:{K}]] Another, Tudor Price, then a sergeant and later a major, landed at Busan and went north by train towards Seoul, through a country laid waste by war.[[cite:{K}]]",
        "## Hill 169 and Hill 355",
        f"By then the fighting had settled into fixed lines, which the veterans compared to the trenches of 1914 and 1915. Tudor Price joined the battalion in January 1952 in the Shimyeondong valley, facing a feature known as Hill 169.[[cite:{K}]] Later the battalion held positions on Hill 355; a photograph of 1952 in the West Wales Veterans’ Archive shows Welch Regiment soldiers in the trenches there, with Bernard Phillips of Llanelli on the far right.[[cite:{P},{K}]]",
        f"The work was patrolling the no-man’s-land between the lines, night after night: reconnaissance patrols to watch the enemy and ambush patrols to catch his patrols. From Hill 355 the battalion’s B Company made an attack on Hill 270, in which many were wounded and some were killed.[[cite:{K}]]",
        "## Snow and shellfire",
        f"The winter of 1951–52 was bitter. Tudor Price remembered coming in from a twelve-hour patrol ‘up to my eyes in snow’, when a young officer put a tumbler of rum in his hand and told him, ‘The King is dead. Long live the Queen.’ It was 6 February 1952, two days after his twenty-third birthday. In the front line the men melted snow to shave when there was no water.[[cite:{K}]]",
        f"Shells and mortar bombs fell often. A wireless operator from Cardiff remembered his friend J. S. Williams, about nineteen years old, who was buried when the bunker fell in on him; when they dug him out he was dead.[[cite:{K}]] Emerest Moore went out on a four-hour ambush patrol on 1 August 1952 and came back safely; days later a patrol of B Company was attacked and lost three killed and seven wounded, among them his friend from the Brecon training, John Hawkins.[[cite:{K}]]",
        f"Korean boys of the Korean Service Corps worked alongside the battalion, bringing up water, carrying washing down the hill and keeping an eye on the soldiers; Tudor Price gave his own cigarette ration to the boy who looked after him, in thanks.[[cite:{K}]]",
        "## Thirty-two who did not come home",
        f"Thirty-two men of the Welch Regiment were killed in Korea, and many more were wounded. In November 1952 the battalion handed over its positions to the Duke of Wellington’s Regiment. Before they sailed, the Welch held a service at the Commonwealth war cemetery at Busan to remember all those they had lost.[[cite:{K}]]",
        f"The memorial at Maindy Barracks in Cardiff, first raised after the First World War, now bears an inscription for the Welch Regiment’s dead in Korea. When the old soldiers gathered there to lay wreaths, the Kohima words were read: ‘When you go home, tell them of us and say, for your tomorrow, we gave our today.’[[cite:{K}]]",
        f"Tudor Price spoke for many of them when he said that he was ‘very, very proud’ to have served in Korea, and that the first two ribbons on his chest were the British Korea Medal and the United Nations medal. He also paid tribute to the people of Korea, who had pulled their country up from nothing to stand among the leading nations of the world.[[cite:{K}]]",
    ],
    cy=[
        f"O Fedi 1951 hyd Dachwedd 1952 bu Bataliwn 1af y Gatrawd Gymreig yn gwasanaethu yn Rhyfel Corea. Gydag ef aeth cwmni o’r Ffiwsilwyr Brenhinol Cymreig a phlatŵn o Gyffinwyr De Cymru, fel bod gan bob un o hen gatrodau troedfilwyr Cymru ran. Buont yn ymladd yn 29ain Brigâd Troedfilwyr Prydain, rhan o Adran 1af y Gymanwlad.[[cite:{K}]]",
        "## Dynion ifanc o Gymru",
        f"Gwŷr ifanc ar wasanaeth cenedlaethol oedd y rhan fwyaf o’r milwyr. Oherwydd y rhyfel roedd y gwasanaeth cenedlaethol wedi’i ymestyn o ddeunaw mis i ddwy flynedd. Hyfforddodd un ohonynt, Emerest Moore, am dri mis gyda’r Gatrawd Gymreig yn Aberhonddu, hwyliodd tua’r dwyrain ar y llong filwyr Empire Windrush, hyfforddodd eto yn Hong Kong ac mewn ysgol frwydr yn Japan, ac ymunodd â’r Bataliwn 1af yng Nghorea yng Ngorffennaf 1952.[[cite:{K}]] Glaniodd un arall, Tudor Price, rhingyll ar y pryd ac uwchgapten wedyn, yn Busan ac aeth tua’r gogledd ar y trên am Seoul, drwy wlad a ddifrodwyd gan ryfel.[[cite:{K}]]",
        "## Bryn 169 a Bryn 355",
        f"Erbyn hynny roedd yr ymladd wedi setlo’n llinellau sefydlog, a gymharai’r cyn-filwyr â ffosydd 1914 a 1915. Ymunodd Tudor Price â’r bataliwn ym mis Ionawr 1952 yn nyffryn Shimyeondong, gyferbyn â thir uchel a elwid yn Fryn 169.[[cite:{K}]] Yn ddiweddarach daliodd y bataliwn safleoedd ar Fryn 355; mae ffotograff o 1952 yn Archif Cyn-filwyr Gorllewin Cymru yn dangos milwyr y Gatrawd Gymreig yn y ffosydd yno, gyda Bernard Phillips o Lanelli ar y dde eithaf.[[cite:{P},{K}]]",
        f"Y gwaith oedd patrolio’r tir neb rhwng y llinellau, noson ar ôl noson: patrolau rhagchwilio i wylio’r gelyn a phatrolau cudd-ymosod i ddal ei batrolau yntau. O Fryn 355 gwnaeth Cwmni B y bataliwn ymosodiad ar Fryn 270, pan glwyfwyd llawer a lladdwyd rhai.[[cite:{K}]]",
        "## Eira a thân sieliau",
        f"Roedd gaeaf 1951–52 yn chwerw. Cofiai Tudor Price ddod i mewn o batrôl deuddeg awr ‘at fy llygaid mewn eira’, pan roddodd swyddog ifanc wydraid o rym yn ei law a dweud wrtho, ‘Mae’r Brenin wedi marw. Hir oes i’r Frenhines.’ Roedd hi’n 6 Chwefror 1952, ddeuddydd wedi ei ben-blwydd yn dair ar hugain. Yn y rheng flaen toddai’r dynion eira i eillio pan nad oedd dŵr.[[cite:{K}]]",
        f"Syrthiai sieliau a bomiau morter yn aml. Cofiai gweithredwr radio o Gaerdydd ei gyfaill J. S. Williams, tua phedair ar bymtheg oed, a gladdwyd pan gwympodd y byncer arno; pan gloddiwyd ef allan roedd wedi marw.[[cite:{K}]] Aeth Emerest Moore allan ar batrôl cudd-ymosod pedair awr ar 1 Awst 1952 a dod yn ôl yn ddiogel; ddyddiau wedyn ymosodwyd ar batrôl o Gwmni B a chollodd dri yn farw a saith wedi’u clwyfo, yn eu plith ei gyfaill o’r hyfforddiant yn Aberhonddu, John Hawkins.[[cite:{K}]]",
        f"Gweithiai bechgyn o Gorea o Gorfflu Gwasanaeth Corea ochr yn ochr â’r bataliwn, yn cario dŵr i fyny, yn cludo’r golch i lawr y bryn ac yn cadw llygad ar y milwyr; rhoddai Tudor Price ei ddogn sigaréts ei hun i’r bachgen a ofalai amdano, yn ddiolch.[[cite:{K}]]",
        "## Y deuddeg ar hugain na ddaethant adref",
        f"Lladdwyd deuddeg ar hugain o ddynion y Gatrawd Gymreig yng Nghorea, a chlwyfwyd llawer mwy. Yn Nhachwedd 1952 trosglwyddodd y bataliwn ei safleoedd i Gatrawd y Duke of Wellington. Cyn hwylio cynhaliodd y Gatrawd Gymreig wasanaeth ym mynwent ryfel y Gymanwlad yn Busan i gofio pawb a gollwyd.[[cite:{K}]]",
        f"Mae’r gofeb ym Marics Maindy yng Nghaerdydd, a godwyd gyntaf wedi’r Rhyfel Byd Cyntaf, bellach yn dwyn arysgrif i feirwon y Gatrawd Gymreig yng Nghorea. Pan ddaeth yr hen filwyr ynghyd yno i osod torchau, darllenwyd geiriau Kohima: ‘Pan ewch adref, soniwch amdanom a dywedwch, er mwyn eich yfory, rhoesom ein heddiw.’[[cite:{K}]]",
        f"Siaradai Tudor Price dros lawer ohonynt pan ddywedodd ei fod ‘yn falch iawn, iawn’ iddo wasanaethu yng Nghorea, a mai’r ddau ruban cyntaf ar ei frest oedd Medal Corea Prydain a medal y Cenhedloedd Unedig. Talodd deyrnged hefyd i bobl Corea, a gododd eu gwlad o ddim i sefyll ymhlith cenhedloedd blaenllaw’r byd.[[cite:{K}]]",
    ],
)

# ---------------------------------------------------------------- Helmand, summer 2009
CITES["b3m-mod-thorneloe"] = dict(
    short=("Ministry of Defence, 2 July 2009", "Y Weinyddiaeth Amddiffyn, 2 Gorffennaf 2009"),
    t="Lieutenant Colonel Rupert Thorneloe and Trooper Joshua Hammond killed in Afghanistan (fatality notice)",
    by=("Ministry of Defence, GOV.UK, 2 July 2009", "Y Weinyddiaeth Amddiffyn, GOV.UK, 2 Gorffennaf 2009"),
    note=("Lt Col Rupert Thorneloe MBE, commanding the 1st Battalion Welsh Guards, and Trooper Joshua Hammond of the 2nd Royal Tank "
          "Regiment were killed on 1 July 2009 by an explosive device under their Viking vehicle on the Shamalan Canal near Lashkar Gah, "
          "during Operation Panchai Palang, while Thorneloe was on a resupply convoy to visit his men; the battalion was Battle Group Centre "
          "South, responsible for Lashkar Gah and about half the province’s people, and had grown to over 1,000 soldiers; he was "
          "commissioned in 1992 and took command on 28 October 2008; he left his wife Sally and daughters Hannah and Sophie; tributes "
          "call him ‘a born leader’ who ‘died leading his men’ and ‘leading from the front’; Trooper Hammond died a week before his 19th "
          "birthday.",
          "Lladdwyd yr Is-gyrnol Rupert Thorneloe MBE, pennaeth Bataliwn 1af y Gwarchodlu Cymreig, a’r Milwr Joshua Hammond o’r 2il Gatrawd "
          "Danciau Frenhinol ar 1 Gorffennaf 2009 gan ddyfais ffrwydrol dan eu cerbyd Viking ar Gamlas Shamalan ger Lashkar Gah, yn ystod "
          "Ymgyrch Panchai Palang, pan oedd Thorneloe ar gonfoi cyflenwi i ymweld â’i ddynion; y bataliwn oedd Grŵp Brwydr Canol y De, yn "
          "gyfrifol am Lashkar Gah a thua hanner pobl y dalaith, ac roedd wedi tyfu i fwy na 1,000 o filwyr; comisiynwyd ef ym 1992 a "
          "chymerodd yr awenau ar 28 Hydref 2008; gadawodd ei wraig Sally a’u merched Hannah a Sophie; mae’r teyrngedau’n ei alw’n ‘arweinydd "
          "wrth reddf’ a ‘fu farw’n arwain ei ddynion’ ac ‘yn arwain o’r blaen’; bu farw’r Milwr Hammond wythnos cyn ei ben-blwydd yn 19."),
    url="https://www.gov.uk/government/fatalities/lieutenant-colonel-rupert-thorneloe-and-trooper-joshua-hammond-killed-in-afghanistan", lang="en")

CITES["b3m-mod-elson"] = dict(
    short=("Ministry of Defence, 7 July 2009", "Y Weinyddiaeth Amddiffyn, 7 Gorffennaf 2009"),
    t="Lance Corporal Dane Elson killed in Afghanistan (fatality notice)",
    by=("Ministry of Defence, GOV.UK, 7 July 2009", "Y Weinyddiaeth Amddiffyn, GOV.UK, 7 Gorffennaf 2009"),
    note=("Lance Corporal Dane Elson of the 1st Battalion Welsh Guards, whose family lived in Bridgend, was killed on 5 July 2009 on "
          "patrol in Babaji during Operation Panchai Palang; a team commander in a Welsh Guards fire support group attached to the Light "
          "Dragoons Battle Group, he was killed by an explosive device as his group moved off after giving fire support to an attack south "
          "of Malgir; a Javelin operator and keen rugby player who had served in Iraq and Bosnia; ‘he died while providing cover to the "
          "rest of his platoon’.",
          "Lladdwyd yr Is-gorporal Dane Elson o Fataliwn 1af y Gwarchodlu Cymreig, yr oedd ei deulu’n byw ym Mhen-y-bont ar Ogwr, ar 5 "
          "Gorffennaf 2009 ar batrôl yn Babaji yn ystod Ymgyrch Panchai Palang; yn bennaeth tîm mewn grŵp cynnal tân o’r Gwarchodlu Cymreig "
          "gyda Grŵp Brwydr y Light Dragoons, fe’i lladdwyd gan ddyfais ffrwydrol wrth i’w grŵp symud ymaith wedi rhoi tân cynnal i ymosodiad "
          "i’r de o Malgir; gweithredwr Javelin a chwaraewr rygbi brwd a fu’n gwasanaethu yn Irac a Bosnia; ‘bu farw’n rhoi cysgod i weddill "
          "ei blatŵn’."),
    url="https://www.gov.uk/government/fatalities/lance-corporal-dane-elson-killed-in-afghanistan", lang="en")

CITES["b3m-dailypost-harnden"] = dict(
    short=("Daily Post, 2013", "Daily Post, 2013"),
    t="Harrowing but their humour kept them going",
    by=("Aled Blake, North Wales Daily Post, 16 April 2013", "Aled Blake, Daily Post, 16 Ebrill 2013"),
    note=("On Toby Harnden’s book Dead Men Risen about the Welsh Guards in Afghanistan in 2009: Operation Panther’s Claw saw some of the "
          "most intense fighting to date; the Guards sometimes fought the Taliban just 20 metres away through poppy and wheat fields; "
          "guardsmen searched each road for low-metal bombs with detectors; about 1,300 men of the 1st Battalion Welsh Guards Battle Group "
          "were deployed around the Shamalan Canal north-west of Lashkar Gah; Lt Col Thorneloe, 39, was killed in July 2009 with Trooper "
          "Joshua Hammond, 18; the Welsh Guards also lost Lance Sergeant Tobie Fasfous, 29, Lieutenant Mark Evison, 26, Major Sean "
          "Birchall, 33, and Lance Corporal Dane Elson, 22, and two attached soldiers, Private John Brackpool, 27, and Guardsman "
          "Christopher King, 20; not since Korea had one battalion lost officers at three levels of command; they freed the town of "
          "Chah-e Anjir and made it a model of counter-insurgency.",
          "Am lyfr Toby Harnden, Dead Men Risen, am y Gwarchodlu Cymreig yn Affganistan yn 2009: gwelodd Ymgyrch Panther’s Claw rai o’r "
          "ymladdfeydd ffyrnicaf hyd hynny; weithiau ymladdai’r Gwarchodlu’r Taliban ddim ond 20 metr i ffwrdd drwy gaeau pabi a gwenith; "
          "chwiliai’r gwarchodwyr bob ffordd am fomiau isel eu metel â synwyryddion; anfonwyd tua 1,300 o ddynion Grŵp Brwydr Bataliwn 1af y "
          "Gwarchodlu Cymreig i gylch Camlas Shamalan i’r gogledd-orllewin o Lashkar Gah; lladdwyd yr Is-gyrnol Thorneloe, 39, yng Ngorffennaf "
          "2009 gyda’r Milwr Joshua Hammond, 18; collodd y Gwarchodlu hefyd y Rhingyll Lans Tobie Fasfous, 29, yr Is-gapten Mark Evison, "
          "26, yr Uwchgapten Sean Birchall, 33, a’r Is-gorporal Dane Elson, 22, a dau filwr ynghlwm, y Preifat John Brackpool, 27, a’r "
          "Gwarchodwr Christopher King, 20; nid ers Corea y collodd un bataliwn swyddogion ar dair lefel o arweiniad; rhyddhawyd tref "
          "Chah-e Anjir a’i gwneud yn batrwm o wrth-wrthryfela."),
    url="https://www.dailypost.co.uk/news/local-news/harrowing-humour-kept-going-2705219", lang="en")

T, EL, DP = "b3m-mod-thorneloe", "b3m-mod-elson", "b3m-dailypost-harnden"
LONG["helmand2009"] = dict(
    refs=REFS,
    en=[
        f"In the summer of 2009 the 1st Battalion of the Welsh Guards fought the hardest battles of its tour of Helmand province in Afghanistan, known to the army as Operation Herrick 10. The regiment’s own history counts it as some of its most intense fighting since the Second World War, and it came at great cost.[[cite:{WG}]]",
        "## Battle Group Centre South",
        f"The battalion served as Battle Group Centre South. Its task was to make Lashkar Gah, the capital of Helmand, and the country around it safer: a great stretch of ground, home to about half the people of the province. As the work grew, the battle group under its command grew to well over a thousand soldiers.[[cite:{T}]]",
        f"Its commanding officer was Lieutenant Colonel Rupert Thorneloe. He had been commissioned into the Welsh Guards in 1992, served as a platoon and company commander in Northern Ireland and as adjutant, and held posts in Germany, Iraq and the Ministry of Defence before taking command of the battalion on 28 October 2008.[[cite:{T}]] Those who served under him remembered his care for his guardsmen and his rallying cry, ‘all of one company’.[[cite:{T}]]",
        "## Panther’s Claw",
        f"In the summer the British forces in Helmand launched Operation Panther’s Claw, Panchai Palang in the army’s notices. About 1,300 men of the Welsh Guards battle group were sent to bring security to the land around the Shamalan Canal, north-west of Lashkar Gah.[[cite:{DP},{T}]] The journalist Toby Harnden, who lived alongside the guardsmen and wrote of them in his book Dead Men Risen, saw them fight the Taliban through poppy and wheat fields, sometimes only twenty metres away. Every road had to be searched for hidden bombs by guardsmen with metal detectors, day after day. ‘Sometimes you can’t believe the bravery of these guys,’ he said.[[cite:{DP}]]",
        "## 1 July 2009",
        f"On 1 July Colonel Thorneloe left his headquarters with a supply convoy so that he could visit his men, who were fighting a major operation in hostile ground. At twenty past three in the afternoon a bomb exploded under his Viking armoured vehicle on the Shamalan Canal, near Lashkar Gah. He was killed with Trooper Joshua Hammond of the 2nd Royal Tank Regiment, a week before his nineteenth birthday.[[cite:{T}]] Rupert Thorneloe was thirty-nine, and the first British Army battalion commander killed in action since 1982.[[cite:{DP},{WG}]]",
        f"The tributes said the same thing in many voices. The Chief of the General Staff called him ‘an outstanding Commanding Officer and a born leader’. The Secretary of State for Defence said that ‘he led his men with energy, care and pride – and he died leading his men’. His brigade commander wrote, ‘He died as he lived his life, leading from the front.’ He left his wife Sally and their daughters Hannah and Sophie.[[cite:{T}]]",
        "## Those who fell",
        f"Four days later, on 5 July, Lance Corporal Dane Elson, twenty-two, of Bridgend, a team commander in a Welsh Guards fire support group serving with the Light Dragoons, was killed at Babaji. His group had given covering fire for an attack on an enemy-held compound, and a bomb exploded as they moved off. ‘It is typical of the man,’ his commanding officer wrote, ‘that he died while providing cover to the rest of his platoon.’[[cite:{EL}]]",
        f"In that tour the Welsh Guards also lost Lance Sergeant Tobie Fasfous of Bridgend, Lieutenant Mark Evison and Major Sean Birchall, and two soldiers serving with them, Private John Brackpool and Guardsman Christopher King. Not since the Korean War had a single British battalion lost officers at all three levels of its command.[[cite:{DP}]]",
        f"The battalion carried on. ‘We have been moulded into an effective team by a great leader who would have wanted us to complete our task,’ his second-in-command said, ‘and we will not let him down.’[[cite:{T}]] Among the things they left behind was the town of Chah-e Anjir, freed and set working again, which Harnden called ‘a model of counter-insurgency’.[[cite:{DP}]]",
    ],
    cy=[
        f"Yn haf 2009 ymladdodd Bataliwn 1af y Gwarchodlu Cymreig frwydrau caletaf ei daith yn nhalaith Helmand yn Affganistan, a elwid gan y fyddin yn Ymgyrch Herrick 10. Mae hanes y gatrawd ei hun yn ei chyfrif ymhlith ei hymladd ffyrnicaf ers yr Ail Ryfel Byd, a daeth ar gost fawr.[[cite:{WG}]]",
        "## Grŵp Brwydr Canol y De",
        f"Gwasanaethodd y bataliwn fel Grŵp Brwydr Canol y De. Ei waith oedd gwneud Lashkar Gah, prifddinas Helmand, a’r wlad o’i chwmpas yn fwy diogel: darn mawr o dir, cartref i tua hanner pobl y dalaith. Wrth i’r gwaith dyfu, tyfodd y grŵp brwydr dan ei arweiniad i ymhell dros fil o filwyr.[[cite:{T}]]",
        f"Ei brif swyddog oedd yr Is-gyrnol Rupert Thorneloe. Comisiynwyd ef i’r Gwarchodlu Cymreig ym 1992, gwasanaethodd fel pennaeth platŵn a chwmni yng Ngogledd Iwerddon ac fel adjiwtant, a bu mewn swyddi yn yr Almaen, Irac a’r Weinyddiaeth Amddiffyn cyn cymryd yr awenau ar y bataliwn ar 28 Hydref 2008.[[cite:{T}]] Cofiai’r rhai a wasanaethodd dano ei ofal am ei warchodwyr a’i gri, ‘all of one company’, oll yn un cwmni.[[cite:{T}]]",
        "## Panther’s Claw",
        f"Yn yr haf lansiodd lluoedd Prydain yn Helmand Ymgyrch Panther’s Claw, Panchai Palang yn hysbysiadau’r fyddin. Anfonwyd tua 1,300 o ddynion grŵp brwydr y Gwarchodlu Cymreig i ddod â diogelwch i’r tir o gwmpas Camlas Shamalan, i’r gogledd-orllewin o Lashkar Gah.[[cite:{DP},{T}]] Gwelodd y newyddiadurwr Toby Harnden, a fu’n byw ochr yn ochr â’r gwarchodwyr ac a ysgrifennodd amdanynt yn ei lyfr Dead Men Risen, hwy’n ymladd y Taliban drwy gaeau pabi a gwenith, weithiau ddim ond ugain metr i ffwrdd. Roedd yn rhaid i warchodwyr â synwyryddion metel chwilio pob ffordd am fomiau cudd, ddydd ar ôl dydd. ‘Weithiau ni allwch gredu dewrder y bechgyn hyn,’ meddai.[[cite:{DP}]]",
        "## 1 Gorffennaf 2009",
        f"Ar 1 Gorffennaf gadawodd y Cyrnol Thorneloe ei bencadlys gyda chonfoi cyflenwi er mwyn ymweld â’i ddynion, a oedd yng nghanol ymgyrch fawr ar dir gelyniaethus. Am ugain munud wedi tri o’r gloch y prynhawn ffrwydrodd bom dan ei gerbyd arfog Viking ar Gamlas Shamalan, ger Lashkar Gah. Fe’i lladdwyd gyda’r Milwr Joshua Hammond o’r 2il Gatrawd Danciau Frenhinol, wythnos cyn ei ben-blwydd yn bedair ar bymtheg.[[cite:{T}]] Roedd Rupert Thorneloe yn dri deg naw oed, a’r cadlywydd bataliwn cyntaf o’r Fyddin Brydeinig i’w ladd mewn brwydr ers 1982.[[cite:{DP},{WG}]]",
        f"Dywedai’r teyrngedau yr un peth â llawer llais. Galwodd Pennaeth y Staff Cyffredinol ef yn ‘brif swyddog rhagorol ac yn arweinydd wrth reddf’. Dywedodd yr Ysgrifennydd Amddiffyn ‘iddo arwain ei ddynion ag egni, gofal a balchder – a bu farw’n arwain ei ddynion’. Ysgrifennodd pennaeth ei frigâd, ‘Bu farw fel y bu fyw, yn arwain o’r blaen.’ Gadawodd ei wraig Sally a’u merched Hannah a Sophie.[[cite:{T}]]",
        "## Y rhai a syrthiodd",
        f"Bedwar diwrnod wedyn, ar 5 Gorffennaf, lladdwyd yr Is-gorporal Dane Elson, dwy ar hugain oed, o Ben-y-bont ar Ogwr, pennaeth tîm mewn grŵp cynnal tân o’r Gwarchodlu Cymreig a wasanaethai gyda’r Light Dragoons, yn Babaji. Roedd ei grŵp wedi rhoi tân cysgodi i ymosodiad ar glwstwr o adeiladau yn nwylo’r gelyn, a ffrwydrodd bom wrth iddynt symud ymaith. ‘Mae’n nodweddiadol o’r dyn,’ ysgrifennodd ei brif swyddog, ‘iddo farw’n rhoi cysgod i weddill ei blatŵn.’[[cite:{EL}]]",
        f"Ar y daith honno collodd y Gwarchodlu Cymreig hefyd y Rhingyll Lans Tobie Fasfous o Ben-y-bont ar Ogwr, yr Is-gapten Mark Evison a’r Uwchgapten Sean Birchall, a dau filwr a wasanaethai gyda hwy, y Preifat John Brackpool a’r Gwarchodwr Christopher King. Nid ers Rhyfel Corea yr oedd un bataliwn Prydeinig wedi colli swyddogion ar bob un o dair lefel ei arweiniad.[[cite:{DP}]]",
        f"Daliodd y bataliwn ati. ‘Cawsom ein mowldio’n dîm effeithiol gan arweinydd mawr a fyddai wedi dymuno i ni gwblhau ein gwaith,’ meddai ei ddirprwy, ‘ac ni wnawn ei siomi.’[[cite:{T}]] Ymhlith yr hyn a adawsant ar eu hôl roedd tref Chah-e Anjir, wedi’i rhyddhau a’i rhoi ar ei thraed eto, a alwodd Harnden yn batrwm o wrth-wrthryfela.[[cite:{DP}]]",
    ],
)
