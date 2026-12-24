"""Richard Maybery of Brecon, flying ace of No. 56 Squadron: a long read (story-richard-maybery-flying-ace.html,
/en/long-reads/richard-maybery-flying-ace, /cy/erthyglau/richard-maybery-flying-ace).

Read for this page (no Wikipedia): his own report of 31 July 1917, in Maurice Baring, Flying Corps Headquarters 1914-1918, and in
H. A. Jones, The War in the Air, volume 4; James McCudden, Five Years in the Royal Flying Corps (1919); the Brecon & Radnor Express,
8 December 2017; the tablet in Brecon Cathedral (IWM War Memorials Register 31154); War Memorials Online 266772 (Sandhurst);
Flight, 24 December 1936; two Noonans lots with the regimental history of the 21st Lancers at Shabkadar; the Dictionary of Welsh Biography
(J. R. Cobb). The CWGC pages, the London Gazette and theaerodrome.com refuse this computer and are not cited.
Birthday: 1895 only. 4 January (on the list) and 10 July are both in print and no firm source was found for either.
Family: John Maybery of Hirwaun (town-hirwaun, five_b27a, proper_g09) is the ironmaster son of Thomas Maybery who bought the Brecon furnace.
Score: 21, as Brecon and Sandhurst give it (McCudden, writing in 1918, counted the last as his twentieth).
"""
from lrkit import SA2, PD, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-rm-")
_BR = "https://www.brecon-radnor.co.uk/news/evensong-to-mark-wwi-aces-sacrifice-80137"
_WMO = "https://www.warmemorialsonline.org.uk/memorial/266772"
_IWM = "https://www.iwm.org.uk/memorials/item/memorial/31154"
_NO1 = "https://www.noonans.co.uk/auctions/archive/lot-archive/results/218479/"
_NO2 = "https://noonans.co.uk/archive/special-collections/818/345322/"
_MCC = "https://archive.org/details/5years-rfc"
_BAR = "https://archive.org/details/flyingcorpsheadquarters"
_JON = "https://archive.org/details/warinairbeingsto04rale"
_FLI = "https://archive.org/details/sim_flight-international_1936-12-24_30_1461"
_COB = "https://biography.wales/article/s-COBB-RIC-1821"

FIGS = {
    "rm-priory": fig("Chapter House and Diocesan Centre, Brecon Cathedral (geograph 4250683).jpg", "Philip Pankhurst", SA2,
        "The Diocesan Centre beside Brecon Cathedral: this was the Priory, where Richard Maybery was born in 1895",
        "Y Ganolfan Esgobaethol wrth ymyl Eglwys Gadeiriol Aberhonddu: dyma’r Priordy, lle y ganed Richard Maybery yn 1895", 6016, 4000),
    "rm-mccudden": fig("McCuddenportrait.jpg", "British Government", PD,
        "James McCudden in 1917: he led one flight of No. 56 Squadron while Maybery led another, and wrote of him",
        "James McCudden yn 1917: arweiniai un adran o Sgwadron 56 tra arweiniai Maybery un arall, ac ysgrifennodd amdano", 1694, 2480),
}

CITES = dict([
    _src("br", "Brecon & Radnor Express, 8 December 2017", "Brecon & Radnor Express, 8 Rhagfyr 2017", "Evensong to mark WWI ace’s sacrifice", "Brecon & Radnor Express", "Brecon & Radnor Express",
         "Born in the Priory in 1895; the Mayberys and the Priory since 1753; his parents and grandfather; Shabkadar; the two Military Crosses; the evensong of 1917 and that of 2017.",
         "Ganed yn y Priordy yn 1895; y Mayberys a’r Priordy er 1753; ei rieni a’i daid; Shabkadar; y ddwy Groes Filwrol; gosber 1917 a gosber 2017.", _BR),
    _src("wmo", "War Memorials Online 266772", "War Memorials Online 266772", "Captain Richard Aveline Maybery, seat in the Royal Memorial Chapel, Sandhurst", "War Memorials Trust", "War Memorials Trust",
         "His schools, his commissions, his wound, his training in Egypt, his promotions, his death and his grave.",
         "Ei ysgolion, ei gomisiynau, ei glwyf, ei hyfforddiant yn yr Aifft, ei ddyrchafiadau, ei farwolaeth a’i fedd.", _WMO),
    _src("iwm", "Imperial War Museums, memorial 31154", "Imperial War Museums, cofeb 31154", "Captain Richard Aveline Maybery, tablet in Brecon Cathedral", "War Memorials Register, Imperial War Museums", "Cofrestr Cofebion Rhyfel, Imperial War Museums",
         "The whole inscription, with the words of the general commanding the Royal Flying Corps, and the two badges.",
         "Yr arysgrif gyfan, gyda geiriau cadfridog y Corfflu Hedfan Brenhinol, a’r ddau fathodyn.", _IWM),
    _src("noona", "21st Lancers at Shabkadar, regimental history", "Y 21ain Lanseriaid yn Shabkadar, hanes y gatrawd", "Private L. Branch, late 21st Lancers", "Noonans, lot archive, quoting the regimental history", "Noonans, archif y lotiau, yn dyfynnu hanes y gatrawd",
         "The charge of 5 September 1915: the canal, the maize, Colonel Scriven and Shoeing-Smith Hull.",
         "Rhuthr 5 Medi 1915: y gamlas, yr indrawn, y Cyrnol Scriven a’r Gof Pedoli Hull.", _NO1),
    _src("noonb", "The Charge at Shabkadar", "Y rhuthr yn Shabkadar", "Lieutenant A. W. Filling, 21st (Empress of India’s) Lancers", "Noonans, special collections", "Noonans, casgliadau arbennig",
         "Shabkadar, about fifteen miles from Peshawar, and the largest battle on that frontier since 1897.",
         "Shabkadar, tua phymtheng milltir o Peshawar, a’r frwydr fwyaf ar y ffin honno er 1897.", _NO2),
    _src("mcc", "James McCudden, Five Years in the Royal Flying Corps", "James McCudden, Five Years in the Royal Flying Corps", "Five Years in the Royal Flying Corps", "Major James McCudden VC, London, 1919", "Yr Uwchgapten James McCudden VC, Llundain, 1919",
         "The orchestra, the ping-pong, the fight with Voss, the 200th victory, cavalry tactics in the air, and the loss of Maybery, whom he spells Mayberry.",
         "Y gerddorfa, y ping-pong, y frwydr â Voss, y 200fed fuddugoliaeth, tactegau’r marchoglu yn yr awyr, a cholli Maybery, y mae’n sillafu ei enw’n Mayberry.", _MCC),
    _src("bar", "Maurice Baring, Flying Corps Headquarters", "Maurice Baring, Flying Corps Headquarters", "Flying Corps Headquarters 1914–1918", "Maurice Baring, London, first published 1920", "Maurice Baring, Llundain, cyhoeddwyd gyntaf 1920",
         "Dinner with No. 56 Squadron on 19 July 1917; what the pilots said the day after Voss fell; Maybery’s own report in full.",
         "Cinio gyda Sgwadron 56 ar 19 Gorffennaf 1917; yr hyn a ddywedodd y peilotiaid drannoeth cwymp Voss; adroddiad Maybery ei hun yn llawn.", _BAR),
    _src("jon", "H. A. Jones, The War in the Air, volume 4", "H. A. Jones, The War in the Air, cyfrol 4", "The War in the Air, volume IV", "H. A. Jones, official history, Oxford", "H. A. Jones, hanes swyddogol, Rhydychen",
         "How the bomb racks were fitted in the night before 31 July 1917, and Maybery’s report as the example of that day’s work.",
         "Sut y gosodwyd y raciau bomiau yn ystod y nos cyn 31 Gorffennaf 1917, ac adroddiad Maybery yn enghraifft o waith y diwrnod.", _JON),
    _src("fli", "Flight, 24 December 1936", "Flight, 24 Rhagfyr 1936", "No. 56 (Fighter) Squadron", "Flight magazine, London", "Cylchgrawn Flight, Llundain",
         "The squadron at Bekesbourne, its return to France on 5 July 1917, and ‘a great lone feat’.",
         "Y sgwadron yn Bekesbourne, ei dychweliad i Ffrainc ar 5 Gorffennaf 1917, a’r gamp fawr unigol.", _FLI),
    _src("cob", "Dictionary of Welsh Biography, J. R. Cobb", "Y Bywgraffiadur Cymreig, J. R. Cobb", "COBB, JOSEPH RICHARD (1821–1897), antiquary", "R. T. Jenkins, National Library of Wales", "R. T. Jenkins, Llyfrgell Genedlaethol Cymru",
         "The Brecon and Merthyr Railway, the priory church, Manorbier and Caldicot.", "Rheilffordd Aberhonddu a Merthyr, eglwys y priordy, Maenorbŷr a Chil-y-coed.", _COB),
])

TITLE = "Richard Maybery: The Brecon Ace Who Charged Like a Lancer"
TITLE_CY = "Richard Maybery: Y Peilot o Aberhonddu a Ymosodai fel Lanser"

P_EN = _own([
    "On the aerodrome at Heule, in Belgium, one man was out early, lighting two smoke fires at one end of it. It was the last morning of July 1917, there was thick cloud at five hundred feet, and nothing else was moving. An aeroplane came over, low down, and went round the aerodrome. The man looked up at it. He did not seem to take any particular notice.[[bar]]",
    "He should have done. The machine was British, there were four bombs under it, and in the seat was a lieutenant of twenty-two who had been a cavalryman. He came back along the line of the sheds and put his first bomb through the third one from the end. ‘This caused immense excitement,’ he wrote in his report.[[bar,wmo]]",
    "His name was Richard Maybery, and he came from Brecon. He had been a fighter pilot in France for less than a month. He had less than five to live, and from first to last he brought down twenty-one enemy aircraft and won the Military Cross twice.[[br,wmo]]",
    "|| Who | Captain Richard Aveline Maybery MC and Bar",
    "|| Born | 1895, at the Priory, Brecon",
    "|| Served with | The 21st Lancers, then No. 56 Squadron, Royal Flying Corps",
    "|| Victories | 21, between 7 July and 19 December 1917",
    "|| Killed | 19 December 1917, over Bourlon Wood, aged 22",
    "|| Remembered | A marble tablet in Brecon Cathedral",
    "## The Boy from the Priory",
    "He was born in the old Priory at Brecon, beside the great church that is now the cathedral. It was the family’s house, and iron had brought them to it. In 1753 Thomas Maybery took the furnace and the forge in the Priory Groves, by the river Honddu. His son John, whom Brecon called the Ironmaster, lived in the tower of the Priory with his wife Ann, and it was she who saved the Groves and had walks cut through the trees.[[br]] John Maybery looked over the hills to the south as well. In 1757 he began the ironworks at Hirwaun.[[cite:g09-coflein-hirwaun]]",
    "!! rm-priory",
    "-> town-hirwaun.html | Hirwaun, where John Maybery began the ironworks",
    "A hundred and forty years on there was a lawyer in the family. Richard’s father, Henry Oxenford Aveline Maybery, was a solicitor in the town.[[br,wmo]] His mother, Lucy, was a daughter of Joseph Richard Cobb of Nythfa. Cobb got the railway made from Brecon to Merthyr. He took a leading part in the restoring of the priory church, and of Manorbier Castle, and he bought Caldicot Castle and brought it back from ruin.[[br,cob]]",
    "-> place-brecon-cathedral.html | Brecon Cathedral, the old priory church",
    "He was the only son. He was sent away to school, to Weymouth and then to Wellington College in Berkshire, and from there he went to Sandhurst. In September 1913, when he was eighteen, he became a second lieutenant in the 21st Lancers, the Empress of India’s.[[wmo]] They were famous for one thing, which was the charge at Omdurman.[[noonb]] They were in India, and he went out to join them.[[br]]",
    "## The Canal at Shabkadar",
    "When the war came, he was a long way from it. The regiment was kept on the North West Frontier, under the hills at the edge of Afghanistan. Then in the late summer of 1915 the Mohmands came down out of the hills in great numbers and entrenched themselves near the fort of Shabkadar, about fifteen miles from Peshawar. The battle on 5 September was the largest on that frontier since 1897.[[wmo,noonb]]",
    "Two squadrons of the 21st charged. There was a canal in the way, which had to be got over first, and the line was broken up in crossing it, and each man was set upon as he scrambled out. The tribesmen were five to one. The maize stood eight feet high. Colonel Scriven had his horse shot under him, and went on, on foot, holding a trooper’s stirrup, until he was shot through the heart. A shoeing-smith, Charles Hull, galloped up under heavy fire to an officer whose horse had been shot, and carried him off on his own. He was given the Victoria Cross.[[noona]]",
    "It was one of the last cavalry charges, and Maybery was wounded in that fighting so badly that he could not go on riding.[[br,wmo]] He was twenty, and he had been trained to do one thing.",
    "There was a unit of the Royal Flying Corps close by. While he was getting better he began to go up with them as an observer.[[br,wmo]] In 1916 the Flying Corps took him on as an observer. After that he went to Egypt and learned to fly, and in April 1917 he had his wings.[[wmo]]",
    "## No. 56 Squadron",
    "He was posted to No. 56 Squadron.[[wmo]] They flew the new S.E.5, a strong, fast scout with two guns: a Vickers firing through the propeller, and a Lewis on the top wing that the pilot could pull down on its rail to fire upwards.[[bar,mcc]] Albert Ball had flown with them that spring, and Arthur Rhys Davids was with them now, just out of Eton, with a volume of Blake’s poems in his pocket.[[bar]]",
    "They were in Kent when July began, guarding London from the Gothas, and there were no raids, and they gave a ball in a marquee. On 5 July they flew back to Estrée-Blanche, behind the front at Ypres.[[fli]] Two days later Maybery had his first victory.[[wmo]]",
    "It was a very unusual mess. Major Blomfield, who commanded it, had gone to the principal London orchestras when the squadron was being formed and asked which of the men were being called up. In the end he had a band of about fifteen. If another squadron had a coppersmith who played the violin, Blomfield would turn up with a coppersmith who did not, and exchange them.[[mcc]] On 19 July the writer Maurice Baring, who was on the staff of General Trenchard, came to dinner. He put down the names of the men at the table, and Maybery’s is among them. The band played through the meal, and one of the pieces was Mendelssohn’s ‘Spring Song’.[[bar]]",
    "## Before Breakfast, 31 July 1917",
    "That was the summer of the third battle of Ypres. It was to open before dawn on the last day of July, and in the front of it were the Welsh. The 38th Division was to go over the top for Pilckem Ridge, and the shepherd and poet Hedd Wyn, of Trawsfynydd, went with them and did not come back.[[cite:v14a7-bangor-yrarwr,bt2-ysgwrn]]",
    "-> person-hedd-wyn.html | Hedd Wyn, the poet of the Black Chair",
    "Somebody at headquarters had the idea of sending fighters out at daybreak with bombs, to keep the German airmen on the ground. The machines had not been built to carry any. The pilots were up most of the night helping to fit the racks, and many who watched them go doubted that any of them would come back.[[jon]]",
    "Maybery took off at a quarter to five. He crossed the lines over Ypres at five hundred feet with the cloud just above his head, ran into the smoke of the barrage, and could see nothing whatever. When he came out he was over Wervicq, at two hundred feet. He went down to thirty and flew along the road.[[bar]] Two German scouts came at him from over Courtrai and he could not shake them off, and they chased him all the way back to the lines. He turned round and went in again.[[bar]]",
    "That was how he came to Heule. The first bomb brought them all out, running about round the sheds. He dropped the second on another shed, and the third on another, and went over for the last time with a machine-gun firing up at him, and the fourth bomb would not go. He pulled again. By then he was over Courtrai station, and it fell between a goods train and a big shed.[[bar]]",
    "Then he went back to deal with the machine-gun. He dived on it, and the crew ran. He went across the aerodrome with both guns firing into the sheds, from twenty feet, and then across it the other way, and at one time, he says, he ‘actually touched the ground’.[[bar]] He pulled up over the roofs and went on to the next aerodrome, at Cuerne, where they were getting a machine out. They put it back.[[bar]]",
    "After that he went for two horsemen, who looked like officers, and their horses bolted. He attacked a goods train. He attacked two hundred infantry marching towards Menin, who scattered to both sides. He attacked them again, and looked up, and saw a German two-seater just under the clouds. He climbed up close under its tail, pulled down his Lewis gun, and shot it down beside the railway line at Wevelgem. A crowd began to gather, so he dived on the crowd. There was a passenger train coming in, and he had just started on that when one gun ran out of ammunition and the other stopped.[[bar]]",
    "He came home. He wrote it all down in a page or two, very plainly, place by place, and signed it ‘R. Maybery, Lt.’ Baring thought it so good that he printed the whole of it in his book, to show what kind of work was being done.[[bar]] The official historian of the war in the air printed it too. Other pilots had the same sort of morning, he says, but they did not perhaps crowd so much variety into it.[[jon]] When Flight magazine told the story of the squadron, nearly twenty years afterwards, the writer called it ‘a great lone feat’, and added: ‘So he went home to breakfast.’[[fli]]",
    "They gave him the Military Cross for it, and for much else like it: for attacking three aerodromes, and goods trains, and large formations single-handed, and for ‘setting a fine example by gallantry and determination’.[[br]]",
    "## The Triplane",
    "In the middle of August a new flight commander came, called James McCudden. He was the son of a soldier in the Engineers and had started as a mechanic, and he became one of the great fighter pilots of the war.[[fli]] He wrote a book, which is how we have Maybery off duty as well as on.",
    "!! rm-mccudden",
    "Maybery and Gerald Maxwell were the squadron’s experts at ping-pong. One day at the end of September McCudden came down to breakfast after a morning in which a German pilot had fallen out of his machine, and found Maybery at the table. He remarked that McCudden was getting very good at turning them out of their aeroplanes. Then the two of them played for the squadron championship, and after a long tussle Maybery won it.[[mcc]]",
    "A few days before that, on the evening of 23 September, a German triplane, silvery blue, took on seven of them single-handed. It stayed among them for ten minutes, and put bullets through every one of their machines. Maybery had gone down after it. A second German, a green one, got on his tail at three thousand feet, and Hoidge drove it off him. It was Rhys Davids who shot the triplane down in the end.[[bar,mcc]]",
    "Next day they learned that the pilot was Werner Voss. He was the bravest German airman that he had ever seen fight, said McCudden, and Rhys Davids said, ‘Oh, if I could only have brought him down alive.’[[mcc]] Baring was sent over to write down what each of them had seen. Maybery told him in eight short sentences.[[bar]]",
    "On 29 September the squadron had 198 victories, and everybody wanted to be the one to get the 200th. Next morning McCudden’s flight went out first and saw nothing for two hours but mist. In the evening Maybery got the 199th and Maxwell the 200th. When it was nearly dark they all stood outside the sheds with every signal pistol in the place, and on the Major’s word forty lights went up together, red and white and green, and lit the country for miles. After that there was dinner, and speeches, and the band.[[mcc]]",
    "## A Lancer in the Air",
    "He had never stopped being a cavalryman. ‘He was all for cavalry tactics in the air,’ says McCudden. When you saw the enemy you went for him, at once, whatever the odds. McCudden thought the opposite, that a man should use cunning, and catch the enemy at a disadvantage, and break off if he was caught at one himself. They argued about it again and again.[[mcc]]",
    "The Army’s own account bears McCudden out. One day Maybery lost his patrol and met eight of the enemy by himself. He went into the middle of them. One was seen to crash and two more went down out of control, and the rest were scattered over the sky. That was in the citation for his second Military Cross. It says that in three months as a leader of patrols he had destroyed nine enemy machines himself.[[br]]",
    "On 18 November he was made a flight commander, with the rank of captain.[[wmo]] Two days later the tanks went forward at Cambrai, and the squadron fought over them under low cloud.[[mcc]] He was still only twenty-two.",
    "## Bourlon Wood",
    "On 19 December his flight and McCudden’s crossed the lines together, Maybery’s underneath. There were Germans over Bourlon Wood, at about six thousand feet. Maybery dived on them with his men behind him. McCudden was going down to follow when eight more came at him from the north, and he had to turn and fight.[[mcc]]",
    "One of Maybery’s pilots, Woodman, saw the rest. Maybery hit his man at once, and the machine burst into flames. He was still firing at it when another Albatros, one with a green tail, came down on him from behind, and his S.E.5 fell out of control.[[mcc]] It came down near the village of Haynecourt. The account kept in Brecon says that the anti-aircraft guns hit him. McCudden, going by Woodman, held that it was the green tail.[[br,wmo,mcc]]",
    "At tea-time he had not come back. A few weeks later a German airman dropped a note over the lines to say that he was dead.[[mcc]] They had buried him in the village.[[wmo]] The bar to his Military Cross had been awarded two days before he fell.[[br,wmo]]",
    "On 18 February McCudden was over Bourlon Wood again and saw some Albatroses climbing below him. He came down out of the sun at the leader. It was only as the machine burned that he had a plain view of the tail. It was green, and there was the letter K, and a white V upside down across the top wing: the very one, he says, that had shot down Maybery.[[mcc]]",
    "## The Tablet in the Cathedral",
    "They held a choral evensong for him in the priory church at Brecon, next to the house where he was born, and the Bishop of Swansea gave the address.[[br]] After the war he was moved from Haynecourt to the British cemetery at Flesquières Hill, not far away, and he is there now.[[wmo]] In the chapel at Sandhurst there is an oak seat with his name.[[wmo]]",
    "His father and mother put up a tablet in the church, of white marble on black. The badge of the Lancers is at the top and the badge of the Royal Flying Corps at the bottom. It says that he was their dearly loved only son. It gives the words of the general who commanded the Flying Corps in France, that he was ‘one of the three bravest officers’ in it, and one of the three who had done the most to win the supremacy of the air.[[iwm]]",
    "In December 2017, a hundred years after he died, the cathedral arranged that evensong again, an exact copy of the first, with photographs of him at the back of the church.[[br]] The Mayberys had made iron on the Honddu, and lit the furnace at Hirwaun. This one went over a canal on a horse and over Heule at twenty feet, and wherever he was he rode straight at them. The Priory is still there, with the Groves below it and the walks that Ann Maybery had cut among the trees.",
])

P_CY = _own([
    "Ar faes awyr Heule, yng Ngwlad Belg, roedd un dyn allan yn gynnar, yn cynnau dau dân mwg yn un pen iddo. Bore olaf Gorffennaf 1917 oedd hi, roedd cwmwl trwchus ar bum can troedfedd, ac nid oedd dim arall yn symud. Daeth awyren drosodd, yn isel, a mynd o gwmpas y maes. Edrychodd y dyn i fyny arni. Ni chymerodd fawr o sylw, i bob golwg.[[bar]]",
    "Dylasai fod wedi gwneud. Peiriant Prydeinig oedd hwn, roedd pedwar bom oddi tano, ac yn y sedd roedd lefftenant dwy ar hugain oed a fu’n farchog. Daeth yn ôl ar hyd rhes y siediau a rhoi ei fom cyntaf drwy’r trydydd o’r pen. Parodd hyn gyffro aruthrol, ysgrifennodd yn ei adroddiad.[[bar,wmo]]",
    "Richard Maybery oedd ei enw, ac o Aberhonddu y deuai. Roedd yn beilot ymladd yn Ffrainc ers llai na mis. Roedd ganddo lai na phump i fyw, ac o’r cyntaf i’r olaf saethodd un ar hugain o awyrennau’r gelyn i lawr ac ennill y Groes Filwrol ddwywaith.[[br,wmo]]",
    "|| Pwy | Y Capten Richard Aveline Maybery MC a Bar",
    "|| Ganed | 1895, yn y Priordy, Aberhonddu",
    "|| Gwasanaethodd | Y 21ain Lanseriaid, yna Sgwadron 56 y Corfflu Hedfan Brenhinol",
    "|| Buddugoliaethau | 21, rhwng 7 Gorffennaf ac 19 Rhagfyr 1917",
    "|| Lladdwyd | 19 Rhagfyr 1917, uwchben Coed Bourlon, yn 22 oed",
    "|| Cofeb | Llechen farmor yn Eglwys Gadeiriol Aberhonddu",
    "## Bachgen y Priordy",
    "Fe’i ganed yn hen Briordy Aberhonddu, wrth ymyl yr eglwys fawr sydd bellach yn eglwys gadeiriol. Tŷ’r teulu oedd hwn, a haearn a ddaeth â nhw yno. Yn 1753 cymerodd Thomas Maybery y ffwrnais a’r efail yng Ngelli’r Priordy, wrth afon Honddu. Trigai ei fab John, y Meistr Haearn i bobl Aberhonddu, yn nhŵr y Priordy gyda’i wraig Ann, a hi a achubodd y Gelli a pheri torri llwybrau drwy’r coed.[[br]] Edrychai John Maybery dros y bryniau i’r de hefyd. Yn 1757 dechreuodd y gwaith haearn yn Hirwaun.[[cite:g09-coflein-hirwaun]]",
    "!! rm-priory",
    "-> town-hirwaun.html | Hirwaun, lle y dechreuodd John Maybery y gwaith haearn",
    "Gant a deugain o flynyddoedd yn ddiweddarach roedd cyfreithiwr yn y teulu. Cyfreithiwr yn y dref oedd tad Richard, Henry Oxenford Aveline Maybery.[[br,wmo]] Merch i Joseph Richard Cobb o Nythfa oedd ei fam, Lucy. Cobb a gafodd y rheilffordd o Aberhonddu i Ferthyr. Cymerodd ran flaenllaw yn adfer eglwys y priordy, a Chastell Maenorbŷr, a phrynodd Gastell Cil-y-coed a’i ddwyn yn ôl o fod yn adfail.[[br,cob]]",
    "-> place-brecon-cathedral.html | Eglwys Gadeiriol Aberhonddu, hen eglwys y priordy",
    "Ef oedd yr unig fab. Anfonwyd ef i ffwrdd i’r ysgol, i Weymouth ac yna i Goleg Wellington yn Berkshire, ac oddi yno aeth i Sandhurst. Ym mis Medi 1913, yn ddeunaw oed, daeth yn ail lefftenant yn y 21ain Lanseriaid, catrawd Ymerodres India.[[wmo]] Am un peth yr oeddent yn enwog, sef y rhuthr yn Omdurman.[[noonb]] Yn India yr oeddent, ac aeth yntau allan i ymuno â nhw.[[br]]",
    "## Y Gamlas yn Shabkadar",
    "Pan ddaeth y rhyfel, roedd ymhell oddi wrtho. Cadwyd y gatrawd ar Ffin y Gogledd-orllewin, dan y bryniau ar gyrion Affganistan. Yna ddiwedd haf 1915 daeth y Mohmandiaid i lawr o’r bryniau yn eu niferoedd ac ymgloddio ger caer Shabkadar, tua phymtheng milltir o Peshawar. Y frwydr ar 5 Medi oedd y fwyaf ar y ffin honno er 1897.[[wmo,noonb]]",
    "Rhuthrodd dau sgwadron o’r 21ain. Roedd camlas ar y ffordd, a rhaid oedd mynd dros honno’n gyntaf, a chwalwyd y rhes wrth ei chroesi, ac ymosodwyd ar bob dyn wrth iddo ddringo allan. Roedd y llwythau’n bump i un. Safai’r indrawn yn wyth troedfedd o uchder. Saethwyd ceffyl y Cyrnol Scriven oddi tano, ac aeth ymlaen ar droed, gan ddal yng ngwarthol milwr, nes ei saethu drwy ei galon. Carlamodd gof pedoli, Charles Hull, dan dân trwm at swyddog y saethwyd ei geffyl, a’i gludo ymaith ar ei geffyl ei hun. Rhoddwyd Croes Victoria iddo.[[noona]]",
    "Un o ruthrau olaf y marchoglu oedd hwn, a chlwyfwyd Maybery yn yr ymladd hwnnw mor ddrwg fel na allai farchogaeth mwyach.[[br,wmo]] Roedd yn ugain oed, ac i wneud un peth yr hyfforddwyd ef.",
    "Roedd uned o’r Corfflu Hedfan Brenhinol gerllaw. Wrth iddo wella dechreuodd fynd i fyny gyda nhw yn sylwedydd.[[br,wmo]] Yn 1916 derbyniodd y Corfflu Hedfan ef yn sylwedydd. Wedi hynny aeth i’r Aifft a dysgu hedfan, ac ym mis Ebrill 1917 cafodd ei adenydd.[[wmo]]",
    "## Sgwadron 56",
    "Anfonwyd ef at Sgwadron 56.[[wmo]] Hedfanent yr S.E.5 newydd, awyren gref, gyflym a dau wn arni: Vickers yn tanio drwy’r llafn gwthio, a Lewis ar ben yr adain uchaf y gallai’r peilot ei dynnu i lawr ar ei reilen i danio ar i fyny.[[bar,mcc]] Buasai Albert Ball yn hedfan gyda nhw’r gwanwyn hwnnw, ac roedd Arthur Rhys Davids gyda nhw yn awr, newydd adael Eton, a chyfrol o gerddi Blake yn ei boced.[[bar]]",
    "Yng Nghaint yr oeddent pan ddechreuodd Gorffennaf, yn gwarchod Llundain rhag y Gothas, ac ni ddaeth cyrch, a chynaliasant ddawns mewn pabell fawr. Ar 5 Gorffennaf hedasant yn ôl i Estrée-Blanche, y tu ôl i’r ffrynt yn Ypres.[[fli]] Ddeuddydd wedyn cafodd Maybery ei fuddugoliaeth gyntaf.[[wmo]]",
    "Mess anghyffredin iawn oedd hwn. Aethai’r Uwchgapten Blomfield, y pennaeth, at brif gerddorfeydd Llundain pan oedd y sgwadron yn cael ei ffurfio, a holi pa rai o’r dynion oedd yn cael eu galw i’r fyddin. Yn y diwedd roedd ganddo fand o ryw bymtheg. Os oedd gan sgwadron arall of copr a ganai’r ffidil, dôi Blomfield yno â gof copr na fedrai, a’u cyfnewid.[[mcc]] Ar 19 Gorffennaf daeth yr awdur Maurice Baring, a oedd ar staff y Cadfridog Trenchard, i ginio. Rhoddodd enwau’r dynion wrth y bwrdd ar bapur, ac mae enw Maybery yn eu plith. Chwaraeai’r band drwy’r pryd, a ‘Spring Song’ Mendelssohn oedd un o’r darnau.[[bar]]",
    "## Cyn Brecwast, 31 Gorffennaf 1917",
    "Dyna haf trydedd frwydr Ypres. Roedd i ddechrau cyn y wawr ar ddiwrnod olaf Gorffennaf, ac yn ei blaen roedd y Cymry. Roedd y 38ain Adran i fynd dros y top am Gefn Pilckem, ac aeth y bugail a’r bardd Hedd Wyn, o Drawsfynydd, gyda nhw ac ni ddaeth yn ôl.[[cite:v14a7-bangor-yrarwr,bt2-ysgwrn]]",
    "-> person-hedd-wyn.html | Hedd Wyn, bardd y Gadair Ddu",
    "Cafodd rhywun yn y pencadlys y syniad o anfon awyrennau ymladd allan ar doriad dydd â bomiau, i gadw awyrenwyr yr Almaen ar y ddaear. Nid oedd y peiriannau wedi’u gwneud i gario dim. Bu’r peilotiaid ar eu traed y rhan fwyaf o’r nos yn helpu i osod y raciau, ac roedd llawer o’r rhai a’u gwyliodd yn mynd yn amau a ddôi’r un ohonynt yn ôl.[[jon]]",
    "Cododd Maybery am chwarter i bump. Croesodd y llinellau uwchben Ypres ar bum can troedfedd a’r cwmwl ychydig uwch ei ben, aeth i ganol mwg y magnelau, ac ni welai ddim byd o gwbl. Pan ddaeth allan roedd uwchben Wervicq, ar ddau gan troedfedd. Aeth i lawr i ddeg ar hugain a hedfan ar hyd y ffordd.[[bar]] Daeth dwy awyren Almaenig ato o gyfeiriad Courtrai ac ni fedrai gael gwared arnynt, ac ymlidiasant ef yr holl ffordd yn ôl at y llinellau. Trodd yn ei ôl a mynd i mewn eto.[[bar]]",
    "Dyna sut y daeth i Heule. Daeth y bom cyntaf â phawb allan, yn rhedeg o gwmpas y siediau. Gollyngodd yr ail ar sied arall, a’r trydydd ar un arall, ac aeth drosodd am y tro olaf a gwn peiriant yn tanio i fyny ato, ac nid âi’r pedwerydd bom. Tynnodd eto. Erbyn hynny roedd uwchben gorsaf Courtrai, a disgynnodd rhwng trên nwyddau a sied fawr.[[bar]]",
    "Yna aeth yn ôl i setlo’r gwn peiriant. Plymiodd arno, a rhedodd y criw. Aeth ar draws y maes awyr a’r ddau wn yn tanio i’r siediau, o ugain troedfedd, ac yna ar ei draws y ffordd arall, ac unwaith, meddai, cyffyrddodd â’r ddaear.[[bar]] Cododd dros y toeau a mynd ymlaen at y maes awyr nesaf, yn Cuerne, lle’r oeddent yn tynnu peiriant allan. Rhoesant ef yn ôl.[[bar]]",
    "Ar ôl hynny ymosododd ar ddau farchog, a edrychai fel swyddogion, a charlamodd eu ceffylau i ffwrdd mewn braw. Ymosododd ar drên nwyddau. Ymosododd ar ddau gant o wŷr traed yn gorymdeithio tua Menin, a wasgarodd i’r ddwy ochr. Ymosododd arnynt eto, ac edrych i fyny, a gweld awyren Almaenig ddwy sedd ychydig o dan y cymylau. Dringodd yn agos o dan ei chynffon, tynnodd ei wn Lewis i lawr, a’i saethu i lawr wrth y rheilffordd yn Wevelgem. Dechreuodd tyrfa gasglu, felly plymiodd ar y dyrfa. Roedd trên teithwyr yn dod i mewn, a phrin yr oedd wedi dechrau ar hwnnw pan ddaeth bwledi un gwn i ben a stopiodd y llall.[[bar]]",
    "Daeth adref. Ysgrifennodd y cyfan mewn tudalen neu ddwy, yn blaen iawn, lle wrth le, a’i lofnodi ‘R. Maybery, Lt.’ Roedd Baring yn ei weld mor dda nes iddo ei argraffu i gyd yn ei lyfr, i ddangos pa fath waith a wneid.[[bar]] Argraffodd hanesydd swyddogol y rhyfel yn yr awyr ef hefyd. Cafodd peilotiaid eraill yr un math o fore, meddai, ond ni wthiasant gymaint o amrywiaeth iddo.[[jon]] Pan adroddodd cylchgrawn Flight hanes y sgwadron, bron ugain mlynedd wedyn, galwodd yr awdur y peth yn gamp fawr unigol, ac ychwanegu iddo fynd adref wedyn at ei frecwast.[[fli]]",
    "Rhoddwyd y Groes Filwrol iddo am hyn, ac am lawer peth tebyg: am ymosod ar dri maes awyr, ac ar drenau nwyddau, ac ar finteioedd mawr ar ei ben ei hun, ac am osod esiampl wych o ddewrder a phenderfyniad.[[br]]",
    "## Yr Awyren Dair Adain",
    "Yng nghanol Awst daeth pennaeth adran newydd, o’r enw James McCudden. Mab i filwr yn y Peirianwyr oedd ef ac wedi cychwyn yn fecanig, a daeth yn un o beilotiaid ymladd mawr y rhyfel.[[fli]] Ysgrifennodd lyfr, a dyna sut y mae gennym Maybery yn ei oriau hamdden yn ogystal ag wrth ei waith.",
    "!! rm-mccudden",
    "Maybery a Gerald Maxwell oedd arbenigwyr y sgwadron ar ping-pong. Un diwrnod ddiwedd Medi daeth McCudden i lawr i frecwast ar ôl bore pan syrthiodd peilot Almaenig allan o’i beiriant, a chael Maybery wrth y bwrdd. Sylwodd hwnnw fod McCudden yn mynd yn dda iawn am eu troi allan o’u hawyrennau. Yna chwaraeodd y ddau am bencampwriaeth y sgwadron, ac ar ôl gornest hir Maybery a enillodd.[[mcc]]",
    "Ychydig ddyddiau cyn hynny, gyda’r nos ar 23 Medi, heriodd awyren Almaenig dair adain, las arian, saith ohonynt ar ei phen ei hun. Arhosodd yn eu canol am ddeng munud, a rhoi bwledi drwy bob un o’u peiriannau. Aethai Maybery i lawr ar ei hôl. Daeth ail Almaenwr ar ei gynffon, un gwyrdd, ar dair mil o droedfeddi, a gyrrodd Hoidge ef oddi arno. Rhys Davids a saethodd yr awyren dair adain i lawr yn y diwedd.[[bar,mcc]]",
    "Drannoeth clywsant mai Werner Voss oedd y peilot. Ef oedd yr awyrennwr Almaenig dewraf a welsai erioed yn ymladd, meddai McCudden, a dywedodd Rhys Davids y byddai’n dda ganddo pe bai wedi gallu dod ag ef i lawr yn fyw.[[mcc]] Anfonwyd Baring draw i ysgrifennu’r hyn a welsai pob un. Dywedodd Maybery wrtho, mewn wyth brawddeg fer.[[bar]]",
    "Ar 29 Medi roedd gan y sgwadron 198 o fuddugoliaethau, ac roedd pawb am fod yr un i gael y 200fed. Bore trannoeth adran McCudden aeth allan gyntaf ac ni welodd ddim am ddwy awr ond niwl. Gyda’r nos cafodd Maybery y 199fed a Maxwell y 200fed. A hithau bron yn dywyll safasant i gyd y tu allan i’r siediau â phob pistol goleuo yn y lle, ac ar air yr Uwchgapten aeth deugain golau i fyny gyda’i gilydd, coch a gwyn a gwyrdd, a goleuo’r wlad am filltiroedd. Ar ôl hynny bu cinio, ac areithiau, a’r band.[[mcc]]",
    "## Lanser yn yr Awyr",
    "Ni pheidiodd erioed â bod yn farchog. Tactegau’r marchoglu yn yr awyr a fynnai, meddai McCudden. Pan welech y gelyn, amdano â chi, ar unwaith, beth bynnag y siawns. I’r gwrthwyneb y credai McCudden, sef y dylai dyn fod yn gyfrwys, a dal y gelyn dan anfantais, a thorri’r ymladd os oedd ef ei hun dan anfantais. Buont yn dadlau am y peth dro ar ôl tro.[[mcc]]",
    "Mae hanes y Fyddin ei hun yn ategu McCudden. Un diwrnod collodd Maybery ei batrôl a chyfarfod ag wyth o’r gelyn ar ei ben ei hun. Aeth i’w canol. Gwelwyd un yn taro’r ddaear ac aeth dwy arall i lawr allan o reolaeth, a chwalwyd y gweddill dros yr awyr. Roedd hynny yn y geiriau a aeth gyda’i ail Groes Filwrol. Mewn tri mis yn arwain patrolau, meddai’r rheini, roedd wedi dinistrio naw o beiriannau’r gelyn ei hun.[[br]]",
    "Ar 18 Tachwedd gwnaed ef yn bennaeth adran, â gradd capten.[[wmo]] Ddeuddydd wedyn aeth y tanciau ymlaen yn Cambrai, ac ymladdodd y sgwadron uwch eu pennau dan gwmwl isel.[[mcc]] Dwy ar hugain oedd ef o hyd.",
    "## Coed Bourlon",
    "Ar 19 Rhagfyr croesodd ei adran ef ac adran McCudden y llinellau gyda’i gilydd, ac un Maybery oddi tanodd. Roedd Almaenwyr uwchben Coed Bourlon, ar ryw chwe mil o droedfeddi. Plymiodd Maybery arnynt a’i ddynion y tu ôl iddo. Roedd McCudden yn mynd i lawr i’w ddilyn pan ddaeth wyth arall ato o’r gogledd, a bu’n rhaid iddo droi ac ymladd.[[mcc]]",
    "Gwelodd un o beilotiaid Maybery, Woodman, y gweddill. Trawodd Maybery ei ddyn ar unwaith, ac aeth y peiriant yn wenfflam. Roedd yn dal i danio ato pan ddaeth Albatros arall, un â chynffon werdd, i lawr arno o’r tu ôl, a syrthiodd ei S.E.5 allan o reolaeth.[[mcc]] Daeth i lawr ger pentref Haynecourt. Yn ôl yr hanes a gedwir yn Aberhonddu, y gynnau gwrthawyrennol a’i trawodd. Y gynffon werdd oedd hi yn ôl McCudden, ar air Woodman.[[br,wmo,mcc]]",
    "Amser te nid oedd wedi dod yn ôl. Ychydig wythnosau wedyn gollyngodd awyrennwr Almaenig nodyn dros y llinellau i ddweud ei fod wedi marw.[[mcc]] Roeddent wedi’i gladdu yn y pentref.[[wmo]] Dyfarnwyd y bar i’w Groes Filwrol ddeuddydd cyn iddo syrthio.[[br,wmo]]",
    "Ar 18 Chwefror roedd McCudden uwchben Coed Bourlon eto a gwelodd ambell Albatros yn dringo oddi tano. Daeth i lawr o’r haul at yr arweinydd. Dim ond wrth i’r peiriant losgi y cafodd olwg glir ar y gynffon. Roedd yn werdd, ac roedd y llythyren K yno, a V wen â’i phen i lawr ar draws yr adain uchaf: yr union un, meddai, a saethodd Maybery i lawr.[[mcc]]",
    "## Y Llechen yn yr Eglwys Gadeiriol",
    "Cynhaliwyd gosber gorawl iddo yn eglwys y priordy yn Aberhonddu, drws nesaf i’r tŷ lle y ganed ef, ac Esgob Abertawe a roddodd yr anerchiad.[[br]] Ar ôl y rhyfel symudwyd ef o Haynecourt i’r fynwent Brydeinig yn Flesquières Hill, heb fod ymhell, ac yno y mae yn awr.[[wmo]] Yn y capel yn Sandhurst mae sedd dderw a’i enw arni.[[wmo]]",
    "Cododd ei dad a’i fam lechen yn yr eglwys, o farmor gwyn ar ddu. Mae bathodyn y Lanseriaid ar y brig a bathodyn y Corfflu Hedfan Brenhinol ar y gwaelod. Dywed mai ef oedd eu hunig fab annwyl iawn. Mae’n rhoi geiriau’r cadfridog a oedd yn bennaeth ar y Corfflu Hedfan yn Ffrainc, ei fod yn un o’r tri swyddog dewraf ynddo, ac yn un o’r tri a wnaeth fwyaf i ennill goruchafiaeth yr awyr.[[iwm]]",
    "Ym mis Rhagfyr 2017, gan mlynedd ar ôl iddo farw, trefnodd yr eglwys gadeiriol y gosber hwnnw eto, yn gopi union o’r cyntaf, a ffotograffau ohono yng nghefn yr eglwys.[[br]] Bu’r Mayberys yn gwneud haearn ar lan afon Honddu, a nhw a gyneuodd y ffwrnais yn Hirwaun. Aeth hwn dros gamlas ar gefn ceffyl a thros Heule ar ugain troedfedd, a ble bynnag yr oedd, marchogodd yn syth amdanynt. Mae’r Priordy yno o hyd, a’r Gelli islaw iddo a’r llwybrau y parodd Ann Maybery eu torri rhwng y coed.",
])

STORY = dict(id="richard-maybery-flying-ace", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-brecon.html", "Brecon", "Aberhonddu"), ("place-brecon-cathedral.html", "Brecon Cathedral", "Eglwys Gadeiriol Aberhonddu")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Richard Maybery was born in the Priory at Brecon and rode with the 21st Lancers until a wound in 1915 took him off his horse. So he learned to fly. With No. 56 Squadron he brought down twenty-one aircraft in five months of 1917, and won the Military Cross twice.",
  sumCy="Ganed Richard Maybery yn y Priordy yn Aberhonddu a marchogodd gyda’r 21ain Lanseriaid nes i glwyf yn 1915 ei dynnu oddi ar ei geffyl. Felly dysgodd hedfan. Gyda Sgwadron 56 saethodd un ar hugain o awyrennau i lawr mewn pum mis yn 1917, ac ennill y Groes Filwrol ddwywaith.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"richard-maybery-flying-ace": dict(cy_slug="richard-maybery-flying-ace", picture="c:Chapter House and Diocesan Centre, Brecon Cathedral (geograph 4250683).jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Maurice Baring", "Flying Corps Headquarters 1914–1918", "London, first published 1920, 248–50 for the report",
       "Maybery’s report in full, and his words on the fight with Voss.", "Adroddiad Maybery yn llawn, a’i eiriau am y frwydr â Voss.", _BAR),
      (_O, "James McCudden", "Five Years in the Royal Flying Corps", "London, 1919",
       "Life in No. 56 Squadron, and the loss of Captain Maybery.", "Bywyd yn Sgwadron 56, a cholli’r Capten Maybery.", _MCC),
      (_B, "H. A. Jones", "The War in the Air, volume IV", "Oxford, 163–5",
       "The official history on the morning of 31 July 1917.", "Yr hanes swyddogol am fore 31 Gorffennaf 1917.", _JON),
      (_O, "Brecon & Radnor Express", "Evensong to mark WWI ace’s sacrifice", "8 December 2017",
       "The family, the Priory and the two evensongs.", "Y teulu, y Priordy a’r ddau osber.", _BR),
      (_O, "Imperial War Museums", "Captain Richard Aveline Maybery, memorial 31154", "War Memorials Register",
       "The tablet in Brecon Cathedral.", "Y llechen yn Eglwys Gadeiriol Aberhonddu.", _IWM),
      (_O, "War Memorials Trust", "Captain Richard Aveline Maybery, memorial 266772", "War Memorials Online",
       "His service, his death and his grave.", "Ei wasanaeth, ei farwolaeth a’i fedd.", _WMO),
      (_O, "Flight", "No. 56 (Fighter) Squadron", "24 December 1936",
       "The squadron’s story.", "Hanes y sgwadron.", _FLI),
      (_W, "R. T. Jenkins", "COBB, JOSEPH RICHARD (1821–1897)", "Dictionary of Welsh Biography",
       "His grandfather.", "Ei daid.", _COB),
    ])}
