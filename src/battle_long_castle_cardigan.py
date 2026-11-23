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
