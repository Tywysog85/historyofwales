"""The battles of Cardigan Castle at ten minutes (Ifan, 23 November 2026: every big castle to a ten-minute page, with
more pages on its sieges, builders and people): Hywel and Cynan at Cardigan (1145), Cardigan and Cilgerran taken (1165)
and William Marshal retakes Cardigan and Carmarthen (1223). Same format as src/battle_long.py; they take the place of the
old entries in battle_long_chron1.py, battle_long_3min_f.py and battle_long_3min_g.py (their CITES are kept).
The new sources (prefix ct-) are in src/place_long_castle_cardigan.py.
House rules: the princes told proudly; the quarrels between Welsh princes told plainly, without blame."""
from battle_long_chron1 import REFS
from refs import GERALD
from refs2 import TURVEY

LONG, CITES = {}, {}

LONG["cardigan1145"] = dict(
    people=["hywel-ab-owain", "owain-gwynedd"],
    refs=REFS + [TURVEY],
    en=[
        "In 1145 two young sons of Owain Gwynedd, Hywel and Cynan, led the men of Gwynedd against Cardigan, the castle at the "
        "mouth of the Teifi that was still held for the Normans. The Brut says that after ‘a most severe battle’ they won the "
        "victory and came home with an immense booty. It was one of many blows struck at the castle in the twenty years after "
        "Crug Mawr, while the house of Gwynedd held the land around it.[[cite:ch1-brut-cardigan,ct-lloyd-1145]]",
        "## Ceredig’s land",
        "The land the brothers fought for was old and proud. Ceredigion was the country that Ceredig ap Cunedda is said to have "
        "carved out for himself, and for some four hundred years, if the royal pedigree is to be trusted, his descendants ruled "
        "it.[[cite:g72-lloyd-ceredigion]] Its southern border was the Teifi, a river that Gerald of Wales praised for the finest "
        "salmon in Wales, and the only river in Wales or England, he said, that still had beavers.[[cite:ct-gerald-1188]]",
        "The Normans came in 1093, the year Rhys ap Tewdwr, king of Deheubarth, fell. That summer, the Brut says, the French came "
        "into Dyfed and Ceredigion and fortified the castles.[[cite:bt5-brut-1093]] Earl Roger of Montgomery built the first Norman "
        "castle of the land near the mouth of the Teifi, at a place called Din Geraint.[[cite:ct-lloyd-dingeraint]] In 1110 "
        "Henry I gave Ceredigion to Gilbert fitz Richard of Clare, and his castle at Cardigan stood on a little hill commanding the "
        "Teifi just where the bridge crossed into Cemais.[[cite:ct-lloyd-1110]]",
        "Whoever held that hill held the crossing between Ceredigion and Dyfed, and a harbour that could bring in men and food by "
        "sea. That is why it mattered so much, and why it was so hard to take.[[cite:ct-lloyd-1110,g04-dwb-cadwaladr]]",
        "## The castle that stood alone",
        "The story begins nine years earlier, in the great Welsh rising of 1136. Owain and Cadwaladr, the sons of Gruffudd ap "
        "Cynan, came into Ceredigion with six thousand foot and two thousand one hundred horsemen in armour, and Gruffudd ap Rhys "
        "of Deheubarth came to join them.[[cite:kw-brut-1135]] They met the Normans at Crug Mawr, two miles from Cardigan, and "
        "won a signal victory. The fleeing army was driven to the Teifi, the bridge broke, and the river was choked with men and "
        "horses.[[cite:bt-lloyd-crug]]",
        "Lloyd writes that the fire in the town swept away the church of Holy Trinity, which the settlers had founded. ‘Only the "
        "castle stood intact’, and it gave shelter to a small company of Normans, among them the widow of Richard fitz Gilbert, "
        "lord of Ceredigion, who had been killed in the woods of Gwent that spring.[[cite:ct-lloyd-1136,bt-lloyd-crug]] The "
        "castle could be reached and supplied by sea, and so it held when every other stronghold in the land had fallen.[[cite:g04-dwb-cadwaladr]]",
        "-> battle-crug-mawr.html | The battle of Crug Mawr, 1136",
        "In 1137 Owain and Cadwaladr came a third time into Ceredigion. Taking the eastern road, they destroyed the castles of "
        "Ystrad Meurig and Humphrey’s Castle, crossed the Teifi and took Carmarthen, the royal stronghold that gave them the whole "
        "valley of the Tywi.[[cite:b3f-lloyd-1137]] Lloyd writes that even when Gruffudd ap Rhys died that year, ‘there was no pause "
        "in the South Welsh movement’.[[cite:b3f-lloyd-1137]] Only Cardigan was left.",
        "## Siege by land and sea",
        "The princes of Gwynedd did not give up. In 1138 Owain and Cadwaladr, with Anarawd and Cadell, the sons of Gruffudd ap "
        "Rhys, brought a fleet of fifteen Danish ships into the mouth of the Teifi, so as to besiege the castle by land and sea "
        "at once.[[cite:ct-lloyd-1138]] It was a bold plan, but it did not succeed. The little garrison beat off the attack, "
        "and the Danes, most likely from Dublin, turned instead to the monastery of St Dogmaels on the far bank.[[cite:ct-lloyd-1138]]",
        "Lloyd sums it up in a line: the castle was not, in fact, captured for many years.[[cite:ct-lloyd-1138]] Everything "
        "around it was Welsh, but the walls on the hill above the bridge stayed in Norman hands.",
        "## A land shared out",
        "With the rest of Ceredigion won, the house of Gwynedd shared it out. Cadwaladr took the northern half, from the Aeron to "
        "the Dyfi, and ruled it from the castle of Aberystwyth. The southern half, between the Aeron and the Teifi, went to a son "
        "of Owain named Hywel, who was now old enough to fend for himself.[[cite:ct-lloyd-1138,ct-lloyd-1145]] The Dictionary of "
        "Welsh Biography dates Owain’s gift of southern Ceredigion to his son to 1139.[[cite:pm-hywel-dwb]]",
        "Lloyd calls Hywel’s share ‘a post of danger which was well fitted to put his valour to the proof’.[[cite:ct-lloyd-1138]] "
        "The castle of Cardigan stood in the middle of it, and every year it reminded him that the work of 1136 was not yet "
        "finished.",
        "## Hywel the poet-prince",
        "Hywel ab Owain Gwynedd was the son of Owain by Pyfog, an Irishwoman. He played a leading part in his father’s hold on "
        "Ceredigion for more than a dozen years.[[cite:pm-hywel-dwb]]",
        "But Wales remembers him most as a poet. The Dictionary of Welsh Biography calls him pre-eminent in his day as a lyric poet, "
        "free of the limits that bound the professional court poets. He sang of love and of the natural beauty of his own Gwynedd, "
        "and eight of his poems survive.[[cite:pm-hywel-dwb]] He was a soldier who wrote love songs, and a prince who wrote of "
        "the land he fought for.",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd, prince and poet",
        "His brother Cynan was another of Owain Gwynedd’s many sons.[[cite:g04-dwb-owaingwynedd]] The two would fight side by "
        "side more than once in these years, at Cardigan in 1145 and in Meirionnydd two years later.[[cite:ch1-brut-cardigan,ch1-brut-cynfael]]",
        "## The keepers of the castle",
        "Who held Cardigan against them? Lloyd thinks it was Robert fitz Stephen, keeping the castle for the Clares.[[cite:ct-lloyd-1145]] "
        "Robert was the son of Stephen, the constable of Cardigan who had led the Normans at Crug Mawr, and of Nest, the daughter "
        "of Rhys ap Tewdwr, and he succeeded his father at Cardigan.[[cite:ct-lloyd-1136,g04-bj-1171]] So the keeper of the last "
        "Norman castle in Ceredigion was himself a grandson of the last king of all Deheubarth.[[cite:g04-bj-1171]]",
        "The Clares had not forgotten the place either. About 1145, Lloyd notes, Earl Gilbert, with the consent of Bishop Bernard "
        "of St Davids, confirmed the church of Holy Trinity at Cardigan, then held by Edward the priest, to the abbey of St Peter "
        "at Gloucester.[[cite:ct-lloyd-1145]]",
        "## Quarrels in the north",
        "For a few years the princes of Gwynedd were busy with their own affairs. In 1143 Hywel seized his uncle Cadwaladr’s "
        "share of Ceredigion and burned his castle at Aberystwyth.[[cite:ch1-brut-abermenai]] Cadwaladr brought a fleet from "
        "Ireland to Abermenai, but in 1144 he and his brother Owain were reconciled, ‘as became brothers’, through the advice of "
        "good men.[[cite:ch1-brut-abermenai,pm-hywel-dwb]]",
        "With the family at peace, the young princes could turn south again, to the one castle in their country that had never "
        "been theirs.",
        "## The battle at Cardigan",
        "In 1145 Hywel and Cynan led their army to Aberteifi. Brut y Tywysogion, which sets the year as 1144, tells it in a few "
        "strong words:[[cite:ch1-brut-cardigan]]",
        "> And then, Howel, son of Owain, and his brother, Cynan, ravaged Aberteivi; and after there had been a most severe battle, and they had obtained the victory, they returned back, with an immense booty. | Brut y Tywysogion, translated by John Williams ab Ithel",
        "The Welsh of the chronicle calls it ‘brwydyr arwdost’, a rough and bitter battle.[[cite:ch1-brut-cardigan]] The "
        "Dictionary of Welsh Biography says that the brothers tried to storm Cardigan castle itself.[[cite:pm-hywel-dwb]] In the "
        "field the men of Gwynedd won.",
        "Did they take the castle? Here the old writers part company. Samuel Lewis, writing in 1849, read the story as a full "
        "victory: the princes raised a considerable army, won a signal victory over the Normans and Flemings, retook town and "
        "castle, left a strong garrison, and went home ‘laden with honour and with spoil’.[[cite:ct-lewis-1136]] Lloyd was more "
        "careful. He found that the brothers raided the town and carried off much booty, but are not credited with taking the "
        "fortress ‘which had so long resisted the onslaughts of the Welsh’.[[cite:ct-lloyd-1145]]",
        "What is certain is the victory in the field, and the booty carried home to Gwynedd. Nine years after Crug Mawr, the Welsh "
        "could still march to the walls of Cardigan and beat its defenders in open battle.[[cite:ch1-brut-cardigan,pm-hywel-dwb]]",
        "## The Normans come back to Dyfed",
        "The Normans of the south-west were not finished. The same year, the Brut goes on, Hugh de Mortimer seized Rhys ap Hywel "
        "and put him in prison, and Earl Gilbert, son of Gilbert, came into Dyfed, subdued the country and built the castle of "
        "Carmarthen and another in the land of the son of Uchdryd.[[cite:ch1-brut-cardigan]]",
        "The answer came quickly, and Hywel was part of it. In 1145 Cadell ap Gruffudd of Deheubarth took the castle of "
        "Dinweileir, and soon afterwards he and Hywel ab Owain overcame the castle of Carmarthen ‘in a severe struggle’.[[cite:ct-brut-1145]] "
        "When the French and Flemings came suddenly to win it back, the young Maredudd ap Gruffudd, its keeper, urged his men on "
        "and drove them off. Then Cadell and his brothers Maredudd and Rhys took Llansteffan, where Maredudd pushed back the "
        "scaling ladders so that the attackers fell into the ditch.[[cite:ct-brut-1145]]",
        "The Rhys of that day was the boy who would one day hold Cardigan as his own: Rhys ap Gruffudd, the Lord Rhys, who first "
        "fought under his brother Cadell at the age of thirteen in 1146.[[cite:pm-rhys-dwb]] The Dictionary of Welsh Biography "
        "says that in 1146 Hywel joined Cadell against the Normans of West Wales, and that together they took Carmarthen, "
        "Llansteffan and Wiston.[[cite:pm-hywel-dwb]]",
        "## The castle of Cynfael",
        "In 1147 Hywel and Cynan rode together again, this time in the north. They came into Meirionnydd against their uncle "
        "Cadwaladr, called out the men of the country who had taken refuge in the churches, and kept the sanctuary of the "
        "churches as they did so.[[cite:ch1-brut-cynfael]] Then they turned against Cadwaladr’s castle of Cynfael.",
        "Its keeper was Morfran, abbot of Whitland, who would not do homage to them for threats or for gifts, ‘for he deemed it "
        "better to die reputably than to lead his life dishonourably’. The brothers made a violent attack on the castle and won it "
        "by force, and its defenders hardly escaped with the help of their friends.[[cite:ch1-brut-cynfael]]",
        "## Lord of all Ceredigion",
        "For a short while Hywel held the whole country. In 1149 Cadwaladr gave his share of Ceredigion and his new castle at "
        "Llanrhystud to his son Cadfan, and in 1150 Hywel took them, so that he was now lord of the whole province.[[cite:ct-lloyd-1145]] "
        "In the same year he took the new castle at Llanrhystud by force.[[cite:pm-hywel-dwb]]",
        "But the princes of Deheubarth had long been waiting for their chance. Cadell, Maredudd and Rhys, the sons of Gruffudd "
        "ap Rhys, claimed the ancient lands of their house and took from Hywel all he held south of the Aeron. In 1151 they won "
        "most of the north as well and rebuilt Ystrad Meurig, and two years later the reconquest was complete.[[cite:ct-lloyd-1145]] "
        "By 1153 Ceredigion belonged to the house of Dinefwr.[[cite:pm-hywel-dwb]]",
        "## Cardigan won at last",
        "The castle by the Teifi still stood apart. It fell at last to the youngest of those brothers. In the great rising of "
        "1164 and 1165 the Lord Rhys took Ceredigion and Emlyn with the castles of Cardigan and Cilgerran, and held them for "
        "life.[[cite:g07-dwb-rhys]] About 1 November 1165 the castle was given up to him and razed, and its keeper, Robert fitz "
        "Stephen, went to Rhys’s prison.[[cite:b3f-lloyd-1165]]",
        "-> battle-cardigan-and-cilgerran-taken.html | Cardigan and Cilgerran taken, 1165",
        "In 1171 Rhys rebuilt Cardigan in stone and mortar, and at Christmas 1176 he held there the gathering of poets and "
        "musicians that is remembered as the first eisteddfod.[[cite:ct-brut-1171,ct-brut-1176]] It is fitting that Hywel, the "
        "poet-prince who fought for the place in 1145, was a cousin of the prince who gave it its chair. At that first eisteddfod, "
        "the chair for poetry went to the men of Gwynedd.[[cite:ct-brut-1176,pm-rhys-dwb,g04-dwb-owaingwynedd]]",
        "## Hywel’s later years",
        "Hywel stood beside his father to the end. In 1157 he was with Owain in the campaign of Basingwerk against Henry II.[[cite:pm-hywel-dwb]] "
        "Owain Gwynedd died on 28 November 1170, and the same year Hywel fell in battle, in the struggle for Gwynedd that followed "
        "his father’s death.[[cite:g04-dwb-owaingwynedd,pm-hywel-dwb]] His poems have outlived his battles, and his name is still "
        "spoken wherever the love poetry of Wales is read.[[cite:pm-hywel-dwb]]",
        "The battle of 1145 was one step on a long road. Every year of war in those decades taught the castle on the Teifi that "
        "the Welsh would keep coming back, until in 1165 it was theirs.[[cite:ct-lloyd-1145,b3f-lloyd-1165]]",
        "## More on Cardigan",
        "-> place-cardigan.html | Cardigan Castle",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> event-the-first-eisteddfod.html | The first eisteddfod, Christmas 1176",
    ],
    cy=[
        "Yn 1145 arweiniodd dau o feibion ifanc Owain Gwynedd, Hywel a Chynan, wŷr Gwynedd yn erbyn Aberteifi, y castell ar aber y "
        "Teifi a ddelid i’r Normaniaid o hyd. Dywed y Brut iddynt, wedi ‘brwydr arwdost’, ennill y fuddugoliaeth a dod adref ag ysbail "
        "anferth. Roedd yn un o lawer o ergydion a drawyd at y castell yn yr ugain mlynedd wedi Crug Mawr, tra oedd tŷ Gwynedd yn dal "
        "y tir o’i gwmpas.[[cite:ch1-brut-cardigan,ct-lloyd-1145]]",
        "## Tir Ceredig",
        "Roedd y wlad yr ymladdai’r brodyr drosti yn hen ac yn falch. Ceredigion oedd y wlad y dywedir i Geredig ap Cunedda ei cherfio "
        "iddo’i hun, ac am ryw bedwar can mlynedd, os gellir ymddiried yn yr ach frenhinol, ei ddisgynyddion a’i rheolai.[[cite:g72-lloyd-ceredigion]] "
        "Ei ffin ddeheuol oedd y Teifi, afon a ganmolodd Gerallt Gymro am yr eogiaid gorau yng Nghymru, a’r unig afon yng Nghymru neu "
        "Loegr, meddai, a oedd â llostlydan ynddi o hyd.[[cite:ct-gerald-1188]]",
        "Daeth y Normaniaid yn 1093, y flwyddyn y syrthiodd Rhys ap Tewdwr, brenin Deheubarth. Yr haf hwnnw, medd y Brut, daeth y "
        "Ffrancod i Ddyfed a Cheredigion a chadarnhau’r cestyll.[[cite:bt5-brut-1093]] Cododd yr Iarll Roger o Drefaldwyn gastell "
        "Normanaidd cyntaf y wlad ger aber y Teifi, mewn lle a elwid Din Geraint.[[cite:ct-lloyd-dingeraint]] Yn 1110 rhoddodd Harri I "
        "Geredigion i Gilbert fitz Richard o Clare, a safai ei gastell yn Aberteifi ar fryncyn bach a reolai’r Teifi yn union lle "
        "croesai’r bont i Gemais.[[cite:ct-lloyd-1110]]",
        "Pwy bynnag a ddaliai’r bryn hwnnw a ddaliai’r groesfan rhwng Ceredigion a Dyfed, a harbwr a allai ddod â gwŷr a bwyd i mewn "
        "o’r môr. Dyna pam yr oedd mor bwysig, a pham yr oedd mor anodd ei gipio.[[cite:ct-lloyd-1110,g04-dwb-cadwaladr]]",
        "## Y castell a safai ar ei ben ei hun",
        "Mae’r stori’n dechrau naw mlynedd ynghynt, yng nghodiad mawr y Cymry yn 1136. Daeth Owain a Chadwaladr, meibion Gruffudd ap "
        "Cynan, i Geredigion gyda chwe mil o wŷr traed a dwy fil a chant o farchogion mewn arfwisg, a daeth Gruffudd ap Rhys o "
        "Ddeheubarth i ymuno â hwy.[[cite:kw-brut-1135]] Cyfarfuant â’r Normaniaid yng Nghrug Mawr, ddwy filltir o Aberteifi, ac "
        "ennill buddugoliaeth nodedig. Gyrrwyd y fyddin a ffoai at y Teifi, torrodd y bont, a thagwyd yr afon gan ddynion a meirch.[[cite:bt-lloyd-crug]]",
        "Mae Lloyd yn ysgrifennu i’r tân yn y dref ysgubo ymaith eglwys y Drindod, a sefydlasai’r gwladychwyr. Dim ond y castell a "
        "safodd yn gyfan, a rhoddodd loches i gwmni bach o Normaniaid, yn eu plith weddw Richard fitz Gilbert, arglwydd Ceredigion, a "
        "laddwyd yng nghoedwigoedd Gwent y gwanwyn hwnnw.[[cite:ct-lloyd-1136,bt-lloyd-crug]] Gellid cyrraedd y castell a’i gyflenwi "
        "o’r môr, ac felly fe ddaliodd pan oedd pob cadarnle arall yn y wlad wedi syrthio.[[cite:g04-dwb-cadwaladr]]",
        "-> battle-crug-mawr.html | Brwydr Crug Mawr, 1136",
        "Yn 1137 daeth Owain a Chadwaladr i Geredigion am y trydydd tro. Gan gymryd y ffordd ddwyreiniol, dinistriasant gestyll "
        "Ystrad Meurig a Chastell Hwmffre, croesi’r Teifi a chipio Caerfyrddin, y cadarnle brenhinol a roddodd iddynt holl ddyffryn "
        "Tywi.[[cite:b3f-lloyd-1137]] Mae Lloyd yn ysgrifennu na fu saib ym mudiad y De hyd yn oed pan fu farw Gruffudd ap Rhys y "
        "flwyddyn honno.[[cite:b3f-lloyd-1137]] Dim ond Aberteifi oedd ar ôl.",
        "## Gwarchae o’r tir ac o’r môr",
        "Nid ildiodd tywysogion Gwynedd. Yn 1138 daeth Owain a Chadwaladr, gydag Anarawd a Chadell, meibion Gruffudd ap Rhys, â llynges "
        "o bymtheg o longau Daniaid i aber y Teifi, er mwyn gwarchae ar y castell o’r tir ac o’r môr ar yr un pryd.[[cite:ct-lloyd-1138]] "
        "Cynllun beiddgar ydoedd, ond ni lwyddodd. Gyrrodd y garsiwn bach yr ymosodiad yn ôl, a throdd y Daniaid, o Ddulyn yn ôl pob "
        "tebyg, at fynachlog Llandudoch ar y lan draw yn lle hynny.[[cite:ct-lloyd-1138]]",
        "Mae Lloyd yn crynhoi’r cyfan mewn llinell: ni chipiwyd y castell, mewn gwirionedd, am flynyddoedd lawer.[[cite:ct-lloyd-1138]] "
        "Roedd popeth o’i gwmpas yn Gymreig, ond arhosodd y muriau ar y bryn uwchben y bont yn nwylo’r Normaniaid.",
        "## Rhannu’r wlad",
        "Wedi ennill gweddill Ceredigion, rhannodd tŷ Gwynedd hi. Cymerodd Cadwaladr yr hanner gogleddol, o Aeron i Ddyfi, a’i reoli o "
        "gastell Aberystwyth. Aeth yr hanner deheuol, rhwng Aeron a Theifi, i fab i Owain o’r enw Hywel, a oedd bellach yn ddigon hen i "
        "ofalu amdano’i hun.[[cite:ct-lloyd-1138,ct-lloyd-1145]] Mae’r Bywgraffiadur yn dyddio rhodd Owain o dde Ceredigion i’w fab i 1139.[[cite:pm-hywel-dwb]]",
        "Mae Lloyd yn galw rhan Hywel yn swydd o berygl a oedd yn addas iawn i roi ei ddewrder ar brawf.[[cite:ct-lloyd-1138]] Safai "
        "castell Aberteifi yn ei chanol, a bob blwyddyn atgoffai ef nad oedd gwaith 1136 wedi’i orffen eto.",
        "## Hywel y tywysog-fardd",
        "Roedd Hywel ab Owain Gwynedd yn fab i Owain o Pyfog, Gwyddeles. Bu ganddo ran flaenllaw yng ngafael ei dad ar Geredigion am "
        "fwy na dwsin o flynyddoedd.[[cite:pm-hywel-dwb]]",
        "Ond fel bardd y mae Cymru’n ei gofio fwyaf. Mae’r Bywgraffiadur yn ei alw’n brif fardd telynegol ei ddydd, yn rhydd o’r "
        "cyfyngiadau a rwymai feirdd proffesiynol y llys. Canodd am gariad ac am harddwch naturiol ei Wynedd ei hun, ac mae wyth o’i "
        "gerddi ar glawr.[[cite:pm-hywel-dwb]] Milwr oedd a ganai gerddi serch, a thywysog a ganai am y wlad yr ymladdai drosti.",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd, tywysog a bardd",
        "Roedd ei frawd Cynan yn un arall o feibion niferus Owain Gwynedd.[[cite:g04-dwb-owaingwynedd]] Byddai’r ddau’n ymladd ochr yn "
        "ochr fwy nag unwaith yn y blynyddoedd hyn, yn Aberteifi yn 1145 ac ym Meirionnydd ddwy flynedd wedyn.[[cite:ch1-brut-cardigan,ch1-brut-cynfael]]",
        "## Ceidwaid y castell",
        "Pwy a ddaliai Aberteifi yn eu herbyn? Mae Lloyd yn tybio mai Robert fitz Stephen ydoedd, yn cadw’r castell i’r Clariaid.[[cite:ct-lloyd-1145]] "
        "Roedd Robert yn fab i Stephen, cwnstabl Aberteifi a arweiniodd y Normaniaid yng Nghrug Mawr, ac i Nest, merch Rhys ap Tewdwr, "
        "a dilynodd ei dad yn Aberteifi.[[cite:ct-lloyd-1136,g04-bj-1171]] Felly roedd ceidwad castell Normanaidd olaf Ceredigion ei "
        "hun yn ŵyr i frenin olaf Deheubarth gyfan.[[cite:g04-bj-1171]]",
        "Nid oedd y Clariaid wedi anghofio’r lle chwaith. Tua 1145, medd Lloyd, cadarnhaodd yr Iarll Gilbert, gyda chaniatâd yr Esgob "
        "Bernard o Dyddewi, eglwys y Drindod yn Aberteifi, a ddelid bryd hynny gan Edward yr offeiriad, i abaty Sant Pedr yng "
        "Nghaerloyw.[[cite:ct-lloyd-1145]]",
        "## Ymrysonau yn y gogledd",
        "Am rai blynyddoedd roedd tywysogion Gwynedd yn brysur â’u materion eu hunain. Yn 1143 cipiodd Hywel ran ei ewythr Cadwaladr o "
        "Geredigion a llosgi ei gastell yn Aberystwyth.[[cite:ch1-brut-abermenai]] Daeth Cadwaladr â llynges o Iwerddon i Abermenai, "
        "ond yn 1144 cymodwyd ef a’i frawd Owain, ‘fel y gweddai i frodyr’, drwy gyngor gwŷr da.[[cite:ch1-brut-abermenai,pm-hywel-dwb]]",
        "Gyda’r teulu mewn heddwch, gallai’r tywysogion ifanc droi tua’r de eto, at yr unig gastell yn eu gwlad na fu erioed yn eiddo iddynt.",
        "## Y frwydr yn Aberteifi",
        "Yn 1145 arweiniodd Hywel a Chynan eu byddin i Aberteifi. Mae Brut y Tywysogion, sy’n rhoi’r flwyddyn yn 1144, yn ei hadrodd "
        "mewn ychydig eiriau cryf:[[cite:ch1-brut-cardigan]]",
        "> Ac yna y diffeithiodd Hywel fab Owain a Chynan ei frawd Aberteifi; a gwedi bod brwydr arwdost, a chael ohonynt y fuddugoliaeth, yr ymchwelasant drachefn ag anrhaith dirfawr. | Brut y Tywysogion",
        "Mae Cymraeg y cronicl yn ei galw’n ‘brwydyr arwdost’, brwydr arw a chwerw.[[cite:ch1-brut-cardigan]] Dywed y Bywgraffiadur i’r "
        "brodyr geisio ymosod ar gastell Aberteifi ei hun.[[cite:pm-hywel-dwb]] Ar y maes, gwŷr Gwynedd a orfu.",
        "A gipiwyd y castell? Yma mae’r hen awduron yn gwahanu. Darllenodd Samuel Lewis, yn 1849, y stori fel buddugoliaeth lawn: cododd "
        "y tywysogion fyddin sylweddol, ennill buddugoliaeth nodedig ar y Normaniaid a’r Fflemingiaid, adennill y dref a’r castell, gadael "
        "garsiwn cryf, a mynd adref yn llwythog o glod ac ysbail.[[cite:ct-lewis-1136]] Roedd Lloyd yn fwy gofalus. Canfu i’r brodyr "
        "ysbeilio’r dref a dwyn llawer o ysbail, ond nad yw’r hen gofnodion yn dweud iddynt gipio’r gaer a wrthsafodd ymosodiadau’r "
        "Cymry cyhyd.[[cite:ct-lloyd-1145]]",
        "Yr hyn sy’n sicr yw’r fuddugoliaeth ar y maes, a’r ysbail a ddygwyd adref i Wynedd. Naw mlynedd wedi Crug Mawr, gallai’r Cymry "
        "orymdeithio at furiau Aberteifi o hyd a threchu ei hamddiffynwyr mewn brwydr agored.[[cite:ch1-brut-cardigan,pm-hywel-dwb]]",
        "## Y Normaniaid yn dychwelyd i Ddyfed",
        "Nid oedd Normaniaid y de-orllewin wedi gorffen. Yr un flwyddyn, medd y Brut, cipiodd Hugh de Mortimer Rys ap Hywel a’i garcharu, "
        "a daeth yr Iarll Gilbert, fab Gilbert, i Ddyfed, darostwng y wlad a chodi castell Caerfyrddin ac un arall yn nhir mab Uchdryd.[[cite:ch1-brut-cardigan]]",
        "Daeth yr ateb yn fuan, ac roedd Hywel yn rhan ohono. Yn 1145 cipiodd Cadell ap Gruffudd o Ddeheubarth gastell Dinweileir, ac yn "
        "fuan wedyn gorchfygodd ef a Hywel ab Owain gastell Caerfyrddin mewn brwydr galed.[[cite:ct-brut-1145]] Pan ddaeth y Ffrancod a’r "
        "Fflemingiaid yn sydyn i’w ennill yn ôl, anogodd Maredudd ap Gruffudd ifanc, ei geidwad, ei wŷr a’u gyrru ymaith. Yna cipiodd "
        "Cadell a’i frodyr Maredudd a Rhys Lansteffan, lle gwthiodd Maredudd yr ysgolion yn ôl nes i’r ymosodwyr gwympo i’r ffos.[[cite:ct-brut-1145]]",
        "Y Rhys hwnnw oedd y bachgen a fyddai un dydd yn dal Aberteifi’n eiddo iddo’i hun: Rhys ap Gruffudd, yr Arglwydd Rhys, a "
        "ymladdodd gyntaf dan ei frawd Cadell yn dair ar ddeg oed yn 1146.[[cite:pm-rhys-dwb]] Dywed y Bywgraffiadur i Hywel ymuno â "
        "Chadell yn 1146 yn erbyn Normaniaid Gorllewin Cymru, ac iddynt gyda’i gilydd gipio Caerfyrddin, Llansteffan a Chas-wis.[[cite:pm-hywel-dwb]]",
        "## Castell Cynfael",
        "Yn 1147 marchogodd Hywel a Chynan gyda’i gilydd eto, y tro hwn yn y gogledd. Daethant i Feirionnydd yn erbyn eu hewythr "
        "Cadwaladr, galw allan wŷr y wlad a giliasai i noddfa’r eglwysi, a pharchu noddfa’r eglwysi wrth wneud hynny.[[cite:ch1-brut-cynfael]] "
        "Yna troesant yn erbyn castell Cadwaladr yng Nghynfael.",
        "Ei geidwad oedd Morfran, abad y Tŷ Gwyn, na fynnai dalu gwrogaeth iddynt er bygythion nac er rhoddion, ‘kanys gwell oed gantaw "
        "y uarw yn aduwyn no dwyn y vuched yn dwyllodrus’. Ymosododd y brodyr yn ffyrnig ar y castell a’i ennill drwy drais, a phrin y "
        "dihangodd ei amddiffynwyr gyda chymorth eu cyfeillion.[[cite:ch1-brut-cynfael]]",
        "## Arglwydd Ceredigion gyfan",
        "Am ychydig daliai Hywel y wlad gyfan. Yn 1149 rhoddodd Cadwaladr ei ran o Geredigion a’i gastell newydd yn Llanrhystud i’w fab "
        "Cadfan, ac yn 1150 cipiodd Hywel hwy, fel ei fod bellach yn arglwydd y dalaith gyfan.[[cite:ct-lloyd-1145]] Yr un flwyddyn "
        "cymerodd y castell newydd yn Llanrhystud drwy rym.[[cite:pm-hywel-dwb]]",
        "Ond bu tywysogion Deheubarth yn disgwyl eu cyfle ers tro. Hawliodd Cadell, Maredudd a Rhys, meibion Gruffudd ap Rhys, hen "
        "diroedd eu tŷ a chymryd oddi ar Hywel y cyfan a ddaliai i’r de o Aeron. Yn 1151 enillasant y rhan fwyaf o’r gogledd hefyd ac "
        "ailgodi Ystrad Meurig, a dwy flynedd wedyn roedd yr adennill yn gyflawn.[[cite:ct-lloyd-1145]] Erbyn 1153 roedd Ceredigion yn "
        "eiddo i dŷ Dinefwr.[[cite:pm-hywel-dwb]]",
        "## Ennill Aberteifi o’r diwedd",
        "Safai’r castell ar lan y Teifi ar wahân o hyd. Syrthiodd o’r diwedd i’r ieuengaf o’r brodyr hynny. Yng nghodiad mawr 1164 a "
        "1165 cymerodd yr Arglwydd Rhys Geredigion ac Emlyn gyda chestyll Aberteifi a Chilgerran, a’u dal am ei oes.[[cite:g07-dwb-rhys]] "
        "Tua 1 Tachwedd 1165 ildiwyd y castell iddo a’i chwalu, ac aeth ei geidwad, Robert fitz Stephen, i garchar Rhys.[[cite:b3f-lloyd-1165]]",
        "-> battle-cardigan-and-cilgerran-taken.html | Cipio Aberteifi a Chilgerran, 1165",
        "Yn 1171 ailgododd Rhys Aberteifi mewn carreg a morter, ac adeg Nadolig 1176 cynhaliodd yno’r cynulliad o feirdd a cherddorion a "
        "gofir fel yr eisteddfod gyntaf.[[cite:ct-brut-1171,ct-brut-1176]] Mae’n addas mai cefnder i’r tywysog a roddodd ei gadair i’r "
        "lle oedd Hywel, y tywysog-fardd a ymladdodd drosto yn 1145. Yn yr eisteddfod gyntaf honno, gwŷr Gwynedd a enillodd gadair y "
        "farddoniaeth.[[cite:ct-brut-1176,pm-rhys-dwb,g04-dwb-owaingwynedd]]",
        "## Blynyddoedd olaf Hywel",
        "Safodd Hywel wrth ochr ei dad hyd y diwedd. Yn 1157 roedd gydag Owain yn ymgyrch Dinas Basing yn erbyn Harri II.[[cite:pm-hywel-dwb]] "
        "Bu farw Owain Gwynedd ar 28 Tachwedd 1170, a’r un flwyddyn syrthiodd Hywel mewn brwydr, yn yr ymgiprys am Wynedd a ddilynodd "
        "farw ei dad.[[cite:g04-dwb-owaingwynedd,pm-hywel-dwb]] Mae ei gerddi wedi goroesi ei frwydrau, a chlywir ei enw o hyd lle "
        "bynnag y darllenir canu serch Cymru.[[cite:pm-hywel-dwb]]",
        "Un cam ar ffordd hir oedd brwydr 1145. Dysgodd pob blwyddyn o ryfel yn y degawdau hynny i’r castell ar lan y Teifi y byddai’r "
        "Cymry’n dal i ddod yn ôl, nes iddo, yn 1165, ddod yn eiddo iddynt.[[cite:ct-lloyd-1145,b3f-lloyd-1165]]",
        "## Rhagor am Aberteifi",
        "-> place-cardigan.html | Castell Aberteifi",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> event-the-first-eisteddfod.html | Yr eisteddfod gyntaf, Nadolig 1176",
    ],
)


LONG["cardigan1165"] = dict(
    people=["yr-arglwydd-rhys", "owain-gwynedd"],
    refs=REFS + [GERALD, TURVEY],
    en=[
        "In the autumn of 1165, in the same months as Henry II’s great army was turned back on the Berwyn, the Lord Rhys broke the "
        "walls of Cardigan and took its castle, the last stronghold of the Clares in Ceredigion. Soon afterwards he took Cilgerran, "
        "high above the gorge of the Teifi, and the whole of Ceredigion was his. He held it for the rest of his life.[[cite:b3f-brut-1165,b3f-lloyd-1165,g07-dwb-rhys]]",
        "## A son of Crug Mawr",
        "Rhys ap Gruffudd was born to fight for this land. He was the younger son of Gruffudd ap Rhys ap Tewdwr, prince of "
        "Deheubarth, and of Gwenllian, daughter of Gruffudd ap Cynan of Gwynedd.[[cite:pm-rhys-dwb]] His father had fought beside "
        "the princes of Gwynedd at Crug Mawr in 1136, the great victory two miles from Cardigan, and Gerald of Wales gave the "
        "glory of that day to Gruffudd’s ‘furious onset’.[[cite:ct-gerald-crugmawr,bt-lloyd-crug]]",
        "Rhys was only four when his father died, and the lead passed to his half-brothers Anarawd and Cadell. At thirteen he was "
        "already fighting, with his brother Maredudd under Cadell, in 1146.[[cite:pm-rhys-dwb]] In the next ten years the brothers "
        "rebuilt the old kingdom of Deheubarth. They drove the Clares from Ceredigion and the Cliffords from Cantref Bychan, and "
        "when Maredudd died in 1155 Rhys became sole ruler of the whole south.[[cite:pm-rhys-dwb]]",
        "## Winning back Ceredigion",
        "The brothers began with the land and left the castle for later. In 1150, when Hywel ab Owain Gwynedd had made himself "
        "lord of the whole province, Cadell, Maredudd and Rhys, ‘vindicating the ancient territorial rights of their house’, took "
        "from him everything south of the Aeron.[[cite:ct-lloyd-1145]] In 1151 they won most of the north and rebuilt the castle "
        "of Ystrad Meurig, and two years later the reconquest was complete.[[cite:ct-lloyd-1145]]",
        "So by 1153 the old kingdom of Ceredigion was ruled again by the house of Dinefwr, the line of Rhys ap Tewdwr. Only the "
        "castle at the mouth of the Teifi was missing.[[cite:ct-lloyd-1145,pm-hywel-dwb]]",
        "## The castle that held out",
        "Ceredigion had been won back from the house of Gwynedd by 1153, but one castle in it had never been Welsh. Cardigan, at "
        "the mouth of the Teifi, had held out against the victors of Crug Mawr in 1136, against a Danish fleet in 1138, and against "
        "Hywel and Cynan in 1145.[[cite:ct-lloyd-1136,ct-lloyd-1138,ct-lloyd-1145]] It could be supplied by sea, and its keeper "
        "Robert fitz Stephen held it for the Clares.[[cite:g04-dwb-cadwaladr,ct-lloyd-1145]]",
        "-> battle-hywel-and-cynan-at-cardigan.html | Hywel and Cynan at Cardigan, 1145",
        "## 1158: ‘the lord Rhys’",
        "In 1158 Henry II forced Rhys to submit. He lost Ceredigion and much of Ystrad Tywi, and from that time the chronicles call "
        "him not king but ‘the lord Rhys’, the name by which Wales has known him ever since.[[cite:g07-dwb-rhys]] The Clares "
        "came back into Ceredigion under Earl Roger of Hertford, and Rhys was left with a small part of his father’s lands.[[cite:g07-dwb-rhys,b3f-lloyd-1165]]",
        "He did not wait long. On 1 July 1163 he did homage to the king at Woodstock, with the other princes of Wales, but Lloyd "
        "writes that the peace did not last.[[cite:b3f-lloyd-1165]] The Brut says that Rhys soon saw that the king ‘fulfilled "
        "nothing of what he had promised’.[[cite:b3f-brut-1165]]",
        "## Einion ab Anarawd",
        "The spark was a killing. Rhys’s young nephew Einion ab Anarawd, whom Lloyd calls ‘gallant’, was murdered in his sleep by "
        "one of his own men, and the killer was sheltered by Earl Roger of Clare.[[cite:b3f-lloyd-1165]] For Rhys this was both a "
        "wrong to his family and a sign of what the earl meant to do in Ceredigion.",
        "So in 1164, the Brut says, Rhys ‘manfully entered the territory of Roger, earl of Clare, the man on whose account his "
        "nephew Einon, son of Anarawd, had been slain’.[[cite:b3f-brut-1165]] He destroyed the castles of Aber Rheidol and of "
        "Mabwynion, ‘and reconquered a second time the whole of Ceredigion’. Lloyd adds that little else but the town and castle "
        "of Cardigan remained in English hands.[[cite:b3f-brut-1165,b3f-lloyd-1165]]",
        "## The year of Corwen",
        "Henry answered with the greatest army yet brought against Wales. It met a Wales united as never before. Lloyd writes that "
        "the Welsh drew together ‘in a close union and confederacy of which earlier Welsh history can scarcely show an example’, "
        "with Owain Gwynedd as their leader.[[cite:b3f-lloyd-1165]]",
        "The Brut names them all. Against the king came Owain Gwynedd and Cadwaladr with all Gwynedd, the lord Rhys with all South "
        "Wales, and the princes of Powys and of the land between Wye and Severn, ‘and together, united and undaunted, they came "
        "into Edeyrnion, and encamped at Corwen’.[[cite:b3f-brut-1165]]",
        "The king never reached them. A few chosen Welshmen fought his men in the woods of the Ceiriog valley, and on the bare "
        "moors of the Berwyn the storm and rain came down and his food ran out. He went back to England, and Lloyd judges that "
        "from then on he gave up the idea of conquering Wales. For Owain Gwynedd ‘it was the crowning moment of his career’.[[cite:b3f-brut-1165,b3f-lloyd-1165]]",
        "-> event-henry-ii-turned-back.html | Henry II turned back, 1165",
        "## Cardigan falls",
        "Rhys turned at once to finish what he had begun. The castle of Cardigan was still held for Earl Roger by Robert fitz "
        "Stephen.[[cite:b3f-lloyd-1165]] About 1 November 1165, Lloyd writes, it was given up to Rhys by a Welsh cleric named "
        "Rhygyfarch, and razed to the ground. Lloyd thinks from his name that Rhygyfarch may have come of the famous family of "
        "Bishop Sulien of Llanbadarn.[[cite:b3f-lloyd-1165]] The castle’s own historians tell that Rhys took it with scaling "
        "ladders.[[cite:ct-cc-timeline]]",
        "The chronicler set it down with pride:",
        "> The same year, the lord Rhys attacked the walls of Aberteivi and its castle, which he broke down and burned, and carried off a vast booty and he seized the castle of Cilgerran, and took Robert, son of Stephen, and imprisoned him. | Brut y Tywysogion, the year 1164 (for 1165)",
        "The garrison were allowed to leave with half their goods.[[cite:b3f-lloyd-1165]] After seventy years of Norman rule the "
        "castle on the Teifi was Welsh at last, and Lloyd counts it the final end of the power of the Clares in Ceredigion.[[cite:b3f-lloyd-1165]]",
        "## Robert fitz Stephen",
        "The captive keeper was a kinsman. Robert was the son of Stephen, constable of Cardigan, and of Nest, the daughter of Rhys "
        "ap Tewdwr, so he and Rhys were cousins.[[cite:g04-bj-1171,ct-lloyd-1136]] Robert was kept in Rhys’s prison for more "
        "than three years.[[cite:b3f-lloyd-1165]]",
        "In 1168, the Brut says, ‘Robert, son of Stephen, was released from the prison of the lord Rhys, his friend’, and Diarmait "
        "son of Murchad took him to Ireland, where they landed and won a castle.[[cite:g07-brut-1168]] So the keeper of Cardigan "
        "went on from Rhys’s prison to become one of the first Normans in Ireland, and Henry II would follow him there in 1171.[[cite:g07-brut-1168,g04-bj-1171]]",
        "## Cilgerran",
        "After Cardigan came Cilgerran, a few miles up the Teifi. Its castle had probably been raised first as a ringwork by Gerald "
        "of Windsor in 1108, on a rock above the deep gorge of the Teifi and the Plysog stream.[[cite:g04-cadw-cilgerran]] Rhys "
        "took it, and with it the way into Emlyn.[[cite:b3f-brut-1165,g07-dwb-rhys]]",
        "In 1166 the Normans of Pembroke and the Flemings came to win it back. ‘After many of their men had been killed, they "
        "returned home empty handed’, the Brut says, and the second time they fought ‘in vain, without getting the castle’.[[cite:b3f-brut-1166]] "
        "Lloyd adds that every attempt that year to drive Rhys from the lower Teifi failed.[[cite:b3f-lloyd-1165]]",
        "-> battle-cilgerran-held-twice.html | Cilgerran held twice, 1166",
        "## The year after",
        "The year 1166 was a year of victories for the Welsh. Henry sailed from Southampton in March and was away from England "
        "for fully four years, and the princes made the most of it.[[cite:b3f-lloyd-1165]] In the north Owain Gwynedd took "
        "Basingwerk and scattered the troops sent to rebuild it, while in the south Rhys held the lower Teifi against every "
        "attempt to move him.[[cite:b3f-lloyd-1165]]",
        "In 1167 Rhys came north to help Owain and Cadwaladr, and for three months they besieged the king’s castle of Rhuddlan "
        "until it fell.[[cite:b3f-lloyd-1165]] The prince who had won Cardigan was now fighting for Wales from one end of the "
        "country to the other.",
        "## Lord of Ceredigion",
        "Lloyd sums up the result. Rhys now held Ceredigion, Ystrad Tywi and a large part of Dyfed, and he would hold them for the "
        "rest of his life.[[cite:b3f-lloyd-1165,g07-dwb-rhys]] In the same year, the Brut records, a convent of monks came for the "
        "first time to Strata Florida.[[cite:b3f-brut-1165]]",
        "That abbey had been founded on 1 June 1164 on land given by none other than Robert fitz Stephen. After 1165 Rhys greatly "
        "enlarged its lands, opening the hills of Pumlumon to its flocks, and a great church began to rise beside the Teifi. Welsh "
        "princes came to regard it as wholly their own.[[cite:t3e-lloyd-strataflorida]]",
        "## The peace of 1171",
        "Six years later the king himself came to terms. In 1171, on his way to Ireland, Henry II met Rhys at Pembroke and gave him "
        "Ceredigion, Ystrad Tywi, Ystlwyf and Efelffre. Rhys rode from the castle of Aberteifi to meet him, and had the horses he "
        "had promised the king gathered at Aberteifi.[[cite:g04-bj-1171,ct-brut-1171]]",
        "Rhys gathered eighty-six of the promised horses, and Lewis tells of the long cavalcade led from Cardigan to Pembroke.[[cite:g04-bj-1171,ct-lewis-1171]] "
        "The king took only thirty-six, ‘not from want of them’, the Brut says, ‘but to express his thanks to Rhys’, and he set "
        "free Rhys’s son Hywel, who had long been a hostage in England.[[cite:g04-bj-1171]]",
        "The next year Henry made Rhys justice over the whole of South Wales.[[cite:g04-bj-1171]] For the rest of his life, Lloyd "
        "writes, Rhys held a position of unquestioned supremacy in the south.[[cite:ct-lloyd-1171]]",
        "## A castle of stone",
        "Rhys did not leave Cardigan in ruins. ‘In that summer’, the Brut says of 1171, ‘the lord Rhys built the castle of "
        "Aberteivi, with stone and mortar, which he had previously demolished, when he took it from the earl of Clare’.[[cite:ct-brut-1171]] "
        "Lloyd writes that he meant Aberteifi to be the chief stronghold of his lands, and that the new castle rose on the ruins "
        "of Robert fitz Stephen’s fortress, ‘a visible emblem of the power of a prince’.[[cite:ct-lloyd-1171]]",
        "There, at Christmas 1176, Rhys held the gathering of poets and musicians, with two chairs for the victors, that is "
        "remembered as the first eisteddfod on record. It had been proclaimed a year before across Wales, England, Scotland and "
        "Ireland.[[cite:ct-brut-1176,ct-lloyd-1176]]",
        "-> event-the-first-eisteddfod.html | The first eisteddfod, Christmas 1176",
        "The broken walls of 1165 had become the seat of the first Welshman of his time. In Lloyd’s words, the eisteddfod honoured "
        "‘the prince whose gifts of leadership had made him the first Welshman of his time’.[[cite:ct-lloyd-1176]]",
        "## The prince at home",
        "Cardigan stayed at the heart of Rhys’s rule. In 1188 he entertained Archbishop Baldwin and Gerald of Wales there, and "
        "stood with his sons Maelgwn and Gruffudd by the bridge while the archbishop preached the Crusade on the Pembrokeshire "
        "bank.[[cite:ct-gerald-1188,ct-lloyd-1188]] Gerald tells how Rhys’s fool, John Spang, teased his master that if Gerald "
        "had preached in Welsh, not one of Rhys’s men would have been left at home.[[cite:ct-gerald-spang]] Then Rhys rode with "
        "his guests from the castle of Aberteifi through the whole of Ceredigion to the Dyfi.[[cite:ct-gerald-1188]]",
        "Rhys died on 28 April 1197. The chronicler mourned him as ‘the head and shield and strength of the South and of all Wales, "
        "and the hope and defence of all the tribes of the Britons’, and the verses on his tomb say that Wales, now widowed, "
        "grieves.[[cite:g07-brut-1197]] Lloyd calls him the greatest of the princes of Deheubarth.[[cite:ct-lloyd-sons]]",
        "## The key of all Wales",
        "The castle Rhys won in 1165 was soon given a famous name. After his death his sons were rivals for his lands, and in 1199 "
        "Maelgwn gave up Cardigan to King John in return for a charter to the four cantrefs of Ceredigion and Emlyn.[[cite:ct-lloyd-1199]] "
        "The chronicler called it, in his grief, ‘Aber Teiui allwed holl Gymry’, Cardigan, the key of all Wales.[[cite:ct-brut-1200]] "
        "Sixteen years later Llywelyn ab Iorwerth and the princes of Wales won the key back, on 26 December 1215.[[cite:b3g-lloyd-1215]]",
        "-> battle-llywelyns-march-on-the-south.html | Llywelyn’s march on the south, 1215",
        "## What stands today",
        "Little of Rhys’s own castle can be seen now. The walls that stand above the Teifi are mostly from a rebuilding of about "
        "1244 to 1254, after the castle had passed to the crown.[[cite:g02-cadw-cardigancastle]] But the castle’s own historians "
        "believe that the Lord Rhys’s hall lies deep beneath the lawn inside the walls, and in the garden stands a figure of Rhys "
        "with sword and spear, carved from the stump of an old oak.[[cite:ct-cc-explore]]",
        "## More on Cardigan",
        "-> place-cardigan.html | Cardigan Castle",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> event-the-lord-rhys.html | The age of the Lord Rhys",
        "-> battle-the-lord-rhys-takes-the-castles.html | The Lord Rhys takes the castles",
    ],
    cy=[
        "Yn hydref 1165, yn yr un misoedd ag y trowyd byddin fawr Harri II yn ôl ar y Berwyn, torrodd yr Arglwydd Rhys furiau "
        "Aberteifi a chipio’i chastell, cadarnle olaf y Clariaid yng Ngheredigion. Yn fuan wedyn cipiodd Gilgerran, yn uchel uwchben "
        "ceunant y Teifi, a daeth Ceredigion gyfan yn eiddo iddo. Fe’i daliodd am weddill ei oes.[[cite:b3f-brut-1165,b3f-lloyd-1165,g07-dwb-rhys]]",
        "## Mab Crug Mawr",
        "Ganed Rhys ap Gruffudd i ymladd dros y wlad hon. Roedd yn fab ieuengaf Gruffudd ap Rhys ap Tewdwr, tywysog Deheubarth, a "
        "Gwenllian, merch Gruffudd ap Cynan o Wynedd.[[cite:pm-rhys-dwb]] Ymladdasai ei dad ochr yn ochr â thywysogion Gwynedd yng "
        "Nghrug Mawr yn 1136, y fuddugoliaeth fawr ddwy filltir o Aberteifi, a rhoddodd Gerallt Gymro ogoniant y dydd hwnnw i "
        "ruthr ffyrnig Gruffudd.[[cite:ct-gerald-crugmawr,bt-lloyd-crug]]",
        "Dim ond pedair oed oedd Rhys pan fu farw ei dad, ac aeth yr arweiniad i’w hanner brodyr Anarawd a Chadell. Yn dair ar ddeg "
        "roedd eisoes yn ymladd, gyda’i frawd Maredudd dan Gadell, yn 1146.[[cite:pm-rhys-dwb]] Yn y deng mlynedd nesaf ailadeiladodd "
        "y brodyr hen deyrnas Deheubarth. Gyrasant y Clariaid o Geredigion a’r Cliffordiaid o Gantref Bychan, a phan fu farw Maredudd "
        "yn 1155 daeth Rhys yn unig reolwr y de cyfan.[[cite:pm-rhys-dwb]]",
        "## Adennill Ceredigion",
        "Dechreuodd y brodyr â’r tir a gadael y castell tan wedyn. Yn 1150, pan oedd Hywel ab Owain Gwynedd wedi’i wneud ei hun yn "
        "arglwydd y dalaith gyfan, cymerodd Cadell, Maredudd a Rhys, gan hawlio hen dir eu tŷ, y cyfan i’r de o Aeron oddi arno.[[cite:ct-lloyd-1145]] "
        "Yn 1151 enillasant y rhan fwyaf o’r gogledd ac ailgodi castell Ystrad Meurig, a dwy flynedd wedyn roedd yr adennill yn gyflawn.[[cite:ct-lloyd-1145]]",
        "Felly erbyn 1153 roedd hen deyrnas Ceredigion dan reolaeth tŷ Dinefwr eto, llinach Rhys ap Tewdwr. Dim ond y castell ar aber "
        "y Teifi oedd ar goll.[[cite:ct-lloyd-1145,pm-hywel-dwb]]",
        "## Y castell a ddaliodd",
        "Roedd Ceredigion wedi’i hadennill oddi ar dŷ Gwynedd erbyn 1153, ond roedd un castell ynddi na fu erioed yn Gymreig. Daliasai "
        "Aberteifi, ar aber y Teifi, yn erbyn buddugwyr Crug Mawr yn 1136, yn erbyn llynges o Ddaniaid yn 1138, ac yn erbyn Hywel a "
        "Chynan yn 1145.[[cite:ct-lloyd-1136,ct-lloyd-1138,ct-lloyd-1145]] Gellid ei gyflenwi o’r môr, a daliai ei geidwad Robert fitz "
        "Stephen ef i’r Clariaid.[[cite:g04-dwb-cadwaladr,ct-lloyd-1145]]",
        "-> battle-hywel-and-cynan-at-cardigan.html | Hywel a Chynan yn Aberteifi, 1145",
        "## 1158: ‘yr Arglwydd Rhys’",
        "Yn 1158 gorfododd Harri II Rhys i ymostwng. Collodd Geredigion a llawer o Ystrad Tywi, ac o’r amser hwnnw mae’r croniclau’n "
        "ei alw nid yn frenin ond yn ‘yr Arglwydd Rhys’, yr enw yr adwaenodd Cymru ef wrtho byth oddi ar hynny.[[cite:g07-dwb-rhys]] "
        "Daeth y Clariaid yn ôl i Geredigion dan yr Iarll Roger o Hertford, a gadawyd Rhys â rhan fach o diroedd ei dad.[[cite:g07-dwb-rhys,b3f-lloyd-1165]]",
        "Nid arhosodd yn hir. Ar 1 Gorffennaf 1163 talodd wrogaeth i’r brenin yn Woodstock, gyda thywysogion eraill Cymru, ond mae "
        "Lloyd yn ysgrifennu na pharhaodd yr heddwch.[[cite:b3f-lloyd-1165]] Dywed y Brut i Rhys weld yn fuan na chyflawnodd y brenin "
        "ddim o’r hyn a addawsai.[[cite:b3f-brut-1165]]",
        "## Einion ab Anarawd",
        "Llofruddiaeth oedd y wreichionen. Llofruddiwyd nai ifanc Rhys, Einion ab Anarawd, a eilw Lloyd yn ‘ddewr’, yn ei gwsg gan un "
        "o’i wŷr ei hun, a chysgodwyd y llofrudd gan yr Iarll Roger o Clare.[[cite:b3f-lloyd-1165]] I Rhys roedd hyn yn gam i’w deulu "
        "ac yn arwydd o’r hyn a fwriadai’r iarll yng Ngheredigion.",
        "Felly yn 1164, medd y Brut, aeth Rhys yn wrol i diriogaeth Roger, iarll Clare, y gŵr y lladdwyd Einion fab Anarawd, ei nai, o’i "
        "achos.[[cite:b3f-brut-1165]] Dinistriodd gestyll Aber Rheidol a Mabwynion, ac adennill Ceredigion gyfan yr eildro. Ychwanega "
        "Lloyd mai prin dim ond tref a chastell Aberteifi a arhosodd yn nwylo’r Saeson.[[cite:b3f-brut-1165,b3f-lloyd-1165]]",
        "## Blwyddyn Corwen",
        "Atebodd Harri â’r fyddin fwyaf a ddygwyd erioed yn erbyn Cymru. Cyfarfu â Chymru unedig fel na bu erioed o’r blaen. Mae Lloyd "
        "yn ysgrifennu i’r Cymry ddod ynghyd mewn undeb a chynghrair clòs na all hanes cynharach Cymru prin ddangos ei fath, ac Owain "
        "Gwynedd yn arweinydd iddynt.[[cite:b3f-lloyd-1165]]",
        "Mae’r Brut yn eu henwi i gyd. Yn erbyn y brenin daeth Owain Gwynedd a Chadwaladr â holl Wynedd, yr Arglwydd Rhys â holl Ddeheudir "
        "Cymru, a thywysogion Powys a’r wlad rhwng Gwy a Hafren, ac yn unol ac yn ddi-ofn daethant i Edeirnion a gwersyllu yng Nghorwen.[[cite:b3f-brut-1165]]",
        "Ni chyrhaeddodd y brenin hwy erioed. Ymladdodd ychydig o Gymry dethol â’i wŷr yng nghoedwigoedd dyffryn Ceiriog, ac ar "
        "rostiroedd moel y Berwyn daeth y storm a’r glaw a phallodd ei fwyd. Aeth yn ôl i Loegr, a barn Lloyd yw iddo, o hynny ymlaen, "
        "roi’r gorau i’r syniad o goncro Cymru. I Owain Gwynedd dyma uchafbwynt ei yrfa.[[cite:b3f-brut-1165,b3f-lloyd-1165]]",
        "-> event-henry-ii-turned-back.html | Troi Harri II yn ôl, 1165",
        "## Aberteifi’n syrthio",
        "Trodd Rhys ar unwaith i orffen yr hyn a ddechreuasai. Roedd castell Aberteifi’n cael ei ddal i’r Iarll Roger gan Robert fitz "
        "Stephen o hyd.[[cite:b3f-lloyd-1165]] Tua 1 Tachwedd 1165, medd Lloyd, ildiwyd ef i Rhys gan glerigwr o Gymro o’r enw "
        "Rhygyfarch, a’i chwalu i’r llawr. Tybia Lloyd o’i enw y gallai Rhygyfarch fod o deulu enwog yr Esgob Sulien o Lanbadarn.[[cite:b3f-lloyd-1165]] "
        "Dywed haneswyr y castell ei hun i Rhys ei gipio ag ysgolion.[[cite:ct-cc-timeline]]",
        "Cofnododd y croniclwr y peth yn falch:",
        "> Yr un flwyddyn yr ymosododd yr Arglwydd Rhys ar furiau Aberteifi a’i chastell, a’u torri a’u llosgi, a dwyn ysbail dirfawr, a chipiodd gastell Cilgerran, a dal Robert fab Stephen a’i garcharu. | Brut y Tywysogion, y flwyddyn 1164 (am 1165)",
        "Caniatawyd i’r garsiwn adael gyda hanner eu heiddo.[[cite:b3f-lloyd-1165]] Wedi saith deg mlynedd o reolaeth Normanaidd roedd "
        "y castell ar lan y Teifi yn Gymreig o’r diwedd, ac mae Lloyd yn ei gyfrif yn ddiwedd terfynol ar rym y Clariaid yng Ngheredigion.[[cite:b3f-lloyd-1165]]",
        "## Robert fitz Stephen",
        "Perthynas oedd y ceidwad a ddaliwyd. Roedd Robert yn fab i Stephen, cwnstabl Aberteifi, ac i Nest, merch Rhys ap Tewdwr, felly "
        "roedd ef a Rhys yn gefndryd.[[cite:g04-bj-1171,ct-lloyd-1136]] Cadwyd Robert yng ngharchar Rhys am fwy na thair blynedd.[[cite:b3f-lloyd-1165]]",
        "Yn 1168, medd y Brut, rhyddhawyd Robert fab Stephen o garchar yr Arglwydd Rhys, ei gyfaill, ac aeth Diarmait fab Murchad ag ef "
        "i Iwerddon, lle glaniasant ac ennill castell.[[cite:g07-brut-1168]] Felly aeth ceidwad Aberteifi o garchar Rhys i fod yn un o’r "
        "Normaniaid cyntaf yn Iwerddon, a byddai Harri II yn ei ddilyn yno yn 1171.[[cite:g07-brut-1168,g04-bj-1171]]",
        "## Cilgerran",
        "Wedi Aberteifi daeth Cilgerran, ychydig filltiroedd i fyny’r Teifi. Mae’n debyg i’w gastell gael ei godi gyntaf yn amddiffynfa "
        "gylch gan Gerallt o Windsor yn 1108, ar graig uwchben ceunant dwfn y Teifi a nant Plysog.[[cite:g04-cadw-cilgerran]] Cipiodd "
        "Rhys ef, a chydag ef y ffordd i Emlyn.[[cite:b3f-brut-1165,g07-dwb-rhys]]",
        "Yn 1166 daeth Normaniaid Penfro a’r Fflemingiaid i’w ennill yn ôl. Wedi lladd llawer o’u gwŷr, dychwelasant adref yn waglaw, "
        "medd y Brut, a’r ail dro ymladdasant yn ofer heb gael y castell.[[cite:b3f-brut-1166]] Ychwanega Lloyd i bob ymgais y flwyddyn "
        "honno i yrru Rhys o waelod y Teifi fethu.[[cite:b3f-lloyd-1165]]",
        "-> battle-cilgerran-held-twice.html | Dal Cilgerran ddwywaith, 1166",
        "## Y flwyddyn wedyn",
        "Blwyddyn o fuddugoliaethau i’r Cymry oedd 1166. Hwyliodd Harri o Southampton ym Mawrth a bu oddi cartref o Loegr am bedair "
        "blynedd gyfan, a gwnaeth y tywysogion y gorau o hynny.[[cite:b3f-lloyd-1165]] Yn y gogledd cipiodd Owain Gwynedd Ddinas Basing "
        "a gwasgaru’r milwyr a anfonwyd i’w ailgodi, tra daliai Rhys waelod y Teifi yn y de yn erbyn pob ymgais i’w symud.[[cite:b3f-lloyd-1165]]",
        "Yn 1167 daeth Rhys i’r gogledd i helpu Owain a Chadwaladr, ac am dri mis buont yn gwarchae ar gastell y brenin yn Rhuddlan nes "
        "iddo syrthio.[[cite:b3f-lloyd-1165]] Roedd y tywysog a enillodd Aberteifi bellach yn ymladd dros Gymru o un pen i’r wlad i’r llall.",
        "## Arglwydd Ceredigion",
        "Mae Lloyd yn crynhoi’r canlyniad. Daliai Rhys bellach Geredigion, Ystrad Tywi a rhan fawr o Ddyfed, a byddai’n eu dal am weddill "
        "ei oes.[[cite:b3f-lloyd-1165,g07-dwb-rhys]] Yr un flwyddyn, cofnoda’r Brut, daeth cwfaint o fynaich am y tro cyntaf i Ystrad Fflur.[[cite:b3f-brut-1165]]",
        "Sefydlwyd yr abaty hwnnw ar 1 Mehefin 1164 ar dir a roddwyd gan neb llai na Robert fitz Stephen. Wedi 1165 helaethodd Rhys ei "
        "diroedd yn fawr, gan agor bryniau Pumlumon i’w ddiadellau, a dechreuodd eglwys fawr godi ar lan y Teifi. Daeth tywysogion Cymru "
        "i’w ystyried yn eiddo llwyr iddynt hwy.[[cite:t3e-lloyd-strataflorida]]",
        "## Heddwch 1171",
        "Chwe blynedd yn ddiweddarach daeth y brenin ei hun i gytundeb. Yn 1171, ar ei ffordd i Iwerddon, cyfarfu Harri II â Rhys ym "
        "Mhenfro a rhoi iddo Geredigion, Ystrad Tywi, Ystlwyf ac Efelffre. Marchogodd Rhys o gastell Aberteifi i’w gyfarfod, a chasglwyd "
        "y meirch a addawsai i’r brenin yn Aberteifi.[[cite:g04-bj-1171,ct-brut-1171]]",
        "Casglodd Rhys chwe cheffyl a phedwar ugain o’r meirch a addawyd, ac mae Lewis yn sôn am yr osgordd hir a arweiniwyd o Aberteifi i Benfro.[[cite:g04-bj-1171,ct-lewis-1171]] "
        "Cymerodd y brenin dri deg a chwech yn unig, nid o’u heisiau, medd y Brut, ond i ddangos ei ddiolch i Rhys, a rhyddhaodd "
        "Hywel fab Rhys, a fu’n wystl yn Lloegr ers tro.[[cite:g04-bj-1171]]",
        "Y flwyddyn wedyn gwnaeth Harri Rhys yn ustus dros Ddeheudir Cymru gyfan.[[cite:g04-bj-1171]] Am weddill ei oes, medd Lloyd, "
        "daliai Rhys oruchafiaeth ddiamheuol yn y de.[[cite:ct-lloyd-1171]]",
        "## Castell o garreg",
        "Ni adawodd Rhys Aberteifi’n adfail. ‘Yn yr haf hwnnw’, medd y Brut am 1171, ‘y cododd yr Arglwydd Rhys gastell Aberteifi â "
        "charreg a morter, a ddinistriasai o’r blaen, pan gymerodd ef oddi ar iarll Clare’.[[cite:ct-brut-1171]] Mae Lloyd yn ysgrifennu "
        "ei fod am wneud Aberteifi’n brif gadarnle ei diroedd, ac i’r castell newydd godi ar adfeilion caer Robert fitz Stephen, yn "
        "arwydd gweladwy o rym tywysog.[[cite:ct-lloyd-1171]]",
        "Yno, adeg Nadolig 1176, cynhaliodd Rhys y cynulliad o feirdd a cherddorion, gyda dwy gadair i’r buddugwyr, a gofir fel yr "
        "eisteddfod gyntaf ar glawr. Fe’i cyhoeddwyd flwyddyn ynghynt drwy Gymru, Lloegr, yr Alban ac Iwerddon.[[cite:ct-brut-1176,ct-lloyd-1176]]",
        "-> event-the-first-eisteddfod.html | Yr eisteddfod gyntaf, Nadolig 1176",
        "Roedd muriau drylliedig 1165 wedi troi’n llys Cymro cyntaf ei oes. Yng ngeiriau Lloyd, anrhydeddodd yr eisteddfod y tywysog a "
        "oedd, drwy ei ddawn i arwain, yn Gymro cyntaf ei oes.[[cite:ct-lloyd-1176]]",
        "## Y tywysog gartref",
        "Arhosodd Aberteifi wrth galon teyrnasiad Rhys. Yn 1188 croesawodd yr Archesgob Baldwin a Gerallt Gymro yno, a safodd gyda’i "
        "feibion Maelgwn a Gruffudd ger y bont tra pregethai’r archesgob y Groesgad ar lan Sir Benfro.[[cite:ct-gerald-1188,ct-lloyd-1188]] "
        "Mae Gerallt yn adrodd sut y tynnodd ffŵl Rhys, John Spang, goes ei feistr: pe bai Gerallt wedi pregethu yn Gymraeg, ni fyddai "
        "un o wŷr Rhys ar ôl gartref.[[cite:ct-gerald-spang]] Yna marchogodd Rhys gyda’i westeion o gastell Aberteifi drwy Geredigion "
        "gyfan hyd at y Ddyfi.[[cite:ct-gerald-1188]]",
        "Bu farw Rhys ar 28 Ebrill 1197. Galarodd y croniclwr amdano fel pen a tharian a chadernid y De a holl Gymru, a gobaith ac "
        "amddiffyn holl genhedloedd y Brytaniaid, ac mae’r penillion ar ei fedd yn dweud bod Cymru, yn weddw yn awr, yn galaru.[[cite:g07-brut-1197]] "
        "Mae Lloyd yn ei alw’n fwyaf o dywysogion Deheubarth.[[cite:ct-lloyd-sons]]",
        "## Allwedd holl Gymry",
        "Cyn hir rhoddwyd enw enwog i’r castell a enillodd Rhys yn 1165. Wedi ei farw bu ei feibion yn ymgiprys am ei diroedd, ac yn "
        "1199 ildiodd Maelgwn Aberteifi i’r Brenin John yn gyfnewid am siarter i bedwar cantref Ceredigion ac Emlyn.[[cite:ct-lloyd-1199]] "
        "Galwodd y croniclwr hi, yn ei alar, yn ‘Aber Teiui allwed holl Gymry’.[[cite:ct-brut-1200]] Un mlynedd ar bymtheg yn ddiweddarach "
        "enillodd Llywelyn ab Iorwerth a thywysogion Cymru’r allwedd yn ôl, ar 26 Rhagfyr 1215.[[cite:b3g-lloyd-1215]]",
        "-> battle-llywelyns-march-on-the-south.html | Ymgyrch Llywelyn yn y de, 1215",
        "## Yr hyn sy’n sefyll heddiw",
        "Ychydig o gastell Rhys ei hun sydd i’w weld bellach. Mae’r muriau sy’n sefyll uwchben y Teifi gan mwyaf o ailgodi o tua 1244 "
        "hyd 1254, wedi i’r castell fynd i’r goron.[[cite:g02-cadw-cardigancastle]] Ond cred haneswyr y castell fod neuadd yr Arglwydd "
        "Rhys yn ddwfn dan y lawnt o fewn y muriau, ac yn yr ardd saif delw o Rhys â chleddyf a gwaywffon, wedi’i cherfio o fonyn hen dderwen.[[cite:ct-cc-explore]]",
        "## Rhagor am Aberteifi",
        "-> place-cardigan.html | Castell Aberteifi",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> event-the-lord-rhys.html | Oes yr Arglwydd Rhys",
        "-> battle-the-lord-rhys-takes-the-castles.html | Yr Arglwydd Rhys yn cipio’r cestyll",
    ],
)


LONG["marshal1223"] = dict(
    people=["llywelyn-fawr", "gruffudd-ap-llywelyn-fawr", "rhys-gryg"],
    refs=REFS + [TURVEY],
    en=[
        "In April 1223 William Marshal, Earl of Pembroke, landed from Ireland with an army and in a few days took back Cardigan "
        "and Carmarthen, the two royal castles that Llywelyn ab Iorwerth had held since 1215. Llywelyn’s son Gruffudd led the "
        "Welsh against him, and on the banks of the Tywi the two armies fought for most of a day. The castles were lost for a "
        "time, but within eight years Cardigan was Welsh again.[[cite:b3g-brut-1223,b3g-lloyd-1223,ct-brut-1231]]",
        "## The key of all Wales",
        "Cardigan had been the castle of the Lord Rhys, who rebuilt it in stone in 1171 and held the first eisteddfod there at "
        "Christmas 1176.[[cite:ct-brut-1171,ct-brut-1176]] After his death in 1197 his sons were rivals for his lands, and in "
        "1199 Maelgwn ap Rhys gave the castle up to King John, in return for a charter to the four cantrefs of Ceredigion and "
        "Emlyn.[[cite:ct-lloyd-sons,ct-lloyd-1199]] The chronicler, grieving, called it ‘the key of all Wales’.[[cite:ct-brut-1200]]",
        "## Llywelyn wins the key",
        "In December 1215, the year of Magna Carta, Llywelyn ab Iorwerth led the princes of Wales south. Lloyd calls it the first "
        "time he had led the whole chieftaincy of Wales to battle.[[cite:b3g-lloyd-1215]] Carmarthen fell in five days, and then "
        "Kidwelly, Llansteffan, St Clears, Laugharne and Newport, and on 26 December Cardigan and Cilgerran. The crown was left "
        "no foothold in the south except around Pembroke and Haverfordwest.[[cite:b3g-lloyd-1215,b3g-brut-1215]]",
        "-> battle-llywelyns-march-on-the-south.html | Llywelyn’s march on the south, 1215",
        "Early in 1216 Llywelyn called the princes to Aberdyfi and shared out the lands of the south among them. Lloyd calls it "
        "‘virtually a Welsh parliament, the first of its kind’, and Llywelyn took no share for himself.[[cite:b3g-lloyd-1215]] "
        "The castle of Cardigan and the castle of Nant yr Ariant, with three cantrefs of Ceredigion, were given to Rhys Ieuanc and "
        "Owain, the sons of Gruffudd ap Rhys.[[cite:g04-bj-1216]]",
        "-> event-the-council-at-aberdyfi.html | The council at Aberdyfi, 1216",
        "## In Llywelyn’s keeping",
        "King John died in 1216, and the new king, Henry III, was a boy. At Worcester in March 1218 Llywelyn did homage to him and "
        "was confirmed in all his conquests. The royal castles of Cardigan and Carmarthen were formally placed in his keeping, to "
        "be held at his own cost until the king came of age.[[cite:ct-lloyd-1218]] The Brut records it in a line: Carmarthen and "
        "Aberteifi ‘were put under the custody of Llywelyn, son of Iorwerth’.[[cite:ct-lloyd-1218,g05-dwb-llew1]]",
        "So for seven years the key of Wales was held by the prince of Gwynedd. In the summer of 1221 Rhys Ieuanc complained that, "
        "though his uncle Maelgwn had been given Carmarthen under the partition of 1216, he himself had never been given Cardigan. "
        "At Shrewsbury Llywelyn yielded the point, and Cardigan went to Rhys.[[cite:ct-lloyd-1218]]",
        "## The earl’s grievance",
        "The man who came to take it was William Marshal, Earl of Pembroke, whose lands in Pembrokeshire bordered Llywelyn’s "
        "friends in the south. In 1220 Llywelyn had complained more than once that the earl’s tenants, regardless of the truce, "
        "raided the Welsh of Dyfed, drove off their cattle, burned their churches and carried off captives.[[cite:b3g-lloyd-1220]]",
        "That August Llywelyn marched south. In the first days of September he destroyed Narberth and Wiston, set fire to "
        "Haverford and ravaged Rhos, and from the priory of Pill on Milford Haven he threatened Pembroke itself, whose men bought "
        "him off with a promise of £100.[[cite:b3g-lloyd-1220]] Rhys Gryg took part, and the poet Prydydd y Moch praised him for "
        "it.[[cite:b3g-lloyd-1220]] The earl never forgot it.",
        "## Early 1223",
        "Early in 1223 Llywelyn crossed the Shropshire border and took the castles of Kinnerley and Whittington.[[cite:b3g-lloyd-1223]] "
        "The king and his justiciar came to Shrewsbury to make peace, and Earl Ranulf of Chester spoke for his friend Llywelyn, but "
        "nothing was settled.[[cite:b3g-lloyd-1223]] Meanwhile in Ireland the Earl Marshal was gathering an army.",
        "## Palm Sunday",
        "About Palm Sunday the earl came from Ireland with many horsemen and men on foot and a great fleet. Lloyd dates his landing, "
        "near St Davids, to 15 April.[[cite:b3g-brut-1223,b3g-lloyd-1223]]",
        "> And on Easter Monday he approached Aberteivi and on that day the castle was delivered to him and on the Wednesday following he drew to Caermarthen, and obtained that castle also. | Brut y Tywysogion, the year 1223",
        "Lloyd gives the dates as 24 and 26 April, and says that neither castle was defended against him.[[cite:b3g-lloyd-1223]] "
        "He went on to win back Emlyn and to fortify its castle of Cilgerran.[[cite:b3g-lloyd-1223]]",
        "## Gruffudd ap Llywelyn",
        "Llywelyn had held the two castles for the king, and when he heard the news he sent his son Gruffudd with a very large army "
        "to meet the earl.[[cite:b3g-brut-1223]] Gruffudd learned that the earl meant to come to Kidwelly, and went there with the "
        "nobles of Wales.[[cite:b3g-brut-1223]]",
        "Rhys Gryg, the old prince of Deheubarth, knew the country well. He warned them to beware of the townsmen of Kidwelly and "
        "urged them to keep to the safety of the woods. But they went on into the town and burned the town and church to the "
        "ground.[[cite:b3g-brut-1223]]",
        "## The fight on the Tywi",
        "When the earl heard of it, he crossed the Tywi by the bridge of Carmarthen and boldly waited for Gruffudd.[[cite:b3g-brut-1223]]",
        "> And after continued fighting for the greater part of the day, each of the two armies separated and returned to their tents, after killing many on both sides, and wounding others. | Brut y Tywysogion, the year 1223, translated by John Williams ab Ithel",
        "Neither side had won. But Gruffudd’s army was far from home, and for lack of food he led it back to his own country.[[cite:b3g-brut-1223]] "
        "The earl repaired the castle of Carmarthen and began to build a new castle at Cilgerran.[[cite:b3g-brut-1223]]",
        "Cadw says that the castle he raised there was ‘an ornate castle of mortar and stones’. Its two great round towers still "
        "stand high above the gorge of the Teifi, a few miles upstream from Cardigan.[[cite:g04-cadw-cilgerran]]",
        "-> battle-cilgerran-held-twice.html | Cilgerran held twice, 1166",
        "## Ludlow and Carnwyllion",
        "The work had hardly begun when letters came from the king and the archbishop of Canterbury. They called the earl to come "
        "in person to answer for what he had done, and to receive amends from the prince for any wrong done to him.[[cite:b3g-brut-1223]] "
        "He sailed for England with a few men and left his army at Cilgerran to carry on the building.[[cite:b3g-brut-1223]]",
        "The prince and the earl stood together before the king’s council at Ludlow, but they could not be reconciled.[[cite:b3g-brut-1223]] "
        "When the earl tried to march home across the prince’s lands, Llywelyn sent Gruffudd and Rhys Gryg with a large army to "
        "Carnwyllion to bar his way, and himself waited with all his power in Mabudryd for news.[[cite:b3g-brut-1223]] The earl "
        "took the sea route instead, and was in his lordship of Nether Went by the middle of May.[[cite:b3g-lloyd-1223]]",
        "## Builth and Montgomery",
        "In September Llywelyn laid siege to the Breos castle of Builth, and now the whole strength of England was called out "
        "against him. The royal army relieved Builth and marched to Montgomery, where it began the new castle on the crag.[[cite:b3g-lloyd-1223,g02-cadw-montgomery]] "
        "On 8 October Llywelyn made peace there, with his allies Rhys Gryg, Maelgwn ap Rhys, Maredudd ap Robert and Madog ap "
        "Gruffudd.[[cite:b3g-lloyd-1223]]",
        "He gave up Cardigan, Carmarthen and his gains in Shropshire, and his allies in the south were promised the lands the earl "
        "had taken from them.[[cite:b3g-lloyd-1223,g05-dwb-llew1]] Lloyd calls 1223 the only serious check Llywelyn suffered in "
        "all the long reign of Henry III. He kept his own lands whole, and five years later, at Ceri, he showed the king again how "
        "strong they were.[[cite:b3g-lloyd-1223,b3g-lloyd-1228]]",
        "## The earl loses the castles",
        "The earl did not keep his prize for long. In August 1226 the king took the custody of Cardigan and Carmarthen from him and "
        "gave them to his own officers. In 1229 the justiciar Hubert de Burgh was given the two lordships, made into a new "
        "marcher holding, and Lloyd judges that Hubert meant to hold in the south the power that Llywelyn held in the north.[[cite:ct-lloyd-1226]]",
        "## 1231: the key won back",
        "It was the Welsh who had the last word. In 1231 Llywelyn rose again, and burned Montgomery, Radnor, Hay and Brecon.[[cite:g05-lloyd-1220]] "
        "That year young Maelgwn, son of Maelgwn ap Rhys, burned the town of Cardigan to the gate of the castle and broke down the "
        "bridge of Aberteifi.[[cite:ct-brut-1231]] Then he came back with his cousin Owain ap Gruffudd and Llywelyn’s men.",
        "> And before the end of a few days, they broke the castle with engines and the garrison was compelled to quit the walls, and to deliver up the castle. | Brut y Tywysogion, the year 1231",
        "Lloyd writes that Llywelyn closed the campaign with an achievement which gave him peculiar pleasure.[[cite:g50-lloyd2-rhysgryg,ct-lloyd-1231]] "
        "By the Pact of Middle in 1234 he kept Cardigan and Builth, and the truce was renewed year after year until his death.[[cite:g05-lloyd-1220]]",
        "-> battle-llywelyns-campaign-of-1231.html | Llywelyn’s campaign of 1231",
        "## After Llywelyn",
        "Llywelyn the Great died at Aberconwy on 11 April 1240.[[cite:g05-dwb-llew1]] That year, the Brut says, ‘the English sent "
        "Walter Marshall, and an army with him, to fortify Aberteivi’.[[cite:ct-brut-1240]] He was a brother of the earl of 1223, "
        "and the keep of Cardigan was rebuilt in spite of the resistance of Maelgwn Fychan, the Welsh lord of southern "
        "Ceredigion.[[cite:ct-lloyd-1240]]",
        "For twenty-five years, from 1215 to 1240, the key of all Wales had been fought over by the prince of Gwynedd and the "
        "Marshals of Pembroke, and for most of those years it was in Welsh hands.[[cite:b3g-lloyd-1215,b3g-lloyd-1223,g05-lloyd-1220]] "
        "The landing of 1223 took it for a while, but it did not take it for good.",
        "## More on Cardigan",
        "-> place-cardigan.html | Cardigan Castle",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-gruffudd-ap-llywelyn-fawr.html | Gruffudd ap Llywelyn",
        "-> person-rhys-gryg.html | Rhys Gryg",
    ],
    cy=[
        "Yn Ebrill 1223 glaniodd William Marshal, Iarll Penfro, o Iwerddon gyda byddin ac mewn ychydig ddyddiau adennill Aberteifi a "
        "Chaerfyrddin, y ddau gastell brenhinol a ddaliasai Llywelyn ab Iorwerth ers 1215. Arweiniodd Gruffudd, mab Llywelyn, y Cymry yn "
        "ei erbyn, ac ar lannau Tywi ymladdodd y ddwy fyddin am y rhan fwyaf o ddiwrnod. Collwyd y cestyll am gyfnod, ond o fewn wyth "
        "mlynedd roedd Aberteifi’n Gymreig eto.[[cite:b3g-brut-1223,b3g-lloyd-1223,ct-brut-1231]]",
        "## Allwedd holl Gymry",
        "Castell yr Arglwydd Rhys fu Aberteifi, a’i hailgododd mewn carreg yn 1171 a chynnal yr eisteddfod gyntaf yno adeg Nadolig 1176.[[cite:ct-brut-1171,ct-brut-1176]] "
        "Wedi ei farw yn 1197 bu ei feibion yn ymgiprys am ei diroedd, ac yn 1199 ildiodd Maelgwn ap Rhys y castell i’r Brenin John, yn "
        "gyfnewid am siarter i bedwar cantref Ceredigion ac Emlyn.[[cite:ct-lloyd-sons,ct-lloyd-1199]] Galwodd y croniclwr ef, yn ei "
        "alar, yn ‘allwed holl Gymry’.[[cite:ct-brut-1200]]",
        "## Llywelyn yn ennill yr allwedd",
        "Ym mis Rhagfyr 1215, blwyddyn y Magna Carta, arweiniodd Llywelyn ab Iorwerth dywysogion Cymru i’r de. Mae Lloyd yn ei alw’r tro "
        "cyntaf iddo arwain holl benaethiaid Cymru i frwydr.[[cite:b3g-lloyd-1215]] Syrthiodd Caerfyrddin mewn pum niwrnod, ac yna "
        "Cydweli, Llansteffan, Sanclêr, Talacharn a Threfdraeth, ac ar 26 Rhagfyr Aberteifi a Chilgerran. Ni adawyd troedle i’r goron "
        "yn y de ond o gwmpas Penfro a Hwlffordd.[[cite:b3g-lloyd-1215,b3g-brut-1215]]",
        "-> battle-llywelyns-march-on-the-south.html | Ymgyrch Llywelyn yn y de, 1215",
        "Ddechrau 1216 galwodd Llywelyn y tywysogion i Aberdyfi a rhannu tiroedd y de rhyngddynt. Mae Lloyd yn ei alw bron yn senedd "
        "Gymreig, y gyntaf o’i bath, ac ni chymerodd Llywelyn ran iddo’i hun.[[cite:b3g-lloyd-1215]] Rhoddwyd castell Aberteifi a "
        "chastell Nant yr Ariannt, gyda thri chantref o Geredigion, i Rys Ieuanc ac Owain, meibion Gruffudd ap Rhys.[[cite:g04-bj-1216]]",
        "-> event-the-council-at-aberdyfi.html | Y cyngor yn Aberdyfi, 1216",
        "## Yng ngofal Llywelyn",
        "Bu farw’r Brenin John yn 1216, ac roedd y brenin newydd, Harri III, yn fachgen. Yng Nghaerwrangon ym Mawrth 1218 talodd "
        "Llywelyn wrogaeth iddo a chael ei gadarnhau yn ei holl goncwestau. Rhoddwyd cestyll brenhinol Aberteifi a Chaerfyrddin yn "
        "ffurfiol yn ei ofal, i’w dal ar ei gost ei hun nes i’r brenin ddod i oed.[[cite:ct-lloyd-1218]] Mae’r Brut yn ei gofnodi mewn "
        "llinell: rhoddwyd Caerfyrddin ac Aberteifi yng ngofal Llywelyn ab Iorwerth.[[cite:ct-lloyd-1218,g05-dwb-llew1]]",
        "Felly am saith mlynedd daliwyd allwedd Cymru gan dywysog Gwynedd. Yn haf 1221 cwynodd Rhys Ieuanc, er i’w ewythr Maelgwn gael "
        "Caerfyrddin yn ôl rhaniad 1216, na chafodd ef ei hun Aberteifi erioed. Yn Amwythig ildiodd Llywelyn y pwynt, ac aeth Aberteifi "
        "i Rys.[[cite:ct-lloyd-1218]]",
        "## Cwyn yr iarll",
        "Y gŵr a ddaeth i’w gipio oedd William Marshal, Iarll Penfro, yr oedd ei diroedd yn Sir Benfro’n ffinio â chyfeillion Llywelyn "
        "yn y de. Yn 1220 cwynasai Llywelyn fwy nag unwaith fod tenantiaid yr iarll, er gwaethaf y cadoediad, yn ymosod ar Gymry Dyfed, "
        "yn dwyn eu gwartheg, yn llosgi eu heglwysi ac yn cipio caethion.[[cite:b3g-lloyd-1220]]",
        "Yr Awst hwnnw gorymdeithiodd Llywelyn i’r de. Ddechrau Medi dinistriodd Arberth a Chas-wis, rhoi Hwlffordd ar dân a "
        "diffeithio Rhos, ac o briordy Pill ar Aberdaugleddau bygythiodd Benfro ei hun, a phrynodd ei gwŷr ef i ffwrdd ag addewid o "
        "£100.[[cite:b3g-lloyd-1220]] Cymerodd Rhys Gryg ran, a chanodd y bardd Prydydd y Moch ei glod am hynny.[[cite:b3g-lloyd-1220]] "
        "Nid anghofiodd yr iarll byth.",
        "## Dechrau 1223",
        "Ddechrau 1223 croesodd Llywelyn ffin Sir Amwythig a chipio cestyll Kinnerley a Whittington.[[cite:b3g-lloyd-1223]] Daeth y "
        "brenin a’i ustus i Amwythig i wneud heddwch, a siaradodd yr Iarll Ranulf o Gaer dros ei gyfaill Llywelyn, ond ni setlwyd dim.[[cite:b3g-lloyd-1223]] "
        "Yn y cyfamser yn Iwerddon roedd yr Iarll Marshal yn casglu byddin.",
        "## Sul y Blodau",
        "Tua Sul y Blodau daeth yr iarll o Iwerddon gyda llawer o farchogion a gwŷr traed a llynges fawr. Mae Lloyd yn dyddio ei "
        "laniad, ger Tyddewi, i 15 Ebrill.[[cite:b3g-brut-1223,b3g-lloyd-1223]]",
        "> A dydd Llun y Pasg y nesaodd at Aberteifi, a’r dydd hwnnw yr ildiwyd y castell iddo; a’r dydd Mercher wedyn y tynnodd at Gaerfyrddin, a chael y castell hwnnw hefyd. | Brut y Tywysogion, y flwyddyn 1223",
        "Mae Lloyd yn rhoi’r dyddiadau fel 24 a 26 Ebrill, ac yn dweud na amddiffynnwyd yr un o’r ddau gastell yn ei erbyn.[[cite:b3g-lloyd-1223]] "
        "Aeth ymlaen i adennill Emlyn a chadarnhau ei gastell yng Nghilgerran.[[cite:b3g-lloyd-1223]]",
        "## Gruffudd ap Llywelyn",
        "Roedd Llywelyn wedi dal y ddau gastell dros y brenin, a phan glywodd y newydd anfonodd ei fab Gruffudd gyda byddin fawr iawn i "
        "gyfarfod yr iarll.[[cite:b3g-brut-1223]] Clywodd Gruffudd fod yr iarll yn bwriadu dod i Gydweli, ac aeth yno gyda phendefigion "
        "Cymru.[[cite:b3g-brut-1223]]",
        "Roedd Rhys Gryg, hen dywysog Deheubarth, yn adnabod y wlad yn dda. Rhybuddiodd hwy i ochel rhag gwŷr tref Cydweli ac anogodd "
        "hwy i gadw at ddiogelwch y coed. Ond aethant ymlaen i’r dref a llosgi’r dref a’r eglwys i’r llawr.[[cite:b3g-brut-1223]]",
        "## Yr ymladd ar lan Tywi",
        "Pan glywodd yr iarll hynny, croesodd Tywi dros bont Caerfyrddin a disgwyl Gruffudd yn hy.[[cite:b3g-brut-1223]]",
        "> A gwedi ymladd yn hir y rhan fwyaf o’r dydd, ymwahanodd y ddwy fyddin ac ymchwelyd i’w pebyll, gwedi lladd llawer o bob tu, a chlwyfo eraill. | Brut y Tywysogion, y flwyddyn 1223",
        "Nid enillodd yr un ochr. Ond roedd byddin Gruffudd ymhell o gartref, ac o eisiau bwyd arweiniodd hi’n ôl i’w wlad ei hun.[[cite:b3g-brut-1223]] "
        "Atgyweiriodd yr iarll gastell Caerfyrddin a dechrau codi castell newydd yng Nghilgerran.[[cite:b3g-brut-1223]]",
        "Dywed Cadw mai castell addurnedig o forter a cherrig a gododd yno. Mae ei ddau dŵr crwn mawr yn dal i sefyll yn uchel uwchben "
        "ceunant y Teifi, ychydig filltiroedd i fyny’r afon o Aberteifi.[[cite:g04-cadw-cilgerran]]",
        "-> battle-cilgerran-held-twice.html | Dal Cilgerran ddwywaith, 1166",
        "## Llwydlo a Charnwyllion",
        "Prin y dechreuodd y gwaith pan ddaeth llythyrau gan y brenin ac archesgob Caergaint. Galwasant yr iarll i ddod ei hun i ateb "
        "am yr hyn a wnaethai, ac i dderbyn iawn gan y tywysog am unrhyw gam a wnaed iddo.[[cite:b3g-brut-1223]] Hwyliodd am Loegr "
        "gydag ychydig o wŷr a gadael ei fyddin yng Nghilgerran i barhau â’r codi.[[cite:b3g-brut-1223]]",
        "Safodd y tywysog a’r iarll gyda’i gilydd gerbron cyngor y brenin yn Llwydlo, ond ni ellid eu cymodi.[[cite:b3g-brut-1223]] Pan "
        "geisiodd yr iarll orymdeithio adref ar draws tiroedd y tywysog, anfonodd Llywelyn Ruffudd a Rhys Gryg gyda byddin fawr i "
        "Garnwyllion i gau ei ffordd, ac arhosodd ef ei hun gyda’i holl rym ym Mabudryd am newyddion.[[cite:b3g-brut-1223]] Aeth yr "
        "iarll ar hyd y môr yn lle hynny, ac roedd yn ei arglwyddiaeth yng Ngwent Is Coed erbyn canol Mai.[[cite:b3g-lloyd-1223]]",
        "## Buellt a Threfaldwyn",
        "Ym Medi gwarchaeodd Llywelyn ar gastell Breos ym Muellt, ac yn awr galwyd holl nerth Lloegr allan yn ei erbyn. Rhyddhaodd y "
        "fyddin frenhinol Fuellt a gorymdeithio i Drefaldwyn, lle dechreuodd y castell newydd ar y graig.[[cite:b3g-lloyd-1223,g02-cadw-montgomery]] "
        "Ar 8 Hydref gwnaeth Llywelyn heddwch yno, gyda’i gynghreiriaid Rhys Gryg, Maelgwn ap Rhys, Maredudd ap Robert a Madog ap Gruffudd.[[cite:b3g-lloyd-1223]]",
        "Ildiodd Aberteifi, Caerfyrddin a’i enillion yn Sir Amwythig, ac addawyd i’w gynghreiriaid yn y de y tiroedd a gymerasai’r iarll "
        "oddi arnynt.[[cite:b3g-lloyd-1223,g05-dwb-llew1]] Mae Lloyd yn galw 1223 yr unig rwystr difrifol a gafodd Llywelyn yn holl "
        "deyrnasiad hir Harri III. Cadwodd ei diroedd ei hun yn gyfan, a phum mlynedd yn ddiweddarach, yng Ngheri, dangosodd i’r brenin "
        "eto mor gryf oeddynt.[[cite:b3g-lloyd-1223,b3g-lloyd-1228]]",
        "## Yr iarll yn colli’r cestyll",
        "Ni chadwodd yr iarll ei wobr yn hir. Yn Awst 1226 cymerodd y brenin ofal Aberteifi a Chaerfyrddin oddi arno a’u rhoi i’w "
        "swyddogion ei hun. Yn 1229 rhoddwyd y ddwy arglwyddiaeth i’r ustus Hubert de Burgh, wedi’u gwneud yn ddaliad newydd yn y Mers, "
        "a barn Lloyd yw bod Hubert am ddal yn y de y grym a oedd gan Lywelyn yn y gogledd.[[cite:ct-lloyd-1226]]",
        "## 1231: ennill yr allwedd yn ôl",
        "Y Cymry a gafodd y gair olaf. Yn 1231 cododd Llywelyn eto, a llosgi Trefaldwyn, Maesyfed, y Gelli ac Aberhonddu.[[cite:g05-lloyd-1220]] "
        "Y flwyddyn honno llosgodd Maelgwn ieuanc, mab Maelgwn ap Rhys, dref Aberteifi hyd at borth y castell a thorri pont Aberteifi.[[cite:ct-brut-1231]] "
        "Yna daeth yn ôl gyda’i gefnder Owain ap Gruffudd a gwŷr Llywelyn.",
        "> A chyn pen ychydig ddyddiau torasant y castell â pheiriannau, a gorfu i’r garsiwn adael y muriau ac ildio’r castell. | Brut y Tywysogion, y flwyddyn 1231",
        "Mae Lloyd yn ysgrifennu i Lywelyn gloi’r ymgyrch â champ a roddodd bleser arbennig iddo.[[cite:g50-lloyd2-rhysgryg,ct-lloyd-1231]] "
        "Drwy Gytundeb Middle yn 1234 cadwodd Aberteifi a Buellt, ac adnewyddwyd y cadoediad flwyddyn ar ôl blwyddyn hyd ei farw.[[cite:g05-lloyd-1220]]",
        "-> battle-llywelyns-campaign-of-1231.html | Ymgyrch Llywelyn 1231",
        "## Wedi Llywelyn",
        "Bu farw Llywelyn Fawr yn Aberconwy ar 11 Ebrill 1240.[[cite:g05-dwb-llew1]] Y flwyddyn honno, medd y Brut, anfonodd y Saeson "
        "Walter Marshal, a byddin gydag ef, i gadarnhau Aberteifi.[[cite:ct-brut-1240]] Brawd i iarll 1223 oedd ef, ac ailgodwyd gorthwr "
        "Aberteifi er gwaethaf gwrthwynebiad Maelgwn Fychan, arglwydd Cymreig de Ceredigion.[[cite:ct-lloyd-1240]]",
        "Am bum mlynedd ar hugain, o 1215 hyd 1240, bu tywysog Gwynedd a Marshaliaid Penfro’n ymladd am allwedd holl Gymry, ac am y "
        "rhan fwyaf o’r blynyddoedd hynny roedd yn nwylo’r Cymry.[[cite:b3g-lloyd-1215,b3g-lloyd-1223,g05-lloyd-1220]] Cipiodd glaniad "
        "1223 hi am gyfnod, ond ni chipiodd hi am byth.",
        "## Rhagor am Aberteifi",
        "-> place-cardigan.html | Castell Aberteifi",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-gruffudd-ap-llywelyn-fawr.html | Gruffudd ap Llywelyn",
        "-> person-rhys-gryg.html | Rhys Gryg",
    ],
)


# Extra sections for marshal1223 (background before 1223; the key after 1240).
_M1223_A = {
  'en': [
    'The castle had a long Welsh story before 1223. In 1136 the princes of Gwynedd, Owain and Cadwaladr, came south with foot soldiers innumerable and many hundreds of well-armed horsemen, and made straight for Cardigan, the chief castle of the province. Lloyd notes that the Welsh had by then learnt the arts of knighthood. At Crug Mawr they broke the Norman array, and only the castle itself held out, giving refuge to a small company within its walls.[[cite:ct-lloyd-1136]]',
    '-> battle-crug-mawr.html | The battle of Crug Mawr, 1136',
    'The way the key passed from Welsh hands is worth telling with care. In 1198 Maelgwn took Cardigan and the castle of Ystrad Meurig while his brother Gruffudd was held in an English prison. When Gruffudd came home he manfully won back his share of their father’s lands, all except those two castles.[[cite:ct-brut-1198]] Maelgwn swore before monks to hand Cardigan to his brother on a fixed day, but he kept it, and on 3 December 1199 King John granted him by charter the four cantrefs of Ceredigion and the cantref of Emlyn, on condition that he gave the crown the castle of Cardigan and the commote of Is Hirwen.[[cite:ct-brut-1198,ct-lloyd-1199]] A few months later it was done. Lloyd’s words are plain: ‘The “Key of Wales”, as it is elsewhere termed, was again placed in English hands’.[[cite:ct-lloyd-1199]] For fifteen years after that the castle was the king’s, until Llywelyn came south.',
  ],
  'cy': [
    'Roedd gan y castell stori Gymreig hir cyn 1223. Yn 1136 daeth tywysogion Gwynedd, Owain a Chadwaladr, i’r de gyda gwŷr traed dirifedi a channoedd lawer o farchogion arfog, a mynd yn syth am Aberteifi, prif gastell y dalaith. Mae Lloyd yn nodi bod y Cymry erbyn hynny wedi dysgu celfyddyd marchogaeth. Yng Nghrug Mawr torasant rengoedd y Normaniaid, a dim ond y castell ei hun a safodd, yn gysgod i gwmni bach o fewn ei furiau.[[cite:ct-lloyd-1136]]',
    '-> battle-crug-mawr.html | Brwydr Crug Mawr, 1136',
    'Mae’n werth adrodd yn ofalus sut yr aeth yr allwedd o ddwylo’r Cymry. Yn 1198 cymerodd Maelgwn Aberteifi a chastell Ystrad Meurig tra oedd ei frawd Gruffudd yng ngharchar y Saeson. Pan ddaeth Gruffudd adref enillodd yn wrol ei ran o diroedd eu tad, oll ond y ddau gastell hynny.[[cite:ct-brut-1198]] Tyngodd Maelgwn gerbron mynachod y rhoddai Aberteifi i’w frawd ar ddiwrnod penodol, ond fe’i cadwodd, ac ar 3 Rhagfyr 1199 rhoddodd y Brenin John iddo trwy siarter bedwar cantref Ceredigion a chantref Emlyn, ar yr amod ei fod yn rhoi i’r goron gastell Aberteifi a chwmwd Is Hirwen.[[cite:ct-brut-1198,ct-lloyd-1199]] Ymhen ychydig fisoedd fe’i gwnaed. Mae geiriau Lloyd yn blaen: ‘The “Key of Wales”, as it is elsewhere termed, was again placed in English hands’.[[cite:ct-lloyd-1199]] Am bymtheng mlynedd wedi hynny eiddo’r brenin oedd y castell, nes i Lywelyn ddod i’r de.',
  ],
}
_M1223_B = {
  'en': [
    '## The key after the Marshals',
    'Even after 1240 the story of the key was not done. Earl Gilbert Marshal claimed Cardigan under a royal grant and sent his brother Walter with an army to the mouth of the Teifi, where the keep was rebuilt, though Maelgwn Fychan, the Welsh lord of southern Ceredigion, stood against him.[[cite:ct-lloyd-1240]] When Gilbert died after a tournament in June 1241, Henry III took Cardigan and Carmarthen back into his own hands, and from then on the king’s keepers held them: Nicholas de Meules from August 1245, Robert Waleran from September 1250.[[cite:ct-lloyd-1240]] In 1254 Henry gave his son Edward the lordships of Cardigan, Carmarthen, Montgomery and Builth, and Prince Edward received the castle on 14 February that year.[[cite:ct-lloyd-1240,ct-cc-timeline]] As king he made Cardigan the county town in 1279, and Lewis records that after his conquest he stayed a month in the castle while he settled the affairs of the principality.[[cite:ct-cc-timeline,ct-lewis-later]]',
    '## Standing on the hill today',
    'Lewis described the castle as standing on the summit of a rise high above the river, overlooking the town and a large tract of open country, and commanding the way into the west of the principality, ‘of which it was considered the key’.[[cite:ct-lewis-remains]] That is the whole reason the earl sailed from Ireland in 1223, and the reason Llywelyn sent his son to meet him. In the Civil War the castle was besieged and taken again, and in 1645 it was left slighted and burned.[[cite:ct-cc-timeline,ct-lewis-later]] Castle Green House was built on its foundations and a thirteenth-century round tower in 1808.[[cite:ct-cc-explore]] Bought by Ceredigion County Council in 2003, the castle was opened again in 2015 after a restoration costing about £12 million, and today anyone can stand on the walls where the earl and the prince’s men once looked out over the Teifi.[[cite:ct-cc-timeline]]',
  ],
  'cy': [
    '## Yr allwedd wedi’r Marshaliaid',
    'Hyd yn oed wedi 1240 nid oedd stori’r allwedd ar ben. Hawliodd yr Iarll Gilbert Marshal Aberteifi dan rodd frenhinol ac anfon ei frawd Walter gyda byddin i aber Teifi, lle ailgodwyd y gorthwr, er i Faelgwn Fychan, arglwydd Cymreig de Ceredigion, sefyll yn ei erbyn.[[cite:ct-lloyd-1240]] Pan fu farw Gilbert wedi twrnamaint ym Mehefin 1241, cymerodd Harri III Aberteifi a Chaerfyrddin yn ôl i’w ddwylo ei hun, ac o hynny ymlaen ceidwaid y brenin a’u daliai: Nicholas de Meules o Awst 1245, Robert Waleran o Fedi 1250.[[cite:ct-lloyd-1240]] Yn 1254 rhoddodd Harri i’w fab Edward arglwyddiaethau Aberteifi, Caerfyrddin, Trefaldwyn a Buellt, a derbyniodd y Tywysog Edward y castell ar 14 Chwefror y flwyddyn honno.[[cite:ct-lloyd-1240,ct-cc-timeline]] Yn frenin gwnaeth Aberteifi’n dref sirol yn 1279, a chofnoda Lewis iddo, wedi ei goncwest, aros mis yn y castell tra oedd yn trefnu materion y dywysogaeth.[[cite:ct-cc-timeline,ct-lewis-later]]',
    '## Sefyll ar y bryn heddiw',
    'Disgrifiodd Lewis y castell yn sefyll ar gopa codiad tir uwchben yr afon, yn edrych dros y dref a darn mawr o wlad agored, ac yn rheoli’r ffordd i mewn i orllewin y dywysogaeth, ‘of which it was considered the key’.[[cite:ct-lewis-remains]] Dyna’r holl reswm i’r iarll hwylio o Iwerddon yn 1223, a’r rheswm i Lywelyn anfon ei fab i’w gyfarfod. Yn y Rhyfel Cartref gwarchaewyd a chipiwyd y castell eto, ac yn 1645 fe’i gadawyd wedi ei ddifrodi a’i losgi.[[cite:ct-cc-timeline,ct-lewis-later]] Codwyd Castle Green House ar ei sylfeini a thŵr crwn o’r drydedd ganrif ar ddeg yn 1808.[[cite:ct-cc-explore]] Prynwyd y castell gan Gyngor Sir Ceredigion yn 2003, ac fe’i hagorwyd eto yn 2015 wedi adferiad a gostiodd tua £12 miliwn, a heddiw gall unrhyw un sefyll ar y muriau lle bu’r iarll a gwŷr y tywysog unwaith yn edrych allan dros Deifi.[[cite:ct-cc-timeline]]',
  ],
}
for _lang in ("en", "cy"):
    _l = LONG["marshal1223"][_lang]
    _l[3:3] = _M1223_A[_lang]
    _i = max(i for i, x in enumerate(_l) if x.startswith("## "))
    _l[_i:_i] = _M1223_B[_lang]
