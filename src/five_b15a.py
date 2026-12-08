"""Five-minute top-ups, batch b15a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_SL = ("Lewis (1849)", "Lewis (1849)")
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_LLOYD1 = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I (1911), Internet Archive",
           "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. I (1911), Internet Archive")
_LLOYD2 = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II (1911), Internet Archive",
           "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. II (1911), Internet Archive")
_LS = ("Lloyd (1911)", "Lloyd (1911)")
_LL1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_LL2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_WCD = ("P. C. Bartrum, A Welsh Classical Dictionary, National Library of Wales, 1993",
        "P. C. Bartrum, A Welsh Classical Dictionary, Llyfrgell Genedlaethol Cymru, 1993")
_WCDS = ("Bartrum (1993)", "Bartrum (1993)")
_WCDU = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"

# ---------- Clive Sullivan ----------
_c("f15a-rlp-final", ("Rugby League Project", "Rugby League Project"), "1972 World Cup Final: Australia 10 drew with Great Britain 10",
   ("Rugby League Project (match record)", "Rugby League Project (cofnod y gêm)"),
   ("Played on Saturday 11 November 1972 at Gerland, Lyon, before a crowd of 4,231, referee Georges Jameau; half-time 5–5, full time 10–10; "
    "tries for Great Britain by Clive Sullivan (captain, on the wing) and Mike Stephenson, with two goals by Terry Clawson, and for Australia by "
    "Arthur Beetson and John O’Neill; an extra ten minutes each way was played with no change to the score, and Great Britain was awarded the Cup "
    "for its better preliminary record; Bob Fulton was named player of the match.",
    "Chwaraewyd ddydd Sadwrn 11 Tachwedd 1972 yn Gerland, Lyon, o flaen torf o 4,231, a Georges Jameau yn dyfarnu; 5–5 ar yr hanner, 10–10 ar y "
    "diwedd; ceisiau i Brydain Fawr gan Clive Sullivan (y capten, ar yr asgell) a Mike Stephenson, a dwy gôl gan Terry Clawson, ac i Awstralia gan "
    "Arthur Beetson a John O’Neill; chwaraewyd deng munud ychwanegol bob ffordd heb newid y sgôr, a dyfarnwyd y Cwpan i Brydain Fawr am ei record well "
    "yn y gemau cynharach; Bob Fulton oedd chwaraewr y gêm."),
   "https://www.rugbyleagueproject.org/matches/14231")
_c("f15a-rfl-codebreakers", ("RFL", "RFL"), "Codebreakers statue unveiled in Cardiff (20 July 2023)",
   ("Rugby Football League, rugby-league.com", "Rugby Football League, rugby-league.com"),
   ("The statue in Cardiff Bay honours Billy Boston, Gus Risman and Clive Sullivan; Boston, who would be 89 the next month, attended, and the "
    "families of the players were well represented; guests included Gareth Edwards, Colin Jackson, Lynn Davies, Nathan Blake and Jim Mills, who "
    "spoke for Boston; it was the first statue in Wales to show real, named Black men; designed by Steve Winterburn, known for realistic, "
    "action-filled work, the three were chosen by a public vote, for Landsea Square; the ‘One Team. One Race’ project was set up in 2020 after "
    "calls from Butetown and the wider Cardiff Bay community for a tribute to players who did so much to improve race relations across Britain; "
    "Sir Stanley Thomas began the fundraising with a large personal gift, and the Welsh Government, Cardiff Council, the Heritage and Cultural "
    "Exchange and the RFL Facilities Trust were among the donors; Cllr Huw Thomas said the statue, in touching distance of the communities where "
    "they grew up, would inspire generations to come and that their achievements had been overlooked for too long; Gaynor Legall said they had "
    "been heroes to her community then and still were.",
    "Mae’r cerflun ym Mae Caerdydd yn anrhydeddu Billy Boston, Gus Risman a Clive Sullivan; daeth Boston, a fyddai’n 89 y mis wedyn, a theuluoedd y "
    "chwaraewyr; ymhlith y gwesteion roedd Gareth Edwards, Colin Jackson, Lynn Davies, Nathan Blake a Jim Mills, a siaradodd ar ran Boston; dyma’r "
    "cerflun cyntaf yng Nghymru o ddynion du go iawn, wrth eu henwau; Steve Winterburn a’i cynlluniodd, a dewiswyd y tri drwy bleidlais gyhoeddus ar "
    "gyfer Sgwâr Landsea; sefydlwyd prosiect ‘One Team. One Race’ yn 2020 ar gais cymuned Butetown a Bae Caerdydd; dechreuodd Syr Stanley Thomas y "
    "codi arian â rhodd fawr, a rhoddodd Llywodraeth Cymru, Cyngor Caerdydd ac eraill hefyd; dywedodd y Cynghorydd Huw Thomas y byddai’r cerflun yn "
    "ysbrydoli cenedlaethau, a Gaynor Legall mai arwyr oeddynt bryd hynny ac arwyr ydynt o hyd."),
   "https://www.rugby-league.com/article/61949/codebreakers-statue-unveiled-in-cardiff")

ADD["person:clive-sullivan"] = dict(
    en=[
        "## The Final at Lyon",
        "The greatest of all his days came in France. The World Cup final was played on Saturday 11 November 1972 at the Stade de Gerland in Lyon, before a crowd of 4,231, and Clive Sullivan led Great Britain out as captain, from his place on the wing.[[cite:f15a-rlp-final]]",
        "Australia were a hard side to beat. The score stood at five points each at half-time and ten each at the end. Sullivan and the hooker Mike Stephenson scored the British tries, Terry Clawson kicked two goals, and Arthur Beetson and John O’Neill crossed for Australia.[[cite:f15a-rlp-final]]",
        "Ten more minutes were played each way, and still neither side could score. Great Britain was then awarded the Cup for its better record in the earlier games of the tournament, and so the Cymro from Splott lifted the trophy.[[cite:f15a-rlp-final]][[cite:pm-csul-dwb]]",
        "## The Codebreakers",
        "Sullivan belonged to a proud line of Cardiff men who crossed from rugby union to rugby league and made their names in the north of England. For years their deeds were honoured in Wigan and Hull far more than in the city where they were born.[[cite:p3d-yp-boston]]",
        "That began to change in 2020, when the ‘One Team. One Race’ project was set up after calls from Butetown and the wider Cardiff Bay community for a fitting tribute to the players who had done so much to improve race relations across Britain.[[cite:f15a-rfl-codebreakers]]",
        "The three men to stand for them all, Billy Boston, Gus Risman and Clive Sullivan, were chosen by a public vote. The sculptor Steve Winterburn, known for his lifelike, action-filled figures, was asked to shape them for Landsea Square, in the heart of Cardiff Bay.[[cite:f15a-rfl-codebreakers]][[cite:p3d-yp-boston]]",
        "The businessman Sir Stanley Thomas started the fundraising with a large gift of his own, and the Welsh Government, Cardiff Council, the Heritage and Cultural Exchange and the Rugby Football League’s Facilities Trust were among the many who gave.[[cite:f15a-rfl-codebreakers]]",
        "## Unveiled at Last",
        "The statue was unveiled in July 2023. Billy Boston, who would be eighty-nine the next month, came in person, his old friend Jim Mills speaking for him, and the families of Clive Sullivan and Gus Risman were there to see their men honoured.[[cite:f15a-rfl-codebreakers]]",
        "The great names of Welsh sport came too: Gareth Edwards of rugby union, the Olympians Colin Jackson and Lynn Davies, and the footballer Nathan Blake. It was the first statue in Wales to show real, named Black men.[[cite:f15a-rfl-codebreakers]]",
        "Huw Thomas, the leader of Cardiff Council, said that a statue so close to the proud communities where the three had grown up would inspire generations to come, and that their achievements had been overlooked for too long. Gaynor Legall, who grew up in the same community, said that they had been heroes to her people then, and they still were.[[cite:f15a-rfl-codebreakers]]",
        "## From Splott to the Bay",
        "So the boy from Wimborne Street came home. His road had run from the streets of Splott to the army camp at Catterick, to the wing for Hull and to the final at Lyon, and in Hull a road and a trophy already carried his name.[[cite:pm-csul-dwb]]",
        "Now Cardiff has its own memorial to him, standing with Boston and Risman by the water of the Bay, a short way from the streets where his story began, and a reminder to every child who passes that a Cymro from Splott once captained Great Britain to the championship of the world.[[cite:f15a-rfl-codebreakers]][[cite:pm-csul-dwb]]",
    ],
    cy=[
        "## Y rownd derfynol yn Lyon",
        "Daeth y dydd mwyaf oll yn Ffrainc. Chwaraewyd rownd derfynol Cwpan y Byd ddydd Sadwrn 11 Tachwedd 1972 yn y Stade de Gerland yn Lyon, o flaen torf o 4,231, ac arweiniodd Clive Sullivan Brydain Fawr i’r maes yn gapten, o’i le ar yr asgell.[[cite:f15a-rlp-final]]",
        "Tîm caled i’w guro oedd Awstralia. Pum pwynt yr un oedd hi ar yr hanner, a deg yr un ar y diwedd. Sullivan a’r bachwr Mike Stephenson a sgoriodd geisiau Prydain, ciciodd Terry Clawson ddwy gôl, ac fe groesodd Arthur Beetson a John O’Neill dros Awstralia.[[cite:f15a-rlp-final]]",
        "Chwaraewyd deng munud arall bob ffordd, a doedd yr un ochr yn gallu sgorio o hyd. Yna dyfarnwyd y Cwpan i Brydain Fawr am ei record well yng ngemau cynharach y gystadleuaeth, ac felly’r Cymro o Sblot a gododd y tlws.[[cite:f15a-rlp-final]][[cite:pm-csul-dwb]]",
        "## Y Torwyr Cod",
        "Roedd Sullivan yn un o linach falch o wŷr Caerdydd a groesodd o rygbi’r undeb i rygbi’r gynghrair a gwneud eu henwau yng ngogledd Lloegr. Am flynyddoedd cawsant fwy o glod yn Wigan a Hull nag yn y ddinas lle cawsant eu geni.[[cite:p3d-yp-boston]]",
        "Dechreuodd hynny newid yn 2020, pan sefydlwyd prosiect ‘One Team. One Race’ ar gais Butetown a chymuned ehangach Bae Caerdydd am deyrnged deilwng i’r chwaraewyr a wnaeth gymaint i wella’r berthynas rhwng hiliau ledled Prydain.[[cite:f15a-rfl-codebreakers]]",
        "Dewiswyd y tri i sefyll dros y cyfan, Billy Boston, Gus Risman a Clive Sullivan, drwy bleidlais gyhoeddus. Gofynnwyd i’r cerflunydd Steve Winterburn, sy’n enwog am ffigurau byw, llawn symud, eu llunio ar gyfer Sgwâr Landsea, yng nghanol Bae Caerdydd.[[cite:f15a-rfl-codebreakers]][[cite:p3d-yp-boston]]",
        "Dechreuodd y dyn busnes Syr Stanley Thomas y codi arian â rhodd fawr o’i boced ei hun, ac roedd Llywodraeth Cymru, Cyngor Caerdydd, yr Heritage and Cultural Exchange ac Ymddiriedolaeth Cyfleusterau’r Rugby Football League ymhlith y llu a roddodd.[[cite:f15a-rfl-codebreakers]]",
        "## Dadorchuddio o’r diwedd",
        "Dadorchuddiwyd y cerflun ym mis Gorffennaf 2023. Daeth Billy Boston, a fyddai’n wyth deg naw y mis wedyn, yno ei hun, gyda’i hen gyfaill Jim Mills yn siarad drosto, ac roedd teuluoedd Clive Sullivan a Gus Risman yno i weld anrhydeddu eu dynion.[[cite:f15a-rfl-codebreakers]]",
        "Daeth mawrion chwaraeon Cymru hefyd: Gareth Edwards o rygbi’r undeb, yr Olympiaid Colin Jackson a Lynn Davies, a’r pêl-droediwr Nathan Blake. Dyma’r cerflun cyntaf yng Nghymru o ddynion du go iawn, wrth eu henwau.[[cite:f15a-rfl-codebreakers]]",
        "Dywedodd Huw Thomas, arweinydd Cyngor Caerdydd, y byddai cerflun mor agos at y cymunedau balch lle magwyd y tri yn ysbrydoli cenedlaethau i ddod, a bod eu camp wedi ei hanwybyddu’n rhy hir. Dywedodd Gaynor Legall, a fagwyd yn yr un gymuned, mai arwyr i’w phobl oeddynt bryd hynny, ac arwyr ydynt o hyd.[[cite:f15a-rfl-codebreakers]]",
        "## O Sblot i’r Bae",
        "Felly daeth y bachgen o Stryd Wimborne adref. Roedd ei ffordd wedi rhedeg o strydoedd Sblot i wersyll y fyddin yn Catterick, i’r asgell i Hull ac i’r rownd derfynol yn Lyon, ac yn Hull roedd ffordd a thlws eisoes yn dwyn ei enw.[[cite:pm-csul-dwb]]",
        "Bellach mae gan Gaerdydd ei chofeb ei hun iddo, yn sefyll gyda Boston a Risman wrth ddŵr y Bae, heb fod ymhell o’r strydoedd lle dechreuodd ei stori, i atgoffa pob plentyn sy’n mynd heibio fod Cymro o Sblot unwaith wedi arwain Prydain Fawr yn gapten i bencampwriaeth y byd.[[cite:f15a-rfl-codebreakers]][[cite:pm-csul-dwb]]",
    ],
)

# ---------- Keir Hardie ----------
_c("f15a-stewart-merthyr", ("Stewart (1921)", "Stewart (1921)"), "J. Keir Hardie: A Biography, chapter 7: South African War, the L.R.C., Merthyr Tydvil",
   ("William Stewart (1921), Electric Scotland", "William Stewart (1921), Electric Scotland"),
   ("In 1900 Hardie fought both Preston, held by two Conservatives, and Merthyr, held by two Liberals; his colleagues had sought a seat with a real "
    "chance, and Merthyr, in view of his work among the miners, seemed the most promising; on 21 September he wrote that he had decided to accept "
    "Preston and that Merthyr was unlikely now to put forward a Labour candidate, but on 22 September the Abernant conference adopted him and decided "
    "to go on whatever happened at Preston; at Preston he was bottom of the poll with 4,834 votes; he passed into Wales one day before the polling; "
    "the victory was practically won before he arrived, by local men who had been preparing for months and brought every available Labour voter to "
    "the booths: ‘It was they who won the victory’; they did not wish to defeat D. A. Thomas, one of the few Liberals opposed to the war, in a "
    "constituency whose glory was that it had sent Henry Richard, the Apostle of Peace, to parliament; Hardie spoke only three times in the "
    "constituency, in the open air at Mountain Ash, at Aberdare and indoors at Merthyr, all on the same day, and spent only eleven waking hours "
    "there before the poll, eleven hours of ‘glorious life’.",
    "Yn 1900 ymladdodd Hardie Preston, a ddelid gan ddau Geidwadwr, a Merthyr, a ddelid gan ddau Ryddfrydwr; Merthyr, oherwydd ei waith gyda’r glowyr, "
    "oedd y gobaith gorau; ar 21 Medi ysgrifennodd ei fod am dderbyn Preston, ond ar 22 Medi mabwysiadodd cynhadledd Abernant ef a phenderfynu mynd "
    "ymlaen beth bynnag a ddigwyddai yn Preston; yn Preston daeth yn olaf gyda 4,834 o bleidleisiau; aeth i Gymru ddiwrnod cyn y pleidleisio; y "
    "dynion lleol a enillodd y fuddugoliaeth; nid oeddent am drechu D. A. Thomas, un o’r ychydig Ryddfrydwyr a wrthwynebai’r rhyfel, mewn etholaeth a "
    "anfonodd Henry Richard, Apostol Heddwch, i’r senedd; siaradodd Hardie dair gwaith yn unig, yn yr awyr agored yn Aberpennar, yn Aberdâr ac o dan do "
    "ym Merthyr, i gyd ar yr un diwrnod, a threuliodd ddim ond un awr ar ddeg effro yno cyn y pôl."),
   "https://electricscotland.com/History/hardie/chapter07.htm")
_c("f15a-fox-1906", ("Fox (1965)", "Fox (1965)"), "The Merthyr Election of 1906",
   ("Kenneth Owen Fox, National Library of Wales Journal XIV/2 (1965), on GENUKI", "Kenneth Owen Fox, Cylchgrawn Llyfrgell Genedlaethol Cymru XIV/2 (1965), ar GENUKI"),
   ("Hardie’s nomination in 1900 came at the Abernant conference of trade union delegates called by the trades councils of Merthyr and Aberdare in "
    "September 1900; he polled 5,745 votes in 1900; his victory stimulated the growth of the Independent Labour Party in south Wales; a local Labour "
    "Representation Committee was formed in Merthyr Boroughs in 1903 and won places on the local boards; the Merthyr Borough Council created in 1905 "
    "had a Labour majority, with the socialist Enoch Morrell the first mayor of Merthyr; in 1904 and 1905 the miners’ associations of the "
    "constituency pledged support for Hardie and hundreds of miners and their families volunteered for his campaign; in 1906 Henry Radcliffe, a "
    "Cardiff shipowner, stood; the Aberdare branch of the South Wales Miners’ Federation publicly disapproved of his candidature; Michael Davitt was "
    "among those who supported Hardie, who polled 10,187 votes, almost double his 1900 total; the sitting members, Thomas and Hardie, were returned.",
    "Daeth enwebiad Hardie yn 1900 yng nghynhadledd Abernant o gynrychiolwyr undebau llafur, a alwyd gan gynghorau llafur Merthyr ac Aberdâr ym mis "
    "Medi 1900; cafodd 5,745 o bleidleisiau yn 1900; ffurfiwyd Pwyllgor Cynrychiolaeth Llafur lleol yn 1903; yn 1905 roedd mwyafrif Llafur ar Gyngor "
    "Bwrdeistref newydd Merthyr, ac Enoch Morrell yn faer cyntaf; yn 1904 a 1905 addawodd cymdeithasau’r glowyr eu cefnogaeth i Hardie; yn 1906 safodd "
    "Henry Radcliffe, perchennog llongau o Gaerdydd; cefnogodd Michael Davitt Hardie, a gafodd 10,187 o bleidleisiau, bron ddwbl ei gyfanswm yn 1900; "
    "dychwelwyd Thomas a Hardie."),
   "https://www.genuki.org.uk/big/wal/Archives/NLWJournals/MerthyrElection")

ADD["person:keir-hardie"] = dict(
    en=[
        "## Preston or Merthyr",
        "The whole world came to know his name, but it was the valleys of Merthyr and Aberdare that first sent him back to parliament, and the way it happened was remarkable. In the autumn of 1900 Hardie was fighting two seats at once, far apart in every way: Preston in Lancashire, held by two Conservatives, and Merthyr, held by two Liberals.[[cite:f15a-stewart-merthyr]]",
        "His friends in the Independent Labour Party had spent months looking for a seat where he would have a real hope of winning, and Merthyr, because of all his work among the miners, seemed the most promising.[[cite:f15a-stewart-merthyr]]",
        "Even so, on 21 September he wrote that he had decided to accept Preston, and that Merthyr was unlikely now to put forward a Labour candidate. The very next day, 22 September, a conference of trade union delegates at Abernant, called by the trades councils of Merthyr and Aberdare, adopted him all the same, and resolved to go on whatever happened at Preston.[[cite:f15a-stewart-merthyr]][[cite:f15a-fox-1906]]",
        "## Eleven Hours in Wales",
        "At Preston Hardie came bottom of the poll, with 4,834 votes. Straight after the count he travelled into Wales, arriving just one day before the polling.[[cite:f15a-stewart-merthyr]]",
        "He spoke only three times in the constituency, and all on the same day: in the open air at Mountain Ash, at Aberdare, and indoors at Merthyr. He spent no more than eleven waking hours there before the poll opened, eleven hours of what he called ‘glorious life’.[[cite:f15a-stewart-merthyr]]",
        "His biographer William Stewart was clear about who had won the seat. The men of the valleys had been preparing for months, and by tremendous efforts they brought every Labour voter they could find to the polling booths. ‘It was they who won the victory.’[[cite:f15a-stewart-merthyr]]",
        "They had no wish to unseat the senior member, D. A. Thomas, one of the few Liberals who opposed the war in South Africa, for Merthyr was proud of its tradition of peace: it had once sent to parliament Henry Richard, the Apostle of Peace.[[cite:f15a-stewart-merthyr]] Hardie took the second seat with 5,745 votes.[[cite:f15a-fox-1906]]",
        "## The Miners Stand by Him",
        "Six years later Merthyr showed that 1900 had been no accident. In 1904 and again in 1905 the miners’ associations of the constituency pledged their support for Hardie, and hundreds of miners and their families offered to work in his campaign long before the election came.[[cite:f15a-fox-1906]]",
        "At the general election of 1906 a new candidate, Henry Radcliffe, a Cardiff shipowner, came forward. But the Aberdare branch of the South Wales Miners’ Federation spoke out publicly against his candidature, and the Irish leader Michael Davitt was among the well-known figures who came to support Hardie.[[cite:f15a-fox-1906]]",
        "When the votes were counted Hardie had 10,187, almost twice his total of 1900, and he and D. A. Thomas were both returned for Merthyr.[[cite:f15a-fox-1906]]",
        "## A Labour Town",
        "His victory gave new life to his party across south Wales. In Merthyr a local Labour Representation Committee was formed in 1903, and in the years that followed Labour candidates began to win places on the local boards.[[cite:f15a-fox-1906]]",
        "When the Merthyr Borough Council was created in 1905, most of its members were Labour men, and the socialist Enoch Morrell became the first mayor of Merthyr.[[cite:f15a-fox-1906]]",
        "So the boy who had gone down the pit at ten found his people in the valleys of Wales, and they kept him as their member for the rest of his life, until his death in 1915.[[cite:g08-hansard-hardie]]",
    ],
    cy=[
        "## Preston neu Ferthyr",
        "Daeth y byd i gyd i adnabod ei enw, ond cymoedd Merthyr ac Aberdâr a’i hanfonodd yn ôl i’r senedd gyntaf, ac roedd y modd y digwyddodd yn rhyfeddol. Yn hydref 1900 roedd Hardie yn ymladd dwy sedd ar unwaith, ymhell oddi wrth ei gilydd ym mhob ffordd: Preston yn Swydd Gaerhirfryn, a ddelid gan ddau Geidwadwr, a Merthyr, a ddelid gan ddau Ryddfrydwr.[[cite:f15a-stewart-merthyr]]",
        "Bu ei gyfeillion yn y Blaid Lafur Annibynnol am fisoedd yn chwilio am sedd lle byddai ganddo wir obaith ennill, a Merthyr, oherwydd ei holl waith ymhlith y glowyr, oedd yr addewid gorau.[[cite:f15a-stewart-merthyr]]",
        "Er hynny, ar 21 Medi ysgrifennodd ei fod wedi penderfynu derbyn Preston, ac nad oedd Merthyr yn debygol bellach o gynnig ymgeisydd Llafur. Drannoeth, 22 Medi, fe’i mabwysiadwyd serch hynny gan gynhadledd o gynrychiolwyr undebau llafur yn Abernant, a alwyd gan gynghorau llafur Merthyr ac Aberdâr, a phenderfynwyd mynd ymlaen beth bynnag a ddigwyddai yn Preston.[[cite:f15a-stewart-merthyr]][[cite:f15a-fox-1906]]",
        "## Un awr ar ddeg yng Nghymru",
        "Yn Preston daeth Hardie ar waelod y pôl, gyda 4,834 o bleidleisiau. Yn syth ar ôl y cyfrif teithiodd i Gymru, gan gyrraedd ddiwrnod yn unig cyn y pleidleisio.[[cite:f15a-stewart-merthyr]]",
        "Dim ond tair gwaith y siaradodd yn yr etholaeth, a hynny i gyd ar yr un diwrnod: yn yr awyr agored yn Aberpennar, yn Aberdâr, ac o dan do ym Merthyr. Treuliodd ddim mwy nag un awr ar ddeg effro yno cyn i’r pôl agor, un awr ar ddeg o’r hyn a alwodd yn ‘fywyd gogoneddus’.[[cite:f15a-stewart-merthyr]]",
        "Roedd ei gofiannydd William Stewart yn sicr pwy a enillodd y sedd. Bu gwŷr y cymoedd yn paratoi ers misoedd, a thrwy ymdrech aruthrol daethant â phob pleidleisiwr Llafur y gallent ei gael i’r bythau pleidleisio. ‘Hwy a enillodd y fuddugoliaeth.’[[cite:f15a-stewart-merthyr]]",
        "Nid oedd arnynt eisiau disodli’r aelod hŷn, D. A. Thomas, un o’r ychydig Ryddfrydwyr a wrthwynebai’r rhyfel yn Ne Affrica, oherwydd roedd Merthyr yn falch o’i thraddodiad heddwch: hi a anfonodd Henry Richard, Apostol Heddwch, i’r senedd gynt.[[cite:f15a-stewart-merthyr]] Enillodd Hardie yr ail sedd gyda 5,745 o bleidleisiau.[[cite:f15a-fox-1906]]",
        "## Y glowyr yn sefyll gydag ef",
        "Chwe blynedd yn ddiweddarach dangosodd Merthyr nad damwain oedd 1900. Yn 1904 ac eto yn 1905 addawodd cymdeithasau glowyr yr etholaeth eu cefnogaeth i Hardie, a chynigiodd cannoedd o lowyr a’u teuluoedd weithio yn ei ymgyrch ymhell cyn i’r etholiad ddod.[[cite:f15a-fox-1906]]",
        "Yn etholiad cyffredinol 1906 daeth ymgeisydd newydd ymlaen, Henry Radcliffe, perchennog llongau o Gaerdydd. Ond siaradodd cangen Aberdâr o Ffederasiwn Glowyr De Cymru yn gyhoeddus yn erbyn ei ymgeisyddiaeth, ac roedd yr arweinydd Gwyddelig Michael Davitt ymhlith y gwŷr adnabyddus a ddaeth i gefnogi Hardie.[[cite:f15a-fox-1906]]",
        "Pan gyfrifwyd y pleidleisiau roedd gan Hardie 10,187, bron ddwywaith ei gyfanswm yn 1900, a dychwelwyd ef a D. A. Thomas ill dau dros Ferthyr.[[cite:f15a-fox-1906]]",
        "## Tref Lafur",
        "Rhoddodd ei fuddugoliaeth fywyd newydd i’w blaid ar draws de Cymru. Ym Merthyr ffurfiwyd Pwyllgor Cynrychiolaeth Llafur lleol yn 1903, ac yn y blynyddoedd wedyn dechreuodd ymgeiswyr Llafur ennill seddau ar y byrddau lleol.[[cite:f15a-fox-1906]]",
        "Pan grëwyd Cyngor Bwrdeistref Merthyr yn 1905, dynion Llafur oedd y rhan fwyaf o’i aelodau, a daeth y sosialydd Enoch Morrell yn faer cyntaf Merthyr.[[cite:f15a-fox-1906]]",
        "Felly cafodd y bachgen a aeth i lawr y pwll yn ddeg oed ei bobl yng nghymoedd Cymru, a chadwasant ef yn aelod iddynt am weddill ei oes, hyd ei farw yn 1915.[[cite:g08-hansard-hardie]]",
    ],
)

# ---------- Llanddewi Brefi ----------
_c("f15a-lewis-brefi", _SL, "Llandewy-Brevi (Llan-Ddewi-Brefi)", _LEWIS,
   ("The parish, crossed by the Teifi and the road from Lampeter to Tregaron, took in the townships of Dothie-Camddwr, Dothie-Pyscottwr, Godwidd and "
    "Prisk with Carvan, the chapelries of Blaen-Penal and Gartheli and the townships of Cugian, Gwynfil and Llanio, with 2,591 people; Lewis writes "
    "that in 1073 a battle was fought here between Gronw and Llewelyn, sons of Cadwgan, and Rhys ab Owain and Rhydderch ab Caradoc, princes of South "
    "Wales; the sons of Cadwgan crossed the river Camddwr by a ford still called Rhyd-y-Meirch, ‘the ford of the cavalry’, and on the western bank "
    "were the remains of a military work called Castell, made by Rhys and Rhydderch on that occasion; the village lay about a mile from the Teifi, "
    "watered by a small brook called in Leland’s time the Brevy; fairs on 7 May, 24 July, 9 October and 13 November; the church of St David, on the "
    "eminence where the saint was said to have stood to preach, had suffered much and was repaired in 1848 by voluntary gifts, among them £100 from "
    "the Society for Building Churches, £20 from the Queen Dowager and £20 from the Bishop of St Davids; a spacious and venerable building with a "
    "massive square tower and about 350 sittings; in it was kept a very large horn called Mat-Corn ych Davydd, said to have been held by the "
    "parishioners ever since the time of St David; over the entrance to the chancel was a Latin inscription noticed by Edward Llwyd: HIC IACET "
    "IDNERT FILIVS I . . . QVI OCCISVS FVIT PROPTER P . . . SANCTI; near the west end an upright stone seven feet high, called David’s Staff, on "
    "which he was said to have leaned while preaching; another stone with a cross served as a gate-post at the western entrance to the churchyard, "
    "and a third stood at the eastern entrance; a society planned a college here for young men preparing for the ministry, and gathered stone and "
    "timber, but the plan was carried out at Lampeter instead; six chapels of the Calvinistic Methodists and eight Sunday schools in the parish.",
    "Roedd y plwyf, a groesid gan y Teifi a’r ffordd o Lanbedr i Dregaron, yn cynnwys trefgorddau Doethïe-Camddwr, Doethïe-Pysgotwr, Godwydd a Phrysg a "
    "Charfan, capelaethau Blaenpennal a Gartheli a threfgorddau Cuguan, Gwynfil a Llanio, gyda 2,591 o bobl; dywed Lewis i frwydr gael ei hymladd yma yn "
    "1073 rhwng Goronwy a Llywelyn, meibion Cadwgan, a Rhys ab Owain a Rhydderch ap Caradog; croesodd meibion Cadwgan afon Camddwr wrth ryd a elwid o "
    "hyd yn Rhyd-y-Meirch, ac ar y lan orllewinol roedd olion amddiffynfa o’r enw Castell, a godwyd gan Rhys a Rhydderch; ffeiriau ar 7 Mai, 24 "
    "Gorffennaf, 9 Hydref a 13 Tachwedd; atgyweiriwyd eglwys Dewi yn 1848 drwy roddion gwirfoddol; adeilad helaeth a hybarch gyda thŵr sgwâr cadarn a "
    "thua 350 o eisteddleoedd; ynddi cedwid corn mawr iawn a elwid ‘Mat-Corn ych Dafydd’; uwchben y fynedfa i’r gangell roedd arysgrif Ladin a nododd "
    "Edward Llwyd; ger y pen gorllewinol safai carreg saith troedfedd o uchder, ‘Ffon Dewi’; carreg arall â chroes arni yn bost llidiart y fynwent, a "
    "thrydedd wrth y fynedfa ddwyreiniol; bwriadwyd coleg yma, ond yn Llanbedr y’i codwyd; chwe chapel i’r Methodistiaid Calfinaidd ac wyth Ysgol Sul."),
   _BHO + "pp524-536")

ADD["town:town-llanddewi-brefi"] = dict(
    en=[
        "## A Battle by the Camddwr",
        "Long before the drovers came, these hills had seen armed men. Samuel Lewis, writing in 1849, placed in this parish the battle that the chronicle records at Camddwr, between Goronwy and Llywelyn, sons of Cadwgan, and the princes of the south, Rhys ab Owain and Rhydderch ap Caradog.[[cite:f15a-lewis-brefi]]",
        "One of the townships of the parish was Doethïe-Camddwr, named after the Camddwr stream. Lewis writes that the sons of Cadwgan crossed the Camddwr by a ford still called Rhyd-y-Meirch, ‘the ford of the cavalry’, and that on the western bank of the stream were the remains of a military work called Castell, which Rhys and Rhydderch had made against them.[[cite:f15a-lewis-brefi]]",
        "The chronicle itself does not say which Camddwr saw the fight, for more than one stream bears the name, but in Llanddewi the old names of ford and fort kept the memory alive.[[cite:f15a-lewis-brefi]][[cite:b3e-morgan-camddwr]]",
        "## Dewi’s Horn and Dewi’s Staff",
        "Inside the church the parishioners kept a treasure of their own. It was a very large horn, which they called ‘Mat-Corn ych Dafydd’, the horn of Dewi’s ox, and they said it had been in the keeping of the parish ever since the days of the saint.[[cite:f15a-lewis-brefi]]",
        "Near the west end of the church stood an upright stone seven feet high and about ten inches broad, with a worn inscription, which the people called Ffon Dewi, Dewi’s Staff. They said that the saint had leaned on it while he preached to the synod.[[cite:f15a-lewis-brefi]]",
        "Two more old stones guarded the churchyard. One, with only a cross cut on it, served as a gate-post at the western entrance, and the other stood at the eastern entrance. Over the entrance to the chancel was the Latin inscription that Edward Llwyd had noted, beginning HIC IACET IDNERT, ‘here lies Idnert’.[[cite:f15a-lewis-brefi]]",
        "## The Great Tower",
        "The church that holds these memories stands on the rise where Dewi was said to have stood. Coflein counts its tower among the finest medieval church towers in Cardiganshire, built on an important early medieval clas site, the home of a community of clergy.[[cite:lp-brefi-coflein]]",
        "By the nineteenth century the old building had suffered badly, and in 1848 it was repaired by gifts from the people and their friends: the Society for Building Churches gave £100, the Queen Dowager £20 and the Bishop of St Davids £20. Lewis found it a spacious and venerable church, with a massive square tower and room for about 350 people.[[cite:f15a-lewis-brefi]]",
        "## A Parish of Many Townships",
        "Llanddewi was the heart of one of the largest parishes in Wales.[[cite:lp-brefi-coflein]] In 1849 it reached from the upper Teifi into the hills, taking in the townships of Doethïe-Camddwr, Doethïe-Pysgotwr, Godwydd, Prysg and Carfan, Cuguan, Gwynfil and Llanio, and the chapelries of Blaenpennal and Gartheli, with 2,591 people in all.[[cite:f15a-lewis-brefi]]",
        "The village lay about a mile from the Teifi, watered by a little brook that in Leland’s day was called the Brefi. Four fairs were held each year, on 7 May, 24 July, 9 October and 13 November, and the parish had six chapels of the Calvinistic Methodists and eight Sunday schools.[[cite:f15a-lewis-brefi]]",
        "In the early nineteenth century Llanddewi was even chosen to be the home of Bishop Burgess’s new college for young men preparing for the ministry. Stone and timber were gathered for it, but in the end the college was built at Lampeter.[[cite:lp-brefi-coflein]][[cite:f15a-lewis-brefi]] So the place where Dewi taught the bishops of Wales came within a few miles of being a seat of learning once more, as the bishop’s college of 1287 had first planned.[[cite:lp-brefi-coflein]]",
    ],
    cy=[
        "## Brwydr ger y Camddwr",
        "Ymhell cyn dyddiau’r porthmyn, roedd y bryniau hyn wedi gweld gwŷr arfog. Gosododd Samuel Lewis, gan ysgrifennu yn 1849, yn y plwyf hwn y frwydr a gofnodir yn y cronicl yn y Camddwr, rhwng Goronwy a Llywelyn, meibion Cadwgan, a thywysogion y de, Rhys ab Owain a Rhydderch ap Caradog.[[cite:f15a-lewis-brefi]]",
        "Un o drefgorddau’r plwyf oedd Doethïe-Camddwr, a enwyd ar ôl nant y Camddwr. Dywed Lewis i feibion Cadwgan groesi’r Camddwr wrth ryd a elwid o hyd yn Rhyd-y-Meirch, ac fod ar lan orllewinol y nant olion amddiffynfa o’r enw Castell, a godwyd gan Rhys a Rhydderch yn eu herbyn.[[cite:f15a-lewis-brefi]]",
        "Nid yw’r cronicl ei hun yn dweud pa Gamddwr a welodd yr ymladd, oherwydd mae mwy nag un nant o’r enw, ond yn Llanddewi cadwodd hen enwau’r rhyd a’r gaer y cof yn fyw.[[cite:f15a-lewis-brefi]][[cite:b3e-morgan-camddwr]]",
        "## Corn Dewi a Ffon Dewi",
        "Y tu mewn i’r eglwys cadwai’r plwyfolion drysor o’u heiddo eu hunain. Corn mawr iawn ydoedd, a alwent yn ‘Mat-Corn ych Dafydd’, corn ych Dewi, a dywedent iddo fod yng ngofal y plwyf er dyddiau’r sant.[[cite:f15a-lewis-brefi]]",
        "Ger pen gorllewinol yr eglwys safai carreg unionsyth saith troedfedd o uchder a thua deng modfedd o led, gydag arysgrif dreuliedig, a alwai’r bobl yn Ffon Dewi. Dywedent fod y sant wedi pwyso arni wrth bregethu i’r synod.[[cite:f15a-lewis-brefi]]",
        "Roedd dwy hen garreg arall yn gwarchod y fynwent. Roedd un, heb ddim ond croes wedi ei thorri arni, yn bost llidiart wrth y fynedfa orllewinol, a’r llall yn sefyll wrth y fynedfa ddwyreiniol. Uwchben y fynedfa i’r gangell roedd yr arysgrif Ladin a nododd Edward Llwyd, yn dechrau HIC IACET IDNERT, ‘yma y gorwedd Idnert’.[[cite:f15a-lewis-brefi]]",
        "## Y tŵr mawr",
        "Saif yr eglwys sy’n cadw’r atgofion hyn ar y codiad tir lle dywedid i Dewi sefyll. Mae Coflein yn cyfrif ei thŵr ymhlith tyrau eglwys canoloesol gorau Ceredigion, wedi ei godi ar safle clas pwysig o’r Oesoedd Canol cynnar, cartref cymuned o glerigwyr.[[cite:lp-brefi-coflein]]",
        "Erbyn y bedwaredd ganrif ar bymtheg roedd yr hen adeilad wedi dioddef yn ddrwg, ac yn 1848 fe’i hatgyweiriwyd drwy roddion y bobl a’u cyfeillion: rhoddodd y Gymdeithas Adeiladu Eglwysi £100, y Frenhines Weddw £20 ac Esgob Tyddewi £20. Cafodd Lewis hi’n eglwys helaeth a hybarch, gyda thŵr sgwâr cadarn a lle i tua 350 o bobl.[[cite:f15a-lewis-brefi]]",
        "## Plwyf y trefgorddau lawer",
        "Llanddewi oedd calon un o blwyfi mwyaf Cymru.[[cite:lp-brefi-coflein]] Yn 1849 ymestynnai o flaenau’r Teifi i’r bryniau, gan gynnwys trefgorddau Doethïe-Camddwr, Doethïe-Pysgotwr, Godwydd, Prysg a Charfan, Cuguan, Gwynfil a Llanio, a chapelaethau Blaenpennal a Gartheli, gyda 2,591 o bobl i gyd.[[cite:f15a-lewis-brefi]]",
        "Gorweddai’r pentref tua milltir o’r Teifi, wedi ei ddyfrhau gan nant fechan a elwid yn nyddiau Leland yn Brefi. Cynhelid pedair ffair bob blwyddyn, ar 7 Mai, 24 Gorffennaf, 9 Hydref a 13 Tachwedd, ac roedd gan y plwyf chwe chapel i’r Methodistiaid Calfinaidd ac wyth Ysgol Sul.[[cite:f15a-lewis-brefi]]",
        "Ar ddechrau’r bedwaredd ganrif ar bymtheg dewiswyd Llanddewi hyd yn oed i fod yn gartref i goleg newydd yr Esgob Burgess i ddynion ifainc a baratoai ar gyfer y weinidogaeth. Casglwyd cerrig a choed ar ei gyfer, ond yn y diwedd yn Llanbedr y codwyd y coleg.[[cite:lp-brefi-coflein]][[cite:f15a-lewis-brefi]] Felly daeth y lle y bu Dewi’n dysgu esgobion Cymru o fewn ychydig filltiroedd i fod yn ganolfan dysg unwaith eto, fel y bwriadodd coleg yr esgob yn 1287 yn gyntaf.[[cite:lp-brefi-coflein]]",
    ],
)

# ---------- David Griffiths ----------
_c("f15a-dacb-griffiths", ("DACB", "DACB"), "Griffiths, David, 1792–1863, London Missionary Society, Madagascar",
   ("Charles W. Forman, Dictionary of African Christian Biography (from the Biographical Dictionary of Christian Missions, 1998)",
    "Charles W. Forman, Dictionary of African Christian Biography (o’r Biographical Dictionary of Christian Missions, 1998)"),
   ("He and his wife Mary were sent by the London Missionary Society to Madagascar in 1821 and reached Antananarivo six months after David Jones; "
    "together they founded the first Protestant mission in Madagascar; each started a school at the behest of King Radama I, and they began to "
    "translate the Bible, published in 1835, the first Bible printed in an African language; in 1824 Radama gave them leave to preach in Malagasy, "
    "and church attendance rapidly swelled; under Queen Ranavalona I he baptised and organised the first church; he published a history of "
    "Madagascar in Welsh, Hanes Madagascar (1842), and A Grammar of the Malagasy Language in English (1854).",
    "Anfonwyd ef a’i wraig Mary gan Gymdeithas Genhadol Llundain i Fadagascar yn 1821, gan gyrraedd Antananarivo chwe mis ar ôl David Jones; gyda’i "
    "gilydd sefydlasant y genhadaeth Brotestannaidd gyntaf ym Madagascar; dechreuodd pob un ysgol ar gais y brenin Radama I, a dechreusant gyfieithu’r "
    "Beibl, a gyhoeddwyd yn 1835, y Beibl cyntaf a argraffwyd mewn iaith Affricanaidd; yn 1824 cawsant ganiatâd Radama i bregethu ym Malagaseg; "
    "trefnodd yr eglwys gyntaf; cyhoeddodd Hanes Madagascar (1842) a gramadeg Malagaseg yn Saesneg (1854)."),
   "https://dacb.org/stories/madagascar/griffiths-david/")
_c("f15a-dacb-jones", ("DACB", "DACB"), "Jones, David, Protestant, Madagascar",
   ("Dictionary of African Christian Biography", "Dictionary of African Christian Biography"),
   ("The Protestant Church in Madagascar began on 18 August 1818, when David Jones and Thomas Bevan landed at Tamatave, and its 150th anniversary "
    "was kept with great meetings in 1968; Jones is still remembered in Madagascar as ‘Jaonjilava’, the great Jones, for his work on the language, "
    "above all its spelling, and for translating the Bible with David Griffiths; in 1820 hardly anyone in Antananarivo could read or write, and "
    "Jones and Bevan opened a school of eight pupils at Tamatave on 8 September 1818; after losing his wife and child Jones went back to Mauritius, taught among the Malagasy there and studied the Farquhar Collection; when James Hastie was sent as British representative to Radama I a new opportunity arose, and Jones opened another school on 8 December 1820 with three pupils; those few who could write used the sorabe, Malagasy in Arabic letters; King Radama I chose Latin letters, and in 1823, after meeting Jones, his colleagues "
    "and James Hastie, he settled the alphabet: c, q, x, u and w were dropped, consonants followed English use and vowels French, and the final i "
    "was written y; by 1828 there were thirty-seven schools, forty-four teachers and 2,309 pupils, and the king inspected the chief schools "
    "himself; Jones and Griffiths translated from the original texts, and the Bible printed by the London Missionary Society in 1835, the first "
    "major work printed in Malagasy, was largely their work.",
    "Dechreuodd yr Eglwys Brotestannaidd ym Madagascar ar 18 Awst 1818, pan laniodd David Jones a Thomas Bevan yn Tamatave, a chadwyd ei chanmlwyddiant "
    "a hanner gyda chyfarfodydd mawr yn 1968; cofir Jones o hyd fel ‘Jaonjilava’, Jones fawr, am ei waith ar yr iaith a’i horgraff ac am gyfieithu’r "
    "Beibl gyda David Griffiths; dewisodd Radama I lythrennau Lladin, ac yn 1823 penderfynodd ar yr wyddor; erbyn 1828 roedd 37 o ysgolion, 44 o "
    "athrawon a 2,309 o ddisgyblion; cyfieithodd Jones a Griffiths o’r testunau gwreiddiol, a’u gwaith hwy yn bennaf oedd Beibl 1835."),
   "https://dacb.org/stories/madagascar/jones-david/")

ADD["person:david-griffiths-missionary"] = dict(
    en=[
        "## The King’s Schools",
        "All that the two families gave rested on the work the two Cymry had begun together in the capital. When Griffiths and his wife Mary reached Antananarivo in 1821, six months after David Jones, the two men founded the first Protestant mission in Madagascar.[[cite:f15a-dacb-griffiths]]",
        "Jones had prepared the ground. He and his colleague Thomas Bevan had first landed at Tamatave, on the east coast, on 18 August 1818, and on 8 September they opened a little school there with eight pupils.[[cite:f15a-dacb-jones]]",
        "Fever drove Jones back to Mauritius, where he taught among the Malagasy living on that island and studied the papers known as the Farquhar Collection to learn their language. A new door opened when James Hastie was sent to Radama’s court as the British representative, and on 8 December 1820, back in Madagascar, Jones opened another school, with three pupils.[[cite:f15a-dacb-jones]]",
        "Each of them opened a school at the wish of the king, Radama I, who took a great personal interest in learning and went himself from time to time to inspect the chief schools of his capital.[[cite:f15a-dacb-griffiths]][[cite:f15a-dacb-jones]]",
        "The schools grew fast. In 1820 the people of Antananarivo who could read and write could have been counted on the fingers of one hand, but by 1828 there were thirty-seven schools, forty-four teachers and 2,309 pupils.[[cite:f15a-dacb-jones]]",
        "## Writing Down a Language",
        "Before the missionaries came, the few who could write Malagasy used the sorabe, the language set down in Arabic letters. Radama made a choice of the greatest importance: his people would write their tongue in Latin letters.[[cite:f15a-dacb-jones]]",
        "In 1823 the king met Jones, his colleagues and the British agent James Hastie to settle the alphabet. Letters with more than one use, c, q, x, u and w, were left out; the consonants followed English practice and the vowels French, and the sound of a final i was written y.[[cite:f15a-dacb-jones]]",
        "Jones in particular is remembered for this work on the spelling of the language. In Madagascar he is still called ‘Jaonjilava’, the great Jones.[[cite:f15a-dacb-jones]]",
        "## Preaching in Malagasy",
        "In 1824 Radama gave Griffiths and Jones leave to preach in Malagasy, and the numbers coming to church swelled rapidly.[[cite:f15a-dacb-griffiths]] Griffiths baptised the new believers and organised the first church on the island.[[cite:f15a-dacb-griffiths]]",
        "All the while the two Cymry worked on the translation. They did not simply put an English Bible into Malagasy, but worked from the original texts, and though others helped them later, the Bible that the London Missionary Society printed in 1835 was largely their work.[[cite:f15a-dacb-jones]]",
        "It was the first great work ever printed in Malagasy, and the first Bible to be printed in any language of Africa.[[cite:f15a-dacb-jones]][[cite:f15a-dacb-griffiths]]",
        "## A Church That Remembers",
        "When Griffiths came home he went on serving the island with his pen. He wrote Hanes Madagascar in Cymraeg in 1842, so that the chapels of Wales could know the story, and in 1854 he published a grammar of the Malagasy language in English.[[cite:f15a-dacb-griffiths]]",
        "The Malagasy still remember where their church began. It counts its birthday from 18 August 1818, when David Jones first set foot at Tamatave, and in 1968 its hundred and fiftieth anniversary was kept with enormous meetings.[[cite:f15a-dacb-jones]]",
        "So the boy from Gwynfe and his friend from Neuadd-lwyd are honoured still, half a world away, as the men who gave a whole people their letters, their schools and the whole Bible in their own tongue.[[cite:f15a-dacb-jones]][[cite:pi-dgriff-dwb]]",
    ],
    cy=[
        "## Ysgolion y brenin",
        "Roedd y cyfan a roddodd y ddau deulu yn gorffwys ar y gwaith a ddechreuodd y ddau Gymro gyda’i gilydd yn y brifddinas. Pan gyrhaeddodd Griffiths a’i wraig Mary Antananarivo yn 1821, chwe mis ar ôl David Jones, sefydlodd y ddau ddyn y genhadaeth Brotestannaidd gyntaf ym Madagascar.[[cite:f15a-dacb-griffiths]]",
        "Roedd Jones wedi paratoi’r tir. Roedd ef a’i gydweithiwr Thomas Bevan wedi glanio gyntaf yn Tamatave, ar yr arfordir dwyreiniol, ar 18 Awst 1818, ac ar 8 Medi agorasant ysgol fechan yno ag wyth o ddisgyblion.[[cite:f15a-dacb-jones]]",
        "Gyrrodd twymyn Jones yn ôl i Mauritius, lle bu’n dysgu ymhlith y Malagasiaid a drigai ar yr ynys honno ac yn astudio’r papurau a elwir yn Gasgliad Farquhar i ddysgu eu hiaith. Agorodd drws newydd pan anfonwyd James Hastie i lys Radama yn gynrychiolydd Prydain, ac ar 8 Rhagfyr 1820, yn ôl ym Madagascar, agorodd Jones ysgol arall, gyda thri disgybl.[[cite:f15a-dacb-jones]]",
        "Agorodd pob un ohonynt ysgol ar ddymuniad y brenin, Radama I, a gymerai ddiddordeb personol mawr mewn dysg ac a âi ei hun o bryd i’w gilydd i arolygu prif ysgolion ei brifddinas.[[cite:f15a-dacb-griffiths]][[cite:f15a-dacb-jones]]",
        "Tyfodd yr ysgolion yn gyflym. Yn 1820 gellid bod wedi cyfrif ar fysedd un llaw y bobl yn Antananarivo a fedrai ddarllen ac ysgrifennu, ond erbyn 1828 roedd tri deg saith o ysgolion, pedwar deg pedwar o athrawon a 2,309 o ddisgyblion.[[cite:f15a-dacb-jones]]",
        "## Ysgrifennu iaith",
        "Cyn i’r cenhadon ddod, defnyddiai’r ychydig a fedrai ysgrifennu Malagaseg y sorabe, yr iaith wedi ei gosod mewn llythrennau Arabeg. Gwnaeth Radama ddewis o’r pwys mwyaf: byddai ei bobl yn ysgrifennu eu hiaith mewn llythrennau Lladin.[[cite:f15a-dacb-jones]]",
        "Yn 1823 cyfarfu’r brenin â Jones, ei gydweithwyr a’r asiant Prydeinig James Hastie i benderfynu ar yr wyddor. Gadawyd allan y llythrennau â mwy nag un defnydd, c, q, x, u a w; dilynai’r cytseiniaid arfer y Saesneg a’r llafariaid arfer y Ffrangeg, ac ysgrifennwyd sain i olaf fel y.[[cite:f15a-dacb-jones]]",
        "Cofir Jones yn arbennig am y gwaith hwn ar orgraff yr iaith. Ym Madagascar fe’i gelwir o hyd yn ‘Jaonjilava’, Jones fawr.[[cite:f15a-dacb-jones]]",
        "## Pregethu ym Malagaseg",
        "Yn 1824 rhoddodd Radama ganiatâd i Griffiths a Jones bregethu ym Malagaseg, a chynyddodd y niferoedd a ddeuai i’r eglwys yn gyflym.[[cite:f15a-dacb-griffiths]] Bedyddiodd Griffiths y credinwyr newydd a threfnu’r eglwys gyntaf ar yr ynys.[[cite:f15a-dacb-griffiths]]",
        "Drwy’r amser bu’r ddau Gymro wrth y cyfieithu. Nid trosi Beibl Saesneg i’r Falagaseg yn unig a wnaethant, ond gweithio o’r testunau gwreiddiol, ac er i eraill eu helpu yn nes ymlaen, eu gwaith hwy yn bennaf oedd y Beibl a argraffodd Cymdeithas Genhadol Llundain yn 1835.[[cite:f15a-dacb-jones]]",
        "Hwn oedd y gwaith mawr cyntaf erioed i’w argraffu ym Malagaseg, a’r Beibl cyntaf i’w argraffu yn unrhyw un o ieithoedd Affrica.[[cite:f15a-dacb-jones]][[cite:f15a-dacb-griffiths]]",
        "## Eglwys sy’n cofio",
        "Pan ddaeth Griffiths adref aeth ymlaen i wasanaethu’r ynys â’i ysgrifbin. Ysgrifennodd Hanes Madagascar yn Gymraeg yn 1842, fel y gallai capeli Cymru wybod yr hanes, ac yn 1854 cyhoeddodd ramadeg o’r iaith Falagaseg yn Saesneg.[[cite:f15a-dacb-griffiths]]",
        "Mae’r Malagasiaid yn dal i gofio ble dechreuodd eu heglwys. Mae’n cyfrif ei phen-blwydd o 18 Awst 1818, pan droediodd David Jones gyntaf yn Tamatave, ac yn 1968 cadwyd ei chanmlwyddiant a hanner â chyfarfodydd anferth.[[cite:f15a-dacb-jones]]",
        "Felly mae’r bachgen o Wynfe a’i gyfaill o Neuadd-lwyd yn cael eu hanrhydeddu o hyd, hanner byd i ffwrdd, fel y dynion a roddodd i genedl gyfan ei llythrennau, ei hysgolion a’r Beibl cyfan yn ei hiaith ei hun.[[cite:f15a-dacb-jones]][[cite:pi-dgriff-dwb]]",
    ],
)

# ---------- Llandeilo Gospels ----------
_c("f15a-lloyd1-llandeilo", _LS, "The Tribal Divisions of Wales, vol. I, pp. 267–268, 277 and 277 n. 139–140", _LLOYD1,
   ("Maenor Deilo, the Manor of St Teilo, lay along the rich banks of the Tywi from Dinefwr to Llanwrda; in that commote of the Cantref Mawr stood "
    "Dinefwr, the ‘principal seat’ of Deheubarth, an ancient stronghold on a little hill above the north bank of the Tywi, whose possession carried "
    "the primacy among the rulers of South Wales; not far off was the important church of Llandeilo Fawr, a principal clas of the saint, which "
    "contested with Llandaff and Penally the honour of being the resting-place of his body; as a Teilo church it was claimed in the twelfth century "
    "by the see of Llandaff, but the hold of the bishop of St Davids over it was substantial, and the name Tir Esgob, Bishop’s land, keeps the memory "
    "of the episcopal manor of Llandeilo; the Book of St Chad furnishes two early instances of the renders of servile trefs; the word maenor, of "
    "undoubted native origin, occurs in its marginalia, and has nothing to do with the English manor but is connected with maen, stone.",
    "Gorweddai Maenor Deilo ar hyd glannau cyfoethog Tywi o Ddinefwr i Lanwrda; yno safai Dinefwr, ‘prif lys’ Deheubarth; heb fod ymhell roedd eglwys bwysig "
    "Llandeilo Fawr, prif glas y sant, a ymrysonai â Llandaf a Phenalun am yr anrhydedd o fod yn orffwysfa ei gorff; hawliwyd hi gan esgobaeth Llandaf yn y "
    "ddeuddegfed ganrif, ond roedd gafael esgob Tyddewi arni yn gadarn, ac mae’r enw Tir Esgob yn cadw’r cof; mae Llyfr Chad yn rhoi dwy enghraifft gynnar "
    "o renti trefi caeth; mae’r gair maenor, o darddiad brodorol, yn ei ymylon, yn perthyn i ‘maen’ ac nid i’r manor Saesneg."),
   _LL1)

ADD["book:llandeilo"] = dict(
    en=[
        "## Teilo’s Clas on the Tywi",
        "Those solemn oaths, if they were sworn on it, were sworn in a great church. Llandeilo Fawr, where the book lay in the ninth century, was a principal clas of Saint Teilo, a community of clergy serving the saint’s church, and it contested with Llandaf and Penally the honour of being the resting-place of his body.[[cite:f15a-lloyd1-llandeilo]]",
        "Teilo, a saint of the sixth century who lived in the time of Dewi, had set up a small monastic settlement where the present church stands, at the crossing of the Tywi.[[cite:g03-coflein-llandeilo]]",
        "In the twelfth century the bishops of Llandaf claimed Llandeilo as a church of Teilo, but the bishop of St Davids held it firmly, and the name Tir Esgob, the Bishop’s Land, still keeps the memory of the bishop’s manor there.[[cite:f15a-lloyd1-llandeilo]]",
        "## Beside the Royal Seat of Dinefwr",
        "The book’s first Welsh home lay in the very heart of the south. The land along the rich banks of the Tywi from Dinefwr to Llanwrda was called Maenor Deilo, the manor of Saint Teilo.[[cite:f15a-lloyd1-llandeilo]]",
        "In the same commote stood Dinefwr, the ancient stronghold on a little hill above the north bank of the Tywi. It was the chief seat of the kingdom of Deheubarth, and whoever held it held the first place among the rulers of South Wales.[[cite:f15a-lloyd1-llandeilo]]",
        "Its early history, like that of Aberffraw in Gwynedd and Mathrafal in Powys, was never written down, but J. E. Lloyd judged that there was good reason for the place of honour that Dinefwr held in the memory of the Middle Ages.[[cite:f15a-lloyd1-llandeilo]]",
        "So the gospels that Gelhi gave for his best horse were kept within sight of the royal court, in a church whose clergy witnessed the grants of land written in their margins.[[cite:f15a-lloyd1-llandeilo]][[cite:bk3b-lloyd1-chad]]",
        "## Words of the Old Law",
        "For the historian those margins are a window on how the land of Wales was held. They give two of the earliest examples of the renders, the food rents, owed by bond townships to a lord, here made over by the givers to the Church; the tenants still owed the same, but now to Teilo.[[cite:f15a-lloyd1-llandeilo]][[cite:bk3b-lloyd1-chad]]",
        "The notes also hold the word maenor, a word of native Welsh origin. J. E. Lloyd showed that it has nothing to do with the English manor, but comes from maen, stone, and was perhaps first used of the stone-girt home of a chief.[[cite:f15a-lloyd1-llandeilo]]",
        "One entry calls down a curse on whoever breaks its agreement, in the name of God and of Teilo, ‘in whose gospel it is written’.[[cite:bk3b-lloyd1-chad]] The book was not only a treasure for the altar; it was the place where the community kept its record of the law.",
        "## A Text of Its Own",
        "The gospel text itself is precious too. It has almost 2,000 differences from the Vulgate, the Latin Bible of Jerome, and nearly a third of them are shared with the Hereford Gospels, another early gospel book of the borderland.[[cite:g11-lichfield-chad]]",
        "Its eight notes in Latin and Old Welsh are among the earliest written Welsh that survives, and because the lands they name all lie within fifteen miles of Llandeilo Fawr, scholars now believe that the book was given to Teilo’s church there.[[cite:g11-lichfield-chad]]",
        "Lichfield has kept it safe for a thousand years, but its margins still speak of the Tywi valley, of Teilo and his clergy, and of the Welsh who first wrote their own language on its pages.[[cite:g03-llandeilo-gospels]]",
    ],
    cy=[
        "## Clas Teilo ar lan Tywi",
        "Os tyngwyd y llwon difrifol hynny arno, mewn eglwys fawr y’u tyngwyd. Roedd Llandeilo Fawr, lle gorweddai’r llyfr yn y nawfed ganrif, yn brif glas Teilo Sant, cymuned o glerigwyr yn gwasanaethu eglwys y sant, a bu’n ymryson â Llandaf a Phenalun am yr anrhydedd o fod yn orffwysfa ei gorff.[[cite:f15a-lloyd1-llandeilo]]",
        "Roedd Teilo, sant o’r chweched ganrif a oedd yn cyd-oesi â Dewi, wedi sefydlu cymuned fynachaidd fechan lle saif yr eglwys bresennol, wrth groesfan Tywi.[[cite:g03-coflein-llandeilo]]",
        "Yn y ddeuddegfed ganrif hawliodd esgobion Llandaf Landeilo fel un o eglwysi Teilo, ond daliai esgob Tyddewi hi’n gadarn, ac mae’r enw Tir Esgob yn cadw o hyd y cof am faenor yr esgob yno.[[cite:f15a-lloyd1-llandeilo]]",
        "## Ger llys brenhinol Dinefwr",
        "Roedd cartref Cymreig cyntaf y llyfr yng nghanol y de. Gelwid y tir ar hyd glannau cyfoethog Tywi o Ddinefwr i Lanwrda yn Faenor Deilo, maenor Teilo Sant.[[cite:f15a-lloyd1-llandeilo]]",
        "Yn yr un cwmwd safai Dinefwr, yr hen gadarnle ar fryncyn uwchben glan ogleddol Tywi. Hwn oedd prif lys teyrnas Deheubarth, a phwy bynnag a’i daliai a ddaliai’r lle blaenaf ymhlith llywodraethwyr De Cymru.[[cite:f15a-lloyd1-llandeilo]]",
        "Ni chofnodwyd ei hanes cynnar, mwy na hanes Aberffraw yng Ngwynedd a Mathrafal ym Mhowys, ond barnai J. E. Lloyd fod rheswm da dros y lle anrhydeddus a oedd gan Ddinefwr yng nghof yr Oesoedd Canol.[[cite:f15a-lloyd1-llandeilo]]",
        "Felly cedwid yr efengylau a roddodd Gelhi am ei geffyl gorau o fewn golwg i’r llys brenhinol, mewn eglwys yr oedd ei chlerigwyr yn dystion i’r rhoddion tir a ysgrifennwyd ar eu hymylon.[[cite:f15a-lloyd1-llandeilo]][[cite:bk3b-lloyd1-chad]]",
        "## Geiriau’r hen gyfraith",
        "I’r hanesydd mae’r ymylon hynny’n ffenestr ar y modd y delid tir Cymru. Rhoddant ddwy o’r enghreifftiau cynharaf o’r gwestfâu, y rhenti bwyd, a oedd yn ddyledus gan drefi caeth i arglwydd, a drosglwyddwyd yma gan y rhoddwyr i’r Eglwys; yr un peth oedd yn ddyledus gan y tenantiaid o hyd, ond i Deilo bellach.[[cite:f15a-lloyd1-llandeilo]][[cite:bk3b-lloyd1-chad]]",
        "Mae’r nodiadau hefyd yn cynnwys y gair maenor, gair o darddiad Cymreig brodorol. Dangosodd J. E. Lloyd nad oes a wnelo ddim â’r manor Saesneg, ond ei fod yn dod o ‘maen’, ac efallai iddo gael ei ddefnyddio gyntaf am gartref pennaeth wedi ei amgylchynu â cherrig.[[cite:f15a-lloyd1-llandeilo]]",
        "Mae un cofnod yn galw melltith ar bwy bynnag a dorro ei gytundeb, yn enw Duw a Theilo, ‘yn yr hwn y mae ei efengyl yn ysgrifenedig’.[[cite:bk3b-lloyd1-chad]] Nid trysor i’r allor yn unig oedd y llyfr; dyma’r lle y cadwai’r gymuned ei chofnod o’r gyfraith.",
        "## Testun ar ei ben ei hun",
        "Mae testun yr efengylau ei hun yn werthfawr hefyd. Mae ynddo bron 2,000 o wahaniaethau oddi wrth y Fwlgat, Beibl Lladin Jerôm, ac mae bron eu traean yn gyffredin ag Efengylau Henffordd, llyfr efengylau cynnar arall o’r gororau.[[cite:g11-lichfield-chad]]",
        "Mae ei wyth nodyn mewn Lladin a Hen Gymraeg ymhlith yr ysgrifennu Cymraeg cynharaf sydd wedi goroesi, ac am fod y tiroedd a enwant i gyd o fewn pymtheng milltir i Landeilo Fawr, cred ysgolheigion bellach i’r llyfr gael ei roi i eglwys Teilo yno.[[cite:g11-lichfield-chad]]",
        "Mae Caerlwytgoed wedi ei gadw’n ddiogel am fil o flynyddoedd, ond mae ei ymylon yn dal i sôn am ddyffryn Tywi, am Deilo a’i glerigwyr, ac am y Cymry a ysgrifennodd eu hiaith eu hunain gyntaf ar ei dudalennau.[[cite:g03-llandeilo-gospels]]",
    ],
)

# ---------- Margaret Price ----------
_c("f15a-gramilano-price", ("Gramilano", "Gramilano"), "Welsh soprano Dame Margaret Price has died aged 69 (29 January 2011)",
   ("Graham Spicer, Gramilano", "Graham Spicer, Gramilano"),
   ("She was born into a musical family in Blackwood and in her youth rarely competed at eisteddfodau, dreaming instead of becoming a biology "
    "teacher; she made her operatic début in 1962 as Cherubino for Welsh National Opera and that year joined the Royal Opera House, where she sang "
    "minor roles; James Lockhart persuaded her to take further lessons, developing the luminous high register that made her one of the most popular "
    "lyric sopranos of the 1970s and 1980s; Otto Klemperer supported her and conducted her first recording of a major role in a complete opera, "
    "Fiordiligi in Mozart’s Così fan tutte; as she did not enjoy travelling she always kept a ‘home’ stage where she stayed and sang for most of each "
    "year, first Covent Garden, then Cologne, and from 1971 the Bavarian State Opera in Munich, where she lived until she retired in 1999; the "
    "Munich Opera made her a Bayerische Kammersängerin.",
    "Fe’i ganed i deulu cerddorol yn y Coed-duon ac ychydig a gystadlai mewn eisteddfodau, gan freuddwydio am fod yn athrawes bioleg; canodd gyntaf mewn "
    "opera yn 1962 fel Cherubino i Opera Cenedlaethol Cymru ac ymunodd â’r Tŷ Opera Brenhinol y flwyddyn honno; datblygodd James Lockhart ei llais uchel "
    "disglair; cefnogodd Otto Klemperer hi ac arwain ei recordiad cyntaf o brif ran mewn opera gyflawn, Fiordiligi yn Così fan tutte Mozart; gan nad "
    "oedd yn hoffi teithio cadwai lwyfan ‘cartref’ bob amser, Covent Garden yn gyntaf, yna Köln, ac o 1971 Opera Talaith Bafaria ym München, lle bu’n byw "
    "hyd ei hymddeoliad yn 1999; gwnaeth Opera München hi’n Bayerische Kammersängerin."),
   "https://www.gramilano.com/2011/01/welsh-soprano-dame-margaret-price-has-died-aged-69/")
_c("f15a-artsdesk-price", ("The Arts Desk", "The Arts Desk"), "Dame Margaret Price, 1941–2011: A soprano with a voice of liquid gold (29 January 2011)",
   ("David Nice, The Arts Desk", "David Nice, The Arts Desk"),
   ("Perhaps her greatest achievement on disc is Wagner’s Isolde, a role she would never have attempted in the theatre, with Carlos Kleiber, ‘one of "
    "the glories of recorded history’; she excelled in Mozart, and a distinguished voice coach singles out a radio broadcast of a Mozart mass as the "
    "most perfect piece of singing he has ever heard; her lyric voice stretched to Donna Anna in Don Giovanni; there was perfection in Verdi and in "
    "lieder, Strauss especially, and Nice names one of her Wigmore Hall recitals the single greatest song recital he has heard; she recorded Schubert "
    "songs with Wolfgang Sawallisch as her accompanist, among them The Shepherd on the Rock, with its part for clarinet beside voice and piano; Munich "
    "treasured her voice most consistently; in later years she bred dogs in a small Welsh seaside place.",
    "Efallai mai ei champ fwyaf ar record yw Isolde Wagner, rhan na fyddai byth wedi ei chynnig yn y theatr, gyda Carlos Kleiber, ‘un o ogoniannau "
    "hanes recordio’; rhagorai ym Mozart, a dywed hyfforddwr llais nodedig mai darllediad radio o offeren gan Mozart yw’r canu perffeithiaf a glywodd "
    "erioed; roedd perffeithrwydd yn ei Verdi a’i lieder, yn enwedig Strauss, a geilw Nice un o’i datganiadau yn Neuadd Wigmore y datganiad caneuon "
    "gorau a glywodd; recordiodd ganeuon Schubert gyda Wolfgang Sawallisch, yn eu plith The Shepherd on the Rock, gyda rhan i’r clarinét; München a "
    "drysorodd ei llais yn fwyaf cyson."),
   "https://theartsdesk.com/opera/dame-margaret-price-1941-2011")
_c("f15a-cm-price", ("BBC Music Magazine", "BBC Music Magazine"), "Greatest sopranos of all time: Margaret Price (1941–2011)",
   ("David Nice, classical-music.com", "David Nice, classical-music.com"),
   ("She owned one of the most sheerly beautiful soprano voices of the last half-century, equally at home in Mozart and Wagner, with equal command "
    "of Mozart, Wagner, Strauss, Verdi and lieder; she gave many Wigmore Hall recitals; in the 1990s she sang a Tove beyond compare in Schoenberg’s "
    "Gurrelieder in Paris; among her recordings are Schubert and Strauss lieder, Amelia in Verdi’s Un ballo in maschera and two discs of Mozart "
    "arias for RCA; in her own words: ‘I initially said no to Donna Anna in Don Giovanni because I thought it was too heavy … but in the end I "
    "accepted the part and it made my career.’",
    "Roedd ganddi un o’r lleisiau soprano harddaf yn yr hanner canrif ddiwethaf, yr un mor gartrefol ym Mozart a Wagner; rhoddodd lawer o ddatganiadau "
    "yn Neuadd Wigmore; yn y 1990au canodd Tove fythgofiadwy yn Gurrelieder Schoenberg ym Mharis; ymhlith ei recordiau mae lieder Schubert a Strauss, "
    "Amelia yn Un ballo in maschera Verdi a dwy ddisg o ariâu Mozart i RCA; yn ei geiriau ei hun, gwrthododd Donna Anna i ddechrau am ei bod yn rhy "
    "drom, ond derbyniodd y rhan yn y diwedd, ‘a gwnaeth fy ngyrfa’."),
   "https://www.classical-music.com/features/artists/margaret-price")
_c("f15a-dailypost-price", ("Daily Post", "Daily Post"), "Tributes to Dame Margaret Price",
   ("Daily Post (North Wales Live)", "Daily Post (North Wales Live)"),
   ("Her cousin Marteine Richards said she died at her home in the village of Moylgrove, near Cardigan, on Friday morning; her career took her to "
    "New York, Vienna, Paris and the Bavarian State Opera in Munich; Peter Karrie called her ‘a beacon for any Welsh music lover’ and her death ‘a "
    "great loss, not only for music in Wales, but across the world’; John Owen Jones spoke of someone who had contributed so much to the Welsh arts; "
    "she was described as having ‘one of the most beautiful, luminous voices ever to grace the opera and concert stages’; Anne Midgette wrote in the "
    "Washington Post that the role she was born to sing was Desdemona in Verdi’s Otello, and that seeing her in what was her début with the company, "
    "‘I thought she was radiant’.",
    "Dywedodd ei chyfnither Marteine Richards iddi farw yn ei chartref yn Nhrewyddel, ger Aberteifi, fore Gwener; aeth ei gyrfa â hi i Efrog Newydd, "
    "Fienna, Paris a München; galwodd Peter Karrie hi’n ‘oleufa i bob un sy’n caru cerddoriaeth Cymru’ a’i marw’n ‘golled fawr, nid yn unig i "
    "gerddoriaeth yng Nghymru, ond ar draws y byd’; dywedwyd bod ganddi ‘un o’r lleisiau harddaf a mwyaf disglair’ a welodd llwyfannau opera a "
    "chyngerdd erioed; ysgrifennodd Anne Midgette mai Desdemona oedd y rhan y ganed hi i’w chanu."),
   "https://www.dailypost.co.uk/news/local-news/tributes-to-dame-margaret-price-2737399")

ADD["person:margaret-price"] = dict(
    en=[
        "## Klemperer and Così",
        "Those quiet summers by the Pembrokeshire shore were a long way from the opera houses of Europe where her name was made. After her first Cherubino with Welsh National Opera in 1962 she joined the Royal Opera House that same year, at first in small roles.[[cite:f15a-gramilano-price]]",
        "One of the great conductors of the century took her side. Otto Klemperer supported the young singer and conducted her first recording of a major role in a complete opera: Fiordiligi in Mozart’s Così fan tutte.[[cite:f15a-gramilano-price]]",
        "With James Lockhart’s help she developed the luminous high register that made her one of the most popular lyric sopranos of the 1970s and 1980s.[[cite:f15a-gramilano-price]] She later admitted that she had at first said no to Donna Anna in Don Giovanni, thinking it too heavy for her: ‘but in the end I accepted the part and it made my career.’[[cite:f15a-cm-price]]",
        "## A Home Stage",
        "She did not enjoy travelling, and so she always kept a ‘home’ stage, where she stayed and sang for most of each year: first Covent Garden, then Cologne, and from 1971 the Bavarian State Opera in Munich, where she lived until she retired in 1999.[[cite:f15a-gramilano-price]]",
        "From there she went out as a guest to the great houses of the world, to New York, Vienna and Paris.[[cite:f15a-dailypost-price]] In Paris in the 1990s she sang Tove in Schoenberg’s Gurrelieder, a performance that critics would recall long afterwards with the deepest admiration.[[cite:f15a-cm-price]]",
        "Munich treasured her above all, and the Munich Opera gave her its own honour, the title of Bayerische Kammersängerin, Bavarian chamber singer.[[cite:f15a-artsdesk-price]][[cite:f15a-gramilano-price]]",
        "## Isolde and the Songs",
        "The critic David Nice wrote that she owned one of the most beautiful soprano voices of the last half-century, equally at home in Mozart and Wagner, and with equal command of Strauss, Verdi and German song.[[cite:f15a-cm-price]]",
        "Perhaps her greatest achievement on record was a part she would never have sung in the theatre: Wagner’s Isolde, with Carlos Kleiber, ‘one of the glories of recorded history’. A distinguished voice coach once singled out a radio broadcast of a Mozart mass sung by her as the most perfect piece of singing he had ever heard.[[cite:f15a-artsdesk-price]]",
        "She was a singer of songs as much as of operas. Nice called one of her many recitals at the Wigmore Hall in London the greatest song recital he had ever heard, and she recorded Schubert with Wolfgang Sawallisch at the piano, among them The Shepherd on the Rock, with its part for clarinet beside the voice.[[cite:f15a-artsdesk-price]][[cite:f15a-cm-price]]",
        "## Mourned at Home",
        "She died in January 2011 at her home in Moylgrove, Trewyddel, near Cardigan, the village of her family’s summers.[[cite:f15a-dailypost-price]] It was said of her that she had ‘one of the most beautiful, luminous voices ever to grace the opera and concert stages’.[[cite:f15a-dailypost-price]]",
        "In America Anne Midgette wrote in the Washington Post that the role Margaret Price was born to sing was Desdemona, and remembered seeing her in what turned out to be her début with the company: ‘I thought she was radiant.’[[cite:f15a-dailypost-price]]",
        "In Wales the singer Peter Karrie called her ‘a beacon for any Welsh music lover’, and her death ‘a great loss, not only for music in Wales, but across the world’.[[cite:f15a-dailypost-price]] The girl from Blackwood who had once meant to teach biology had carried the voice of Wales to the great stages of the world, and then come home to its western shore.[[cite:f15a-gramilano-price]]",
    ],
    cy=[
        "## Klemperer a Così",
        "Roedd yr hafau tawel hynny ar lan môr Penfro ymhell o dai opera Ewrop lle gwnaed ei henw. Ar ôl ei Cherubino cyntaf gydag Opera Cenedlaethol Cymru yn 1962 ymunodd â’r Tŷ Opera Brenhinol yr un flwyddyn, mewn rhannau bychain i ddechrau.[[cite:f15a-gramilano-price]]",
        "Safodd un o arweinyddion mawr y ganrif o’i phlaid. Cefnogodd Otto Klemperer y gantores ifanc ac arwain ei recordiad cyntaf o brif ran mewn opera gyflawn: Fiordiligi yn Così fan tutte Mozart.[[cite:f15a-gramilano-price]]",
        "Gyda chymorth James Lockhart datblygodd y llais uchel disglair a’i gwnaeth yn un o sopranos telynegol mwyaf poblogaidd y 1970au a’r 1980au.[[cite:f15a-gramilano-price]] Cyfaddefodd yn ddiweddarach iddi wrthod Donna Anna yn Don Giovanni i ddechrau, gan feddwl ei bod yn rhy drom iddi: ‘ond yn y diwedd derbyniais y rhan a gwnaeth fy ngyrfa.’[[cite:f15a-cm-price]]",
        "## Llwyfan cartref",
        "Nid oedd yn hoffi teithio, ac felly cadwai lwyfan ‘cartref’ bob amser, lle arhosai a chanu am y rhan fwyaf o bob blwyddyn: Covent Garden yn gyntaf, yna Köln, ac o 1971 Opera Talaith Bafaria ym München, lle bu’n byw nes iddi ymddeol yn 1999.[[cite:f15a-gramilano-price]]",
        "Oddi yno âi’n westai i dai mawr y byd, i Efrog Newydd, Fienna a Pharis.[[cite:f15a-dailypost-price]] Ym Mharis yn y 1990au canodd Tove yn Gurrelieder Schoenberg, perfformiad y byddai beirniaid yn ei gofio’n hir wedyn gyda’r edmygedd dyfnaf.[[cite:f15a-cm-price]]",
        "München a’i trysorodd yn fwy na’r un, a rhoddodd Opera München ei hanrhydedd ei hun iddi, y teitl Bayerische Kammersängerin, cantores siambr Bafaria.[[cite:f15a-artsdesk-price]][[cite:f15a-gramilano-price]]",
        "## Isolde a’r caneuon",
        "Ysgrifennodd y beirniad David Nice fod ganddi un o leisiau soprano harddaf yr hanner canrif ddiwethaf, yr un mor gartrefol ym Mozart a Wagner, a’r un mor feistrolgar yn Strauss, Verdi a chân Almaeneg.[[cite:f15a-cm-price]]",
        "Efallai mai ei champ fwyaf ar record oedd rhan na fyddai byth wedi ei chanu yn y theatr: Isolde Wagner, gyda Carlos Kleiber, ‘un o ogoniannau hanes recordio’. Dywedodd hyfforddwr llais nodedig unwaith mai darllediad radio o offeren gan Mozart, a hithau’n canu, oedd y darn perffeithiaf o ganu a glywodd erioed.[[cite:f15a-artsdesk-price]]",
        "Roedd hi’n gantores caneuon gymaint ag operâu. Galwodd Nice un o’i datganiadau niferus yn Neuadd Wigmore yn Llundain y datganiad caneuon gorau a glywodd erioed, a recordiodd Schubert gyda Wolfgang Sawallisch wrth y piano, yn eu plith The Shepherd on the Rock, gyda’i rhan i’r clarinét wrth ochr y llais.[[cite:f15a-artsdesk-price]][[cite:f15a-cm-price]]",
        "## Galar gartref",
        "Bu farw ym mis Ionawr 2011 yn ei chartref yn Nhrewyddel, ger Aberteifi, pentref hafau ei theulu.[[cite:f15a-dailypost-price]] Dywedwyd amdani fod ganddi ‘un o’r lleisiau harddaf a mwyaf disglair a fu erioed ar lwyfannau opera a chyngerdd’.[[cite:f15a-dailypost-price]]",
        "Yn America ysgrifennodd Anne Midgette yn y Washington Post mai Desdemona oedd y rhan y ganed Margaret Price i’w chanu, a chofiai ei gweld yn yr hyn a fu, fel y deallodd wedyn, ei pherfformiad cyntaf gyda’r cwmni: ‘Roeddwn i’n meddwl ei bod hi’n ddisglair.’[[cite:f15a-dailypost-price]]",
        "Yng Nghymru galwodd y canwr Peter Karrie hi’n ‘oleufa i bob un sy’n caru cerddoriaeth Cymru’, a’i marw’n ‘golled fawr, nid yn unig i gerddoriaeth yng Nghymru, ond ar draws y byd’.[[cite:f15a-dailypost-price]] Roedd y ferch o’r Coed-duon a fwriadai unwaith ddysgu bioleg wedi cario llais Cymru i lwyfannau mawr y byd, ac yna wedi dod adref i’w glannau gorllewinol.[[cite:f15a-gramilano-price]]",
    ],
)

# ---------- Tsingtao ----------
_c("f15a-nam-swb", ("NAM", "NAM"), "The South Wales Borderers",
   ("National Army Museum", "Yr Amgueddfa Fyddin Genedlaethol"),
   ("Raised as the 24th Regiment of Foot; it fought at Abukir in 1801, gaining the sphinx on its badge; soldiers of the regiment won ten Victoria "
    "Crosses in the Zulu War of 1879, two at Isandlwana for trying to save the colour, the first posthumous awards of the cross, and seven for the "
    "defence of Rorke’s Drift; in 1873 the regimental depot moved to Brecon, and in the 1881 reforms it was renamed The South Wales Borderers, the "
    "county regiment for Monmouthshire, Breconshire, Radnorshire and Montgomeryshire; the 2nd Battalion served in the Third Burma War (1885) and "
    "the Boer War (1899–1902), including the battle of Elands River (1901), and garrisoned India, Burma, South Africa and China; in the First World War the 1st Battalion went to France in 1914 "
    "and stayed on the Western Front, while the 2nd joined the Japanese invasion of Tsingtao, landed at Gallipoli (1915) and served in France and "
    "Flanders (1916–18); the regiment raised 19 reserve, territorial and service battalions; a 2nd Battalion raised in 1804 fought in the Peninsular War and won nine battle honours, including Talavera (1809), Salamanca (1812) and Vitoria (1813); in 1922 the Prince of Wales became colonel-in-chief; in the Second World War the 2nd Battalion fought in Norway (1940) and was the only Welsh battalion to land on D-Day; in 1969 it joined The Welch Regiment to form The Royal "
    "Regiment of Wales; its story is kept at the Royal Welsh Museum in Brecon.",
    "Codwyd hi fel 24ain Gatrawd y Traed; enillodd ei milwyr ddeg Croes Fictoria yn Rhyfel y Zulu yn 1879, saith ohonynt am amddiffyn Rorke’s Drift; yn "
    "1873 symudodd y depo i Aberhonddu, ac yn 1881 cafodd yr enw The South Wales Borderers, catrawd sirol Mynwy, Brycheiniog, Maesyfed a Threfaldwyn; "
    "gwasanaethodd yr 2il Fataliwn yn Burma a Rhyfel y Boer ac yn India, De Affrica a Tsieina; yn y Rhyfel Byd Cyntaf ymunodd yr 2il â’r ymosodiad ar "
    "Tsingtao, glaniodd yn Gallipoli (1915) ac ymladd yn Ffrainc a Fflandrys (1916–18); codwyd 19 o fataliynau eraill; yn 1969 unodd â’r Gatrawd Gymreig "
    "i ffurfio Catrawd Frenhinol Cymru; cedwir ei hanes yn Amgueddfa’r Cymry Brenhinol yn Aberhonddu."),
   "https://www.nam.ac.uk/explore/south-wales-borderers")
_c("f15a-llt-swb", ("The Long, Long Trail", "The Long, Long Trail"), "The South Wales Borderers in the Great War",
   ("The Long, Long Trail: The British Army in the Great War", "The Long, Long Trail: The British Army in the Great War"),
   ("The 2nd Battalion was at Tientsin, China, in August 1914; it landed at Lao Shan Bay on 23 September 1914 for operations against the German "
    "territory of Tsingtao; it came home by way of Hong Kong to Plymouth early in 1915 and joined the 29th Division; it embarked at Avonmouth on 17 "
    "March 1915 for Gallipoli and landed at Cape Helles on 25 April 1915; on 11 January 1916 it moved to Egypt, landing at Alexandria, and on 10 "
    "March 1916 left for France, reaching Marseilles on 15 March; the 1st Battalion landed at Le Havre on 13 August 1914 and fought at Gheluvelt, "
    "where it has a memorial beside that of the 2nd Worcesters.",
    "Roedd yr 2il Fataliwn yn Tientsin, Tsieina, ym mis Awst 1914; glaniodd ym Mae Lao Shan ar 23 Medi 1914 i ymladd yn erbyn tiriogaeth Almaenig Tsingtao; "
    "daeth adref drwy Hong Kong i Plymouth ddechrau 1915 ac ymuno â’r 29ain Adran; hwyliodd o Avonmouth ar 17 Mawrth 1915 am Gallipoli a glanio ym Mhenrhyn "
    "Helles ar 25 Ebrill 1915; ar 11 Ionawr 1916 symudodd i’r Aifft, ac ar 10 Mawrth 1916 gadawodd am Ffrainc, gan gyrraedd Marseille ar 15 Mawrth; "
    "glaniodd yr 1af Fataliwn yn Le Havre ar 13 Awst 1914 ac ymladd yn Gheluvelt."),
   "https://www.longlongtrail.co.uk/army/regiments-and-corps/the-british-infantry-regiments-of-1914-1918/south-wales-borderers/")

ADD["battle:tsingtao1914"] = dict(
    en=[
        "## A Regiment of Brecon",
        "The men who won that honour came of an old and famous regiment. It had been raised as the 24th Regiment of Foot, and it carried a sphinx on its badge for its part in the fighting at Abukir in Egypt in 1801.[[cite:f15a-nam-swb]]",
        "A second battalion raised in 1804 fought through the Peninsular War against Napoleon’s armies and won nine battle honours, among them Talavera in 1809, Salamanca in 1812 and Vitoria in 1813.[[cite:f15a-nam-swb]]",
        "In the Zulu War of 1879 its soldiers won ten Victoria Crosses: two at Isandlwana, for trying to save the regiment’s colour, the first ever awarded after a soldier’s death, and seven for the defence of Rorke’s Drift.[[cite:f15a-nam-swb]]",
        "In 1873 the regiment’s depot moved to Brecon, and in the army reforms of 1881 it was given the name it carried to China: The South Wales Borderers, the county regiment of Monmouthshire, Breconshire, Radnorshire and Montgomeryshire.[[cite:f15a-nam-swb]]",
        "## Far From Home",
        "Its 2nd Battalion was used to long service far from Wales. It had fought in the Third Burma War in 1885 and in the Boer War, where it was at the battle of Elands River in 1901, and in the years before 1914 the regiment’s battalions took their turn on garrison duty in India, Burma, South Africa and China.[[cite:f15a-nam-swb]]",
        "When war broke out in August 1914 the battalion was at Tientsin in northern China, and from there it was sent against the German base. On 23 September it landed at Lao Shan Bay for the operations against Tsingtao.[[cite:f15a-llt-swb]]",
        "Meanwhile the 1st Battalion had landed at Le Havre on 13 August 1914 and gone to the Western Front, where it fought at Gheluvelt, so that within a few weeks the two battalions of the same Welsh regiment were fighting at opposite ends of the world. At Gheluvelt the 1st Battalion has its own memorial today, standing beside that of the 2nd Worcesters.[[cite:f15a-llt-swb]][[cite:f15a-nam-swb]]",
        "## From China to Gallipoli",
        "After the surrender of Tsingtao the 2nd Battalion came home by way of Hong Kong, reaching Plymouth early in 1915, and joined the new 29th Division.[[cite:f15a-llt-swb]]",
        "It did not stay long in England. On 17 March 1915 it embarked at Avonmouth for the Dardanelles, and on 25 April 1915 it landed at Cape Helles, at the tip of the Gallipoli peninsula, on the day of the first landings of that hard campaign.[[cite:f15a-llt-swb]]",
        "In January 1916 the battalion moved to Egypt, and in March it sailed from Alexandria for France, reaching Marseilles on 15 March. It served in France and Flanders from then until the very end of the war in 1918.[[cite:f15a-llt-swb]][[cite:f15a-nam-swb]]",
        "## The Regiment Remembered",
        "Across the war the South Wales Borderers raised nineteen more battalions of reserves, territorials and volunteers. In 1922 the Prince of Wales became the regiment’s colonel-in-chief, and in the Second World War its 2nd Battalion fought in Norway in 1940 and was the only Welsh battalion to land on D-Day. In 1969 the regiment joined with The Welch Regiment to form The Royal Regiment of Wales.[[cite:f15a-nam-swb]]",
        "Its story is kept today at the Royal Welsh Museum in Brecon, the town that became its home in 1873.[[cite:f15a-nam-swb]] Among the many honours on its colours, one word stands apart: TSINGTAO, won in the autumn of 1914 by Welsh soldiers in thin summer uniforms, fighting beside the army of Japan on the far side of the world.[[cite:b3l-nam-tsingtao]][[cite:b3l-sb-tsingtao]]",
    ],
    cy=[
        "## Catrawd Aberhonddu",
        "Deuai’r dynion a enillodd yr anrhydedd honno o gatrawd hen ac enwog. Fe’i codwyd fel 24ain Gatrawd y Traed, a chariai sffincs ar ei bathodyn am ei rhan yn yr ymladd yn Abukir yn yr Aifft yn 1801.[[cite:f15a-nam-swb]]",
        "Bu ail fataliwn, a godwyd yn 1804, yn ymladd drwy Ryfel y Penrhyn yn erbyn byddinoedd Napoleon ac enillodd naw anrhydedd brwydr, yn eu plith Talavera yn 1809, Salamanca yn 1812 a Vitoria yn 1813.[[cite:f15a-nam-swb]]",
        "Yn Rhyfel y Zulu yn 1879 enillodd ei milwyr ddeg Croes Fictoria: dwy yn Isandlwana, am geisio achub lliw’r gatrawd, y rhai cyntaf erioed a ddyfarnwyd ar ôl marw milwr, a saith am amddiffyn Rorke’s Drift.[[cite:f15a-nam-swb]]",
        "Yn 1873 symudodd depo’r gatrawd i Aberhonddu, ac yn niwygiadau’r fyddin yn 1881 rhoddwyd iddi’r enw a gariodd i Tsieina: The South Wales Borderers, catrawd sirol Mynwy, Brycheiniog, Maesyfed a Threfaldwyn.[[cite:f15a-nam-swb]]",
        "## Ymhell o gartref",
        "Roedd ei 2il Fataliwn yn gyfarwydd â gwasanaeth hir ymhell o Gymru. Bu’n ymladd yn Nhrydydd Rhyfel Burma yn 1885 ac yn Rhyfel y Boer, lle bu ym mrwydr Elands River yn 1901, ac yn y blynyddoedd cyn 1914 cymerai bataliynau’r gatrawd eu tro ar ddyletswydd garsiwn yn India, Burma, De Affrica a Tsieina.[[cite:f15a-nam-swb]]",
        "Pan dorrodd y rhyfel ym mis Awst 1914 roedd y bataliwn yn Tientsin yng ngogledd Tsieina, ac oddi yno fe’i hanfonwyd yn erbyn y ganolfan Almaenig. Ar 23 Medi glaniodd ym Mae Lao Shan ar gyfer yr ymgyrch yn erbyn Tsingtao.[[cite:f15a-llt-swb]]",
        "Yn y cyfamser roedd yr 1af Fataliwn wedi glanio yn Le Havre ar 13 Awst 1914 a mynd i’r Ffrynt Gorllewinol, lle bu’n ymladd yn Gheluvelt, fel bod dau fataliwn yr un gatrawd Gymreig, o fewn ychydig wythnosau, yn ymladd ym mhen draw’r byd oddi wrth ei gilydd. Yn Gheluvelt mae gan yr 1af Fataliwn ei gofeb ei hun heddiw, yn sefyll wrth ochr cofeb yr 2nd Worcesters.[[cite:f15a-llt-swb]][[cite:f15a-nam-swb]]",
        "## O Tsieina i Gallipoli",
        "Wedi ildio Tsingtao daeth yr 2il Fataliwn adref drwy Hong Kong, gan gyrraedd Plymouth ddechrau 1915, ac ymuno â’r 29ain Adran newydd.[[cite:f15a-llt-swb]]",
        "Nid arhosodd yn hir yn Lloegr. Ar 17 Mawrth 1915 hwyliodd o Avonmouth am y Dardanelles, ac ar 25 Ebrill 1915 glaniodd ym Mhenrhyn Helles, ar flaen penrhyn Gallipoli, ar ddiwrnod glaniadau cyntaf yr ymgyrch galed honno.[[cite:f15a-llt-swb]]",
        "Ym mis Ionawr 1916 symudodd y bataliwn i’r Aifft, ac ym mis Mawrth hwyliodd o Alexandria am Ffrainc, gan gyrraedd Marseille ar 15 Mawrth. Gwasanaethodd yn Ffrainc a Fflandrys o hynny hyd ddiwedd un y rhyfel yn 1918.[[cite:f15a-llt-swb]][[cite:f15a-nam-swb]]",
        "## Cofio’r gatrawd",
        "Ar hyd y rhyfel cododd y South Wales Borderers bedwar ar bymtheg o fataliynau eraill o filwyr wrth gefn, tiriogaethwyr a gwirfoddolwyr. Yn 1922 daeth Tywysog Cymru yn gyrnol pennaf y gatrawd, ac yn yr Ail Ryfel Byd bu ei 2il Fataliwn yn ymladd yn Norwy yn 1940, a hwn oedd yr unig fataliwn Cymreig i lanio ar D-Day. Yn 1969 unodd y gatrawd â’r Gatrawd Gymreig i ffurfio Catrawd Frenhinol Cymru.[[cite:f15a-nam-swb]]",
        "Cedwir ei hanes heddiw yn Amgueddfa’r Cymry Brenhinol yn Aberhonddu, y dref a ddaeth yn gartref iddi yn 1873.[[cite:f15a-nam-swb]] Ymhlith yr holl anrhydeddau ar ei lliwiau, mae un gair ar wahân: TSINGTAO, a enillwyd yn hydref 1914 gan filwyr o Gymru mewn gwisgoedd haf tenau, yn ymladd ochr yn ochr â byddin Japan ar ochr draw’r byd.[[cite:b3l-nam-tsingtao]][[cite:b3l-sb-tsingtao]]",
    ],
)

# ---------- Camddwr ----------
_c("f15a-lloyd2-carn", _LS, "The Norman Conquest, first stage, vol. II, pp. 376–378 and 392–394", _LLOYD2,
   ("Caradog ap Gruffudd ap Rhydderch, of the line of Rhydderch ab Iestyn, which was shut out of Deheubarth, held Gwynllŵg and Upper Gwent; Bleddyn "
    "ruled twelve years not ingloriously, defended his crown at Mechain in 1070, and belonged to the gentle and high-minded type of ruler of Hywel "
    "the Good; the Chronicle of the Princes, keeping a Llanbadarn record, calls him ‘the mildest and most clement of kings’, gentle to his kinsmen, "
    "defender of widows, orphans and the weak, ‘terrible in war, but in peace beloved’; he is one of the very few Welsh princes known to have amended "
    "the law of Hywel; he founded a dynasty in Powys that lasted until the fourteenth century; in 1081 Caradog ap Gruffudd tried to conquer "
    "Deheubarth, and Rhys ap Tewdwr was forced to take refuge at St Davids, where Gruffudd ap Cynan joined him at Porth Clais with troops from "
    "Ireland; the host marched out with the blessing of Bishop Sulien and his clergy and at the close of the day came upon the enemy’s camp at "
    "Mynydd Carn, a spot not identified, though it cannot have been far from the borders of Dyfed; the victory disposed of Caradog and firmly "
    "established Rhys upon his throne; Gruffudd had sailed from Waterford harbour; Rhys ap Tewdwr was a great-grandson of Einon ab Owain ap Hywel Dda; the poem of Meilyr Brydydd on the battle is the earliest piece of Welsh verse that can be dated by its "
    "allusions; in 1081 William the Conqueror made his one visit to Wales, as far as St Davids, a pilgrimage according to the monks of St Davids, though Lloyd thought his real motive was to impress the chieftains of South Wales.",
    "Daliai Caradog ap Gruffudd ap Rhydderch, o linach Rhydderch ab Iestyn, Wynllŵg a Gwent Uwch Coed; ‘y mwyaf tirion a’r mwyaf trugarog o frenhinoedd’ "
    "oedd Bleddyn yn ôl y Brut, ‘ofnadwy mewn rhyfel, ond annwyl mewn heddwch’; un o’r ychydig dywysogion a ddiwygiodd gyfraith Hywel; sefydlodd linach "
    "ym Mhowys a barhaodd hyd y bedwaredd ganrif ar ddeg; yn 1081 bu raid i Rys ap Tewdwr gilio i Dyddewi, lle ymunodd Gruffudd ap Cynan ag ef ym Mhorth "
    "Clais gyda milwyr o Iwerddon; gyda bendith yr Esgob Sulien daethant at wersyll y gelyn ym Mynydd Carn; sefydlodd y fuddugoliaeth Rys ar ei orsedd; "
    "cerdd Meilyr Brydydd yw’r gerdd Gymraeg gynharaf y gellir ei dyddio; yn 1081 daeth Gwilym y Gorchfygwr i Dyddewi."),
   _LL2)

ADD["battle:camddwr"] = dict(
    en=[
        "## Mynydd Carn",
        "Rhys ap Tewdwr’s reign did not begin in peace. In 1081 Caradog ap Gruffudd, who had stood against Rhys and Rhydderch at Camddwr, tried to conquer Deheubarth, and Rhys was pressed so hard that he had to take refuge in the church of St Davids.[[cite:f15a-lloyd2-carn]]",
        "Caradog came of the line of Rhydderch ab Iestyn, which had been shut out of Deheubarth, and from his lands in Gwynllŵg and Upper Gwent he had since become lord of Morgannwg as well.[[cite:f15a-lloyd2-carn]]",
        "At Porth Clais, near St Davids, Rhys was joined by Gruffudd ap Cynan, who had sailed from Waterford with troops from Ireland. The host marched out with the blessing of Bishop Sulien and his clergy, and at the close of the day came upon the enemy’s camp at Mynydd Carn, a place whose site has never been found, though it surely cannot have been far from the borders of Dyfed.[[cite:f15a-lloyd2-carn]]",
        "The victory there ended the hopes of Caradog and set Rhys firmly upon his throne. The poet Meilyr Brydydd sang of it, and his poem is the earliest piece of Welsh verse that can be dated by what it tells of its own day.[[cite:f15a-lloyd2-carn]]",
        "## The King Who Came to Dewi",
        "The same year brought a stranger to St Davids. In 1081 William the Conqueror made his one visit to Wales, and came as far as Dewi’s church. The monks of St Davids remembered his journey as a pilgrimage, made out of respect for their saint.[[cite:f15a-lloyd2-carn]]",
        "Lloyd thought that the king came rather to impress the rulers of South Wales with his power. Whatever his true purpose may have been, Rhys ap Tewdwr kept his kingdom, and the line of Hywel Dda ruled Deheubarth again.[[cite:f15a-lloyd2-carn]]",
        "## The Mildest of Kings",
        "All these struggles had followed from the death of one man, and the chronicle kept his memory with honour. Bleddyn ap Cynfyn had ruled for twelve years, and in 1070 he had defended his crown in the battle of Mechain.[[cite:f15a-lloyd2-carn]]",
        "The Chronicle of the Princes, keeping a record made at Llanbadarn, called him ‘the mildest and most clement of kings’. He was gentle to his kinsmen, the defender of widows and orphans and the weak, the support of the wise, open-handed to all, ‘terrible in war, but in peace beloved’.[[cite:f15a-lloyd2-carn]]",
        "Lloyd added that he was one of the very few Welsh princes known to have brought amendments into the law of Hywel, solid proof of his care for his people, and that he founded a dynasty in Powys which lasted until the fourteenth century.[[cite:f15a-lloyd2-carn]]",
        "## The Ford of the Cavalry",
        "Where Camddwr itself was fought, the chronicle does not say. But Samuel Lewis, writing in 1849, placed the battle in the parish of Llanddewi Brefi, where one township was called Doethïe-Camddwr after the stream.[[cite:f15a-lewis-brefi]]",
        "There, he tells, the sons of Cadwgan crossed the Camddwr by a ford still called Rhyd-y-Meirch, ‘the ford of the cavalry’, and on the western bank were the remains of a military work called Castell, which Rhys and Rhydderch had made on that occasion.[[cite:f15a-lewis-brefi]]",
        "If Lewis was right, the princes of the south made their stand by a winding mountain stream in the heart of Ceredigion, not far from the hill where Dewi had preached, and the names of ford and fort kept the memory of that crowded year for nearly eight hundred years.[[cite:f15a-lewis-brefi]][[cite:b3e-morgan-camddwr]]",
    ],
    cy=[
        "## Mynydd Carn",
        "Ni ddechreuodd teyrnasiad Rhys ap Tewdwr mewn heddwch. Yn 1081 ceisiodd Caradog ap Gruffudd, a safodd yn erbyn Rhys a Rhydderch yn y Camddwr, oresgyn Deheubarth, a gwasgwyd Rhys mor galed nes bu raid iddo gilio i eglwys Tyddewi.[[cite:f15a-lloyd2-carn]]",
        "Deuai Caradog o linach Rhydderch ab Iestyn, a gaewyd allan o Ddeheubarth, ac o’i diroedd yng Ngwynllŵg a Gwent Uwch Coed roedd wedi dod yn arglwydd Morgannwg hefyd erbyn hyn.[[cite:f15a-lloyd2-carn]]",
        "Ym Mhorth Clais, ger Tyddewi, ymunodd Gruffudd ap Cynan â Rhys, wedi hwylio o Waterford gyda milwyr o Iwerddon. Aeth y llu allan gyda bendith yr Esgob Sulien a’i glerigwyr, ac ar ddiwedd y dydd daethant at wersyll y gelyn ym Mynydd Carn, lle na chafwyd hyd i’w safle erioed, er na all yn sicr fod ymhell o derfynau Dyfed.[[cite:f15a-lloyd2-carn]]",
        "Rhoddodd y fuddugoliaeth yno ben ar obeithion Caradog a gosod Rhys yn gadarn ar ei orsedd. Canodd y bardd Meilyr Brydydd amdani, a’i gerdd ef yw’r darn cynharaf o farddoniaeth Gymraeg y gellir ei ddyddio wrth yr hyn a ddywed am ei ddydd ei hun.[[cite:f15a-lloyd2-carn]]",
        "## Y brenin a ddaeth at Ddewi",
        "Daeth yr un flwyddyn â dieithryn i Dyddewi. Yn 1081 gwnaeth Gwilym y Gorchfygwr ei unig ymweliad â Chymru, a daeth cyn belled ag eglwys Dewi. Cofiai mynaich Tyddewi ei daith fel pererindod, a wnaed o barch i’w sant.[[cite:f15a-lloyd2-carn]]",
        "Barnai Lloyd mai dod i ddangos ei rym i lywodraethwyr De Cymru a wnaeth y brenin yn hytrach. Beth bynnag oedd ei wir amcan, cadwodd Rhys ap Tewdwr ei deyrnas, a llinach Hywel Dda a lywodraethai Ddeheubarth unwaith eto.[[cite:f15a-lloyd2-carn]]",
        "## Y mwyaf tirion o frenhinoedd",
        "Roedd yr holl ymrafael hwn wedi dilyn o farwolaeth un gŵr, a chadwodd y cronicl ei gof yn anrhydeddus. Roedd Bleddyn ap Cynfyn wedi teyrnasu am ddeuddeng mlynedd, ac yn 1070 roedd wedi amddiffyn ei goron ym mrwydr Mechain.[[cite:f15a-lloyd2-carn]]",
        "Galwodd Brut y Tywysogion, gan gadw cofnod a wnaed yn Llanbadarn, ef yn ‘y mwyaf tirion a’r mwyaf trugarog o frenhinoedd’. Roedd yn dyner wrth ei geraint, yn amddiffynnydd gweddwon ac amddifaid a’r gwan, yn gynhaliaeth i’r doethion, yn hael wrth bawb, ‘ofnadwy mewn rhyfel, ond annwyl mewn heddwch’.[[cite:f15a-lloyd2-carn]]",
        "Ychwanegodd Lloyd ei fod yn un o’r ychydig iawn o dywysogion Cymru y gwyddys iddynt ddiwygio cyfraith Hywel, prawf cadarn o’i ofal dros ei bobl, ac iddo sefydlu llinach ym Mhowys a barhaodd hyd y bedwaredd ganrif ar ddeg.[[cite:f15a-lloyd2-carn]]",
        "## Rhyd-y-Meirch",
        "Ble yn union yr ymladdwyd y Camddwr, nid yw’r cronicl yn dweud. Ond gosododd Samuel Lewis, gan ysgrifennu yn 1849, y frwydr ym mhlwyf Llanddewi Brefi, lle gelwid un drefgordd yn Doethïe-Camddwr ar ôl y nant.[[cite:f15a-lewis-brefi]]",
        "Yno, meddai, croesodd meibion Cadwgan y Camddwr wrth ryd a elwid o hyd yn Rhyd-y-Meirch, ac ar y lan orllewinol roedd olion amddiffynfa o’r enw Castell, a godwyd gan Rhys a Rhydderch y pryd hwnnw.[[cite:f15a-lewis-brefi]]",
        "Os oedd Lewis yn iawn, safodd tywysogion y de wrth nant fynydd droellog yng nghanol Ceredigion, heb fod ymhell o’r bryn lle pregethodd Dewi, a chadwodd enwau’r rhyd a’r gaer y cof am y flwyddyn lawn honno am bron wyth gan mlynedd.[[cite:f15a-lewis-brefi]][[cite:b3e-morgan-camddwr]]",
    ],
)

# ---------- Richard Roberts ----------
_c("f15a-gg-roberts", ("Grace’s Guide", "Grace’s Guide"), "Richard Roberts (1789–1864)",
   ("Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History"),
   ("Born on 22 April 1789 at Carreghofa, Llanymynech; educated by the parish priest, he worked for a boatman on the Ellesmere Canal and in the "
    "limestone quarries, and had some instruction in drawing from Robert Baugh, a road surveyor working under Thomas Telford; in 1809 a pattern-maker "
    "at Bradley Iron Works, Staffordshire, and about 1813 in the pattern shop of the Horseley Ironworks, Tipton; drawn for the militia, he went to "
    "Liverpool and Manchester and in 1814, with the militia still seeking him, walked to London with Francis Lewis and Murgatroyd, who both later worked for him, working for Holtzapffel and Deyerlein and then for Henry Maudslay as a fitter and turner, "
    "absorbing his master’s belief in accurate machine tools; in 1816 he set up at 15 Deansgate, Manchester, with a single lathe and drilling machine "
    "upstairs, driven by a big wheel in the basement; his first machine tool was a gear-cutting machine, and his use of rotary cutters is one of the "
    "earliest records of a milling cutter in engineering; in 1817 he made a lathe to turn work six feet long, with a back gear and a sliding saddle "
    "driven by a screw, and a planing machine for flat surfaces, which before had been made by hand with hammers, chisels, files and scrapers; in 1822 "
    "he patented an iron power loom, made at 4,000 a year by 1825; in 1824 he invented the self-acting spinning mule, patented in March 1825, and "
    "his improved patent of 1830 established the principle on which self-actors were built for over a century; the machines were made in hundreds, "
    "with templates and gauges to standardise production; in 1825 he invented a slotting machine for key-ways; his work influenced Joseph Whitworth; "
    "in 1826 the firms were joined as Sharp, Roberts and Co, later well known for locomotives; Charles Beyer joined the firm in 1834; a founder member "
    "of the Manchester Mechanics’ Institute in 1824; in 1847 he patented machines for punching metal plates, one of them with a series of punches "
    "controlled by a Jacquard system, used first on the tubes for the Conwy railway bridge and then for Stephenson’s bridge over the Menai.",
    "Ganed 22 Ebrill 1789 yng Ngharreghwfa, Llanymynech; gweithiodd i gychwr ar Gamlas Ellesmere ac yn y chwareli calch, a chafodd wersi arlunio gan Robert "
    "Baugh, syrfëwr ffyrdd dan Thomas Telford; yn 1809 gwneuthurwr patrymau yng ngwaith haearn Bradley, a thua 1813 yng ngwaith Horseley, Tipton; yn 1814 "
    "cerddodd i Lundain, a gweithio i Henry Maudslay; yn 1816 sefydlodd yn 15 Deansgate gydag un turn a pheiriant drilio i fyny’r grisiau, a’u gyrru gan "
    "olwyn fawr yn y seler; ei beiriant cyntaf oedd peiriant torri gêr, ymhlith y torwyr melino cynharaf; yn 1817 turn chwe throedfedd a pheiriant plaenio; "
    "yn 1822 gwŷdd haearn, 4,000 y flwyddyn erbyn 1825; yn 1824 y mul hunanweithiol, patent Mawrth 1825, a’r patent gwell yn 1830 yn sylfaen am dros ganrif; "
    "yn 1826 Sharp, Roberts and Co, enwog yn ddiweddarach am locomotifau; yn 1847 peiriannau pwnsio platiau dan reolaeth system Jacquard, a ddefnyddiwyd "
    "gyntaf ar diwbiau pont reilffordd Conwy ac yna ar bont Stephenson dros y Fenai."),
   "https://www.gracesguide.co.uk/Richard_Roberts")

ADD["person:richard-roberts-engineer"] = dict(
    en=[
        "## From the Canal to the Workshop",
        "The canal and the quarries were the boy’s first school, but he had another teacher too. Robert Baugh, a road surveyor working under Thomas Telford, gave him lessons in drawing, the skill on which every engineer depends.[[cite:f15a-gg-roberts]]",
        "In 1809 he went to work as a pattern-maker at the Bradley Iron Works in Staffordshire, and about 1813 he was put in charge in the pattern shop of the Horseley Ironworks at Tipton, where he learned turning, wheel-making and the mending of mill work.[[cite:f15a-gg-roberts]]",
        "When he was drawn for the militia he went to Liverpool, and, finding no work there, moved to Manchester to work as a turner for a cabinet-maker, and then to Salford. In 1814, with the militia still seeking him, he walked to London with two friends, Francis Lewis and Murgatroyd, who both later worked for him.[[cite:f15a-gg-roberts]]",
        "In London he worked first for Holtzapffel and Deyerlein, and then for the great Henry Maudslay, as a fitter and turner. From Maudslay he took the lesson that shaped his life: that accurate machine tools could do what had once been done only by hand.[[cite:f15a-gg-roberts]]",
        "## Machines That Made Machines",
        "His first workshop in Deansgate was small indeed: a single lathe and a drilling machine upstairs, driven by a big wheel in the basement. The first machine he built there was one for cutting the teeth of gear wheels, and his use of rotary cutters is one of the earliest records of a milling cutter in engineering.[[cite:f15a-gg-roberts]]",
        "In 1817 he made a lathe that could turn work six feet long, with a back gear to give more speeds and a sliding saddle driven by a screw to carry the tool along the work. The same year he built a planing machine for making flat surfaces, which until then fitters had laboured over by hand with hammers, chisels, files and scrapers.[[cite:f15a-gg-roberts]]",
        "In 1825 he invented a slotting machine to cut key-ways in gears and pulleys. His tools were copied and admired, and they shaped the work of later engineers such as Joseph Whitworth when he came to Manchester.[[cite:f15a-gg-roberts]]",
        "## The Self-Acting Mule",
        "In 1822 he patented a power loom made entirely of iron, so precisely built that it could run at high speed, and by 1825 they were being turned out at 4,000 a year.[[cite:f15a-gg-roberts]]",
        "His most famous machine followed. In 1824 he invented the self-acting spinning mule, which he patented in March 1825, and his improved patent of 1830 set down the principle on which self-acting mules were built for more than a century. They were made in hundreds, and Roberts used templates and gauges so that each one was made the same.[[cite:f15a-gg-roberts]]",
        "## Bridges to Môn",
        "In 1826 his partnership with Thomas Sharp became Sharp, Roberts and Company, a firm that grew famous for its locomotives, and in 1834 the young Charles Beyer joined it.[[cite:f15a-gg-roberts]]",
        "One of his inventions came home to Wales. In 1847 he patented machines for punching holes in metal plates, one of them with a whole row of punches whose action was set, like a loom’s pattern, by a Jacquard control.[[cite:f15a-gg-roberts]]",
        "His machines were used first on the great iron tubes of the railway bridge at Conwy, and then on Robert Stephenson’s bridge over the Menai.[[cite:f15a-gg-roberts]] So the toll-keeper’s son from Llanymynech, who had learned his trade on a Welsh canal, helped to build the bridges that carry the railway across the waters of north Wales to Conwy and to Môn.",
    ],
    cy=[
        "## O’r gamlas i’r gweithdy",
        "Y gamlas a’r chwareli oedd ysgol gyntaf y bachgen, ond roedd ganddo athro arall hefyd. Rhoddodd Robert Baugh, syrfëwr ffyrdd a weithiai dan Thomas Telford, wersi arlunio iddo, y ddawn y mae pob peiriannydd yn dibynnu arni.[[cite:f15a-gg-roberts]]",
        "Yn 1809 aeth i weithio’n wneuthurwr patrymau yng Ngwaith Haearn Bradley yn Swydd Stafford, a thua 1813 rhoddwyd ef yng ngofal siop batrymau Gwaith Haearn Horseley yn Tipton, lle dysgodd durnio, gwneud olwynion a thrwsio peiriannau melinau.[[cite:f15a-gg-roberts]]",
        "Pan dynnwyd ei enw i’r milisia aeth i Lerpwl, ac, wedi methu cael gwaith yno, symudodd i Fanceinion i weithio’n durniwr i wneuthurwr dodrefn, ac yna i Salford. Yn 1814, a’r milisia’n dal i chwilio amdano, cerddodd i Lundain gyda dau gyfaill, Francis Lewis a Murgatroyd, a fu’n gweithio iddo yn nes ymlaen.[[cite:f15a-gg-roberts]]",
        "Yn Llundain gweithiodd yn gyntaf i Holtzapffel a Deyerlein, ac yna i’r enwog Henry Maudslay, yn ffitiwr ac yn durniwr. Gan Maudslay y cafodd y wers a luniodd ei fywyd: y gallai offer peiriant cywir wneud yr hyn a wnaed gynt â llaw yn unig.[[cite:f15a-gg-roberts]]",
        "## Peiriannau i wneud peiriannau",
        "Bychan iawn oedd ei weithdy cyntaf yn Deansgate: un turn a pheiriant drilio i fyny’r grisiau, a’u gyrru gan olwyn fawr yn y seler. Y peiriant cyntaf a adeiladodd yno oedd un i dorri dannedd olwynion gêr, ac mae ei ddefnydd o dorwyr cylchdro yn un o’r cofnodion cynharaf o dorrwr melino mewn peirianneg.[[cite:f15a-gg-roberts]]",
        "Yn 1817 gwnaeth durn a allai durnio gwaith chwe throedfedd o hyd, gydag ôl-gêr i roi mwy o gyflymderau a chyfrwy llithr a yrrid gan sgriw i gludo’r offeryn ar hyd y gwaith. Yr un flwyddyn adeiladodd beiriant plaenio i wneud arwynebau gwastad, a fu cyn hynny’n llafur llaw i’r ffitwyr gyda morthwylion, cynion, ffeiliau a chrafwyr.[[cite:f15a-gg-roberts]]",
        "Yn 1825 dyfeisiodd beiriant slotio i dorri rhigolau allwedd mewn gêrs a phwlïau. Copïwyd ac edmygwyd ei offer, a buont yn ddylanwad ar beirianwyr diweddarach megis Joseph Whitworth pan ddaeth i Fanceinion.[[cite:f15a-gg-roberts]]",
        "## Y mul hunanweithiol",
        "Yn 1822 cafodd batent ar wŷdd pŵer wedi ei wneud yn gyfan gwbl o haearn, wedi ei adeiladu mor fanwl fel y gallai redeg yn gyflym iawn, ac erbyn 1825 roeddent yn cael eu cynhyrchu ar gyfradd o 4,000 y flwyddyn.[[cite:f15a-gg-roberts]]",
        "Dilynodd ei beiriant enwocaf. Yn 1824 dyfeisiodd y mul nyddu hunanweithiol, a gafodd batent ym mis Mawrth 1825, a gosododd ei batent gwell yn 1830 yr egwyddor yr adeiladwyd mulod hunanweithiol arni am fwy na chanrif. Fe’u gwnaed wrth y cannoedd, a defnyddiai Roberts dempledi a mesuryddion fel bod pob un yr un fath.[[cite:f15a-gg-roberts]]",
        "## Pontydd i Fôn",
        "Yn 1826 daeth ei bartneriaeth â Thomas Sharp yn Sharp, Roberts and Company, cwmni a ddaeth yn enwog am ei locomotifau, ac yn 1834 ymunodd y Charles Beyer ifanc ag ef.[[cite:f15a-gg-roberts]]",
        "Daeth un o’i ddyfeisiadau adref i Gymru. Yn 1847 cafodd batent ar beiriannau i bwnsio tyllau mewn platiau metel, un ohonynt â rhes gyfan o bwnsiau y gosodid eu gwaith, fel patrwm gwŷdd, gan reolaeth Jacquard.[[cite:f15a-gg-roberts]]",
        "Defnyddiwyd ei beiriannau yn gyntaf ar diwbiau haearn mawr y bont reilffordd yng Nghonwy, ac yna ar bont Robert Stephenson dros y Fenai.[[cite:f15a-gg-roberts]] Felly helpodd mab ceidwad y tollborth o Lanymynech, a ddysgodd ei grefft ar gamlas yng Nghymru, i adeiladu’r pontydd sy’n cludo’r rheilffordd dros ddyfroedd gogledd Cymru i Gonwy ac i Fôn.",
    ],
)

# ---------- Mwrog ----------
_c("f15a-cpat-llanfwrog", ("CPAT", "CPAT"), "Denbighshire Churches Survey: Church of St Mwrog, Llanfwrog (HER 16951)",
   ("Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys"),
   ("St Mwrog’s church stands on an eminence projecting into a valley less than a mile south of Ruthin; a double-naved church whose nave and chancel "
    "are a fifteenth-century addition to a church of unknown date, largely rebuilt in the nineteenth century, keeping its west tower, probably of "
    "the fourteenth century; the nave and chancel roof appears original; remnants of a sub-circular churchyard with early memorials; the location, "
    "dedication and shape of the churchyard signal an early medieval origin, and a seventh-century date has been suggested because Mwrog was then "
    "active; in the Norwich Taxatio of 1254 the church ‘de Lammitant’ was valued at 13s 4d, and in the Taxatio of 1291 ‘Lanmurrock’ at £4 0s 10d; "
    "Glynne found a whitewashed church with late Perpendicular windows and barn-like roofs; J. D. Sedding of Bristol restored it in 1869–70 at a cost "
    "of £1,300, rebuilding the north aisle, renewing the windows, restoring the chancel with a low screen modelled on its predecessor, removing the "
    "box pews and a west gallery, raising the nave roof by 18 inches and making the base of the tower a vestry; the tower was restored in 1906 for "
    "£100; Hubbard found the Perpendicular tracery of a type alien to the region.",
    "Saif eglwys Mwrog ar godiad tir yn ymwthio i ddyffryn lai na milltir i’r de o Ruthun; eglwys ddeu-gorff, gyda thŵr gorllewinol o’r bedwaredd ganrif ar "
    "ddeg yn ôl pob tebyg; mae’r safle, y cysegriad a siâp y fynwent yn awgrymu tarddiad yn yr Oesoedd Canol cynnar; yn Nhrethiad Norwich 1254 prisiwyd "
    "eglwys ‘de Lammitant’ yn 13s 4c, ac yn Nhrethiad 1291 ‘Lanmurrock’ yn £4 0s 10c; adferodd J. D. Sedding o Fryste hi yn 1869–70 am £1,300, gan ailgodi’r "
    "eil ogleddol, adnewyddu’r ffenestri, codi sgrin isel, symud y côr-seddau a’r oriel, a chodi to’r corff 18 modfedd; adferwyd y tŵr yn 1906 am £100."),
   "https://cpat.org.uk/Archive/churches/denbigh/16951.htm")
_c("f15a-cadw-llanfwrog", ("Cadw", "Cadw"), "Church of St Mwrog, Llanfwrog, Ruthin (listed building 890)",
   ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn Adeiladau Rhestredig"),
   ("Grade II*, designated 24 October 1950; in a prominent raised position in the centre of the village; of the Denbighshire twin-chamber type: the "
    "original nave and chancel were aligned with the west tower, probably of the fourteenth century, which holds the original entrance, and an aisle "
    "added to the south, probably in the fifteenth century, later became the nave and chancel; restored in 1869–70 by John Dando Sedding of Bristol; "
    "built of unusually large blocks of roughly coursed stone; a massive embattled tower of three stages, with its original shallow-pointed doorway "
    "of hollow-moulded red sandstone; inside, a three-bay arcade of red sandstone on piers of four clustered shafts, a medieval seven-bay "
    "arched-brace roof over nave and chancel with two tiers of curved windbraces, and a fine medieval tower arch with four orders of red sandstone "
    "mouldings; the south porch keeps some seventeenth-century features.",
    "Gradd II*, dynodwyd 24 Hydref 1950; mewn safle uchel amlwg yng nghanol y pentref; o’r math dwy-siambr sy’n nodweddiadol o Sir Ddinbych: roedd y corff a’r "
    "gangell wreiddiol yn unol â’r tŵr gorllewinol, o’r bedwaredd ganrif ar ddeg yn ôl pob tebyg, ac ychwanegwyd eil i’r de yn y bymthegfed ganrif; tŵr "
    "cadarn tri llawr â bylchfuriau; arcêd tri bwa o dywodfaen coch, to bwa-brês canoloesol saith bae, a bwa tŵr canoloesol gwych."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=890")

ADD["person:mwrog"] = dict(
    en=[
        "## The Church on the Hill",
        "Far from Scotland, Mwrog’s own home was the hill above Ruthin. His church stands on a rise that juts out into the valley, less than a mile south of the town, and the remains of a roughly round churchyard can still be traced around it.[[cite:f15a-cpat-llanfwrog]]",
        "The site, the name and the round churchyard all point to a church founded early in the Middle Ages, and a date in the seventh century has been suggested, as the time when Mwrog was at work.[[cite:f15a-cpat-llanfwrog]]",
        "The church appears in the great tax lists of the medieval Church. In the Norwich Taxation of 1254 the church ‘de Lammitant’ was valued at 13s 4d, and in the Taxation of 1291 ‘Lanmurrock’ was valued at £4 0s 10d.[[cite:f15a-cpat-llanfwrog]]",
        "## Two Naves and a Tower",
        "What stands today is a fine example of the twin-chambered churches of the Vale of Clwyd. The first nave and chancel were set in line with the west tower, probably of the fourteenth century, whose original doorway of red sandstone is still the way in.[[cite:f15a-cadw-llanfwrog]]",
        "A second aisle was added on the south, probably in the fifteenth century, and in time it became the nave and chancel, while the old nave became the north aisle. The walls are built of unusually large blocks of stone, and the massive tower rises in three stages to its battlements.[[cite:f15a-cadw-llanfwrog]]",
        "Inside, an arcade of three red sandstone arches divides the two halves of the church. Above the nave and chancel is the medieval roof of seven bays, with two tiers of curved windbraces, and at the west end of the north aisle is a fine medieval arch into the tower.[[cite:f15a-cadw-llanfwrog]] Cadw lists the church at Grade II*, and it still stands in a prominent raised position at the centre of the village.[[cite:f15a-cadw-llanfwrog]]",
        "## Restored by Sedding",
        "By the nineteenth century the church had grown plain and tired. The antiquary Glynne found it whitewashed, with late medieval windows and barn-like roofs.[[cite:f15a-cpat-llanfwrog]]",
        "In 1869 and 1870 the architect John Dando Sedding of Bristol restored it, at a cost of £1,300. He rebuilt the north aisle, renewed the windows, restored the chancel with a low screen modelled on the old one, took out the box pews and a gallery at the west end, raised the nave roof by eighteen inches, and made the foot of the tower into a vestry.[[cite:f15a-cpat-llanfwrog]][[cite:f15a-cadw-llanfwrog]]",
        "The tower was restored on its own in 1906, at a cost of £100. Sedding’s windows, the historian Edward Hubbard noted, have a tracery unusual in that part of Wales.[[cite:f15a-cpat-llanfwrog]]",
        "## In Cybi’s Company",
        "The poets who named Mwrog among the twelve ‘seamen’ of Cybi placed him in famous company. Cybi, in the pedigrees the son of Selyf ap Geraint ab Erbin, made his chief foundation at Holyhead, Caergybi, where he settled within the walls of a Roman fort.[[cite:ps-cybi]]",
        "The clas that Cybi founded there had a long history. It lived on through the Middle Ages as a collegiate church, and in the sixteenth century it still had twelve prebendaries, as if the twelve of the poem still served their master.[[cite:ps-cybi]][[cite:sp-mwrog-lbs]]",
        "So Mwrog is remembered at both ends of north Wales: by the clas of Cybi on Môn, where his second church stands, and on the hill above Ruthin, where a church of red sandstone and great grey stones has kept his name for more than seven hundred years of written record.[[cite:sp-mwrog-lbs]][[cite:f15a-cpat-llanfwrog]]",
    ],
    cy=[
        "## Yr eglwys ar y bryn",
        "Ymhell o’r Alban, cartref Mwrog ei hun oedd y bryn uwchben Rhuthun. Saif ei eglwys ar godiad tir sy’n ymwthio i’r dyffryn, lai na milltir i’r de o’r dref, ac mae olion mynwent fwy neu lai gron i’w gweld o’i chwmpas o hyd.[[cite:f15a-cpat-llanfwrog]]",
        "Mae’r safle, yr enw a’r fynwent gron i gyd yn awgrymu eglwys a sefydlwyd yn gynnar yn yr Oesoedd Canol, ac awgrymwyd dyddiad yn y seithfed ganrif, fel yr amser pan oedd Mwrog wrth ei waith.[[cite:f15a-cpat-llanfwrog]]",
        "Mae’r eglwys yn ymddangos yn rhestrau trethi mawr yr Eglwys yn yr Oesoedd Canol. Yn Nhrethiad Norwich 1254 prisiwyd eglwys ‘de Lammitant’ yn 13s 4c, ac yn Nhrethiad 1291 prisiwyd ‘Lanmurrock’ yn £4 0s 10c.[[cite:f15a-cpat-llanfwrog]]",
        "## Dau gorff a thŵr",
        "Mae’r hyn sy’n sefyll heddiw yn enghraifft wych o eglwysi dwy-siambr Dyffryn Clwyd. Gosodwyd y corff a’r gangell gyntaf yn unol â’r tŵr gorllewinol, o’r bedwaredd ganrif ar ddeg yn ôl pob tebyg, a’i ddrws gwreiddiol o dywodfaen coch yw’r ffordd i mewn o hyd.[[cite:f15a-cadw-llanfwrog]]",
        "Ychwanegwyd ail eil ar y de, yn y bymthegfed ganrif yn ôl pob tebyg, ac ymhen amser daeth honno’n gorff ac yn gangell, a’r hen gorff yn eil ogleddol. Codwyd y muriau o flociau anarferol o fawr o gerrig, a chyfyd y tŵr cadarn mewn tri llawr i’w fylchfuriau.[[cite:f15a-cadw-llanfwrog]]",
        "Y tu mewn, mae arcêd o dri bwa tywodfaen coch yn rhannu dau hanner yr eglwys. Uwchben y corff a’r gangell mae’r to canoloesol o saith bae, gyda dwy res o freichiau gwynt crwm, ac ym mhen gorllewinol yr eil ogleddol mae bwa canoloesol gwych i’r tŵr.[[cite:f15a-cadw-llanfwrog]] Mae Cadw yn rhestru’r eglwys yng Ngradd II*, ac mae’n dal i sefyll mewn safle uchel amlwg yng nghanol y pentref.[[cite:f15a-cadw-llanfwrog]]",
        "## Adferiad Sedding",
        "Erbyn y bedwaredd ganrif ar bymtheg roedd yr eglwys wedi mynd yn blaen a blinedig. Cafodd yr hynafiaethydd Glynne hi wedi ei gwyngalchu, gyda ffenestri canoloesol hwyr a thoeau fel ysgubor.[[cite:f15a-cpat-llanfwrog]]",
        "Yn 1869 a 1870 adferwyd hi gan y pensaer John Dando Sedding o Fryste, am gost o £1,300. Ailgododd yr eil ogleddol, adnewyddodd y ffenestri, adferodd y gangell gyda sgrin isel ar batrwm yr hen un, tynnodd allan y côr-seddau a’r oriel yn y pen gorllewinol, cododd do’r corff ddeunaw modfedd, a gwnaeth waelod y tŵr yn festri.[[cite:f15a-cpat-llanfwrog]][[cite:f15a-cadw-llanfwrog]]",
        "Adferwyd y tŵr ar ei ben ei hun yn 1906, am gost o £100. Mae gan ffenestri Sedding, nododd yr hanesydd Edward Hubbard, rwyllwaith anarferol yn y rhan honno o Gymru.[[cite:f15a-cpat-llanfwrog]]",
        "## Yng nghwmni Cybi",
        "Gosododd y beirdd a enwodd Mwrog ymhlith deuddeg ‘morwr’ Cybi ef mewn cwmni enwog. Gwnaeth Cybi, yn yr achau mab Selyf ap Geraint ab Erbin, ei brif sefydliad yng Nghaergybi, lle ymsefydlodd o fewn muriau caer Rufeinig.[[cite:ps-cybi]]",
        "Bu hanes hir i’r clas a sefydlodd Cybi yno. Parhaodd drwy’r Oesoedd Canol yn eglwys golegol, ac yn yr unfed ganrif ar bymtheg roedd ganddi ddeuddeg prebendari o hyd, fel petai deuddeg y gerdd yn dal i wasanaethu eu meistr.[[cite:ps-cybi]][[cite:sp-mwrog-lbs]]",
        "Felly cofir Mwrog yn nau ben gogledd Cymru: gan glas Cybi ym Môn, lle saif ei ail eglwys, ac ar y bryn uwchben Rhuthun, lle mae eglwys o dywodfaen coch a cherrig llwydion mawr wedi cadw ei enw am fwy na saith can mlynedd o gofnod ysgrifenedig.[[cite:sp-mwrog-lbs]][[cite:f15a-cpat-llanfwrog]]",
    ],
)

# ---------- Newport castle broken, 1257 ----------
_c("f15a-lewis-newport", _SL, "Newport (Trêvdraeth), Pembrokeshire", _LEWIS,
   ("The ancient name Trêvdraeth means ‘the town on the sands’, from the broad sandy beach between it and Newport bay; William, son of Martin, built "
    "a castle here as the head of his barony and gave the inhabitants a charter with a mayor and burgesses, lands, a weekly market and immunities, "
    "confirmed by his son Nicholas, whose charter says the burgesses ‘ought to have a bailiff and common council’; the lordship was independent of "
    "the palatinate of Pembroke, its lord held his courts in the castle and issued writs in his own name, until such jurisdictions were abolished "
    "under Henry VIII; about the beginning of the sixteenth century the town carried on an extensive woollen manufacture; the town stands at the "
    "mouth of the Nevern, on ground rising to Carn Ingli; slate quarries on the coast, where vessels could load from beneath the cliffs, lime-burning, "
    "a salmon fishery on the Nevern and a herring fishery; exports of corn, butter and slate, imports of coal, culm and limestone; market on Friday, "
    "fairs on 27 June and 16 October; the mayor was appointed by the lord of the borough from two burgesses presented by a jury, the aldermen were "
    "those who had served as mayor, and the boundaries of the borough were walked at set times; the cruciform church of St Mary had a square west "
    "tower and roofs of carved oak.",
    "Ystyr yr hen enw Trefdraeth yw ‘y dref ar y traeth’; adeiladodd William fab Martin gastell yma yn ben ar ei farwniaeth a rhoi siarter i’r trigolion gyda "
    "maer a bwrdeisiaid, a chadarnhaodd ei fab Nicholas hi; roedd yr arglwyddiaeth yn annibynnol ar balatinad Penfro hyd ddyddiau Harri VIII; ar ddechrau’r "
    "unfed ganrif ar bymtheg roedd gan y dref fasnach wlân helaeth; chwareli llechi ar yr arfordir, llosgi calch, pysgodfa eog ar y Nyfer a physgodfa "
    "sgadan; marchnad ar ddydd Gwener, ffeiriau ar 27 Mehefin ac 16 Hydref; penodid y maer gan arglwydd y fwrdeistref o ddau fwrdais a gyflwynid gan "
    "reithgor, a cherddid terfynau’r fwrdeistref ar adegau penodol."),
   _BHO + "pp255-271")

ADD["battle:trefdraeth1257"] = dict(
    en=[
        "## The Town on the Sands",
        "The town that grew beneath those walls kept an old Welsh name. Trefdraeth means ‘the town on the sands’, from the broad sandy beach between the town and Newport bay, where the Nevern runs out to the sea beneath the slopes of Carn Ingli.[[cite:f15a-lewis-newport]]",
        "William, son of Martin, made his castle here the head of his barony of Cemaes, and gave the townspeople a charter, with a mayor and burgesses, lands, a weekly market and many privileges. About 1241 his son Nicholas confirmed by charter the rights his father had granted.[[cite:g03-heneb-newport]][[cite:f15a-lewis-newport]]",
        "The lordship stood apart from the earldom of Pembroke. Its lord held his own courts in Newport castle and issued writs in his own name, and so it went on until the time of Henry VIII, when all such lordships were brought to an end.[[cite:f15a-lewis-newport]]",
        "## Glyndŵr and the Ruined Castle",
        "The castle that rose again after 1257 stood for a century and a half. Most of what remains today probably dates from the time of William FitzMartin, sixth lord of Cemaes, and from a rebuilding after it was damaged in the rising of Owain Glyndŵr, about 1405.[[cite:g03-cadw-newport-castle]]",
        "Twice in the thirteenth century the Cymry had thrown the castle down, and each time it had quickly been built again.[[cite:g03-coflein-newport-town]] But after Glyndŵr’s time its day was over, and by the sixteenth century it had been ‘in utter ruin for a long time’.[[cite:g03-cadw-newport-castle]]",
        "In 1859 its gatehouse was made into a house for Sir Thomas Lloyd of Bronwydd, the twenty-fifth lord of Cemaes, who was reviving the old customs of the barony.[[cite:g03-cadw-newport-castle]]",
        "## A Port Beneath Carn Ingli",
        "The town lived on by the sea. About the beginning of the sixteenth century it carried on a large trade in woollen cloth, and from that century its little port exported cloth and wool.[[cite:f15a-lewis-newport]][[cite:g03-heneb-newport]]",
        "In 1849 Samuel Lewis found slate quarries along the coast, where ships could come close in and take the slates straight from beneath the cliffs, with lime-burning, a salmon fishery on the Nevern and a herring fishery in the bay. The port sent out corn, butter and slate, and brought in coal, culm and limestone.[[cite:f15a-lewis-newport]]",
        "When the river mouth silted up, a new quay was made at the Parrog, with shipbuilding, storehouses and limekilns, and in 1884 no fewer than 97 vessels called there.[[cite:g03-heneb-newport]]",
        "## The Mayor of Trefdraeth",
        "Through all these changes the town kept the form of government that William and Nicholas had given it. In Lewis’s day the mayor was still chosen by the lord of the borough from two burgesses put forward by a jury, and the aldermen were those who had already served as mayor.[[cite:f15a-lewis-newport]]",
        "The bounds of the borough were walked at set times, and the freemen had the right of common on the waste lands around. Fairs were held on 27 June and 16 October, and the market each Friday.[[cite:f15a-lewis-newport]]",
        "Above the streets and the harbour stood the church of St Mary, an ancient and venerable cross-shaped building with a square tower at its west end and roofs of carved oak over nave, chancel and transepts.[[cite:f15a-lewis-newport]]",
        "So the borough that Maredudd ap Rhys and Rhys Fychan broke open in 1257 lived on, under the ruined castle on its hill, still choosing its mayor and walking its bounds in the old way that its first charters had laid down.[[cite:g03-cadw-newport-castle]][[cite:f15a-lewis-newport]]",
    ],
    cy=[
        "## Y dref ar y traeth",
        "Cadwodd y dref a dyfodd o dan y muriau hynny hen enw Cymraeg. Ystyr Trefdraeth yw ‘y dref ar y traeth’, o’r traeth tywod llydan rhwng y dref a bae Trefdraeth, lle mae’r Nyfer yn rhedeg i’r môr o dan lethrau Carn Ingli.[[cite:f15a-lewis-newport]]",
        "Gwnaeth William fab Martin ei gastell yma yn ben ar ei farwniaeth yng Nghemaes, a rhoddodd siarter i bobl y dref, gyda maer a bwrdeisiaid, tiroedd, marchnad wythnosol a llawer o freintiau. Tua 1241 cadarnhaodd ei fab Nicholas drwy siarter y hawliau a roddodd ei dad.[[cite:g03-heneb-newport]][[cite:f15a-lewis-newport]]",
        "Safai’r arglwyddiaeth ar wahân i iarllaeth Penfro. Cynhaliai ei harglwydd ei lysoedd ei hun yng nghastell Trefdraeth a chyhoeddi gwritiau yn ei enw ei hun, ac felly y bu hyd amser Harri VIII, pan ddaeth pob arglwyddiaeth o’r fath i ben.[[cite:f15a-lewis-newport]]",
        "## Glyndŵr a’r castell adfeiliedig",
        "Safodd y castell a gododd eto ar ôl 1257 am ganrif a hanner. Mae’r rhan fwyaf o’r hyn sy’n weddill heddiw yn dyddio, yn ôl pob tebyg, o amser William FitzMartin, chweched arglwydd Cemaes, ac o ailadeiladu wedi iddo gael ei ddifrodi yng ngwrthryfel Owain Glyndŵr, tua 1405.[[cite:g03-cadw-newport-castle]]",
        "Ddwywaith yn y drydedd ganrif ar ddeg roedd y Cymry wedi bwrw’r castell i lawr, a bob tro fe’i codwyd yn gyflym eto.[[cite:g03-coflein-newport-town]] Ond ar ôl amser Glyndŵr daeth ei ddydd i ben, ac erbyn yr unfed ganrif ar bymtheg roedd ‘yn adfail llwyr ers amser maith’.[[cite:g03-cadw-newport-castle]]",
        "Yn 1859 gwnaed ei borthdy yn dŷ i Syr Thomas Lloyd o Fronwydd, pumed arglwydd ar hugain Cemaes, a oedd yn adfywio hen arferion y farwniaeth.[[cite:g03-cadw-newport-castle]]",
        "## Porthladd dan Garn Ingli",
        "Byw ar y môr a wnaeth y dref. Tua dechrau’r unfed ganrif ar bymtheg roedd ganddi fasnach fawr mewn brethyn gwlân, ac o’r ganrif honno allforiai ei phorthladd bach frethyn a gwlân.[[cite:f15a-lewis-newport]][[cite:g03-heneb-newport]]",
        "Yn 1849 cafodd Samuel Lewis chwareli llechi ar hyd yr arfordir, lle gallai llongau ddod yn agos a chymryd y llechi’n syth o dan y clogwyni, gyda llosgi calch, pysgodfa eog ar y Nyfer a physgodfa sgadan yn y bae. Anfonai’r porthladd ŷd, menyn a llechi allan, a deuai glo, cwlwm a chalchfaen i mewn.[[cite:f15a-lewis-newport]]",
        "Pan lenwodd aber yr afon â thywod, gwnaed cei newydd ar y Parrog, gydag adeiladu llongau, stordai ac odynau calch, ac yn 1884 galwodd dim llai na 97 o longau yno.[[cite:g03-heneb-newport]]",
        "## Maer Trefdraeth",
        "Drwy’r holl newidiadau hyn cadwodd y dref y drefn lywodraeth a roddodd William a Nicholas iddi. Yn nyddiau Lewis dewisid y maer o hyd gan arglwydd y fwrdeistref o ddau fwrdais a gyflwynid gan reithgor, a’r henaduriaid oedd y rhai a fu eisoes yn feiri.[[cite:f15a-lewis-newport]]",
        "Cerddid terfynau’r fwrdeistref ar adegau penodol, ac roedd gan y rhyddfreinwyr hawl comin ar y tiroedd diffaith o amgylch. Cynhelid ffeiriau ar 27 Mehefin ac 16 Hydref, a’r farchnad bob dydd Gwener.[[cite:f15a-lewis-newport]]",
        "Uwchben y strydoedd a’r harbwr safai eglwys y Santes Fair, adeilad hynafol a hybarch ar ffurf croes gyda thŵr sgwâr yn ei phen gorllewinol a thoeau o dderw cerfiedig dros y corff, y gangell a’r croesfeydd.[[cite:f15a-lewis-newport]]",
        "Felly bu’r fwrdeistref a dorrodd Maredudd ap Rhys a Rhys Fychan ar agor yn 1257 fyw ymlaen, o dan y castell adfeiliedig ar ei fryn, yn dal i ddewis ei maer a cherdded ei therfynau yn yr hen ffordd a osododd ei siarteri cyntaf.[[cite:g03-cadw-newport-castle]][[cite:f15a-lewis-newport]]",
    ],
)

# ---------- Arafon ----------
ADD["person:arafon"] = dict(
    en=[
        "## Before the Union",
        "Long before the zip wires, the men of the Great Pit had fought for the right to speak with one voice, and Arafon grew up with that struggle. On a Saturday morning in November 1865, between 1,200 and 1,500 men gathered on the hillside above Bethesda to launch the United Society of Welsh Quarrymen, the first recorded attempt to organise a union in the quarries.[[cite:sl-uwp-mjones]]",
        "It failed almost at once, but, as the historian R. Merfyn Jones wrote, ‘an idea had been planted’.[[cite:sl-uwp-mjones]] In 1874 the North Wales Quarrymen’s Union was founded, with William John Parry of Bethesda as its first secretary and later its president, and that same year came the first of the great disputes at Penrhyn.[[cite:pd-dwb-parry]][[cite:pd-pcw-story]]",
        "Under the quarry committee that followed, from 1874 to 1885, a member told the Commons long afterwards, ‘there was not a single strike’.[[cite:pd-hansard-apr]]",
        "## The Long Stoppage",
        "The peace did not last. In 1896 the Penrhyn men were locked out, and the stoppage went on for about eleven months.[[cite:pd-bangor-pqs]] Arafon led the strikers through that hard year.[[cite:sl-dwb-arafon]]",
        "In 1897 the dispute was at last settled through the Board of Trade, and William Jones, the member for Arfon, later reminded parliament of that settlement when he pleaded for the quarrymen again.[[cite:pd-hansard-mar]]",
        "## Bethesda Stands Together",
        "When the Great Strike came, and nearly 3,000 men walked out of the quarry on 22 November 1900, the whole valley stood behind the men Arafon advised.[[cite:pd-bangor-pqs]] The women joined the marches, and choirs from Bethesda, men’s and women’s, among them the Penrhyn Ladies’ Choir, travelled Britain to raise money for the families at home.[[cite:pd-cadw]][[cite:pd-tuc]]",
        "Gifts came in from right across Britain, among them a Christmas pudding weighing two and a half tonnes from a company in Ashton-under-Lyne.[[cite:pd-tuc]] W. J. Parry served as chairman of the Penrhyn Relief Fund, which raised money for the striking quarrymen and their families through the long years of the dispute.[[cite:pd-pcw-appeal]]",
        "In the Commons in March 1903, William Jones spoke of the quarrymen’s ‘severe privation and loss’. Many had gone to work in the south Wales coalfield, keeping two homes so that their families could stay in Bethesda, and he said they were ‘too proud to ask for alms or relief’.[[cite:pd-hansard-mar]]",
        "He told the House that ‘the men were amongst the most law-abiding citizens on the face of the globe’, and he quoted the chairman of the county’s Standing Joint Committee, who said that ‘the whole community deserved the greatest possible credit for the self-restraint they had shown’.[[cite:pd-hansard-mar]]",
        "## The End and the Memory",
        "In November 1903 the strikers voted to go back to work, though the main question, the right of their union to speak for them, was still unresolved.[[cite:pd-bangor-end]][[cite:pd-bangor-pqs]] By then many had left the valley for good, most of them for the coalfield of the south.[[cite:pd-pcw-story]]",
        "Bethesda has never let the memory fade. In 2000, a hundred years after the strike began, a slate memorial was unveiled in the town.[[cite:pd-cadw]] In November 2003 the Ogwen Valley history society marked the centenary of the end of the strike with a meeting at Neuadd Ogwen and a pamphlet in Cymraeg, Coffau diwedd Streic Fawr.[[cite:pd-museum]]",
        "Arafon stayed among his own people to the end, and died in 1917 in Mynydd Llandygái, the quarry village where he was born, remembered as a cultured man and a sane leader of his people.[[cite:sl-dwb-arafon]]",
    ],
    cy=[
        "## Cyn yr undeb",
        "Ymhell cyn y gwifrau gwib, roedd dynion y Twll Mawr wedi ymladd am yr hawl i siarad ag un llais, a magwyd Arafon yng nghanol y frwydr honno. Ar fore Sadwrn ym mis Tachwedd 1865, ymgasglodd rhwng 1,200 a 1,500 o ddynion ar y llethr uwchben Bethesda i lansio Cymdeithas Unedig Chwarelwyr Cymru, yr ymgais gyntaf a gofnodwyd i drefnu undeb yn y chwareli.[[cite:sl-uwp-mjones]]",
        "Methodd bron ar unwaith, ond, fel yr ysgrifennodd yr hanesydd R. Merfyn Jones, ‘roedd syniad wedi ei blannu’.[[cite:sl-uwp-mjones]] Yn 1874 sefydlwyd Undeb Chwarelwyr Gogledd Cymru, gyda William John Parry o Fethesda yn ysgrifennydd cyntaf ac yn llywydd yn ddiweddarach, a’r un flwyddyn daeth y cyntaf o’r anghydfodau mawr ym Mhenrhyn.[[cite:pd-dwb-parry]][[cite:pd-pcw-story]]",
        "O dan bwyllgor y chwarel a ddilynodd, o 1874 hyd 1885, meddai aelod wrth Dŷ’r Cyffredin ymhen blynyddoedd, ‘ni fu un streic’.[[cite:pd-hansard-apr]]",
        "## Yr atal gwaith hir",
        "Ni pharhaodd yr heddwch. Yn 1896 cloiwyd dynion y Penrhyn allan, a pharhaodd yr atal gwaith am tua un mis ar ddeg.[[cite:pd-bangor-pqs]] Arafon a arweiniodd y streicwyr drwy’r flwyddyn galed honno.[[cite:sl-dwb-arafon]]",
        "Yn 1897 setlwyd yr anghydfod o’r diwedd drwy’r Bwrdd Masnach, ac atgoffodd William Jones, yr aelod dros Arfon, y senedd o’r setliad hwnnw yn ddiweddarach pan ymbiliodd dros y chwarelwyr eto.[[cite:pd-hansard-mar]]",
        "## Bethesda’n sefyll gyda’i gilydd",
        "Pan ddaeth y Streic Fawr, a bron 3,000 o ddynion yn cerdded allan o’r chwarel ar 22 Tachwedd 1900, safodd yr holl ddyffryn y tu ôl i’r dynion a gynghorai Arafon.[[cite:pd-bangor-pqs]] Ymunodd y gwragedd â’r gorymdeithiau, ac aeth corau o Fethesda, corau meibion a merched, yn eu plith Côr Merched y Penrhyn, ar daith drwy Brydain i godi arian i’r teuluoedd gartref.[[cite:pd-cadw]][[cite:pd-tuc]]",
        "Daeth rhoddion o bob rhan o Brydain, yn eu plith bwdin Nadolig yn pwyso dwy dunnell a hanner gan gwmni yn Ashton-under-Lyne.[[cite:pd-tuc]] Bu W. J. Parry yn gadeirydd Cronfa Gynorthwyo’r Penrhyn, a gododd arian i’r chwarelwyr ar streic a’u teuluoedd drwy flynyddoedd hir yr anghydfod.[[cite:pd-pcw-appeal]]",
        "Yn Nhŷ’r Cyffredin ym mis Mawrth 1903, soniodd William Jones am ‘gyni a cholled difrifol’ y chwarelwyr. Roedd llawer wedi mynd i weithio ym maes glo’r de, gan gadw dau gartref fel y gallai eu teuluoedd aros ym Methesda, a dywedodd eu bod ‘yn rhy falch i ofyn am elusen na chymorth’.[[cite:pd-hansard-mar]]",
        "Dywedodd wrth y Tŷ fod ‘y dynion ymhlith y dinasyddion mwyaf ufudd i’r gyfraith ar wyneb y ddaear’, a dyfynnodd gadeirydd Cyd-bwyllgor Sefydlog y sir, a ddywedodd fod ‘yr holl gymuned yn haeddu’r clod mwyaf posibl am yr hunanddisgyblaeth a ddangoswyd’.[[cite:pd-hansard-mar]]",
        "## Y diwedd a’r cof",
        "Ym mis Tachwedd 1903 pleidleisiodd y streicwyr dros fynd yn ôl i’r gwaith, er bod y prif gwestiwn, hawl eu hundeb i siarad drostynt, heb ei ddatrys o hyd.[[cite:pd-bangor-end]][[cite:pd-bangor-pqs]] Erbyn hynny roedd llawer wedi gadael y dyffryn am byth, y rhan fwyaf am faes glo’r de.[[cite:pd-pcw-story]]",
        "Nid yw Bethesda erioed wedi gadael i’r cof bylu. Yn 2000, gan mlynedd wedi dechrau’r streic, dadorchuddiwyd cofeb lechen yn y dref.[[cite:pd-cadw]] Ym mis Tachwedd 2003 nododd Cymdeithas Hanes Dyffryn Ogwen ganmlwyddiant diwedd y streic gyda chyfarfod yn Neuadd Ogwen a phamffled Cymraeg, Coffau diwedd Streic Fawr.[[cite:pd-museum]]",
        "Arhosodd Arafon ymhlith ei bobl ei hun hyd y diwedd, a bu farw yn 1917 ym Mynydd Llandygái, y pentref chwarel lle’i ganed, a chofir amdano fel gŵr diwylliedig ac arweinydd call i’w bobl.[[cite:sl-dwb-arafon]]",
    ],
)

# ---------- Gwerthefyr Fendigaid ----------
_c("f15a-wcd-gwerth", _WCDS, "A Welsh Classical Dictionary, s.v. Gwerthefyr Fendigaid ap Gwrtheyrn (pp. 363–364): the battles and Geoffrey’s account", _WCD,
   ("The Historia Brittonum names only three of his four battles: on the Derguentid, at Episford, in British Rithergabail, where Horsa fell with "
    "Categirn, and on the plain by Lapis Tituli, ‘the stone of Titulus’, on the shore of the Gallic sea; the fourth is perhaps the driving into "
    "Thanet of §43; the first river, Derwent in Geoffrey and Derwennydd in Brut y Brenhinedd, is probably the Darent, and as the Cray flows into "
    "the Darent near Crayford the battle probably answers to that at Crecganford in the Anglo-Saxon Chronicle under 457; Rithergabail is an attempt "
    "to translate Aylesford, where the English chronicle under 455 says that Hengist and Horsa fought against Vortigern and Horsa was slain; in "
    "Geoffrey, while the Saxons asked leave to depart they slipped aboard their ships and went back to Germany, leaving their wives and children; "
    "Geoffrey writes that Ronwen, the Saxon wife of Vortigern, contrived to have Vortimer poisoned.",
    "Dim ond tair o’i bedair brwydr a enwir yn yr Historia Brittonum: ar y Derguentid, yn Episford, Rhyd yr Afael, lle syrthiodd Horsa a Chateyrn, ac ar y "
    "gwastad ger Lapis Tituli ar lan môr Gâl; y bedwaredd efallai yw’r gyrru i Ynys Thanet; y Darent yn ôl pob tebyg yw’r afon gyntaf, a chyfetyb y frwydr "
    "i Crecganford y Cronicl Eingl-Sacsonaidd dan 457; cais i gyfieithu Aylesford yw Rhyd yr Afael, lle lladdwyd Horsa yn ôl y cronicl Saesneg dan 455; "
    "yn ôl Sieffre, trefnodd Ronwen, gwraig Sacsonaidd Gwrtheyrn, i Werthefyr gael ei wenwyno."),
   _WCDU)
_c("f15a-wcd-cateyrn", _WCDS, "A Welsh Classical Dictionary, s.v. Cateyrn ap Gwrtheyrn", _WCD,
   ("The name appears in inscriptions as Catotigirni, meaning ‘war-lord’ or ‘battle-king’, modern Welsh Cad-teyrn; the Historia Brittonum (§44) says "
    "he fought with his brother Guorthemir at Episford, Rithergabail, where Horsa and Categirn both fell, and (§48) calls him the second son of "
    "Vortigern; from the English chronicle’s entry for 455 it has been deduced that he died in 455; Brut y Brenhinedd turned his name into "
    "Cyndeyrn; the pedigrees from Jesus College MS 20 make him an ancestor of Cadell Ddyrnllug, and he was probably Cadell’s father.",
    "Ymddengys yr enw mewn arysgrifau fel Catotigirni, ‘arglwydd rhyfel’ neu ‘frenin brwydr’, Cad-teyrn yn Gymraeg diweddar; yn ôl yr Historia Brittonum "
    "ymladdodd gyda’i frawd Gwerthefyr yn Rhyd yr Afael, lle syrthiodd ef a Horsa, a’r ail fab i Wrtheyrn ydoedd; casglwyd iddo farw yn 455; trodd Brut "
    "y Brenhinedd ei enw yn Cyndeyrn; mae’r achau yn ei wneud yn hynafiad Cadell Ddyrnllug, a’i dad yn ôl pob tebyg."),
   _WCDU)
_c("f15a-wcd-pasgen", _WCDS, "A Welsh Classical Dictionary, s.v. Pasgen ap Gwrtheyrn", _WCD,
   ("The Historia Brittonum (§48) names him Pascent, the third son of Guorthigirn, ‘who reigned in the two provinces of Buellt and Gwrtheyrnion "
    "after the death of his father. They were bestowed on him by Ambrosius, who was the great king among the kings of Britain’; by §49 he was the "
    "father of Briacat, whose descendants apparently ruled the two provinces until the time of Ffernfael ap Tewdwr at the end of the eighth century; later pedigrees fitted Pasgen into the line of the kings of Powys in various ways, showing the tendency to string the sons of Vortigern into a pedigree.",
    "Geilw’r Historia Brittonum (§48) ef yn Pascent, trydydd mab Gwrtheyrn, ‘a deyrnasodd yn nwy dalaith Buellt a Gwrtheyrnion ar ôl marw ei dad. Fe’u "
    "rhoddwyd iddo gan Emrys, a oedd yn frenin mawr ymhlith brenhinoedd Prydain’; yn ôl §49 ef oedd tad Briacat, y bu ei ddisgynyddion yn llywodraethu’r "
    "ddwy dalaith hyd amser Ffernfael ap Tewdwr ar ddiwedd yr wythfed ganrif."),
   _WCDU)

ADD["person:gwerthefyr-fendigaid"] = dict(
    en=[
        "## In the English Chronicle",
        "The English remembered his wars too, though they told them from the other side. The ford the Cymry called Rhyd yr Afael, where Horsa fell, is Aylesford in Kent, and the Anglo-Saxon Chronicle records under the year 455 that Hengist and Horsa fought there and that Horsa was slain.[[cite:f15a-wcd-gwerth]][[cite:mf-wcd-gwerthefyr]]",
        "Peter Bartrum showed that the Historia Brittonum, in its account of the war, in fact names only three of the four battles. The first, on a river the Britons called Derguentid, is probably the Darent, and since the Cray runs into the Darent near Crayford it may be the same fight that the English chronicle sets at Crecganford in 457. In Geoffrey’s history that river becomes the Derwent, and in the Welsh Brut y Brenhinedd the Derwennydd.[[cite:f15a-wcd-gwerth]]",
        "The third was fought on the plain by Lapis Tituli, ‘the stone of Titulus’, on the shore of the Gallic sea, and the fourth was perhaps the driving of the Saxons into Thanet.[[cite:f15a-wcd-gwerth]] So the two peoples’ records, set side by side, point to the same fords and rivers of Kent where Gwerthefyr made his stand.",
        "## Cateyrn the Battle-King",
        "Gwerthefyr did not fight alone. Beside him at Rhyd yr Afael was his brother Cateyrn, the second son of Gwrtheyrn, who fell there in the same battle as Horsa, and from the English chronicle it has been reckoned that he died in 455.[[cite:f15a-wcd-cateyrn]]",
        "His name was a proud one. It is found on old inscribed stones as Catotigirni, meaning ‘war-lord’ or ‘battle-king’, Cad-teyrn in modern Cymraeg. In the Welsh Brut y Brenhinedd, the Cymraeg version of Geoffrey’s history, it was later turned into Cyndeyrn.[[cite:f15a-wcd-cateyrn]]",
        "The Cymry kept the memory of his line. The pedigrees of Powys count Cateyrn among the forefathers of Cadell Ddyrnllug, and Bartrum thought it probable that Cateyrn was Cadell’s father.[[cite:f15a-wcd-cateyrn]]",
        "## Pasgen of Buellt",
        "The third brother was Pasgen. The Historia Brittonum records that after the death of his father he reigned in the two lands of Buellt and Gwrtheyrnion, which were given to him by Emrys, ‘the great king among the kings of Britain’.[[cite:f15a-wcd-pasgen]]",
        "He was the father of Briacat, and his descendants seem to have ruled those two lands of the middle march until the time of Ffernfael ap Tewdwr, at the end of the eighth century. In later centuries the genealogists wove Pasgen into the pedigree of the kings of Powys in several different ways, so strongly did they wish to join the sons of Gwrtheyrn to the royal line.[[cite:f15a-wcd-pasgen]]",
        "## The Poisoned Cup",
        "Geoffrey of Monmouth tells how the Saxons, beaten on the coast and shut up in Thanet, asked leave to go home, and while the talks went on they slipped aboard their ships and sailed back to Germany, leaving their wives and children behind them.[[cite:f15a-wcd-gwerth]]",
        "But Gwerthefyr did not live long to enjoy his peace. Geoffrey writes that Ronwen, the Saxon wife of Gwrtheyrn, contrived to have him poisoned.[[cite:f15a-wcd-gwerth]] So the champion whom the Saxon armies could not beat in open battle fell instead to treachery, in the very hour of his victory.",
        "Of the three brothers, one fell beside the river ford, one ruled in Buellt, and the eldest, Gwerthefyr the Blessed, was remembered by his people as a guardian of the whole island, whose bones would keep it safe while they lay hidden in its harbours.[[cite:mf-wcd-gwerthefyr]]",
    ],
    cy=[
        "## Yn y cronicl Saesneg",
        "Cofiai’r Saeson ei ryfeloedd hefyd, er mai o’r ochr arall y’u hadroddent. Aylesford yng Nghaint yw’r rhyd a alwai’r Cymry yn Rhyd yr Afael, lle syrthiodd Horsa, ac mae’r Cronicl Eingl-Sacsonaidd yn cofnodi dan y flwyddyn 455 i Hengist a Horsa ymladd yno ac i Horsa gael ei ladd.[[cite:f15a-wcd-gwerth]][[cite:mf-wcd-gwerthefyr]]",
        "Dangosodd Peter Bartrum mai dim ond tair o’r pedair brwydr a enwir mewn gwirionedd yn hanes y rhyfel yn yr Historia Brittonum. Y gyntaf, ar afon a alwai’r Brythoniaid yn Derguentid, yw’r Darent yn ôl pob tebyg, a chan fod y Cray yn llifo i’r Darent ger Crayford, efallai mai’r un ymladd ydyw ag a esyd y cronicl Saesneg yn Crecganford yn 457. Yn hanes Sieffre daw’r afon honno’n Derwent, ac ym Mrut y Brenhinedd Cymraeg yn Dderwennydd.[[cite:f15a-wcd-gwerth]]",
        "Ymladdwyd y drydedd ar y gwastad ger Lapis Tituli, ‘carreg Titulus’, ar lan môr Gâl, a’r bedwaredd efallai oedd gyrru’r Saeson i Ynys Thanet.[[cite:f15a-wcd-gwerth]] Felly mae cofnodion y ddwy genedl, o’u gosod ochr yn ochr, yn cyfeirio at yr un rhydau ac afonydd yng Nghaint lle safodd Gwerthefyr.",
        "## Cateyrn, y brenin brwydr",
        "Nid ar ei ben ei hun yr ymladdodd Gwerthefyr. Wrth ei ochr yn Rhyd yr Afael roedd ei frawd Cateyrn, ail fab Gwrtheyrn, a syrthiodd yno yn yr un frwydr â Horsa, ac o’r cronicl Saesneg cyfrifwyd iddo farw yn 455.[[cite:f15a-wcd-cateyrn]]",
        "Roedd ei enw’n un balch. Fe’i ceir ar hen gerrig arysgrifedig fel Catotigirni, sef ‘arglwydd rhyfel’ neu ‘frenin brwydr’, Cad-teyrn yn Gymraeg heddiw. Ym Mrut y Brenhinedd, fersiwn Cymraeg hanes Sieffre, fe’i trowyd yn ddiweddarach yn Cyndeyrn.[[cite:f15a-wcd-cateyrn]]",
        "Cadwodd y Cymry gof am ei linach. Mae achau Powys yn cyfrif Cateyrn ymhlith cyndadau Cadell Ddyrnllug, a barnai Bartrum mai tebyg mai Cateyrn oedd tad Cadell.[[cite:f15a-wcd-cateyrn]]",
        "## Pasgen o Fuellt",
        "Pasgen oedd y trydydd brawd. Dywed yr Historia Brittonum iddo, ar ôl marw ei dad, deyrnasu yn nwy wlad Buellt a Gwrtheyrnion, a roddwyd iddo gan Emrys, ‘y brenin mawr ymhlith brenhinoedd Prydain’.[[cite:f15a-wcd-pasgen]]",
        "Ef oedd tad Briacat, ac ymddengys i’w ddisgynyddion lywodraethu’r ddwy wlad honno yng nghanol y gororau hyd amser Ffernfael ap Tewdwr, ar ddiwedd yr wythfed ganrif. Mewn canrifoedd diweddarach plethodd yr achwyr Basgen i ach brenhinoedd Powys mewn sawl ffordd wahanol, mor gryf oedd eu dymuniad i gysylltu meibion Gwrtheyrn â’r llinach frenhinol.[[cite:f15a-wcd-pasgen]]",
        "## Y cwpan gwenwynig",
        "Mae Sieffre o Fynwy yn adrodd sut y gofynnodd y Saeson, wedi eu trechu ar yr arfordir a’u cau yn Ynys Thanet, am ganiatâd i fynd adref, a thra parhâi’r trafod llithrasant ar fwrdd eu llongau a hwylio’n ôl i’r Almaen, gan adael eu gwragedd a’u plant ar eu hôl.[[cite:f15a-wcd-gwerth]]",
        "Ond ni chafodd Gwerthefyr fyw yn hir i fwynhau ei heddwch. Dywed Sieffre i Ronwen, gwraig Sacsonaidd Gwrtheyrn, drefnu iddo gael ei wenwyno.[[cite:f15a-wcd-gwerth]] Felly syrthiodd yr arwr na allai byddinoedd y Saeson ei guro mewn brwydr agored i frad yn lle hynny, yn awr ei fuddugoliaeth.",
        "O’r tri brawd, syrthiodd un wrth ryd yr afon, teyrnasodd un ym Muellt, a chofiwyd yr hynaf, Gwerthefyr Fendigaid, gan ei bobl yn warchodwr yr holl ynys, y byddai ei esgyrn yn ei chadw’n ddiogel tra gorweddent yn guddiedig yn ei phorthladdoedd.[[cite:mf-wcd-gwerthefyr]]",
    ],
)

# ---------- Strathclyde laid waste, 946 ----------
_c("f15a-lloyd1-rhydderch", _LS, "The Struggle with the Angles, vol. I, pp. 165–167 and notes", _LLOYD1,
   ("Rhydderch, known in later times as Rhydderch the Open-handed (Hael), appears with Nudd and Mordaf as one of ‘Tri hael Ynys Prydain’; Adamnan’s "
    "Life of St Columba, written at the end of the seventh century, speaks of him as a friend of the saint, who ruled at the Rock of Clyde, the Allt "
    "Glud of the Britons, now Dumbarton; he had many enemies and sent a private message to the prophet of Iona to ask whether he would fall by their "
    "hands, and Columba answered that he would escape all their wiles and die in his own house, on his couch of feathers, as Adamnan says came true; "
    "the old Welsh form Alt Glut, in which alt means height, is found in the Namur manuscript of Bede and in Harleian MS 3859; Dumbarton is "
    "Dunbretan, the fort of the Britons; Jocelin of Furness writes that the hostility of Morken had driven Kentigern, Cyndeyrn, from the Clyde to "
    "North Wales, where he founded the monastery of Llanelwy or St Asaph, but when Rhydderch won supreme power he invited him back; there was a "
    "memorable meeting at Hoddam in Dumfriesshire, and in a few years the monastic centre of Glasgow was founded not far from Rhydderch’s stronghold; "
    "the battle of Arderydd, fought at Arthuret near Carlisle about 575, was a triumph won by Rhydderch over Gwenddoleu ap Ceidio; the family of "
    "Rhydderch, in a collateral branch, furnished kings of Cumbria or Strathclyde for many generations.",
    "Roedd Rhydderch, a elwid wedyn yn Rhydderch Hael, gyda Nudd a Mordaf yn un o ‘Dri Hael Ynys Prydain’; yn ôl buchedd Columba gan Adamnan, roedd yn gyfaill i’r "
    "sant ac yn llywodraethu yn Allt Glud, Dumbarton; atebodd Columba y byddai’n marw yn ei dŷ ei hun ar ei wely plu, a dyna a ddigwyddodd; ystyr Dunbretan "
    "yw caer y Brythoniaid; gyrrwyd Cyndeyrn i ogledd Cymru, lle sefydlodd Lanelwy, ond galwodd Rhydderch ef yn ôl; cyfarfod yn Hoddam, a sefydlu Glasgow; "
    "brwydr Arfderydd tua 575 yn fuddugoliaeth i Rydderch dros Wenddoleu ap Ceidio; rhoddodd ei deulu frenhinoedd i Ystrad Clud am genedlaethau lawer."),
   _LL1)
_c("f15a-lloyd1-937", _LS, "Hywel the Good, vol. I, pp. 333–336 and note 52", _LLOYD1,
   ("Hywel entered heartily into Athelstan’s design of linking Wales with England by attendance at the English court; he led no expedition across "
    "the border, and secured to Athelstan the faithful allegiance of his brother chiefs even in 937, the year of rebellion, when the league against "
    "Wessex included the Scots, the Danes and the Strathclyde Britons, and only the Southern Britons held aloof; the Welsh annal hereabouts runs a "
    "year ahead, so that the battle of Brunanburh, the death of Athelstan, the death of Olaf Godfreyson, the devastation of Strathclyde and the "
    "death of Edmund are all post-dated a year.",
    "Ymunodd Hywel yn galonnog â chynllun Athelstan; ni arweiniodd ymgyrch dros y ffin, a chadwodd ffyddlondeb ei gyd-dywysogion i Athelstan hyd yn oed yn 937, "
    "pan oedd yr Albanwyr, y Daniaid a Brythoniaid Ystrad Clud yn y cynghrair yn erbyn Wessex, a’r Brythoniaid Deheuol yn unig yn cadw draw; mae’r cronicl "
    "Cymreig flwyddyn ar y blaen yma, fel bod Brunanburh, marw Athelstan, anrheithio Ystrad Clud a marw Edmund i gyd flwyddyn yn hwyr."),
   _LL1)

ADD["battle:strathclyde946"] = dict(
    en=[
        "## Rhydderch Hael at the Rock of Clyde",
        "That kinship was very old. Long before the wasting of 946, the Cymry remembered a king of the Clyde as one of the greatest of their own: Rhydderch, called in later times Rhydderch Hael, the Open-handed, and counted with Nudd and Mordaf among the Three Generous Men of the Island of Britain.[[cite:f15a-lloyd1-rhydderch]]",
        "He ruled at the Rock of Clyde, which the Britons called Allt Glud, ‘the height of the Clyde’, now Dumbarton, whose name means the fort of the Britons. The old Welsh form of the name, Alt Glut, is found in an early manuscript of Bede.[[cite:f15a-lloyd1-rhydderch]]",
        "Adamnan, writing the Life of Saint Columba at the end of the seventh century, calls Rhydderch a friend of the saint. When the king sent to Iona to ask whether he would fall by the hands of his enemies, Columba answered that he would escape all their wiles and die in his own house, on his couch of feathers, and Adamnan says it came true.[[cite:f15a-lloyd1-rhydderch]]",
        "## Cyndeyrn Between Clyde and Clwyd",
        "Rhydderch’s kingdom was joined to Wales by a saint as well. Kentigern, Cyndeyrn in Cymraeg, had been driven from the banks of the Clyde to north Wales, where he founded the monastery of Llanelwy, St Asaph.[[cite:f15a-lloyd1-rhydderch]]",
        "When Rhydderch won the chief power in the north, he invited Cyndeyrn back. There was a memorable meeting at Hoddam in Dumfriesshire, and within a few years the monastic centre of Glasgow was founded, not far from Rhydderch’s stronghold at Dumbarton.[[cite:f15a-lloyd1-rhydderch]]",
        "About 575 Rhydderch won the battle of Arfderydd, at Arthuret near Carlisle, over Gwenddoleu ap Ceidio, and his power was firmly set. A branch of his family gave kings to Strathclyde for many generations.[[cite:f15a-lloyd1-rhydderch]]",
        "## The Siege of Dumbarton",
        "The Rock of Clyde had already stood one terrible siege before the Saxons came. In 870 Olaf and Ivar, two kings of the Northmen, besieged Dumbarton, and at the end of four months they destroyed and plundered it; an Irish writer says that the people inside were brought down by hunger and thirst after the well in the middle of the fortress dried up.[[cite:g50-essh-strathclyde]]",
        "The Welsh chroniclers recorded that loss too. The Welsh Annals say, ‘The citadel of Dumbarton was broken by the gentiles’, and the Chronicle of the Princes, ‘the castle of Dumbarton was destroyed by the pagans’.[[cite:g50-essh-strathclyde]]",
        "The next year Olaf and Ivar came back to Dublin with two hundred ships and a great spoil of English, Britons and Picts, and in 872 Artgal, king of the Britons of Strathclyde, was slain.[[cite:g50-essh-strathclyde]] Yet the kingdom of the Britons on the Clyde lived on.",
        "## The Year of Brunanburh",
        "In 937 the Britons of Strathclyde joined the Scots and the Danes in a great league against Athelstan of Wessex, which ended in the battle of Brunanburh. Hywel Dda kept the princes of Wales out of that war: as J. E. Lloyd wrote, only the Southern Britons held aloof.[[cite:f15a-lloyd1-937]]",
        "The Welsh Annals noted Brunanburh, the death of Athelstan, the wasting of Strathclyde and the death of Edmund, each a year later than the true date, for in these years the annal runs a year ahead.[[cite:f15a-lloyd1-937]]",
        "So the clerks of St Davids, who had once mourned the fall of Dumbarton, set down the wasting of 946 in the same spirit, as one more sorrow that had fallen on their own kin in the north.[[cite:f15a-lloyd1-937]][[cite:g50-essh-strathclyde]]",
    ],
    cy=[
        "## Rhydderch Hael yn Allt Glud",
        "Roedd y berthynas honno’n hen iawn. Ymhell cyn anrheithio 946, cofiai’r Cymry frenin ar y Clud fel un o’r mwyaf o’u heiddo eu hunain: Rhydderch, a elwid yn ddiweddarach yn Rhydderch Hael, ac a gyfrifid gyda Nudd a Mordaf ymhlith Tri Hael Ynys Prydain.[[cite:f15a-lloyd1-rhydderch]]",
        "Llywodraethai yng Nghraig y Clud, a alwai’r Brythoniaid yn Allt Glud, ‘uchelder y Clud’, sef Dumbarton heddiw, a’i enw’n golygu caer y Brythoniaid. Ceir yr hen ffurf Gymraeg ar yr enw, Alt Glut, mewn llawysgrif gynnar o Beda.[[cite:f15a-lloyd1-rhydderch]]",
        "Mae Adamnan, wrth ysgrifennu Buchedd Columba Sant ar ddiwedd y seithfed ganrif, yn galw Rhydderch yn gyfaill i’r sant. Pan anfonodd y brenin i Iona i ofyn a fyddai’n syrthio gan ddwylo ei elynion, atebodd Columba y byddai’n dianc rhag eu holl ddichellion ac yn marw yn ei dŷ ei hun, ar ei wely plu, a dywed Adamnan i hynny ddod yn wir.[[cite:f15a-lloyd1-rhydderch]]",
        "## Cyndeyrn rhwng Clud a Chlwyd",
        "Cysylltwyd teyrnas Rhydderch â Chymru gan sant hefyd. Roedd Kentigern, Cyndeyrn yn Gymraeg, wedi ei yrru o lannau’r Clud i ogledd Cymru, lle sefydlodd fynachlog Llanelwy.[[cite:f15a-lloyd1-rhydderch]]",
        "Pan enillodd Rhydderch y prif rym yn y gogledd, gwahoddodd Gyndeyrn yn ôl. Bu cyfarfod cofiadwy yn Hoddam yn Dumfries, ac ymhen ychydig flynyddoedd sefydlwyd canolfan fynachaidd Glasgow, heb fod ymhell o gadarnle Rhydderch yn Dumbarton.[[cite:f15a-lloyd1-rhydderch]]",
        "Tua 575 enillodd Rhydderch frwydr Arfderydd, yn Arthuret ger Caerliwelydd, dros Wenddoleu ap Ceidio, a sefydlwyd ei rym yn gadarn. Rhoddodd cangen o’i deulu frenhinoedd i Ystrad Clud am genedlaethau lawer.[[cite:f15a-lloyd1-rhydderch]]",
        "## Gwarchae Dumbarton",
        "Roedd Craig y Clud eisoes wedi wynebu un gwarchae ofnadwy cyn i’r Saeson ddod. Yn 870 gwarchaeodd Olaf ac Ivar, dau frenin y Llychlynwyr, ar Dumbarton, ac ar ddiwedd pedwar mis dinistriasant ac ysbeiliasant hi; dywed awdur Gwyddelig i’r bobl oddi mewn gael eu trechu gan newyn a syched wedi i’r ffynnon yng nghanol y gaer sychu.[[cite:g50-essh-strathclyde]]",
        "Cofnododd croniclwyr Cymru y golled honno hefyd. Dywed Annales Cambriae, ‘Torrwyd caer Dumbarton gan y cenhedloedd’, a Brut y Tywysogion, ‘dinistriwyd castell Dumbarton gan y paganiaid’.[[cite:g50-essh-strathclyde]]",
        "Y flwyddyn wedyn daeth Olaf ac Ivar yn ôl i Ddulyn gyda dau gant o longau ac ysbail fawr o Saeson, Brythoniaid a Phictiaid, ac yn 872 lladdwyd Artgal, brenin Brythoniaid Ystrad Clud.[[cite:g50-essh-strathclyde]] Eto parhaodd teyrnas y Brythoniaid ar y Clud.",
        "## Blwyddyn Brunanburh",
        "Yn 937 ymunodd Brythoniaid Ystrad Clud â’r Albanwyr a’r Daniaid mewn cynghrair mawr yn erbyn Athelstan o Wessex, a ddaeth i ben ym mrwydr Brunanburh. Cadwodd Hywel Dda dywysogion Cymru allan o’r rhyfel hwnnw: fel yr ysgrifennodd J. E. Lloyd, dim ond y Brythoniaid Deheuol a gadwodd draw.[[cite:f15a-lloyd1-937]]",
        "Nododd Annales Cambriae Brunanburh, marw Athelstan, anrheithio Ystrad Clud a marw Edmund, bob un flwyddyn yn hwyrach na’r gwir ddyddiad, oherwydd yn y blynyddoedd hyn mae’r cronicl flwyddyn ar y blaen.[[cite:f15a-lloyd1-937]]",
        "Felly cofnododd clerigwyr Tyddewi, a fu unwaith yn galaru am gwymp Dumbarton, anrheithio 946 yn yr un ysbryd, fel un gofid arall a ddaethai ar eu ceraint eu hunain yn y gogledd.[[cite:f15a-lloyd1-937]][[cite:g50-essh-strathclyde]]",
    ],
)

# ---------- Narberth ----------
_c("f15a-lewis-narberth", _SL, "Narberth (Arberth), Pembrokeshire", _LEWIS,
   ("In ancient records called Arberth, and still so called by the Welsh; mention occurs of Pwyll Pendefig, of the royal house of Dyfed, setting out "
    "from his palace of Narberth to hunt in the Vale of Cych; on the conquest of Pembrokeshire by Arnulph de Montgomery the place became the head of "
    "a lordship, said to have been given to Stephen Perrot, who raised a fortress on Camp Hill, between Templeton and the town, in thick forest, "
    "whose works the Welsh chronicles say were destroyed by Gruffudd ap Rhys; Sir Andrew Perrot later built the castle, commanding the pass of the "
    "valley, garrisoned it with Flemings settled by Henry I and built houses for them, the origin of the town; Henry VIII gave the lordship and "
    "castle to Sir Rhys ap Thomas, when it was in good repair, Leland describing it as ‘a praty pile of old Sir Rees’; it suffered in the Civil "
    "War but stayed habitable until 1657, when it was part of the possessions of the Barlows of Slebech, who under James II won leave to hold a "
    "market and fair; the town of three streets from the market-place stands on an eminence above a narrow valley; limestone in the south of the "
    "parish, burnt for lime and quarried for building, some polished into mantelpieces of great beauty; a new market-house, one of the most "
    "commodious in South Wales, built by the Baron de Rutzen of Slebech Hall; market on Thursday; fairs on 21 March, 13 May, 2 and 29 June, 10 "
    "August, 23 September, 26 October and 11 December, all noted cattle fairs, much resorted to by graziers and drovers from England; hats and "
    "shoes made; by the Act of 1832 Narberth was made a borough contributory with Fishguard to Haverfordwest; a county court from 1847; the "
    "church of St Andrew, supposed to have been first built by Sir Andrew Perrot, lately rebuilt partly by subscription with £150 from the "
    "Incorporated Society, in the later English style, with 150 free sittings.",
    "Arberth mewn hen gofnodion, a dyna’i enw o hyd gan y Cymry; sonnir am Bwyll Pendefig Dyfed yn cychwyn o’i lys yn Arberth i hela yng Nglyn Cuch; daeth yn "
    "ben arglwyddiaeth a roddwyd, meddir, i Stephen Perrot, a gododd amddiffynfa ar Camp Hill rhwng Templeton a’r dref; adeiladodd Syr Andrew Perrot y castell "
    "a’i gadw gyda Fflemingiaid; rhoddodd Harri VIII y castell i Syr Rhys ap Thomas, ‘a praty pile of old Sir Rees’ yn ôl Leland; yn gyfannedd hyd 1657, yn "
    "eiddo i Farlowiaid Slebech; calchfaen a gaboli’n fantelli hardd; neuadd farchnad newydd gan y Barwn de Rutzen; wyth ffair wartheg y flwyddyn, a phorwyr "
    "a phorthmyn o Loegr yn dod iddynt; yn 1832 gwnaed Arberth yn fwrdeistref gyda Abergwaun yn rhan o etholaeth Hwlffordd; eglwys Sant Andreas, a godwyd "
    "gyntaf, meddir, gan Syr Andrew Perrot, newydd ei hailadeiladu."),
   _BHO + "pp242-255")

ADD["town:town-narberth"] = dict(
    en=[
        "## Pwyll Rides Out to Glyn Cuch",
        "The lords who lived in those rooms knew that they held an ancient place. When Samuel Lewis described the town in 1849, he began with the Mabinogi: Arberth, as the Welsh still called it, had been the home of the rulers of the country, and from his palace here Pwyll, prince of Dyfed, set out to hunt in Glyn Cuch.[[cite:f15a-lewis-narberth]]",
        "## Perrot’s Castle and the Flemings",
        "Lewis went on to tell the town’s beginnings as they were told in his day. When Arnulph de Montgomery conquered Pembrokeshire, Narberth became the head of a lordship, which, it was said, was given to Stephen Perrot. He raised a fortress on Camp Hill, between Templeton and the present town, then deep in thick forest, and its works, the Welsh chronicles said, were destroyed by Gruffudd ap Rhys.[[cite:f15a-lewis-narberth]]",
        "In Samuel Lewis’s account, his grandson, Sir Andrew Perrot, built a castle overlooking the valley, stationed Flemish settlers there and built houses for them below the walls. Lewis saw this as the beginning of the town.[[cite:f15a-lewis-narberth]] The visible castle remains are generally dated to the mid-thirteenth century and later.[[cite:g03-cadw-narberth-castle]]",
        "## A Pretty Pile of Old Sir Rhys",
        "When Henry VIII gave the castle to Sir Rhys ap Thomas, it was in good repair. The traveller John Leland saw it and called it ‘a praty pile of old Sir Rees’.[[cite:f15a-lewis-narberth]][[cite:g03-cadw-narberth-castle]]",
        "It was damaged in the Civil War, but people still lived there until 1657, when it formed part of the great estates of the Barlows of Slebech. In the reign of James II the Barlows won leave to hold a market and a fair at Narberth and to take their tolls.[[cite:f15a-lewis-narberth]]",
        "## The Market Town",
        "By 1849 Narberth was a busy market town of three streets meeting at the market-place, on a rise above a narrow valley. The Baron de Rutzen of Slebech Hall, lord of the manor, had built a new market-house at his own expense, said to be one of the most spacious in South Wales, and the market was held every Thursday.[[cite:f15a-lewis-narberth]]",
        "Eight fairs were held through the year, on 21 March, 13 May, 2 and 29 June, 10 August, 23 September, 26 October and 11 December. All of them were noted cattle fairs, and graziers and drovers came to them from England.[[cite:f15a-lewis-narberth]]",
        "In the south of the parish good limestone was burnt for lime and quarried for building, and some of it, taking a fine polish, was made into mantelpieces of great beauty. Hats were made in the town, and the shoe trade was large.[[cite:f15a-lewis-narberth]]",
        "By the Reform Act of 1832 Narberth was made a borough, joining with Fishguard in sending a member for Haverfordwest, and from 1847 a county court sat in the town.[[cite:f15a-lewis-narberth]]",
        "## St Andrew’s Church",
        "The parish church is dedicated to St Andrew, and it was believed to have been first built by Sir Andrew Perrot, the founder of the castle. It had lately been rebuilt, partly by subscription, with a grant of £150 from the Incorporated Society for building churches, and it gave 150 free seats to the people.[[cite:f15a-lewis-narberth]]",
        "So the town of Arberth, on its rise above the valley, kept both its stories: the Norman castle and the Flemish settlers in the records of the lords, and in the mouths of its people the old Welsh name of Pwyll’s court.[[cite:f15a-lewis-narberth]][[cite:t3b-morgan-narberth]]",
    ],
    cy=[
        "## Pwyll yn marchogaeth i Lyn Cuch",
        "Gwyddai’r arglwyddi a fu’n byw yn yr ystafelloedd hynny eu bod yn dal lle hynafol. Pan ddisgrifiodd Samuel Lewis y dref yn 1849, dechreuodd gyda’r Mabinogi: Arberth, fel y’i gelwid o hyd gan y Cymry, fu cartref llywodraethwyr y wlad, ac o’i lys yma y cychwynnodd Pwyll, pendefig Dyfed, i hela yng Nglyn Cuch.[[cite:f15a-lewis-narberth]]",
        "## Castell Perrot a’r Fflemingiaid",
        "Aeth Lewis ymlaen i adrodd dechreuadau’r dref fel yr adroddid hwy yn ei ddydd ef. Pan orchfygodd Arnulph de Montgomery Sir Benfro, daeth Arberth yn ben arglwyddiaeth, a roddwyd, meddid, i Stephen Perrot. Cododd ef amddiffynfa ar Camp Hill, rhwng Templeton a’r dref bresennol, mewn coedwig drwchus bryd hynny, a dinistriwyd ei gwaith, meddai’r croniclau Cymreig, gan Ruffudd ap Rhys.[[cite:f15a-lewis-narberth]]",
        "Yn ôl hanes Samuel Lewis, cododd ei ŵyr, Syr Andrew Perrot, gastell uwchlaw’r dyffryn, gosododd ymsefydlwyr Fflemaidd ynddo ac adeiladodd dai iddynt islaw’r muriau. Gwelai Lewis hyn fel dechrau’r dref.[[cite:f15a-lewis-narberth]] Fel arfer dyddir olion gweladwy’r castell i ganol y drydedd ganrif ar ddeg ac wedyn.[[cite:g03-cadw-narberth-castle]]",
        "## Pentwr del yr hen Syr Rhys",
        "Pan roddodd Harri VIII y castell i Syr Rhys ap Thomas, roedd mewn cyflwr da. Gwelodd y teithiwr John Leland ef a’i alw’n ‘a praty pile of old Sir Rees’.[[cite:f15a-lewis-narberth]][[cite:g03-cadw-narberth-castle]]",
        "Fe’i difrodwyd yn y Rhyfel Cartref, ond roedd pobl yn byw ynddo o hyd hyd 1657, pan oedd yn rhan o ystadau mawr Barlowiaid Slebech. Yn nheyrnasiad Iago II cafodd y Barlowiaid ganiatâd i gynnal marchnad a ffair yn Arberth a chodi eu tollau.[[cite:f15a-lewis-narberth]]",
        "## Y dref farchnad",
        "Erbyn 1849 roedd Arberth yn dref farchnad brysur o dair stryd yn cyfarfod wrth y farchnad, ar godiad tir uwchben dyffryn cul. Roedd y Barwn de Rutzen o Neuadd Slebech, arglwydd y faenor, wedi codi neuadd farchnad newydd ar ei gost ei hun, un o’r rhai helaethaf yn Ne Cymru, meddid, a chynhelid y farchnad bob dydd Iau.[[cite:f15a-lewis-narberth]]",
        "Cynhelid wyth ffair drwy’r flwyddyn, ar 21 Mawrth, 13 Mai, 2 a 29 Mehefin, 10 Awst, 23 Medi, 26 Hydref ac 11 Rhagfyr. Ffeiriau gwartheg enwog oeddynt i gyd, a deuai porwyr a phorthmyn iddynt o Loegr.[[cite:f15a-lewis-narberth]]",
        "Yn ne’r plwyf llosgid calchfaen da yn galch a’i chwarela i adeiladu, a gwnaed peth ohono, gan ei fod yn cymryd sglein dda, yn fantelli o harddwch mawr. Gwneid hetiau yn y dref, ac roedd y fasnach esgidiau’n fawr.[[cite:f15a-lewis-narberth]]",
        "Drwy Ddeddf Ddiwygio 1832 gwnaed Arberth yn fwrdeistref, gan ymuno ag Abergwaun i anfon aelod dros Hwlffordd, ac o 1847 eisteddai llys sirol yn y dref.[[cite:f15a-lewis-narberth]]",
        "## Eglwys Sant Andreas",
        "Cysegrwyd eglwys y plwyf i Sant Andreas, a chredid iddi gael ei chodi gyntaf gan Syr Andrew Perrot, sylfaenydd y castell. Roedd newydd ei hailadeiladu, yn rhannol drwy danysgrifiadau, gyda grant o £150 gan y Gymdeithas Gorfforedig er adeiladu eglwysi, a rhoddai 150 o seddau rhydd i’r bobl.[[cite:f15a-lewis-narberth]]",
        "Felly cadwodd tref Arberth, ar ei chodiad tir uwchben y dyffryn, ei dwy stori: y castell Normanaidd a’r ymsefydlwyr Fflemaidd yng nghofnodion yr arglwyddi, ac ar wefusau ei phobl hen enw Cymraeg llys Pwyll.[[cite:f15a-lewis-narberth]][[cite:t3b-morgan-narberth]]",
    ],
)
