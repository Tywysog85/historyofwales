"""Ten-minute top-ups, batch q0312b (3 December 2026): the person pages Ivor Allchurch and Philip Jones Griffiths.
Lines go after the earlier write-ups (person_long_modern_i.py, person_more_3min_c.py and five_b17b.py for Ivor
Allchurch; person_long_modern_j.py and five_b13c.py for Philip Jones Griffiths). Read from Swansea City's own
history pages, the Newcastle United history site, Cardiff City's 125-year history, the Welsh Sports Hall of Fame,
the Dictionary of Welsh Biography, the Guardian obituary as kept by the Philip Jones Griffiths Foundation, the
Frontline Club, the History News Network (New York Times obituary) and Amgueddfa Cymru."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_SCFC = ("Swansea City AFC", "Swansea City AFC")

# ---------------------------------------------------------------- Ivor Allchurch
_c("q0312b-scfc-dragons", ("Swansea City, Swans and Dragons", "Swansea City, Swans and Dragons"),
   "Swans and Dragons: Ivor Allchurch", _SCFC,
   ("Spotted at 14 playing for Cwm Level’s under-18s by Joe Sykes; first goal in a 3–0 FA Cup third-round win over Birmingham City, January 1950; "
    "Joe Mercer of Arsenal said he had ‘nearly frightened us to death’; Welsh Cup won 4–1 against Wrexham, April 1950; in 1950–51 the youngest "
    "player in club history to play every match of a season; Wales debut a month after Len joined the club, a 4–2 defeat by England at Roker Park; "
    "first goal the winner in a 1–0 win in Scotland, November 1951; last cap against Chile in 1966; after Billy McCandless died in 1955 he sat on a "
    "three-man selection committee with Ron Burgess and Joe Sykes; second spell 1965–68, 52 goals in 144 games; winner in the 1966 Welsh Cup final "
    "against Chester; 17 league goals in 40 games in 1967–68; last match a 2–0 defeat at Hartlepool United, 11 May 1968; 186 goals in 502 games for "
    "Swansea, the club record; later Worcester City, Pontardawe Athletic and player-manager of Haverfordwest County.",
    "Fe’i gwelwyd yn 14 oed yn chwarae i dîm dan-18 Cwm Level gan Joe Sykes; ei gôl gyntaf mewn buddugoliaeth 3–0 dros Birmingham City yn nhrydedd "
    "rownd Cwpan FA, Ionawr 1950; dywedodd Joe Mercer o Arsenal ei fod bron â’u dychryn i farwolaeth; Cwpan Cymru wedi’i ennill 4–1 yn erbyn Wrecsam, "
    "Ebrill 1950; yn 1950–51 y chwaraewr ieuengaf yn hanes y clwb i chwarae pob gêm mewn tymor; ei gap cyntaf fis wedi i Len ymuno â’r clwb, colled "
    "4–2 i Loegr yn Roker Park; ei gôl gyntaf yn gôl fuddugol 1–0 yn yr Alban, Tachwedd 1951; ei gap olaf yn erbyn Chile yn 1966; wedi marw Billy "
    "McCandless yn 1955 bu ar bwyllgor dewis tri dyn gyda Ron Burgess a Joe Sykes; ail gyfnod 1965–68, 52 gôl mewn 144 gêm; y gôl fuddugol yn "
    "rownd derfynol Cwpan Cymru 1966 yn erbyn Caer; 17 gôl gynghrair mewn 40 gêm yn 1967–68; ei gêm olaf yn golled 2–0 yn Hartlepool, 11 Mai 1968; "
    "186 gôl mewn 502 gêm i Abertawe, record y clwb; wedyn Worcester City, Pontardawe a chwaraewr-reolwr Hwlffordd."),
   "https://swanseacity.com/news/swans-and-dragons-ivor-allchurch")

_c("q0312b-scfc-len", ("Swansea City, 2016", "Swansea City, 2016"), "Sad passing of Len Allchurch", _SCFC,
   ("Len, younger brother of Ivor, died aged 83 (statement of 16 November 2016); captained Swansea Schoolboys and won a Welsh Schoolboy cap; "
    "signed professional in October 1950; a regular from 1954–55 for seven seasons; to Sheffield United in March 1961 for £14,000, helping them to "
    "promotion; to Stockport County in September 1965, starring in the 1966–67 Fourth Division title; back at Swansea in July 1969, helped win "
    "promotion and retired there in 1971 aged 38; 60 goals in 347 league games; 11 Wales caps and the 1958 World Cup; finished at Haverfordwest.",
    "Bu farw Len, brawd iau Ivor, yn 83 oed (datganiad 16 Tachwedd 2016); bu’n gapten Ysgolion Abertawe ac enillodd gap ysgolion Cymru; arwyddodd "
    "yn broffesiynol ym mis Hydref 1950; yn chwaraewr cyson o 1954–55 am saith tymor; i Sheffield United ym mis Mawrth 1961 am £14,000, gan eu helpu "
    "i ddyrchafiad; i Stockport County ym mis Medi 1965, yn serennu wrth ennill y Bedwaredd Adran yn 1966–67; yn ôl yn Abertawe ym mis Gorffennaf "
    "1969, helpodd i ennill dyrchafiad ac ymddeolodd yno yn 1971 yn 38 oed; 60 gôl mewn 347 gêm gynghrair; 11 cap a Chwpan y Byd 1958; gorffen yn Hwlffordd."),
   "https://www.swanseacity.com/news/sad-passing-len-allchurch")

_c("q0312b-scfc-mural", ("Swansea City, 2024", "Swansea City, 2024"),
   "Swansea City Supporters’ Trust honour Swans legends with new project", _SCFC,
   ("The Supporters’ Trust and the Former Players’ Association honoured Ivor and Len Allchurch with a mural on an equipment box on Cwm Level Road, "
    "close to where the brothers grew up in Plasmarl; pupils of Plasmarl Primary School were invited; Esme Allchurch, Ivor’s widow, said it was "
    "‘brilliant for kids at the school now to see’; the project recognises former players who represented Swansea City and Wales.",
    "Anrhydeddodd yr Ymddiriedolaeth Cefnogwyr a Chymdeithas y Cyn-chwaraewyr Ivor a Len Allchurch â murlun ar focs offer ar Heol Cwm Level, yn "
    "agos at lle magwyd y brodyr ym Mhlasmarl; gwahoddwyd disgyblion Ysgol Gynradd Plasmarl; dywedodd Esme Allchurch, gweddw Ivor, ei fod yn wych "
    "i blant yr ysgol ei weld; mae’r prosiect yn cydnabod cyn-chwaraewyr a gynrychiolodd Abertawe a Chymru."),
   "https://www.swanseacity.com/news/swansea-city-supporters-trust-honour-swans-legends-new-project")

_c("q0312b-nufc", ("NUFC history", "Hanes NUFC"), "Ivor Allchurch (1958/59 to 1961/62)",
   ("nufc-history.co.uk, Newcastle United history site", "nufc-history.co.uk, gwefan hanes Newcastle United"),
   ("Signed in October 1958, aged 28, the forms signed at Manchester’s Exchange Station; two goals on his debut against Leicester City at St James’ "
    "Park; linked up with George Eastham and Len White; captained the side; Newcastle relegated during his time; became the club’s highest-paid "
    "player at £60 a week after the maximum wage was lifted; 154 games and 51 goals; joined Cardiff in August 1962, his wife having ‘yearned to "
    "return to Wales’; Dave Bowen: ‘He possessed that extra bit of magic which makes great players stand apart.’",
    "Arwyddodd ym mis Hydref 1958, yn 28 oed, a’r ffurflenni wedi’u llofnodi yng ngorsaf Exchange Manceinion; dwy gôl yn ei gêm gyntaf yn erbyn "
    "Leicester City yn St James’ Park; cydweithiodd â George Eastham a Len White; bu’n gapten; disgynnodd Newcastle yn ystod ei gyfnod; daeth yn "
    "chwaraewr ar y cyflog uchaf yn y clwb, £60 yr wythnos, wedi codi’r uchafswm cyflog; 154 gêm a 51 gôl; ymunodd â Chaerdydd ym mis Awst 1962, "
    "a’i wraig yn hiraethu am ddychwelyd i Gymru; Dave Bowen: roedd ganddo’r tamaid ychwanegol o hud sy’n gwahanu chwaraewyr mawr."),
   "https://nufc-history.co.uk/profiles/1950s/ivor-allchurch.html")

_c("q0312b-ccfc", ("Cardiff City FC", "Cardiff City FC"), "125 years of Cardiff City: Adventures in Europe, 1962–1974",
   ("Cardiff City FC", "Cardiff City FC"),
   ("Bill Jones spent £18,000 to bring Ivor Allchurch from Newcastle; he captained City on his debut in a 4–4 draw with Newcastle, his former club; "
    "Mel Charles had become a Bluebird in 1962 and John Charles came from Roma; the club won the Welsh Cup in 1964, beating Bangor City 2–0 in a "
    "replayed final; Esbjerg were the club’s first European opponents, in September 1964; then Sporting Lisbon (2–1 away, 0–0 at Ninian Park) and "
    "Real Zaragoza (2–2 away, 1–0 lost at home).",
    "Gwariodd Bill Jones £18,000 i ddod ag Ivor Allchurch o Newcastle; bu’n gapten ar City yn ei gêm gyntaf, gêm gyfartal 4–4 yn erbyn Newcastle, "
    "ei hen glwb; roedd Mel Charles wedi ymuno yn 1962 a daeth John Charles o Roma; enillodd y clwb Gwpan Cymru yn 1964, gan guro Bangor 2–0 mewn "
    "ailchwarae; Esbjerg oedd gwrthwynebwyr Ewropeaidd cyntaf y clwb, ym mis Medi 1964; wedyn Sporting Lisbon (2–1 oddi cartref, 0–0 ar Barc Ninian) "
    "a Real Zaragoza (2–2 oddi cartref, colli 1–0 gartref)."),
   "https://www.cardiffcityfc.co.uk/news/125-years-cardiff-city-adventures-europe-1962-1974")

_c("q0312b-whof", ("Welsh Sports Hall of Fame", "Oriel Anfarwolion Chwaraeon Cymru"), "Ivor Allchurch, induction no. 30 (1995)",
   ("Welsh Sports Hall of Fame", "Oriel Anfarwolion Chwaraeon Cymru"),
   ("Inducted in 1995, football; signed for Cardiff City in August 1962 for £15,000; 694 league games and 251 goals; Cliff Jones: ‘He had the lot, "
    "including a marvellous temperament’, and he ‘would have been a sensation in the game today’; Dave Bowen, Wales captain in 1958: ‘He could have "
    "played for any of the teams out there’, and he kept urging Arsenal to sign him.",
    "Fe’i derbyniwyd yn 1995, pêl-droed; arwyddodd i Gaerdydd ym mis Awst 1962 am £15,000; 694 gêm gynghrair a 251 gôl; Cliff Jones: roedd popeth "
    "ganddo, gan gynnwys anian ryfeddol, a byddai’n ‘sensation’ yn y gêm heddiw; Dave Bowen, capten Cymru yn 1958: gallai fod wedi chwarae i unrhyw "
    "un o’r timau yno, a bu’n annog Arsenal dro ar ôl tro i’w arwyddo."),
   "https://welsh-sports-hall-of-fame.wales/?p=593")

ADD["person:ivor-allchurch"] = dict(
    en=[
        "## The Boy From Cwm Level",
        "Long before the statue and the record books, there was a fair-haired boy playing on the fields near home. Joe Sykes first saw him when he was fourteen, turning out for the under-18 side of Cwm Level, the local club near Plasmarl, and a year later Ivor was on the books at the Vetch Field as an amateur.[[cite:q0312b-scfc-dragons]] He was given time to grow, and when he was ready, he was ready all at once.",
        "His first goal for Swansea came in January 1950, in a 3–0 win over Birmingham City in the third round of the FA Cup. In the next round the Swans went to Arsenal and lost only 2–1, and Ivor played so well that Joe Mercer, the great Arsenal half-back, said afterwards that the young Welshman had ‘nearly frightened us to death’. Arsenal went on to win the cup that season. In April 1950 Ivor had his first medal, when Swansea beat Wrexham 4–1 in the final of the Welsh Cup, and he was again the best man on the field. In 1950–51 he played in every one of the club’s matches, the youngest player in Swansea’s history to do so.[[cite:q0312b-scfc-dragons]]",
        "## Two Brothers at the Vetch",
        "He was not the only Allchurch on his way. His younger brother Len, four years his junior, had captained Swansea Schoolboys and won a Welsh schoolboy cap, and in October 1950 he signed as a professional at the Vetch.[[cite:q0312b-scfc-len]] Only a month later Ivor won his first cap for Wales, against England at Roker Park in Sunderland. Wales lost 4–2, but a year later, in November 1951, Ivor scored his first goal for his country, and it won the match 1–0 in Scotland.[[cite:q0312b-scfc-dragons]]",
        "Len was a winger, quick and direct, and from 1954–55 he was a regular in the Swansea side for seven seasons. In March 1961 he went to Sheffield United for £14,000 and helped them win promotion that very season; in 1965 he moved to Stockport County, where he was the star of the side that won the Fourth Division title in 1966–67. Like his brother he came home in the end, rejoining Swansea in July 1969, helping them to promotion and retiring at his boyhood club in 1971, at the age of thirty-eight. He won eleven caps for Wales and went with Ivor to the World Cup in Sweden in 1958.[[cite:q0312b-scfc-len]]",
        "Ivor was trusted with more than goals. When the Swansea manager Billy McCandless died in 1955, the club did not appoint a new man straight away; instead the team was picked by a committee of three, Ron Burgess, Joe Sykes and Ivor himself, still only in his mid-twenties.[[cite:q0312b-scfc-dragons]] It says much about the respect in which the quiet young man was held in the dressing room.",
        "## Captain on Tyneside",
        "When the move to Newcastle came at last, in October 1958, it came in a hurry. The forms were signed, so the Newcastle story goes, at Manchester’s Exchange Station, and the very next day, 11 October, he played his first game at St James’ Park against Leicester City and scored twice in a 3–1 win.[[cite:q0312b-nufc]][[cite:q0312b-scfc-dragons]] He played up front alongside George Eastham and the goalscorer Len White, and he was soon made captain.[[cite:q0312b-nufc]]",
        "These were years of change in English football. After George Eastham’s fight with the club over his contract, and the lifting of the maximum wage in 1961, Ivor became the best-paid player at Newcastle, on £60 a week. The team itself struggled, and Newcastle went down to the Second Division during his time there. He played 154 games and scored 51 goals in the black and white stripes, and the man who had refused so many offers to leave Wales was never quite at home in the north-east: his wife, the Newcastle historians say, ‘yearned to return to Wales’.[[cite:q0312b-nufc]] Dave Bowen, who captained Wales in Sweden and later managed them, summed him up: ‘He possessed that extra bit of magic which makes great players stand apart.’[[cite:q0312b-nufc]]",
        "## Captain at Ninian Park",
        "In August 1962 he came back to Wales, to Cardiff City, for a fee the sources give as between £15,000 and £18,000.[[cite:q0312b-whof]][[cite:q0312b-ccfc]] The fixture list had a sense of humour: in his first game for Cardiff he led the side out as captain against Newcastle, his old club, and the match ended in a 4–4 draw.[[cite:q0312b-ccfc]]",
        "!! person-john-charles",
        "Ninian Park in those years was full of old friends from Sweden. Mel Charles had joined Cardiff in 1962, and his brother John, the Gentle Giant himself, came home from Roma to join them.[[cite:q0312b-ccfc]] The club was hoping for a quick return to the First Division, and that did not come, but in 1964 Cardiff won the Welsh Cup, beating Bangor City 2–0 in a replayed final, and the cup took them into European football for the first time. In the Cup Winners’ Cup of 1964–65 they beat Esbjerg of Denmark, then won 2–1 in Lisbon against Sporting and held them 0–0 at Ninian Park, before going out to Real Zaragoza.[[cite:q0312b-ccfc]] By the summer of 1965 the club was turning to younger men, and Ivor, at thirty-five, went home.",
        "## The Last Seasons at the Vetch",
        "His second spell at Swansea lasted three seasons, and he scored 52 goals in it. In 1966 he scored the winning goal in the final of the Welsh Cup against Chester, and in the same year he was made an MBE. The club was relegated to the bottom division in 1966–67, but Ivor did not stop: in 1967–68, at thirty-eight, he scored 17 league goals in 40 games. His last match for Swansea was a 2–0 defeat at Hartlepool United on 11 May 1968.[[cite:q0312b-scfc-dragons]]",
        "By then he had played 502 games for the Swans and scored 186 goals, a record for the club. He had won the last of his 68 caps two years before, against Chile in 1966.[[cite:q0312b-scfc-dragons]] Even then he did not hang up his boots. He played for Worcester City, was player-manager of Haverfordwest County, where Len too would finish his career, and played on for Pontardawe Athletic in the Welsh League.[[cite:q0312b-scfc-dragons]][[cite:q0312b-scfc-len]]",
        "## What His Team-Mates Said",
        "The men who played beside him never tired of praising him. Cliff Jones, the winger who scored the second goal against Israel in 1958, said simply: ‘He had the lot, including a marvellous temperament’, and added that he ‘would have been a sensation in the game today’. Dave Bowen went further: ‘He could have played for any of the teams out there’, he said of the World Cup, and he told how he had urged Arsenal again and again to sign him.[[cite:q0312b-whof]] In 1995, two years before his death, Ivor was received into the Welsh Sports Hall of Fame.[[cite:q0312b-whof]]",
        "## A Mural in Plasmarl",
        "Len outlived his brother by nearly twenty years. He was a regular at the Liberty Stadium until ill health stopped him, and he died in November 2016, aged eighty-three.[[cite:q0312b-scfc-len]] Eight years later the two brothers came home to Plasmarl together. In 2024 the Swansea City Supporters’ Trust and the Former Players’ Association painted their pictures on an equipment box on Cwm Level Road, a few yards from where they grew up, and the children of Plasmarl Primary School were invited to come and learn who they were. Esme Allchurch, Ivor’s widow, said it was ‘brilliant for kids at the school now to see’.[[cite:q0312b-scfc-mural]] The boy whom Joe Sykes saw playing for Cwm Level is back on Cwm Level Road, where the next fair-haired boy can look up and see him.",
    ],
    cy=[
        "## Y Bachgen o Gwm Level",
        "Ymhell cyn y cerflun a’r llyfrau record, roedd bachgen pengolau yn chwarae ar y caeau ger ei gartref. Gwelodd Joe Sykes ef gyntaf pan oedd yn bedair ar ddeg oed, yn chwarae i dîm dan-18 Cwm Level, y clwb lleol ger Plasmarl, a blwyddyn yn ddiweddarach roedd Ivor ar lyfrau’r Vetch fel amatur.[[cite:q0312b-scfc-dragons]] Cafodd amser i dyfu, a phan oedd yn barod, roedd yn barod ar unwaith.",
        "Daeth ei gôl gyntaf i Abertawe ym mis Ionawr 1950, mewn buddugoliaeth 3–0 dros Birmingham City yn nhrydedd rownd Cwpan FA Lloegr. Yn y rownd nesaf aeth yr Elyrch i Arsenal a cholli dim ond 2–1, a chwaraeodd Ivor mor dda nes i Joe Mercer, hanerwr mawr Arsenal, ddweud wedyn fod y Cymro ifanc ‘bron â’n dychryn ni i farwolaeth’. Aeth Arsenal ymlaen i ennill y cwpan y tymor hwnnw. Ym mis Ebrill 1950 enillodd Ivor ei fedal gyntaf, pan gurodd Abertawe Wrecsam 4–1 yn rownd derfynol Cwpan Cymru, ac ef eto oedd y gorau ar y cae. Yn 1950–51 chwaraeodd ym mhob un o gemau’r clwb, y chwaraewr ieuengaf yn hanes Abertawe i wneud hynny.[[cite:q0312b-scfc-dragons]]",
        "## Dau Frawd yn y Vetch",
        "Nid ef oedd yr unig Allchurch ar ei ffordd. Roedd ei frawd iau Len, bedair blynedd yn iau, wedi bod yn gapten ar dîm Ysgolion Abertawe ac wedi ennill cap ysgolion Cymru, ac ym mis Hydref 1950 arwyddodd yn chwaraewr proffesiynol yn y Vetch.[[cite:q0312b-scfc-len]] Fis yn unig yn ddiweddarach enillodd Ivor ei gap cyntaf dros Gymru, yn erbyn Lloegr yn Roker Park yn Sunderland. Collodd Cymru 4–2, ond flwyddyn wedyn, ym mis Tachwedd 1951, sgoriodd Ivor ei gôl gyntaf dros ei wlad, a honno a enillodd y gêm 1–0 yn yr Alban.[[cite:q0312b-scfc-dragons]]",
        "Asgellwr oedd Len, yn gyflym ac yn uniongyrchol, ac o 1954–55 roedd yn chwarae’n gyson i Abertawe am saith tymor. Ym mis Mawrth 1961 aeth i Sheffield United am £14,000 a’u helpu i ennill dyrchafiad yr un tymor; yn 1965 symudodd i Stockport County, lle bu’n seren y tîm a enillodd y Bedwaredd Adran yn 1966–67. Fel ei frawd, daeth adref yn y diwedd, gan ailymuno ag Abertawe ym mis Gorffennaf 1969, eu helpu i ddyrchafiad ac ymddeol yng nghlwb ei blentyndod yn 1971, yn dri deg wyth oed. Enillodd un cap ar ddeg dros Gymru ac aeth gydag Ivor i Gwpan y Byd yn Sweden yn 1958.[[cite:q0312b-scfc-len]]",
        "Roedd Ivor yn cael ei drystio â mwy na goliau. Pan fu farw rheolwr Abertawe, Billy McCandless, yn 1955, ni phenododd y clwb ddyn newydd ar unwaith; yn hytrach dewiswyd y tîm gan bwyllgor o dri, Ron Burgess, Joe Sykes ac Ivor ei hun, ac yntau ond yng nghanol ei ugeiniau.[[cite:q0312b-scfc-dragons]] Mae’n dweud llawer am y parch a oedd i’r dyn ifanc tawel yn yr ystafell newid.",
        "## Capten ar Lannau Tyne",
        "Pan ddaeth y symud i Newcastle o’r diwedd, ym mis Hydref 1958, daeth ar frys. Llofnodwyd y ffurflenni, yn ôl stori Newcastle, yng ngorsaf Exchange ym Manceinion, a’r diwrnod wedyn, 11 Hydref, chwaraeodd ei gêm gyntaf yn St James’ Park yn erbyn Leicester City a sgorio dwy gôl mewn buddugoliaeth 3–1.[[cite:q0312b-nufc]][[cite:q0312b-scfc-dragons]] Chwaraeodd yn y blaen ochr yn ochr â George Eastham a’r sgoriwr Len White, a chyn hir fe’i gwnaed yn gapten.[[cite:q0312b-nufc]]",
        "Roedd y rhain yn flynyddoedd o newid ym mhêl-droed Lloegr. Wedi brwydr George Eastham â’r clwb dros ei gytundeb, a chodi’r uchafswm cyflog yn 1961, daeth Ivor yn chwaraewr ar y cyflog uchaf yn Newcastle, £60 yr wythnos. Cael trafferth a wnaeth y tîm ei hun, a disgynnodd Newcastle i’r Ail Adran yn ystod ei gyfnod yno. Chwaraeodd 154 o gemau a sgorio 51 gôl yn y streipiau du a gwyn, ac ni fu’r dyn a wrthododd gymaint o gynigion i adael Cymru erioed yn gwbl gartrefol yn y gogledd-ddwyrain: roedd ei wraig, medd haneswyr Newcastle, yn hiraethu am ddychwelyd i Gymru.[[cite:q0312b-nufc]] Crynhodd Dave Bowen, a fu’n gapten ar Gymru yn Sweden ac yn rheolwr arnynt wedyn, y cyfan: ‘Roedd ganddo’r tamaid ychwanegol hwnnw o hud sy’n gwneud i chwaraewyr mawr sefyll ar wahân.’[[cite:q0312b-nufc]]",
        "## Capten ar Barc Ninian",
        "Ym mis Awst 1962 daeth yn ôl i Gymru, i Gaerdydd, am ffi y mae’r ffynonellau’n ei rhoi rhwng £15,000 a £18,000.[[cite:q0312b-whof]][[cite:q0312b-ccfc]] Roedd gan restr y gemau synnwyr digrifwch: yn ei gêm gyntaf i Gaerdydd arweiniodd y tîm allan yn gapten yn erbyn Newcastle, ei hen glwb, a daeth y gêm i ben yn gyfartal 4–4.[[cite:q0312b-ccfc]]",
        "!! person-john-charles",
        "Roedd Parc Ninian yn y blynyddoedd hynny yn llawn hen ffrindiau o Sweden. Roedd Mel Charles wedi ymuno â Chaerdydd yn 1962, a daeth ei frawd John, y Cawr Addfwyn ei hun, adref o Roma atynt.[[cite:q0312b-ccfc]] Roedd y clwb yn gobeithio dychwelyd yn gyflym i’r Adran Gyntaf, ac ni ddaeth hynny, ond yn 1964 enillodd Caerdydd Gwpan Cymru, gan guro Bangor 2–0 mewn ailchwarae, ac aeth y cwpan â hwy i bêl-droed Ewrop am y tro cyntaf. Yng Nghwpan Enillwyr y Cwpanau 1964–65 curasant Esbjerg o Ddenmarc, yna ennill 2–1 yn Lisbon yn erbyn Sporting a’u dal 0–0 ar Barc Ninian, cyn colli i Real Zaragoza.[[cite:q0312b-ccfc]] Erbyn haf 1965 roedd y clwb yn troi at ddynion iau, ac aeth Ivor, yn dri deg pump oed, adref.",
        "## Y Tymhorau Olaf yn y Vetch",
        "Parhaodd ei ail gyfnod yn Abertawe dri thymor, a sgoriodd 52 gôl ynddo. Yn 1966 sgoriodd y gôl fuddugol yn rownd derfynol Cwpan Cymru yn erbyn Caer, ac yn yr un flwyddyn fe’i gwnaed yn MBE. Disgynnodd y clwb i’r adran isaf yn 1966–67, ond ni stopiodd Ivor: yn 1967–68, yn dri deg wyth oed, sgoriodd 17 gôl gynghrair mewn 40 gêm. Ei gêm olaf i Abertawe oedd colled 2–0 yn Hartlepool United ar 11 Mai 1968.[[cite:q0312b-scfc-dragons]]",
        "Erbyn hynny roedd wedi chwarae 502 o gemau i’r Elyrch a sgorio 186 gôl, record i’r clwb. Roedd wedi ennill yr olaf o’i 68 cap ddwy flynedd ynghynt, yn erbyn Chile yn 1966.[[cite:q0312b-scfc-dragons]] Hyd yn oed wedyn ni roddodd ei esgidiau o’r neilltu. Chwaraeodd i Worcester City, bu’n chwaraewr-reolwr Hwlffordd, lle byddai Len hefyd yn gorffen ei yrfa, a chwaraeodd ymlaen i Bontardawe yng Nghynghrair Cymru.[[cite:q0312b-scfc-dragons]][[cite:q0312b-scfc-len]]",
        "## Yr Hyn a Ddywedodd ei Gyd-chwaraewyr",
        "Ni flinodd y dynion a chwaraeodd wrth ei ochr ar ei ganmol. Dywedodd Cliff Jones, yr asgellwr a sgoriodd yr ail gôl yn erbyn Israel yn 1958, yn syml: ‘Roedd popeth ganddo, gan gynnwys anian ryfeddol’, gan ychwanegu y byddai wedi bod yn seren fawr yn y gêm heddiw. Aeth Dave Bowen ymhellach: ‘Gallai fod wedi chwarae i unrhyw un o’r timau yno’, meddai am Gwpan y Byd, a dywedodd sut y bu’n annog Arsenal dro ar ôl tro i’w arwyddo.[[cite:q0312b-whof]] Yn 1995, ddwy flynedd cyn ei farw, derbyniwyd Ivor i Oriel Anfarwolion Chwaraeon Cymru.[[cite:q0312b-whof]]",
        "## Murlun ym Mhlasmarl",
        "Bu Len fyw bron ugain mlynedd yn hwy na’i frawd. Roedd yn wyneb cyson yn Stadiwm Liberty nes i afiechyd ei rwystro, a bu farw ym mis Tachwedd 2016, yn wyth deg tri oed.[[cite:q0312b-scfc-len]] Wyth mlynedd yn ddiweddarach daeth y ddau frawd adref i Blasmarl gyda’i gilydd. Yn 2024 peintiodd Ymddiriedolaeth Cefnogwyr Abertawe a Chymdeithas y Cyn-chwaraewyr eu lluniau ar focs offer ar Heol Cwm Level, ychydig lathenni o’r fan lle cawsant eu magu, a gwahoddwyd plant Ysgol Gynradd Plasmarl i ddod i ddysgu pwy oeddent. Dywedodd Esme Allchurch, gweddw Ivor, ei bod yn ‘wych i blant yr ysgol ei weld nawr’.[[cite:q0312b-scfc-mural]] Mae’r bachgen a welodd Joe Sykes yn chwarae i Gwm Level yn ôl ar Heol Cwm Level, lle gall y bachgen pengolau nesaf edrych i fyny a’i weld.",
    ],
)

# ---------------------------------------------------------------- Philip Jones Griffiths
_PJGF = ("Philip Jones Griffiths Foundation (from the Guardian obituary, March 2008)",
         "Sefydliad Philip Jones Griffiths (o ysgrif goffa’r Guardian, Mawrth 2008)")

_c("q0312b-pjgf-bio", ("Guardian obituary, 2008", "Ysgrif goffa’r Guardian, 2008"), "Philip Jones Griffiths: biography", _PJGF,
   ("One of three boys, a native Welsh speaker in rural north Wales; the picture by Henri Cartier-Bresson that ‘first inspired the 16-year-old Jones "
    "Griffiths at the Rhyl camera club’; typical of his modesty to put reading pharmacy at Liverpool ‘down to chance rather than ability’; by 1961 he "
    "had met Ian Berry, the former Drum Magazine photographer and early Magnum member; assignments ‘from Northern Ireland to Rhodesia, Algeria to "
    "Israel, Zambia to Cambodia’; in Phnom Penh ‘he got a major break, photographing Jackie Kennedy on holiday’, which ‘made him enough to fund his "
    "whole Vietnam project’; Vietnam a country where ‘a mechanised monster had despoiled an innocent landscape’; ‘I truly felt at home there, among "
    "family’; Noam Chomsky: ‘If anybody in Washington had read that book, we wouldn’t have had these wars in Iraq or Afghanistan’; president of "
    "Magnum 1980–85, ‘the longest term ever served by a single member’; Cambodia work of 1973–75; ‘he had just completed a new book of Recollections, "
    "images of British daily life from the 1950s to the 1970s’.",
    "Un o dri bachgen, yn siarad Cymraeg o’r crud yng nghefn gwlad y gogledd; y llun gan Henri Cartier-Bresson a ysbrydolodd y bachgen 16 oed gyntaf "
    "yng nghlwb camera’r Rhyl; nodweddiadol o’i wyleidd-dra oedd priodoli astudio fferylliaeth yn Lerpwl i hap yn hytrach na gallu; erbyn 1961 roedd "
    "wedi cwrdd ag Ian Berry, cyn-ffotograffydd Drum Magazine ac aelod cynnar o Magnum; gwaith o Ogledd Iwerddon i Rhodesia, o Algeria i Israel, o "
    "Zambia i Cambodia; yn Phnom Penh cafodd doriad mawr wrth dynnu lluniau Jackie Kennedy ar wyliau, a enillodd ddigon iddo ariannu ei holl brosiect "
    "yn Fietnam; Fietnam yn wlad lle roedd anghenfil peiriannol wedi difetha tirwedd ddiniwed; teimlai’n gartrefol yno, ymysg teulu; Noam Chomsky: "
    "pe bai unrhyw un yn Washington wedi darllen y llyfr, ni fyddai’r rhyfeloedd yn Irac ac Affganistan wedi digwydd; llywydd Magnum 1980–85, y tymor "
    "hiraf erioed gan un aelod; gwaith Cambodia 1973–75; newydd orffen llyfr newydd, Recollections, o luniau o fywyd beunyddiol Prydain o’r 1950au i’r 1970au."),
   "https://philipjonesgriffiths.org/?p=10")

_c("q0312b-dwb-pjg", ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"), "Griffiths, Philip Jones (1936–2008), photographer",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("He went to Vietnam in 1966 as an associate member of Magnum; he saw a peaceful Northern Ireland in 1965 while photographing Orange Order parades "
    "but could foresee the discord to come, and later recorded the Troubles; he had known since 2001 that his cancer was terminal, and died at his "
    "London home in 2008.",
    "Aeth i Fietnam yn 1966 yn aelod cyswllt o Magnum; gwelodd Ogledd Iwerddon heddychlon yn 1965 wrth dynnu lluniau gorymdeithiau’r Urdd Oren, ond "
    "gallai ragweld yr anghydfod i ddod, a chofnododd yr Helyntion wedyn; gwyddai er 2001 fod ei ganser yn derfynol, a bu farw yn ei gartref yn Llundain yn 2008."),
   "https://biography.wales/article/s11-GRIF-JON-1936")

_c("q0312b-hnn", ("New York Times obituary, 2008", "Ysgrif goffa’r New York Times, 2008"),
   "Philip Jones Griffiths, War Photographer, Dies at 72",
   ("History News Network, from the New York Times", "History News Network, o’r New York Times"),
   ("His pictures of civilian suffering were among the defining images of the Vietnam War; Vietnam Inc (1971) helped turn public opinion against "
    "the war; its pictures included a badly burned victim and a South Vietnamese boy in soldier’s fatigues under an oversized helmet; a pacifist who "
    "did not see himself as a traditional war photographer; Richard Hughes, an actor and activist who befriended him in Vietnam, gave the cause of death as cancer; in 2002 he said he ‘saw myself as producing a historical document’ and that ‘Journalists "
    "should be by their very nature anarchists, people who want to point out things that are not generally approved of.’",
    "Roedd ei luniau o ddioddefaint sifiliaid ymysg delweddau diffiniol Rhyfel Fietnam; helpodd Vietnam Inc (1971) i droi barn y cyhoedd yn erbyn y "
    "rhyfel; roedd ei luniau’n cynnwys un a losgwyd yn ddrwg a bachgen o Dde Fietnam mewn dillad milwr dan helmed rhy fawr; heddychwr nad oedd yn "
    "ystyried ei hun yn ffotograffydd rhyfel traddodiadol; Richard Hughes, actor ac ymgyrchydd a ddaeth yn gyfaill iddo yn Fietnam, a roddodd ganser fel achos ei farw; yn 2002 dywedodd ei fod yn gweld ei hun yn cynhyrchu dogfen hanesyddol, ac y dylai "
    "newyddiadurwyr fod yn anarchwyr o ran eu natur, pobl sydd am dynnu sylw at bethau nad ydynt yn cael eu cymeradwyo’n gyffredinol."),
   "https://historynewsnetwork.org/article/48626")

_c("q0312b-frontline", ("Frontline Club, 2008", "Frontline Club, 2008"), "Philip Jones Griffiths (1936–2008)",
   ("The Frontline Club, London", "The Frontline Club, Llundain"),
   ("Died on 19 March after a long battle with cancer; John G. Morris, Magnum’s first editorial director: ‘Philip saw beyond the military dimension "
    "of war’; David Hume Kennerly: ‘Philip Jones Griffiths was one of the giants of our business’; Stuart Franklin: ‘He died as he wanted so "
    "passionately that we should live – in peace.’",
    "Bu farw ar 19 Mawrth wedi brwydr hir â chanser; John G. Morris, cyfarwyddwr golygyddol cyntaf Magnum: roedd Philip yn gweld y tu hwnt i agwedd "
    "filwrol rhyfel; David Hume Kennerly: roedd yn un o gewri’r busnes; Stuart Franklin: bu farw fel yr oedd mor angerddol am i ni fyw, mewn heddwch."),
   "https://www.frontlineclub.com/philip_jones_griffiths_1936_-_2008/")

_c("q0312b-amgueddfa", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Philip Jones Griffiths, Civilian Victim, Vietnam, 1967 (NMW A 55059)",
   ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   ("Photographic print, 1967; gift of David Hurn, 25 April 2017; Griffiths ‘felt great affinity with the Vietnamese people and re-visited the "
    "country every year until his death in 2008’.",
    "Print ffotograffig, 1967; rhodd gan David Hurn, 25 Ebrill 2017; teimlai Griffiths affinedd mawr â phobl Fietnam ac ymwelodd â’r wlad bob "
    "blwyddyn hyd ei farw yn 2008."),
   "https://museum.wales/collections/online/object/73224aa3-b01a-3723-a754-5fcb1be745a7?page=33")

_c("q0312b-hurn", ("Amgueddfa Cymru, 2017", "Amgueddfa Cymru, 2017"),
   "Magnum photographer David Hurn donates his photography collections to Amgueddfa Cymru",
   ("Amgueddfa Cymru – Museum Wales blog", "Blog Amgueddfa Cymru"),
   ("David Hurn, of Welsh descent and living and working in Wales, gave about 1,500 of his own photographs and about 700 from his private collection, "
    "gathered by swapping prints with other photographers, many of them Magnum colleagues; a selection went on show at National Museum Cardiff from "
    "30 September 2017, opening the museum’s new gallery for photography.",
    "Rhoddodd David Hurn, o dras Gymreig ac yn byw a gweithio yng Nghymru, tua 1,500 o’i luniau ei hun a thua 700 o’i gasgliad preifat, a gasglwyd "
    "drwy gyfnewid printiau â ffotograffwyr eraill, llawer ohonynt yn gydweithwyr yn Magnum; aeth detholiad i’w ddangos yn Amgueddfa Genedlaethol "
    "Caerdydd o 30 Medi 2017, gan agor oriel newydd yr amgueddfa i ffotograffiaeth."),
   "https://museum.wales/blog/1787/Magnum-photographerDavid-Hurn-donates-his-photography-collections-to-AmgueddfaCymru-National-Museum-Wales")

ADD["person:philip-jones-griffiths"] = dict(
    en=[
        "## The Picture at Rhyl Camera Club",
        "Philip was one of three boys, and like his brothers he grew up speaking Cymraeg in the countryside of the Vale of Clwyd.[[cite:q0312b-pjgf-bio]] The town he knew was dominated by its castle, and much of what he later saw in the world he first learned to look at there.",
        "!! place-rhuddlan",
        "What turned the boy with the box camera into a photographer was a single picture. At Rhyl Camera Club, when he was sixteen, he came across a photograph by Henri Cartier-Bresson, and it was Cartier-Bresson who remained his hero for the rest of his life.[[cite:q0312b-pjgf-bio]] Years later the two men would be colleagues at Magnum, and it was Cartier-Bresson who would write the famous line comparing Philip to Goya. The friend in the rowing boat off Holyhead had led, by way of a camera club in Rhyl, to the greatest photographer of the age.",
        "He was always modest about himself. He put his place to read pharmacy at Liverpool down to ‘chance rather than ability’, and he never pretended that his road into journalism had been planned.[[cite:q0312b-pjgf-bio]] By 1961, working nights at Boots in Piccadilly, he had met Ian Berry, the former photographer of Drum, the South African magazine, and one of the early members of Magnum; through such friendships the way into the agency opened.[[cite:q0312b-pjgf-bio]] When he went to Vietnam in 1966 it was as an associate member of Magnum.[[cite:q0312b-dwb-pjg]]",
        "## From Northern Ireland to Zambia",
        "The years before Vietnam took him all over the world. His assignments, as his Guardian obituary put it, ran ‘from Northern Ireland to Rhodesia, Algeria to Israel, Zambia to Cambodia’.[[cite:q0312b-pjgf-bio]] In 1965 he photographed the Orange Order parades in a Northern Ireland that was still at peace, yet even then, the Dictionary of Welsh Biography says, he could see the trouble that was coming, and when the Troubles began he went back to record them.[[cite:q0312b-dwb-pjg]] A boy who had grown up in a Welsh town beneath an English castle had a sharp eye for a divided country.",
        "## Jackie Kennedy in Phnom Penh",
        "The book that made his name had to be paid for, and the money came from an unlikely place. It was in Phnom Penh, the capital of Cambodia, that he got his first great break, photographing Jackie Kennedy, the widow of the murdered American president, on holiday. The pictures sold so well that they earned him enough to fund his whole Vietnam project.[[cite:q0312b-pjgf-bio]] The magazines paid for a famous face, and he spent the money on the faces of farmers and their children whom the magazines would never have sent him to photograph.",
        "Cambodia stayed with him. He photographed the country again between 1973 and 1975, in the years of its own war, and it was those Cambodian pictures, half forgotten in his files, that he was rediscovering and gathering together in the last weeks of his life.[[cite:q0312b-pjgf-bio]]",
        "## A Historical Document",
        "He did not think of himself as a war photographer in the usual sense. He was a pacifist, passionately opposed to the war, and he said that in Vietnam he ‘saw myself as producing a historical document’.[[cite:q0312b-hnn]] He had a clear view of what a reporter was for: ‘Journalists should be by their very nature anarchists, people who want to point out things that are not generally approved of.’[[cite:q0312b-hnn]]",
        "What he found in Vietnam moved him deeply. He saw it as a country where ‘a mechanised monster had despoiled an innocent landscape’, and among its farming people he felt, as he said, ‘truly at home there, among family’.[[cite:q0312b-pjgf-bio]] The pictures in Vietnam Inc are remembered for their quiet force: a badly burned victim, a young South Vietnamese boy in a soldier’s uniform far too big for him, his face half lost beneath an oversized helmet. Such images, the New York Times wrote when he died, were among the defining pictures of the war, and the book helped to turn public opinion against it.[[cite:q0312b-hnn]]",
        "Its readers did not forget it. The American thinker Noam Chomsky said many years later: ‘If anybody in Washington had read that book, we wouldn’t have had these wars in Iraq or Afghanistan.’[[cite:q0312b-pjgf-bio]]",
        "## The Longest President of Magnum",
        "When he was chosen president of Magnum in 1980, the agency founded by Cartier-Bresson, Robert Capa and their friends was a co-operative of strong-minded photographers who did not easily agree. He held the office until 1985, the longest term ever served by a single member.[[cite:q0312b-pjgf-bio]] His colleagues understood what set him apart. John G. Morris, Magnum’s first editorial director, said: ‘Philip saw beyond the military dimension of war’; and the American photographer David Hume Kennerly called him ‘one of the giants of our business’.[[cite:q0312b-frontline]]",
        "He had known since 2001 that his cancer could not be cured, and he went on working for seven years more.[[cite:q0312b-dwb-pjg]] Among the friends who stood by him was Richard Hughes, an American actor and campaigner who had come to know him in Vietnam and who told the newspapers of his death.[[cite:q0312b-hnn]] He died at his home in London on 19 March 2008, after a long illness, and Stuart Franklin of Magnum wrote the words that many of his friends remembered: ‘He died as he wanted so passionately that we should live – in peace.’[[cite:q0312b-frontline]]",
        "## Britain in Recollections",
        "His last book took him back to where he began. Just before he died he finished Recollections, a book of his pictures of daily life in Britain from the 1950s to the 1970s.[[cite:q0312b-pjgf-bio]] These were the years of the box Brownie and the camera club, of weddings and holidaymakers on the north Wales coast and of his first commissions in London, and they showed that the same eye that had looked at Vietnam had first been trained on the ordinary people of home. After his death an exhibition of the same name carried those pictures to Bodelwyddan and Cardiff.",
        "## In the Nation’s Collections",
        "Today his work is kept in both of the great national institutions of Wales. His archive lies at the National Library in Aberystwyth, and Amgueddfa Cymru, the national museum, holds his prints as well. One of them is Civilian Victim, Vietnam, 1967, given to the museum in April 2017 by the photographer David Hurn.[[cite:q0312b-amgueddfa]]",
        "Hurn, a Magnum photographer of Welsh descent who lives and works in Wales, had spent a lifetime swapping prints with other photographers, many of them his Magnum colleagues, and in 2017 he gave the museum some 700 of those swapped pictures together with about 1,500 of his own. A selection opened the museum’s first gallery for photography, in Cardiff, on 30 September 2017.[[cite:q0312b-hurn]] So Philip’s picture came home by the hand of a fellow Welshman and a colleague in the agency they both served. The museum’s note on him says what mattered most: that he ‘felt great affinity with the Vietnamese people and re-visited the country every year until his death’.[[cite:q0312b-amgueddfa]]",
        "There is a fitting circle in that gift. The swapped pictures Hurn gave to the museum include work by Henri Cartier-Bresson, as well as by Eve Arnold, Martin Parr and younger photographers such as Bieke Depoorter.[[cite:q0312b-hurn]] The boy who first saw a Cartier-Bresson photograph at a camera club in Rhyl now hangs in the same national collection as his hero, in the museum in Cardiff that Hurn remembered visiting as a child. For a man who believed that a photograph was a historical document, there could hardly be a better place for his pictures to rest than among the treasures of his own nation, where anyone in Wales may come and look at them.",
    ],
    cy=[
        "## Y Llun yng Nghlwb Camera’r Rhyl",
        "Roedd Philip yn un o dri bachgen, ac fel ei frodyr fe’i magwyd yn siarad Cymraeg yng nghefn gwlad Dyffryn Clwyd.[[cite:q0312b-pjgf-bio]] Roedd y dref a adwaenai dan gysgod ei chastell, a dysgodd yno gyntaf edrych ar lawer o’r hyn a welodd yn y byd wedyn.",
        "!! place-rhuddlan",
        "Un llun a drodd y bachgen â’r camera bocs yn ffotograffydd. Yng nghlwb camera’r Rhyl, ac yntau’n un ar bymtheg oed, daeth ar draws ffotograff gan Henri Cartier-Bresson, a Cartier-Bresson a arhosodd yn arwr iddo weddill ei oes.[[cite:q0312b-pjgf-bio]] Flynyddoedd wedyn byddai’r ddau’n gydweithwyr yn Magnum, a Cartier-Bresson a fyddai’n ysgrifennu’r frawddeg enwog yn cymharu Philip â Goya. Roedd y ffrind yn y cwch rhwyfo ger Caergybi wedi arwain, drwy glwb camera yn y Rhyl, at ffotograffydd mwyaf yr oes.",
        "Roedd bob amser yn wylaidd amdano’i hun. Priodolai ei le i astudio fferylliaeth yn Lerpwl i ‘hap yn hytrach na gallu’, ac ni honnodd erioed fod ei lwybr i newyddiaduraeth wedi’i gynllunio.[[cite:q0312b-pjgf-bio]] Erbyn 1961, ac yntau’n gweithio’r nos yn Boots yn Piccadilly, roedd wedi cwrdd ag Ian Berry, cyn-ffotograffydd Drum, cylchgrawn De Affrica, ac un o aelodau cynnar Magnum; drwy gyfeillgarwch o’r fath yr agorodd y ffordd i’r asiantaeth.[[cite:q0312b-pjgf-bio]] Pan aeth i Fietnam yn 1966 roedd yn aelod cyswllt o Magnum.[[cite:q0312b-dwb-pjg]]",
        "## O Ogledd Iwerddon i Zambia",
        "Aeth y blynyddoedd cyn Fietnam ag ef ar hyd a lled y byd. Roedd ei waith, fel y dywedodd ei ysgrif goffa yn y Guardian, yn ymestyn ‘o Ogledd Iwerddon i Rhodesia, o Algeria i Israel, o Zambia i Cambodia’.[[cite:q0312b-pjgf-bio]] Yn 1965 tynnodd luniau gorymdeithiau’r Urdd Oren mewn Gogledd Iwerddon a oedd yn dal mewn heddwch, ond hyd yn oed bryd hynny, medd y Bywgraffiadur Cymreig, gallai weld yr helynt a oedd ar ddod, a phan ddechreuodd yr Helyntion aeth yn ôl i’w cofnodi.[[cite:q0312b-dwb-pjg]] Roedd gan fachgen a fagwyd mewn tref Gymreig dan gastell Seisnig lygad craff am wlad ranedig.",
        "## Jackie Kennedy yn Phnom Penh",
        "Roedd yn rhaid talu am y llyfr a wnaeth ei enw, a daeth yr arian o le annisgwyl. Yn Phnom Penh, prifddinas Cambodia, y cafodd ei doriad mawr cyntaf, yn tynnu lluniau Jackie Kennedy, gweddw’r arlywydd Americanaidd a lofruddiwyd, ar ei gwyliau. Gwerthodd y lluniau mor dda nes ennill digon iddo ariannu ei holl brosiect yn Fietnam.[[cite:q0312b-pjgf-bio]] Talodd y cylchgronau am wyneb enwog, a gwariodd yntau’r arian ar wynebau ffermwyr a’u plant na fyddai’r cylchgronau byth wedi’i anfon i’w tynnu.",
        "Arhosodd Cambodia gydag ef. Tynnodd luniau’r wlad eto rhwng 1973 a 1975, ym mlynyddoedd ei rhyfel ei hun, a’r lluniau Cambodaidd hynny, a oedd bron yn angof yn ei ffeiliau, yr oedd yn eu hailddarganfod a’u casglu ynghyd yn wythnosau olaf ei fywyd.[[cite:q0312b-pjgf-bio]]",
        "## Dogfen Hanesyddol",
        "Nid oedd yn ei ystyried ei hun yn ffotograffydd rhyfel yn yr ystyr arferol. Heddychwr ydoedd, yn angerddol yn erbyn y rhyfel, a dywedodd ei fod yn Fietnam yn ‘gweld fy hun yn cynhyrchu dogfen hanesyddol’.[[cite:q0312b-hnn]] Roedd ganddo farn glir ynghylch diben gohebydd: ‘Dylai newyddiadurwyr fod, o’u hanfod, yn anarchwyr, yn bobl sydd am dynnu sylw at bethau nad ydynt yn cael eu cymeradwyo’n gyffredinol.’[[cite:q0312b-hnn]]",
        "Cyffyrddodd yr hyn a welodd yn Fietnam ag ef i’r byw. Gwelai’r wlad fel lle yr oedd ‘anghenfil peiriannol wedi difetha tirwedd ddiniwed’, ac ymysg ei phobl amaethyddol teimlai, meddai, ‘yn wirioneddol gartrefol yno, ymysg teulu’.[[cite:q0312b-pjgf-bio]] Cofir lluniau Vietnam Inc am eu grym tawel: un a losgwyd yn ddrwg, bachgen ifanc o Dde Fietnam mewn gwisg milwr llawer yn rhy fawr iddo, a’i wyneb ar goll dan helmed rhy fawr. Roedd delweddau o’r fath, ysgrifennodd y New York Times pan fu farw, ymysg lluniau diffiniol y rhyfel, a helpodd y llyfr i droi barn y cyhoedd yn ei erbyn.[[cite:q0312b-hnn]]",
        "Nid anghofiodd ei ddarllenwyr ef. Dywedodd y meddyliwr Americanaidd Noam Chomsky flynyddoedd lawer wedyn: ‘Pe bai unrhyw un yn Washington wedi darllen y llyfr hwnnw, ni fyddai’r rhyfeloedd hyn yn Irac nac Affganistan wedi bod.’[[cite:q0312b-pjgf-bio]]",
        "## Llywydd Hiraf Magnum",
        "Pan ddewiswyd ef yn llywydd Magnum yn 1980, roedd yr asiantaeth a sefydlwyd gan Cartier-Bresson, Robert Capa a’u cyfeillion yn gwmni cydweithredol o ffotograffwyr penderfynol nad oeddent yn cytuno’n hawdd. Daliodd y swydd tan 1985, y tymor hiraf erioed i un aelod.[[cite:q0312b-pjgf-bio]] Deallai ei gydweithwyr beth a’i gwnâi’n wahanol. Dywedodd John G. Morris, cyfarwyddwr golygyddol cyntaf Magnum: ‘Roedd Philip yn gweld y tu hwnt i agwedd filwrol rhyfel’; a galwodd y ffotograffydd Americanaidd David Hume Kennerly ef yn ‘un o gewri ein busnes’.[[cite:q0312b-frontline]]",
        "Gwyddai er 2001 na ellid gwella ei ganser, a daliodd ati i weithio am saith mlynedd arall.[[cite:q0312b-dwb-pjg]] Ymysg y cyfeillion a safodd wrth ei ochr roedd Richard Hughes, actor ac ymgyrchydd Americanaidd a ddaethai i’w adnabod yn Fietnam ac a hysbysodd y papurau newydd am ei farw.[[cite:q0312b-hnn]] Bu farw yn ei gartref yn Llundain ar 19 Mawrth 2008, wedi salwch hir, ac ysgrifennodd Stuart Franklin o Magnum y geiriau a gofiodd llawer o’i gyfeillion: ‘Bu farw fel yr oedd mor angerddol am i ni fyw – mewn heddwch.’[[cite:q0312b-frontline]]",
        "## Prydain yn Recollections",
        "Aeth ei lyfr olaf ag ef yn ôl i’r man cychwyn. Ychydig cyn ei farw gorffennodd Recollections, llyfr o’i luniau o fywyd beunyddiol ym Mhrydain o’r 1950au i’r 1970au.[[cite:q0312b-pjgf-bio]] Dyma flynyddoedd y Brownie bocs a’r clwb camera, y priodasau a’r ymwelwyr gwyliau ar arfordir y gogledd a’i gomisiynau cyntaf yn Llundain, a dangosent fod yr un llygad a edrychodd ar Fietnam wedi’i hyfforddi gyntaf ar bobl gyffredin ei gartref. Wedi ei farw aeth arddangosfa o’r un enw â’r lluniau hynny i Fodelwyddan ac i Gaerdydd.",
        "## Yng Nghasgliadau’r Genedl",
        "Heddiw cedwir ei waith yn y ddau sefydliad cenedlaethol mawr yng Nghymru. Mae ei archif yn y Llyfrgell Genedlaethol yn Aberystwyth, ac mae Amgueddfa Cymru, yr amgueddfa genedlaethol, yn cadw ei brintiau hefyd. Un ohonynt yw Civilian Victim, Vietnam, 1967, a roddwyd i’r amgueddfa ym mis Ebrill 2017 gan y ffotograffydd David Hurn.[[cite:q0312b-amgueddfa]]",
        "Roedd Hurn, ffotograffydd Magnum o dras Gymreig sy’n byw ac yn gweithio yng Nghymru, wedi treulio oes yn cyfnewid printiau â ffotograffwyr eraill, llawer ohonynt yn gydweithwyr yn Magnum, ac yn 2017 rhoddodd tua 700 o’r lluniau cyfnewid hynny i’r amgueddfa ynghyd â thua 1,500 o’i rai ei hun. Agorodd detholiad ohonynt oriel gyntaf yr amgueddfa i ffotograffiaeth, yng Nghaerdydd, ar 30 Medi 2017.[[cite:q0312b-hurn]] Felly daeth llun Philip adref drwy law cyd-Gymro a chydweithiwr yn yr asiantaeth a wasanaethodd y ddau. Mae nodyn yr amgueddfa amdano yn dweud yr hyn a oedd bwysicaf: ei fod yn ‘teimlo affinedd mawr â phobl Fietnam ac wedi ymweld â’r wlad bob blwyddyn hyd ei farw’.[[cite:q0312b-amgueddfa]]",
        "Mae cylch addas yn y rhodd honno. Mae’r lluniau cyfnewid a roddodd Hurn i’r amgueddfa yn cynnwys gwaith gan Henri Cartier-Bresson, yn ogystal ag Eve Arnold, Martin Parr a ffotograffwyr iau fel Bieke Depoorter.[[cite:q0312b-hurn]] Mae’r bachgen a welodd ffotograff gan Cartier-Bresson gyntaf mewn clwb camera yn y Rhyl bellach yn yr un casgliad cenedlaethol â’i arwr, yn yr amgueddfa yng Nghaerdydd y cofiai Hurn ymweld â hi yn blentyn. I ddyn a gredai fod ffotograff yn ddogfen hanesyddol, prin y gallai fod lle gwell i’w luniau orffwys nag ymysg trysorau ei genedl ei hun, lle gall unrhyw un yng Nghymru ddod i edrych arnynt.",
    ],
)
