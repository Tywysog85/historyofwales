"""More for the person pages still under a three-minute read (Ifan, 18 November 2026: "all pages are meant to be at least a 3 minute read"). Loaded by src/person_long.py."""
CITES = {}
ADD = {}

# ---------------------------------------------------------------- Tysul
CITES["p3d-cadw-llandysul"] = dict(short=("Cadw, St Tysul’s Church", "Cadw, Eglwys Sant Tysul"),
    t="Church of St Tysul, Llandysul: listed building full report",
    by=("Cadw, listed building record 10574", "Cadw, cofnod adeilad rhestredig 10574"),
    note=("A parish church of the thirteenth to fifteenth centuries, altered in 1829–31 by Rees Davies of Trewindsor and restored in 1873–4 by Middleton and Goodman of Cheltenham, when the chancel is said to have been wholly rebuilt and the nave roof raised; the tower has a rubble barrel vault, rare in Cardiganshire, with an inscribed Romano-British stone reset on its north wall; the north aisle has a retooled medieval four-lobed font, and the twentieth-century Lady Chapel altar includes an ancient cross-inscribed stone found near Coedfoel; the church is said to have been thatched until 1783.",
          "Eglwys blwyf o’r drydedd ganrif ar ddeg i’r bymthegfed, a newidiwyd yn 1829–31 gan Rees Davies o Trewindsor ac a adferwyd yn 1873–4 gan Middleton a Goodman o Cheltenham, pan ddywedir i’r gangell gael ei hailgodi’n llwyr a tho corff yr eglwys ei godi; mae gan y tŵr gladdgell faril o rwbel, peth prin yng Ngheredigion, a charreg arysgrifedig o gyfnod y Rhufeiniaid wedi’i gosod yn ei fur gogleddol; yn yr ystlys ogleddol mae bedyddfaen canoloesol pedair llabed, ac mae allor Capel Mair o’r ugeinfed ganrif yn cynnwys hen garreg ac arni groes a gafwyd ger Coedfoel; dywedir mai to gwellt oedd ar yr eglwys hyd 1783."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=10574", lang="en")
CITES["p3d-cadw-oldtyssil"] = dict(short=("Cadw, Old St Tyssil’s porch", "Cadw, porth hen eglwys Sant Tysul"),
    t="South porch of Old St Tyssil’s Church, Llandyssil: listed building full report",
    by=("Cadw, listed building record 7712", "Cadw, cofnod adeilad rhestredig 7712"),
    note=("The south porch is the only surviving part of Old St Tyssil’s; the old church, with its porch, is shown in an engraving in Archaeologia Cambrensis (series iii, vol. X, 1864) and in a painting in the vestry of the new church.",
          "Y porth deheuol yw’r unig ran sydd ar ôl o hen eglwys Sant Tysul; dangosir yr hen eglwys a’i phorth mewn engrafiad yn Archaeologia Cambrensis (cyfres iii, cyf. X, 1864) ac mewn darlun yn festri’r eglwys newydd."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=7712", lang="en")
ADD["tysul"] = dict(en=[
    "## Stones of the church",
    "Inside Tysul’s church at Llandysul, the tower has a rubble barrel vault, rare in Cardiganshire, and an inscribed stone from Roman Britain is set in its north wall. The altar of the Lady Chapel holds an ancient stone carved with a cross, found near Coedfoel, and the north aisle keeps a medieval font of four lobes. The church is said to have had a thatched roof until 1783; it was altered in 1829–31 and restored in 1873–4, when the chancel was rebuilt.[[cite:p3d-cadw-llandysul,g62-cadw-llandysul]]",
    "In 1833 the parish had 2,724 people, a market every Thursday and five fairs a year. On the hills around stood several carneddau, and when one was opened three earthen vessels were found, with the ashes of human bones.[[cite:g02-chs-llandysul]]",
    "## Tysul’s kin and his name",
    "Ffynnon Dysul, his holy well, was walled in during 1892, and across the sea in Brittany a pardon of Saint Sul is held on the fourth Sunday in May. His brother Carannog is remembered at Llangrannog, where Ogof Granog, his cave, lies in the rock above the church, and in Brittany, where the parish of Carantec bears his name.[[cite:g62-lbs-tyssul,g62-lbs-carannog]]",
    "The old church of Llandyssil, with its porch, can still be seen in an engraving printed in Archaeologia Cambrensis in 1864, and in a painting that hangs in the vestry of the new church.[[cite:p3d-cadw-oldtyssil]]",
], cy=[
    "## Meini’r eglwys",
    "Yn eglwys Tysul yn Llandysul, mae gan y tŵr gladdgell faril o rwbel, peth prin yng Ngheredigion, ac mae carreg arysgrifedig o Brydain Rufeinig wedi’i gosod yn ei fur gogleddol. Mae allor Capel Mair yn cynnwys hen garreg ac arni groes, a gafwyd ger Coedfoel, ac yn yr ystlys ogleddol mae bedyddfaen canoloesol pedair llabed. Dywedir mai to gwellt oedd ar yr eglwys hyd 1783; fe’i newidiwyd yn 1829–31 a’i hadfer yn 1873–4, pan ailgodwyd y gangell.[[cite:p3d-cadw-llandysul,g62-cadw-llandysul]]",
    "Yn 1833 roedd 2,724 o bobl yn y plwyf, marchnad bob dydd Iau a phum ffair y flwyddyn. Ar y bryniau o gwmpas safai sawl carnedd, a phan agorwyd un ohonynt cafwyd tri llestr pridd, gyda llwch esgyrn dynol.[[cite:g02-chs-llandysul]]",
    "## Teulu Tysul a’i enw",
    "Codwyd mur o amgylch Ffynnon Dysul, ei ffynnon sanctaidd, yn 1892, a thros y môr yn Llydaw cynhelir pardwn Sant Sul ar y pedwerydd Sul ym mis Mai. Cofir ei frawd Carannog yn Llangrannog, lle mae Ogof Granog, ei ogof, yn y graig uwchben yr eglwys, ac yn Llydaw, lle mae plwyf Carantec yn dwyn ei enw.[[cite:g62-lbs-tyssul,g62-lbs-carannog]]",
    "Gellir gweld hen eglwys Llandysul ger Trefaldwyn, a’i phorth, o hyd mewn engrafiad a argraffwyd yn Archaeologia Cambrensis yn 1864, ac mewn darlun sy’n hongian yn festri’r eglwys newydd.[[cite:p3d-cadw-oldtyssil]]",
])

# ---------------------------------------------------------------- Nicole Cooke
CITES["p3d-teamgb-ncoo"] = dict(short=("Team GB", "Team GB"),
    t="How Nicole Cooke made road race history for British cycling at Beijing 2008",
    by=("Team GB (Sportsbeat), 2025", "Team GB (Sportsbeat), 2025"),
    note=("She began cycling at eleven at Cardiff Ajax Cycling Club and, as races were scarce, rode every discipline, track, mountain bike, cyclo-cross and hill climbs, dreaming of the Tour de France; at sixteen she won the British road race title ahead of Yvonne McGregor; a UCI rule that Olympic road racers be nineteen kept her out of Sydney 2000; in Beijing on 10 August 2008, in driving rain, she eased off through the turns at a toll booth with a kilometre to go, where there had been a crash the lap before, had to chase, swept past the leaders on the inside of a corner and took the lead with 250 metres left, holding off Emma Johansson and Tatiana Guderzo after more than three and a half hours in the saddle: ‘I had done it! I had become Olympic Champion!’; never before had a female Team GB athlete won Olympic gold in any cycling event, and she was the first Welsh woman to win Olympic gold.",
          "Dechreuodd seiclo yn un ar ddeg oed gyda Chlwb Seiclo Ajax Caerdydd ac, am fod rasys yn brin, rasiodd ym mhob math, y trac, beic mynydd, seiclo-cros a dringo bryniau, gan freuddwydio am y Tour de France; yn un ar bymtheg enillodd deitl ras ffordd Prydain o flaen Yvonne McGregor; cadwodd rheol yr UCI fod rhaid i raswyr ffordd yr Olympaidd fod yn bedair ar bymtheg hi o Sydney 2000; yn Beijing ar 10 Awst 2008, mewn glaw trwm, arafodd drwy’r troeon wrth fwth tollau gyda chilometr i fynd, lle bu damwain y lap cynt, bu’n rhaid iddi erlid, gwibiodd heibio i’r blaenwyr ar du mewn cornel a mynd ar y blaen gyda 250 metr ar ôl, gan ddal Emma Johansson a Tatiana Guderzo yn ôl wedi mwy na thair awr a hanner yn y cyfrwy: ‘Roeddwn i wedi’i wneud! Roeddwn i’n Bencampwraig Olympaidd!’; nid oedd yr un athletwraig o Team GB wedi ennill aur Olympaidd mewn seiclo erioed o’r blaen, a hi oedd y Gymraes gyntaf i ennill aur Olympaidd."),
    url="https://www.teamgb.com/article/how-nicole-cooke-road-race-history-british-cycling-beijing-2008/2azqTSEmyAwhVZjdKtdYYV", lang="en")
CITES["p3d-wshof-ncoo"] = dict(short=("Welsh Sports Hall of Fame", "Oriel Anfarwolion Chwaraeon Cymru"),
    t="Nicole Cooke",
    by=("Welsh Sports Hall of Fame, induction no. 112, 2013", "Oriel Anfarwolion Chwaraeon Cymru, rhif 112, 2013"),
    note=("Born in Swansea on 13 April 1983; her other wins included La Flèche Wallonne Féminine (2003, 2005, 2006), the Amstel Gold Race (2003), the GP de Plouay (2003), the Tour of Flanders for Women (2007) and the Geelong World Cup (2007); second in the world road race in 2005 and third in 2006; bronze for Wales at the 2006 Commonwealth Games; she rode her third Olympic Games in London in 2012.",
          "Ganed yn Abertawe ar 13 Ebrill 1983; ymhlith ei buddugoliaethau eraill roedd La Flèche Wallonne Féminine (2003, 2005, 2006), Ras Aur Amstel (2003), GP de Plouay (2003), Taith Fflandrys i Fenywod (2007) a Chwpan y Byd Geelong (2007); yn ail ym mhencampwriaeth ras ffordd y byd yn 2005 ac yn drydedd yn 2006; efydd i Gymru yng Ngemau’r Gymanwlad 2006; rasiodd yn ei thrydydd Gemau Olympaidd yn Llundain yn 2012."),
    url="https://welsh-sports-hall-of-fame.wales/hall-of-fame/nicole-cooke/", lang="en")
ADD["nicole-cooke"] = dict(en=[
    "## Every kind of race",
    "Nicole was born in Swansea on 13 April 1983.[[cite:p3d-wshof-ncoo]] She began racing at eleven with Cardiff Ajax Cycling Club, and because races were few she rode every kind: track, mountain bike, cyclo-cross and hill climbs, all with her dream of the Tour de France in mind. At sixteen she beat Yvonne McGregor, soon to be an Olympic medallist, for the British title, but a rule that Olympic road racers must be nineteen kept her from the Sydney Games of 2000.[[cite:p3d-teamgb-ncoo]]",
    "## Rain in Beijing",
    "In Beijing the rain lashed down. With a kilometre to go she eased off through the turns at a toll booth, where there had been a crash the lap before, and then had to chase. She swept past on the inside of a corner, took the lead with 250 metres left and held off Emma Johansson and Tatiana Guderzo after more than three and a half hours in the saddle. “I had done it! I had become Olympic Champion!” No woman from Team GB had ever won Olympic gold in cycling, and she was the first Welsh woman to win Olympic gold.[[cite:p3d-teamgb-ncoo]]",
    "Along the way she won La Flèche Wallonne three times, the Amstel Gold Race, the GP de Plouay and the Tour of Flanders, and in 2012 she rode her third Olympic Games, in London.[[cite:p3d-wshof-ncoo]]",
], cy=[
    "## Pob math o ras",
    "Ganed Nicole yn Abertawe ar 13 Ebrill 1983.[[cite:p3d-wshof-ncoo]] Dechreuodd rasio yn un ar ddeg oed gyda Chlwb Seiclo Ajax Caerdydd, ac am fod rasys yn brin rasiodd ym mhob math: y trac, beic mynydd, seiclo-cros a dringo bryniau, a’i breuddwyd am y Tour de France o hyd yn ei meddwl. Yn un ar bymtheg curodd Yvonne McGregor, a fyddai cyn hir yn ennill medal Olympaidd, am deitl Prydain, ond cadwodd rheol fod rhaid i raswyr ffordd yr Olympaidd fod yn bedair ar bymtheg hi o Gemau Sydney yn 2000.[[cite:p3d-teamgb-ncoo]]",
    "## Glaw yn Beijing",
    "Yn Beijing roedd y glaw yn pistyllio. Gyda chilometr i fynd arafodd drwy’r troeon wrth fwth tollau, lle bu damwain y lap cynt, ac yna bu’n rhaid iddi erlid. Gwibiodd heibio ar du mewn cornel, aeth ar y blaen gyda 250 metr ar ôl a dal Emma Johansson a Tatiana Guderzo yn ôl wedi mwy na thair awr a hanner yn y cyfrwy. “Roeddwn i wedi’i wneud! Roeddwn i’n Bencampwraig Olympaidd!” Nid oedd yr un fenyw o Team GB wedi ennill aur Olympaidd mewn seiclo erioed, a hi oedd y Gymraes gyntaf i ennill aur Olympaidd.[[cite:p3d-teamgb-ncoo]]",
    "Ar hyd y daith enillodd La Flèche Wallonne deirgwaith, Ras Aur Amstel, GP de Plouay a Thaith Fflandrys, ac yn 2012 rasiodd yn ei thrydydd Gemau Olympaidd, yn Llundain.[[cite:p3d-wshof-ncoo]]",
])

# ---------------------------------------------------------------- Ioan Gruffudd
CITES["p3d-herald-igru"] = dict(short=("The Herald, Ioan Gruffudd", "The Herald, Ioan Gruffudd"),
    t="Ioan Gruffudd: From Llwydcoed to Hollywood",
    by=("Doug Evans, The Herald (herald.wales), 2021", "Doug Evans, The Herald (herald.wales), 2021"),
    note=("Born on 6 October 1973 in Llwydcoed, Aberdare, the eldest of three; his father was headmaster of two Welsh comprehensives, first Ysgol Gyfun Llanhari and then Ysgol Gyfun Rhydfelen; a brother, Alun, and a sister, Siwan; he went to Ysgol Gynradd Gymraeg Aberdâr, Ysgol Gymraeg Melin Gruffydd and Ysgol Gyfun Gymraeg Glantaf; he reached Grade 8 on the oboe and played for several years in the South Glamorgan Youth Orchestra, and won prizes for his high baritone singing, one at the National Eisteddfod; ‘As a Welshman, I grew up in a culture of singing and performing with music, and I think it was through this performing that I got my confidence as an actor.’",
          "Ganed ar 6 Hydref 1973 yn Llwydcoed, Aberdâr, yr hynaf o dri; bu ei dad yn brifathro dwy ysgol gyfun Gymraeg, Ysgol Gyfun Llanhari ac yna Ysgol Gyfun Rhydfelen; brawd, Alun, a chwaer, Siwan; aeth i Ysgol Gynradd Gymraeg Aberdâr, Ysgol Gymraeg Melin Gruffydd ac Ysgol Gyfun Gymraeg Glantaf; cyrhaeddodd Radd 8 ar yr obo a chwarae am rai blynyddoedd yng Ngherddorfa Ieuenctid De Morgannwg, ac enillodd wobrau am ganu bariton uchel, un yn yr Eisteddfod Genedlaethol; ‘Fel Cymro, cefais fy magu mewn diwylliant o ganu a pherfformio cerddoriaeth, a thrwy’r perfformio hwnnw, rwy’n credu, y cefais fy hyder fel actor.’"),
    url="https://herald.wales/national-news/entertainment/ioan-gruffudd-from-llwydcoed-to-hollywood/", lang="en")
CITES["p3d-bbcw-igru"] = dict(short=("BBC Wales Arts, Ioan Gruffudd", "BBC Cymru Celfyddydau, Ioan Gruffudd"),
    t="Ioan Gruffudd: biography",
    by=("BBC Wales Arts (archived copy)", "BBC Cymru Celfyddydau (copi wedi’i archifo)"),
    note=("His first acting break was Austin (1986), a BBC Cymru Wales television film written by Hazel Williams; he voiced the part of God in the Welsh animation Gŵr y Gwyrthiau (The Miracle Maker); he starred in Very Annie Mary in 2001; he played Tony Blair in Oliver Stone’s W.; in the autumn of 2009 he narrated Morgana’s Secret Island, written by the Welsh author Catrin Dafydd, for the BBC Wales History website.",
          "Ei gyfle cyntaf fel actor oedd Austin (1986), ffilm deledu BBC Cymru Wales a ysgrifennwyd gan Hazel Williams; lleisiodd ran Duw yn yr animeiddiad Cymraeg Gŵr y Gwyrthiau; serennodd yn Very Annie Mary yn 2001; chwaraeodd Tony Blair yn W. Oliver Stone; yn hydref 2009 adroddodd Morgana’s Secret Island, gan yr awdur Catrin Dafydd, i wefan Hanes BBC Cymru."),
    url="https://web.archive.org/web/20170304085346/http://www.bbc.co.uk/wales/arts/sites/ioan-gruffudd/pages/biography.shtml", lang="en")
ADD["ioan-gruffudd"] = dict(en=[
    "## A Welsh-medium boyhood",
    "Ioan was born on 6 October 1973, and a brother, Alun, and a sister, Siwan, followed. His father was headmaster of two Welsh-medium comprehensives, first Ysgol Gyfun Llanhari and then Ysgol Gyfun Rhydfelen, and Ioan went to Ysgol Gynradd Gymraeg Aberdâr, Ysgol Gymraeg Melin Gruffydd and Ysgol Gyfun Gymraeg Glantaf. He reached Grade 8 on the oboe, played for years in the South Glamorgan Youth Orchestra, and won prizes for his high baritone singing. “As a Welshman,” he has said, “I grew up in a culture of singing and performing with music, and I think it was through this performing that I got my confidence as an actor.”[[cite:p3d-herald-igru]]",
    "His first film, Austin, was written by Hazel Williams. He gave his voice to God in the Welsh animated film Gŵr y Gwyrthiau, starred in Very Annie Mary in 2001, and played Tony Blair in Oliver Stone’s W. In 2009 he narrated Morgana’s Secret Island, by the Welsh author Catrin Dafydd, for BBC Wales History.[[cite:p3d-bbcw-igru]]",
], cy=[
    "## Bachgen o’r ysgolion Cymraeg",
    "Ganed Ioan ar 6 Hydref 1973, a daeth brawd, Alun, a chwaer, Siwan, ar ei ôl. Bu ei dad yn brifathro dwy ysgol gyfun Gymraeg, Ysgol Gyfun Llanhari ac yna Ysgol Gyfun Rhydfelen, ac aeth Ioan i Ysgol Gynradd Gymraeg Aberdâr, Ysgol Gymraeg Melin Gruffydd ac Ysgol Gyfun Gymraeg Glantaf. Cyrhaeddodd Radd 8 ar yr obo, chwaraeodd am flynyddoedd yng Ngherddorfa Ieuenctid De Morgannwg, ac enillodd wobrau am ganu bariton uchel. “Fel Cymro,” meddai, “cefais fy magu mewn diwylliant o ganu a pherfformio cerddoriaeth, a thrwy’r perfformio hwnnw, rwy’n credu, y cefais fy hyder fel actor.”[[cite:p3d-herald-igru]]",
    "Hazel Williams a ysgrifennodd ei ffilm gyntaf, Austin. Rhoddodd ei lais i Dduw yn y ffilm animeiddiedig Gymraeg Gŵr y Gwyrthiau, serennodd yn Very Annie Mary yn 2001, a chwaraeodd Tony Blair yn W. Oliver Stone. Yn 2009 adroddodd Morgana’s Secret Island, gan yr awdur Catrin Dafydd, i Hanes BBC Cymru.[[cite:p3d-bbcw-igru]]",
])

# ---------------------------------------------------------------- Sam Warburton
CITES["p3d-lions-classic13"] = dict(short=("British & Irish Lions", "Llewod Prydain ac Iwerddon"),
    t="Classic Match: 2013 British & Irish Lions claim first win with North stunner",
    by=("The British & Irish Lions website", "Gwefan Llewod Prydain ac Iwerddon"),
    note=("For the first Test against Australia at Suncorp Stadium, Brisbane, in 2013, the Lions, coached by Warren Gatland and captained by Sam Warburton, picked eight Wales players in the starting XV, who had won a second straight Six Nations title that year; George North ran 60 metres and beat four tacklers for a famous try, Alex Cuthbert scored another, and Leigh Halfpenny kicked the goals; Warburton said: ‘It was too close for comfort and the last 20 minutes were really hard. There’s massive delight to get the first win and get some momentum.’",
          "Ar gyfer y prawf cyntaf yn erbyn Awstralia yn Stadiwm Suncorp, Brisbane, yn 2013, dewisodd y Llewod, dan yr hyfforddwr Warren Gatland a’r capten Sam Warburton, wyth o chwaraewyr Cymru yn y pymtheg cyntaf, a oedd wedi ennill y Chwe Gwlad am yr ail flwyddyn yn olynol; rhedodd George North 60 metr a churo pedwar taclwr am gais enwog, sgoriodd Alex Cuthbert un arall, a chiciodd Leigh Halfpenny y goliau; meddai Warburton: ‘Roedd yn rhy agos o lawer ac roedd yr ugain munud olaf yn galed iawn. Mae llawenydd mawr o gael y fuddugoliaeth gyntaf a chael tipyn o fomentwm.’"),
    url="https://www.lionsrugby.com/en/news/classic-match-2013-british-and-irish-lions-claim-first-win-with-north-stunner", lang="en")
CITES["p3d-gdn-swar-lions13"] = dict(short=("The Guardian, 2013", "The Guardian, 2013"),
    t="Lions squad 2013: Sam Warburton fits bill in back row and as the captain",
    by=("The Guardian, 30 April 2013", "The Guardian, 30 Ebrill 2013"),
    note=("Warburton was one of 15 Wales players in the 37-man squad; ‘Playing for the Lions is something I have aspired to since I was a boy and just to be picked in the squad, never mind as captain, is everything to me,’ said the 24-year-old.",
          "Roedd Warburton yn un o 15 o chwaraewyr Cymru yn y garfan o 37; ‘Mae chwarae i’r Llewod yn rhywbeth rwyf wedi dyheu amdano ers pan oeddwn yn fachgen, ac mae cael fy newis yn y garfan, heb sôn am fod yn gapten, yn golygu popeth i mi,’ meddai’r gŵr 24 oed."),
    url="https://www.theguardian.com/sport/2013/apr/30/lions-tour-2013-sam-warburton", lang="en")
ADD["sam-warburton"] = dict(en=[
    "## Brisbane, 2013",
    "He was one of fifteen Wales players in that Lions squad. “Playing for the Lions is something I have aspired to since I was a boy,” he said when he was named captain, “and just to be picked in the squad, never mind as captain, is everything to me.”[[cite:p3d-gdn-swar-lions13]]",
    "When he led the Lions out for the first Test at Suncorp Stadium in Brisbane, eight of the starting fifteen were Welshmen, fresh from a second Six Nations title in a row. His fellow Welshman George North ran sixty metres and beat four tacklers for a famous try, Alex Cuthbert scored another, and Leigh Halfpenny kicked the goals. “It was too close for comfort and the last 20 minutes were really hard,” Sam said. “There’s massive delight to get the first win and get some momentum.”[[cite:p3d-lions-classic13]]",
], cy=[
    "## Brisbane, 2013",
    "Roedd yn un o bymtheg o chwaraewyr Cymru yng ngharfan y Llewod. “Mae chwarae i’r Llewod yn rhywbeth rwyf wedi dyheu amdano ers pan oeddwn yn fachgen,” meddai pan gafodd ei enwi’n gapten, “ac mae cael fy newis yn y garfan, heb sôn am fod yn gapten, yn golygu popeth i mi.”[[cite:p3d-gdn-swar-lions13]]",
    "Pan arweiniodd y Llewod allan ar gyfer y prawf cyntaf yn Stadiwm Suncorp yn Brisbane, roedd wyth o’r pymtheg cyntaf yn Gymry, newydd ennill y Chwe Gwlad am yr ail flwyddyn yn olynol. Rhedodd ei gyd-Gymro George North drigain metr a churo pedwar taclwr am gais enwog, sgoriodd Alex Cuthbert un arall, a chiciodd Leigh Halfpenny y goliau. “Roedd yn rhy agos o lawer ac roedd yr ugain munud olaf yn galed iawn,” meddai Sam. “Mae llawenydd mawr o gael y fuddugoliaeth gyntaf a chael tipyn o fomentwm.”[[cite:p3d-lions-classic13]]",
])

# ---------------------------------------------------------------- Michael Moritz
CITES["p3d-nation-auslander"] = dict(short=("Nation.Cymru, Ausländer", "Nation.Cymru, Ausländer"),
    t="Book review: Ausländer: One Family’s Story of Escape and Exile by Michael Moritz",
    by=("Nation.Cymru", "Nation.Cymru"),
    note=("The title is German for ‘foreigner’; his grandfather Max sent his two sons to school in England, while Max and his brother Oskar, trapped in Germany, were killed in the Holocaust; his mother Doris arrived at Liverpool Street Station on the Kindertransport from Cologne, and her parents escaped to England on virtually the last day in 1939 before war made travel impossible; Moritz was born in Cardiff and lived there until he was nineteen; his mother once wrote: ‘My children were born in Wales, and I consider them Welsh.’",
          "Ystyr y teitl Almaeneg yw ‘estron’; anfonodd ei daid Max ei ddau fab i’r ysgol yn Lloegr, tra lladdwyd Max a’i frawd Oskar, a oedd yn gaeth yn yr Almaen, yn yr Holocost; cyrhaeddodd ei fam Doris orsaf Liverpool Street ar y Kindertransport o Köln, a dihangodd ei rhieni hi i Loegr bron ar y diwrnod olaf yn 1939 cyn i’r rhyfel atal pob teithio; ganed Moritz yng Nghaerdydd a bu’n byw yno nes ei fod yn bedair ar bymtheg; ysgrifennodd ei fam unwaith: ‘Ganed fy mhlant yng Nghymru, ac rwy’n eu hystyried yn Gymry.’"),
    url="https://nation.cymru/culture/book-review-auslander-one-familys-story-of-escape-and-exile-by-michael-moritz/", lang="en")
CITES["p3d-the-moritz"] = dict(short=("Times Higher Education, 2012", "Times Higher Education, 2012"),
    t="Touch of Ivy League as Welsh billionaire bankrolls dreaming spires’ poor",
    by=("Times Higher Education, 2012", "Times Higher Education, 2012"),
    note=("The Moritz-Heyman Scholarships give £11,000 a year to each student from a family earning under £16,000, half as a bursary and half as a waiver of the tuition fee; about 100 students would receive them in 2012–13; Moritz, a Cardiff-born Oxford graduate who moved to California in the 1970s, said: ‘This is a fresh approach to student funding in the UK – fuelled by philanthropy, catering to the dreams and aspirations of individuals determined to excel.’",
          "Mae Ysgoloriaethau Moritz-Heyman yn rhoi £11,000 y flwyddyn i bob myfyriwr o deulu sy’n ennill llai na £16,000, hanner yn fwrsari a hanner yn ostyngiad yn y ffi ddysgu; byddai tua 100 o fyfyrwyr yn eu cael yn 2012–13; meddai Moritz, a aned yng Nghaerdydd ac a raddiodd yn Rhydychen cyn symud i Galiffornia yn y 1970au: ‘Dyma ffordd newydd o ariannu myfyrwyr yn y DU, wedi’i hysgogi gan ddyngarwch, ac yn ateb breuddwydion a dyheadau unigolion sy’n benderfynol o ragori.’"),
    url="https://www.timeshighereducation.com/news/touch-of-ivy-league-as-welsh-billionaire-bankrolls-dreaming-spires-poor/420546.article", lang="en")
ADD["michael-moritz"] = dict(en=[
    "## Ausländer",
    "In later life he wrote his family’s story, Ausländer, German for ‘foreigner’. His grandfather Max sent his two sons to school in England, while Max and his brother Oskar, trapped in Germany, were killed in the Holocaust. His mother Doris came into Liverpool Street Station on the Kindertransport from Cologne, and her parents escaped to England almost on the last day before the war made travel impossible. Michael lived in Cardiff until he was nineteen, and his mother once wrote: “My children were born in Wales, and I consider them Welsh.”[[cite:p3d-nation-auslander]]",
    "His Oxford scholarships give each student from the poorest homes £11,000 a year, half as a bursary and half off the tuition fee. “This is a fresh approach to student funding in the UK,” he said, “fuelled by philanthropy, catering to the dreams and aspirations of individuals determined to excel.”[[cite:p3d-the-moritz]]",
], cy=[
    "## Ausländer",
    "Yn ddiweddarach ysgrifennodd hanes ei deulu, Ausländer, sef ‘estron’ yn Almaeneg. Anfonodd ei daid Max ei ddau fab i’r ysgol yn Lloegr, tra lladdwyd Max a’i frawd Oskar, a oedd yn gaeth yn yr Almaen, yn yr Holocost. Daeth ei fam Doris i orsaf Liverpool Street ar y Kindertransport o Köln, a dihangodd ei rhieni hi i Loegr bron ar y diwrnod olaf cyn i’r rhyfel atal pob teithio. Bu Michael yn byw yng Nghaerdydd nes ei fod yn bedair ar bymtheg, ac ysgrifennodd ei fam unwaith: “Ganed fy mhlant yng Nghymru, ac rwy’n eu hystyried yn Gymry.”[[cite:p3d-nation-auslander]]",
    "Mae ei ysgoloriaethau yn Rhydychen yn rhoi £11,000 y flwyddyn i bob myfyriwr o’r cartrefi tlotaf, hanner yn fwrsari a hanner oddi ar y ffi ddysgu. “Dyma ffordd newydd o ariannu myfyrwyr yn y DU,” meddai, “wedi’i hysgogi gan ddyngarwch, ac yn ateb breuddwydion a dyheadau unigolion sy’n benderfynol o ragori.”[[cite:p3d-the-moritz]]",
])

# ---------------------------------------------------------------- Joe Calzaghe
CITES["p3d-guardian-jcal"] = dict(short=("The Guardian, 2010", "The Guardian, 2010"),
    t="Joe Calzaghe: My family values",
    by=("The Guardian, 6 November 2010", "The Guardian, 6 Tachwedd 2010"),
    note=("His father Enzo was a musician who sang and played guitar, had a record contract and still has a recording studio in his gym; he was Joe’s trainer: ‘I appreciate what I’ve achieved, and nearly all of that is because of my dad … He’s my best friend’; his mother never watched any of his fights live, but waited by the phone; his grandfather Joe, 85, has his first title belt in his house.",
          "Cerddor oedd ei dad Enzo a ganai ac a chwaraeai’r gitâr, a gafodd gytundeb recordio ac sydd â stiwdio recordio yn ei gampfa o hyd; ef oedd hyfforddwr Joe: ‘Rwy’n gwerthfawrogi’r hyn a gyflawnais, ac mae bron y cyfan oherwydd fy nhad … Ef yw fy ffrind gorau’; ni welodd ei fam yr un o’i ornestau’n fyw, ond arhosai wrth y ffôn; mae ei daid Joe, 85, yn cadw ei wregys pencampwriaeth cyntaf yn ei dŷ."),
    url="https://www.theguardian.com/lifeandstyle/2010/nov/06/joe-calzaghe-my-family-values", lang="en")
CITES["p3d-wshof-jcal"] = dict(short=("Welsh Sports Hall of Fame", "Oriel Anfarwolion Chwaraeon Cymru"),
    t="Joe Calzaghe",
    by=("Welsh Sports Hall of Fame", "Oriel Anfarwolion Chwaraeon Cymru"),
    note=("He held the unified WBA (Super), WBC, IBF, WBO, Ring magazine and lineal super-middleweight titles, as well as the Ring light-heavyweight title; between 2006 and 2008 The Ring rated him one of the world’s top ten boxers pound for pound, reaching third in January 2009; British Young Boxer of the Year in 1995.",
          "Daliodd deitlau pwysau canol-uwch unedig WBA (Super), WBC, IBF, WBO, cylchgrawn Ring a’r teitl llinach, yn ogystal â theitl pwysau trwm-ysgafn Ring; rhwng 2006 a 2008 rhoddodd The Ring ef ymysg deg paffiwr gorau’r byd, pwys am bwys, gan gyrraedd y trydydd safle ym mis Ionawr 2009; Paffiwr Ifanc Prydain y Flwyddyn yn 1995."),
    url="https://welsh-sports-hall-of-fame.wales/hall-of-fame/joe-calzaghe/", lang="en")
ADD["joe-calzaghe"] = dict(en=[
    "## Enzo’s son",
    "His father Enzo was a musician who sang and played the guitar; he once had a record contract, and he kept a recording studio in his boxing gym. He was Joe’s trainer and, Joe has said, his best friend: “I appreciate what I’ve achieved, and nearly all of that is because of my dad.” His mother could never bear to watch a fight live, and waited by the phone instead. His grandfather Joe kept his first title belt in his house.[[cite:p3d-guardian-jcal]]",
    "At his peak he held the WBA, WBC, IBF, WBO and Ring magazine super-middleweight titles together. Between 2006 and 2008 The Ring rated him one of the ten best boxers in the world, pound for pound, and in January 2009 he stood third. He had been British Young Boxer of the Year in 1995.[[cite:p3d-wshof-jcal]]",
], cy=[
    "## Mab Enzo",
    "Cerddor oedd ei dad Enzo, a ganai ac a chwaraeai’r gitâr; cafodd gytundeb recordio unwaith, a chadwai stiwdio recordio yn ei gampfa focsio. Ef oedd hyfforddwr Joe ac, meddai Joe, ei ffrind gorau: “Rwy’n gwerthfawrogi’r hyn a gyflawnais, ac mae bron y cyfan oherwydd fy nhad.” Ni allai ei fam oddef gwylio gornest yn fyw, ac arhosai wrth y ffôn yn lle hynny. Cadwai ei daid Joe ei wregys pencampwriaeth cyntaf yn ei dŷ.[[cite:p3d-guardian-jcal]]",
    "Ar ei anterth daliai deitlau pwysau canol-uwch WBA, WBC, IBF, WBO a chylchgrawn Ring gyda’i gilydd. Rhwng 2006 a 2008 rhoddodd The Ring ef ymysg deg paffiwr gorau’r byd, pwys am bwys, ac ym mis Ionawr 2009 roedd yn drydydd. Bu’n Baffiwr Ifanc Prydain y Flwyddyn yn 1995.[[cite:p3d-wshof-jcal]]",
])

# ---------------------------------------------------------------- Shane Williams
CITES["p3d-bbc-swil-2008"] = dict(short=("BBC News, 2008", "BBC News, 2008"),
    t="Wales Grand Slam celebration plans",
    by=("BBC News Wales, March 2008", "BBC News Cymru, Mawrth 2008"),
    note=("His record-breaking try against France, his 41st, was his first against France and completed the set: he had now scored against every major rugby-playing nation; the winger from the Amman Valley said: ‘It feels fantastic to break the Welsh try-scoring record and do so well in this championship.’",
          "Ei gais yn erbyn Ffrainc a dorrodd y record, ei 41ain, oedd ei gyntaf yn erbyn Ffrainc a chwblhaodd y set: roedd bellach wedi sgorio yn erbyn pob un o brif wledydd y byd rygbi; meddai’r asgellwr o Ddyffryn Aman: ‘Mae’n deimlad gwych torri record ceisiau Cymru a gwneud mor dda yn y bencampwriaeth hon.’"),
    url="https://news.bbc.co.uk/2/hi/uk_news/wales/7300137.stm", lang="en")
CITES["p3d-lions-swil-end"] = dict(short=("British & Irish Lions", "Llewod Prydain ac Iwerddon"),
    t="Shane ends with try",
    by=("The British & Irish Lions website, 2011", "Gwefan Llewod Prydain ac Iwerddon, 2011"),
    note=("After his last Test he said: ‘There’s no better place to play than the Millennium Stadium … I know I’m biased but that was the best atmosphere I’ve ever played in.’",
          "Wedi ei brawf olaf meddai: ‘Does unman gwell i chwarae na Stadiwm y Mileniwm … Rwy’n gwybod fy mod yn rhagfarnllyd, ond dyna’r awyrgylch gorau i mi chwarae ynddo erioed.’"),
    url="https://www.lionsrugby.com/en/news/shane-ends-with-try", lang="en")
CITES["p3d-swan-swil"] = dict(short=("Swansea University", "Prifysgol Abertawe"),
    t="Honorary Fellows: Shane Williams MBE",
    by=("Swansea University", "Prifysgol Abertawe"),
    note=("He played for the Barbarians against Wales in June 2012, then signed to play in Japan for Mitsubishi Sagamihara DynaBoars, extending his stay several times as player-coach before returning home at the end of the 2014–15 Japanese Top League season; in November 2016 he was inducted into the World Rugby Hall of Fame during the opening of the Hall’s first physical home, in Rugby, Warwickshire.",
          "Chwaraeodd i’r Barbariaid yn erbyn Cymru ym mis Mehefin 2012, yna arwyddodd i chwarae yn Japan i Mitsubishi Sagamihara DynaBoars, gan aros yno fwy nag unwaith fel chwaraewr-hyfforddwr cyn dod adref ar ddiwedd tymor 2014–15 Uwch Gynghrair Japan; ym mis Tachwedd 2016 aeth i Oriel Anfarwolion World Rugby wrth agor cartref cyntaf yr Oriel, yn Rugby, Swydd Warwick."),
    url="https://www.swansea.ac.uk/alumni/honorary-awards/honorary-fellows/shane-williams-mbe/", lang="en")
ADD["shane-williams"] = dict(en=[
    "## Every nation, and Japan",
    "His record try against France in 2008 was his first against them, and with it he had scored against every major rugby nation. “It feels fantastic to break the Welsh try-scoring record and do so well in this championship,” he said.[[cite:p3d-bbc-swil-2008]] He played in three World Cups, scoring six tries in 2007.[[cite:g67-wr-swil]]",
    "After his last Test he said: “There’s no better place to play than the Millennium Stadium … I know I’m biased but that was the best atmosphere I’ve ever played in.”[[cite:p3d-lions-swil-end]]",
    "In June 2012 he played for the Barbarians against Wales, and then went to play in Japan for Mitsubishi Sagamihara DynaBoars, where he stayed on as player-coach until the 2014–15 season. In November 2016 he entered the World Rugby Hall of Fame at the opening of its first home, in Rugby, Warwickshire.[[cite:p3d-swan-swil]]",
], cy=[
    "## Pob gwlad, a Japan",
    "Ei gais a dorrodd y record yn erbyn Ffrainc yn 2008 oedd ei gyntaf yn eu herbyn, a chyda hi roedd wedi sgorio yn erbyn pob un o brif wledydd y byd rygbi. “Mae’n deimlad gwych torri record ceisiau Cymru a gwneud mor dda yn y bencampwriaeth hon,” meddai.[[cite:p3d-bbc-swil-2008]] Chwaraeodd mewn tri Chwpan y Byd, gan sgorio chwe chais yn 2007.[[cite:g67-wr-swil]]",
    "Wedi ei brawf olaf meddai: “Does unman gwell i chwarae na Stadiwm y Mileniwm … Rwy’n gwybod fy mod yn rhagfarnllyd, ond dyna’r awyrgylch gorau i mi chwarae ynddo erioed.”[[cite:p3d-lions-swil-end]]",
    "Ym mis Mehefin 2012 chwaraeodd i’r Barbariaid yn erbyn Cymru, ac yna aeth i chwarae yn Japan i Mitsubishi Sagamihara DynaBoars, lle arhosodd fel chwaraewr-hyfforddwr hyd dymor 2014–15. Ym mis Tachwedd 2016 aeth i Oriel Anfarwolion World Rugby wrth agor ei chartref cyntaf, yn Rugby, Swydd Warwick.[[cite:p3d-swan-swil]]",
])

# ---------------------------------------------------------------- Dafydd Wigley
CITES["p3d-wo-wigley"] = dict(short=("WalesOnline, 2016", "WalesOnline, 2016"),
    t="The story of the outrage that has shaped Welsh politics for more than five decades",
    by=("David Williamson, WalesOnline, 14 November 2016", "David Williamson, WalesOnline, 14 Tachwedd 2016"),
    note=("Dafydd Wigley: ‘There were three factors that brought me into Plaid politics. One was the rundown of the slate quarries … Another was the total lack of the status of the Welsh language which wasn’t allowed to be spoken in any council chamber even or in the courts of law at that time. And the third thing was Tryweryn where it showed how impotent Welsh MPs were when all but one voted against Liverpool Corporation’s Bill but of course they were outvoted.’",
          "Dafydd Wigley: ‘Roedd tri pheth a’m tynnodd i wleidyddiaeth Plaid Cymru. Un oedd dirywiad y chwareli llechi … Un arall oedd diffyg statws llwyr yr iaith Gymraeg, na châi ei siarad hyd yn oed mewn siambr cyngor nac mewn llys barn bryd hynny. A’r trydydd oedd Tryweryn, a ddangosodd mor ddi-rym oedd ASau Cymru pan bleidleisiodd pob un ond un yn erbyn Mesur Corfforaeth Lerpwl, ac eto fe’u trechwyd.’"),
    url="https://www.walesonline.co.uk/news/politics/story-outrage-shaped-welsh-politics-12173216", lang="en")
CITES["p3d-dwb-gwynfor"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
    t="EVANS, GWYNFOR RICHARD (1912-2005), Welsh nationalist and politician",
    by=("Cynog Dafis, Dictionary of Welsh Biography, National Library of Wales", "Cynog Dafis, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
    note=("Following the 1974 elections, when Gwynfor regained Carmarthen, he had two new parliamentary colleagues, Dafydd Wigley and Dafydd Elis Thomas, and the aim was to use their position to push Labour into committing to establish a national assembly for Wales.",
          "Wedi etholiadau 1974, pan adenillodd Gwynfor Gaerfyrddin, roedd ganddo ddau gyd-aelod seneddol newydd, Dafydd Wigley a Dafydd Elis Thomas, a’r nod oedd defnyddio’u safle i wthio Llafur i ymrwymo i sefydlu cynulliad cenedlaethol i Gymru."),
    url="https://biography.wales/article/s10-EVAN-RIC-1912", url_cy="https://bywgraffiadur.cymru/article/s10-EVAN-RIC-1912")
CITES["p3d-bbccy-elisthomas"] = dict(short=("BBC Cymru Fyw, 2025", "BBC Cymru Fyw, 2025"),
    t="Yr Arglwydd Dafydd Elis-Thomas wedi marw yn 78 oed",
    by=("BBC Cymru Fyw, February 2025", "BBC Cymru Fyw, Chwefror 2025"),
    note=("Dafydd Wigley said that Elis-Thomas had broken through many barriers that had held back the national movement for decades, and that he, more than any other person, made sure the National Assembly was founded on firm principles.",
          "Ychwanegodd Dafydd Wigley fod Elis-Thomas wedi ‘torri drwy sawl rhwystr oedd wedi atal y mudiad cenedlaethol am ddegawdau’, ac mai ef, ‘mwy na’r un unigolyn arall, a sicrhaodd fod y Cynulliad Cenedlaethol wedi ei seilio ar egwyddorion cadarn’."),
    url="https://www.bbc.co.uk/cymrufyw/erthyglau/cjdep97r88mo", lang="cy")
CITES["p3d-llechi-nomination"] = dict(short=("Llechi Cymru, the nomination", "Llechi Cymru, yr enwebiad"),
    t="The Nomination",
    by=("Llechi Cymru / Wales Slate partnership (archived copy, 2021)", "Llechi Cymru (copi wedi’i archifo, 2021)"),
    note=("The chair of the Partnership Steering Group, Lord Wigley of Caernarfon, said of the slate communities: ‘These are excellent examples of industrial-era communities but they also have their unique Welsh character’; the application was presented to the Department of Culture, Media and Sport in 2009.",
          "Meddai cadeirydd Grŵp Llywio’r Bartneriaeth, yr Arglwydd Wigley o Gaernarfon, am gymunedau’r llechi: ‘Dyma enghreifftiau rhagorol o gymunedau’r oes ddiwydiannol, ond mae ganddynt hefyd eu cymeriad Cymreig unigryw’; cyflwynwyd y cais i’r Adran Diwylliant, y Cyfryngau a Chwaraeon yn 2009."),
    url="https://web.archive.org/web/20210929024613/https://www.llechi.cymru/nomination", lang="en")
ADD["dafydd-wigley"] = dict(en=[
    "## Three things that made him",
    "Three things, he has said, brought him into Plaid Cymru: the running down of the slate quarries; the total lack of status of the Welsh language, which could not then be spoken even in a council chamber or a court of law; and Tryweryn, which “showed how impotent Welsh MPs were”, for all but one of them voted against Liverpool Corporation’s Bill and they were still outvoted.[[cite:p3d-wo-wigley]]",
    "In 1974 he and Dafydd Elis Thomas joined Gwynfor Evans at Westminster, and the three set out to use their place there to push Labour into promising a national assembly for Wales.[[cite:p3d-dwb-gwynfor]] When Dafydd Elis-Thomas died in 2025, Dafydd Wigley said that he, more than anyone, had made sure the National Assembly was built on firm principles.[[cite:p3d-bbccy-elisthomas]]",
    "Of the slate villages whose World Heritage bid he led, he said: “These are excellent examples of industrial-era communities but they also have their unique Welsh character.”[[cite:p3d-llechi-nomination]]",
], cy=[
    "## Tri pheth a’i gwnaeth",
    "Tri pheth, meddai, a’i tynnodd at Blaid Cymru: dirywiad y chwareli llechi; diffyg statws llwyr yr iaith Gymraeg, na châi ei siarad bryd hynny hyd yn oed mewn siambr cyngor nac mewn llys barn; a Thryweryn, a “ddangosodd mor ddi-rym oedd ASau Cymru”, oherwydd pleidleisiodd pob un ond un ohonynt yn erbyn Mesur Corfforaeth Lerpwl, ac fe’u trechwyd serch hynny.[[cite:p3d-wo-wigley]]",
    "Yn 1974 ymunodd ef a Dafydd Elis Thomas â Gwynfor Evans yn San Steffan, a mynd ati gyda’i gilydd i ddefnyddio’u lle yno i wthio Llafur i addo cynulliad cenedlaethol i Gymru.[[cite:p3d-dwb-gwynfor]] Pan fu farw Dafydd Elis-Thomas yn 2025, dywedodd Dafydd Wigley mai ef, yn fwy na neb, a sicrhaodd fod y Cynulliad Cenedlaethol wedi’i seilio ar egwyddorion cadarn.[[cite:p3d-bbccy-elisthomas]]",
    "Am bentrefi’r llechi, yr arweiniodd eu cais am statws Treftadaeth y Byd, meddai: “Dyma enghreifftiau rhagorol o gymunedau’r oes ddiwydiannol, ond mae ganddynt hefyd eu cymeriad Cymreig unigryw.”[[cite:p3d-llechi-nomination]]",
])

# ---------------------------------------------------------------- Rowan Williams
CITES["p3d-gresham-rwilliams"] = dict(short=("Gresham College", "Coleg Gresham"),
    t="The Lord Archbishop of Canterbury Rowan Williams",
    by=("Gresham College", "Coleg Gresham"),
    note=("His doctorate at Wadham College, Oxford, was on the theology of Vladimir Lossky, a leading figure in Russian twentieth-century religious thought; after two years as a lecturer at the College of the Resurrection near Leeds he was ordained deacon in Ely Cathedral; he became a lecturer in Divinity at Cambridge in 1983 and dean and chaplain of Clare College in 1984; at Oxford from 1986 he was Lady Margaret Professor of Divinity and Canon of Christ Church; as Archbishop of Wales he was one of the 38 primates of the Anglican Communion.",
          "Roedd ei ddoethuriaeth yng Ngholeg Wadham, Rhydychen, ar ddiwinyddiaeth Vladimir Lossky, un o brif ffigurau meddwl crefyddol Rwsia yn yr ugeinfed ganrif; wedi dwy flynedd yn ddarlithydd yng Ngholeg yr Atgyfodiad ger Leeds fe’i hordeiniwyd yn ddiacon yn Eglwys Gadeiriol Ely; daeth yn ddarlithydd mewn Diwinyddiaeth yng Nghaergrawnt yn 1983 ac yn ddeon a chaplan Coleg Clare yn 1984; yn Rhydychen o 1986 roedd yn Athro Diwinyddiaeth y Fonesig Margaret ac yn Ganon Eglwys Crist; fel Archesgob Cymru roedd yn un o 38 archesgob Cymundeb Anglicanaidd y byd."),
    url="https://www.gresham.ac.uk/speakers/lord-archbishop-canterbury-rowan-williams", lang="en")
CITES["p3d-it-rowan"] = dict(short=("The Irish Times, 2002", "The Irish Times, 2002"),
    t="Welshman is reluctant favourite to be Archbishop of Canterbury",
    by=("Robert Nowell, The Irish Times, 2002", "Robert Nowell, The Irish Times, 2002"),
    note=("Among those backing his candidacy was Desmond Tutu, Archbishop of Cape Town 1986–96; he said: ‘The Archbishopric of Canterbury is an intimidating and enormous job, and it would be a very foolish man who thought he was adequate to its demands’; the previous November he had swapped places with a 12-year-old schoolgirl for a day to raise funds for Children in Need.",
          "Ymhlith y rhai a’i cefnogai roedd Desmond Tutu, Archesgob Cape Town 1986–96; meddai: ‘Mae Archesgobaeth Caergaint yn swydd frawychus ac enfawr, a dyn ffôl iawn a dybiai ei fod yn ddigonol i’w gofynion’; y mis Tachwedd cynt roedd wedi cyfnewid lle â merch ysgol ddeuddeg oed am ddiwrnod i godi arian i Plant mewn Angen."),
    url="https://www.irishtimes.com/news/welshman-is-reluctant-favourite-to-be-archbishop-of-canterbury-1.1061599", lang="en")
CITES["p3d-aru-rwilliams"] = dict(short=("Anglia Ruskin University", "Prifysgol Anglia Ruskin"),
    t="Lord Rowan Williams: honorary award citation",
    by=("Anglia Ruskin University", "Prifysgol Anglia Ruskin"),
    note=("He led the 77-million-strong worldwide Anglican Communion, in an office that goes back to Augustine, appointed in 597; on leaving Canterbury he accepted the role of chair of the board of trustees of Christian Aid, a British charity which campaigns for the relief of poverty around the world.",
          "Arweiniodd Gymundeb Anglicanaidd y byd, 77 miliwn o bobl, mewn swydd sy’n mynd yn ôl at Awstin, a benodwyd yn 597; wedi gadael Caergaint derbyniodd gadeiryddiaeth bwrdd ymddiriedolwyr Cymorth Cristnogol, elusen Brydeinig sy’n ymgyrchu i leddfu tlodi drwy’r byd."),
    url="https://www.aru.ac.uk/graduation-and-alumni/honorary-award-holders2/rowan-williams", lang="en")
ADD["rowan-williams"] = dict(en=[
    "## The making of a theologian",
    "His doctorate was on the theology of Vladimir Lossky, a leading Russian religious thinker of the twentieth century. He lectured at the College of the Resurrection near Leeds, was ordained deacon in Ely Cathedral, and in 1984 became dean and chaplain of Clare College, Cambridge; at Oxford he was also a canon of Christ Church.[[cite:p3d-gresham-rwilliams]]",
    "When Canterbury beckoned in 2002, Archbishop Desmond Tutu was among those who backed him, but he spoke of the post modestly: “an intimidating and enormous job, and it would be a very foolish man who thought he was adequate to its demands.” The November before, as Archbishop of Wales, he had swapped places for a day with a twelve-year-old schoolgirl to raise money for Children in Need.[[cite:p3d-it-rowan]]",
    "He led some 77 million Anglicans worldwide, and after Canterbury he became chair of the trustees of Christian Aid, which works against poverty around the world.[[cite:p3d-aru-rwilliams]]",
], cy=[
    "## Gwneud diwinydd",
    "Roedd ei ddoethuriaeth ar ddiwinyddiaeth Vladimir Lossky, un o brif feddylwyr crefyddol Rwsia yn yr ugeinfed ganrif. Bu’n darlithio yng Ngholeg yr Atgyfodiad ger Leeds, fe’i hordeiniwyd yn ddiacon yn Eglwys Gadeiriol Ely, ac yn 1984 daeth yn ddeon a chaplan Coleg Clare, Caergrawnt; yn Rhydychen roedd hefyd yn ganon Eglwys Crist.[[cite:p3d-gresham-rwilliams]]",
    "Pan alwodd Caergaint yn 2002, roedd yr Archesgob Desmond Tutu ymhlith ei gefnogwyr, ond soniodd ef am y swydd yn wylaidd: “swydd frawychus ac enfawr, a dyn ffôl iawn a dybiai ei fod yn ddigonol i’w gofynion.” Y mis Tachwedd cynt, ac yntau’n Archesgob Cymru, roedd wedi cyfnewid lle am ddiwrnod â merch ysgol ddeuddeg oed i godi arian i Plant mewn Angen.[[cite:p3d-it-rowan]]",
    "Arweiniodd tua 77 miliwn o Anglicaniaid drwy’r byd, ac wedi Caergaint daeth yn gadeirydd ymddiriedolwyr Cymorth Cristnogol, sy’n gweithio yn erbyn tlodi ledled y byd.[[cite:p3d-aru-rwilliams]]",
])

# ---------------------------------------------------------------- Mark Williams
CITES["p3d-bbc-mwil-coc"] = dict(short=("BBC Sport", "BBC Sport"),
    t="Mark Williams wins first Champion of Champions title by beating Xiao Guodong",
    by=("BBC Sport", "BBC Sport"),
    note=("Williams, 49, held off a fightback from Xiao Guodong to win his first Champion of Champions title 10–6 in the final in Bolton, after surging into a 5–0 lead; he made the highest break of the tournament, 140; ‘I can’t believe it,’ he said.",
          "Daliodd Williams, 49 oed, yn ôl adfywiad gan Xiao Guodong i ennill ei deitl Pencampwr y Pencampwyr cyntaf o 10–6 yn y rownd derfynol yn Bolton, wedi mynd 5–0 ar y blaen; gwnaeth rediad uchaf y bencampwriaeth, 140; ‘Alla i ddim credu’r peth,’ meddai."),
    url="https://www.bbc.co.uk/sport/snooker/articles/cz9x0pd4724o", lang="en")
ADD["mark-williams-snooker"] = dict(en=[
    "## Titles in every decade",
    "His first title came at the Welsh Open in 1996, a few weeks before his twenty-first birthday.[[cite:g67-es-mwil]] In 2018, the year of his third world crown, he came back from 9–5 down to win the World Open in China, his twenty-second ranking title.[[cite:g67-bbc-mwil-2018]] He has made two maximum breaks of 147.[[cite:g67-sorg-mwil]]",
    "At forty-nine he won the Champion of Champions in Bolton for the first time, racing to a 5–0 lead and beating Xiao Guodong 10–6, and he made the highest break of the event, 140. “I can’t believe it,” he said.[[cite:p3d-bbc-mwil-coc]] In the Xi’an final of 2025 he beat Shaun Murphy 10–3 for his twenty-seventh ranking title.[[cite:g67-rte-mwil-xian]]",
], cy=[
    "## Teitlau ym mhob degawd",
    "Daeth ei deitl cyntaf ym Mhencampwriaeth Agored Cymru yn 1996, ychydig wythnosau cyn ei ben-blwydd yn un ar hugain.[[cite:g67-es-mwil]] Yn 2018, blwyddyn ei drydedd goron byd, daeth yn ôl o 9–5 i lawr i ennill Pencampwriaeth Agored y Byd yn Tsieina, ei ddwyfed teitl detholi ar hugain.[[cite:g67-bbc-mwil-2018]] Mae wedi gwneud dau rediad uchaf posibl o 147.[[cite:g67-sorg-mwil]]",
    "Yn bedwar deg naw oed enillodd Bencampwr y Pencampwyr yn Bolton am y tro cyntaf, gan wibio 5–0 ar y blaen a churo Xiao Guodong o 10–6, a gwnaeth rediad uchaf y bencampwriaeth, 140. “Alla i ddim credu’r peth,” meddai.[[cite:p3d-bbc-mwil-coc]] Yn rownd derfynol Xi’an yn 2025 curodd Shaun Murphy o 10–3 am ei seithfed teitl detholi ar hugain.[[cite:g67-rte-mwil-xian]]",
])

# ---------------------------------------------------------------- Taron Egerton
CITES["p3d-sondheim-tege"] = dict(short=("Stephen Sondheim Society", "Cymdeithas Stephen Sondheim"),
    t="Student Performer of the Year 2011",
    by=("The Stephen Sondheim Society (archived copy)", "Cymdeithas Stephen Sondheim (copi wedi’i archifo)"),
    note=("The competition was held at the Queen’s Theatre in Shaftesbury Avenue, with a first prize of £1,000; the title of Student Performer of the Year 2011 went to ‘Taron Egerton, the Welsh-speaking second-year RADA student who shone in his delivery of “Giants in the Sky”’, and he received his prize from the Society’s patron Julia McKenzie.",
          "Cynhaliwyd y gystadleuaeth yn Theatr y Queen’s yn Shaftesbury Avenue, gyda gwobr gyntaf o £1,000; aeth teitl Perfformiwr Myfyriwr y Flwyddyn 2011 i ‘Taron Egerton, y myfyriwr Cymraeg ei iaith yn ei ail flwyddyn yn RADA a ddisgleiriodd yn ei berfformiad o “Giants in the Sky”’, a derbyniodd ei wobr gan noddwr y Gymdeithas, Julia McKenzie."),
    url="https://web.archive.org/web/20160412051724/http://sondheim.org/student-competition/2011-2/", lang="en")
CITES["p3d-gdn-tege"] = dict(short=("The Guardian, 2016", "The Guardian, 2016"),
    t="Taron Egerton: ‘A part of everyone wants to be Leonardo DiCaprio’",
    by=("The Guardian, 31 March 2016", "The Guardian, 31 Mawrth 2016"),
    note=("Colin Firth, his on- and off-screen mentor in Kingsman, said: ‘he carried it all with remarkably unassuming grace’; his Eddie the Eagle co-star Hugh Jackman said it had taken him 12 years to feel the level of comfort Egerton had attained; as a boy, a Pixar enthusiast, he drew strange and fabulous beasts inspired by Monsters, Inc.",
          "Meddai Colin Firth, ei fentor ar y sgrin ac oddi arni yn Kingsman: ‘ymdopodd â’r cyfan gyda gras rhyfeddol o ddiymhongar’; dywedodd ei gyd-seren yn Eddie the Eagle, Hugh Jackman, iddo gymryd deuddeng mlynedd i deimlo’r esmwythder a gyrhaeddodd Egerton; yn fachgen, ac yntau’n dwlu ar Pixar, tynnai luniau o fwystfilod rhyfedd a rhyfeddol wedi’u hysbrydoli gan Monsters, Inc."),
    url="https://www.theguardian.com/film/2016/mar/31/taron-egerton-eddie-eagle-kingsman-secret-service-interview", lang="en")
CITES["p3d-wo-tege-lazy"] = dict(short=("WalesOnline", "WalesOnline"),
    t="Kingsman’s Taron Egerton goes back to barman for new music video",
    by=("Kathryn Williams, WalesOnline", "Kathryn Williams, WalesOnline"),
    note=("The Aberystwyth actor plays a harassed glass collector in the video for The Breach, by the hip hop band Lazy Habits; the band’s bass player Tom Sansbury and Taron are both Aberystwyth boys who had known each other since school, and he asked to be in the video.",
          "Mae’r actor o Aberystwyth yn chwarae casglwr gwydrau dan bwysau yn y fideo i The Breach, gan y band hip hop Lazy Habits; mae chwaraewr bas y band, Tom Sansbury, a Taron ill dau’n fechgyn o Aberystwyth sy’n adnabod ei gilydd ers dyddiau ysgol, a gofynnodd ef am gael bod yn y fideo."),
    url="https://www.walesonline.co.uk/whats-on/film-news/kingsmans-taron-egerton-goes-back-8786832", lang="en")
ADD["taron-egerton"] = dict(en=[
    "## A Welsh-speaking student",
    "When he won the Sondheim prize in 2011, he was hailed as “the Welsh-speaking second-year RADA student”, and he took the £1,000 prize on the stage of the Queen’s Theatre in Shaftesbury Avenue from the actress Julia McKenzie.[[cite:p3d-sondheim-tege]]",
    "Colin Firth, his mentor on Kingsman, said he carried his sudden fame “with remarkably unassuming grace”. Hugh Jackman, his co-star in Eddie the Eagle, said it had taken him twelve years to feel the ease that Taron already had. As a boy he had been a Pixar fan who drew strange beasts inspired by Monsters, Inc.[[cite:p3d-gdn-tege]]",
    "He has stayed loyal to his Aberystwyth friends: he asked to be in the video for The Breach by the hip hop band Lazy Habits, whose bass player Tom Sansbury had been at school with him, and played a harassed glass collector in it.[[cite:p3d-wo-tege-lazy]]",
], cy=[
    "## Myfyriwr Cymraeg ei iaith",
    "Pan enillodd wobr Sondheim yn 2011, fe’i canmolwyd fel “y myfyriwr Cymraeg ei iaith yn ei ail flwyddyn yn RADA”, a derbyniodd y wobr o £1,000 ar lwyfan Theatr y Queen’s yn Shaftesbury Avenue gan yr actores Julia McKenzie.[[cite:p3d-sondheim-tege]]",
    "Dywedodd Colin Firth, ei fentor ar Kingsman, iddo ymdopi â’i enwogrwydd sydyn “gyda gras rhyfeddol o ddiymhongar”. Dywedodd Hugh Jackman, ei gyd-seren yn Eddie the Eagle, iddo ef gymryd deuddeng mlynedd i deimlo’r esmwythder a oedd gan Taron eisoes. Yn fachgen bu’n dwlu ar ffilmiau Pixar, gan dynnu lluniau o fwystfilod rhyfedd wedi’u hysbrydoli gan Monsters, Inc.[[cite:p3d-gdn-tege]]",
    "Mae wedi aros yn ffyddlon i’w ffrindiau yn Aberystwyth: gofynnodd am gael bod yn y fideo i The Breach gan y band hip hop Lazy Habits, y bu eu chwaraewr bas Tom Sansbury yn yr ysgol gydag ef, a chwaraeodd gasglwr gwydrau dan bwysau ynddo.[[cite:p3d-wo-tege-lazy]]",
])

# ---------------------------------------------------------------- Julien Macdonald
CITES["p3d-bbcw-jmac"] = dict(short=("BBC Wales Arts, Julien Macdonald", "BBC Cymru Celfyddydau, Julien Macdonald"),
    t="BBC Wales – Arts – Julien Macdonald",
    by=("BBC Wales Arts", "BBC Cymru Celfyddydau"),
    note=("Born in Merthyr Tydfil on 19 March 1972; as a student his flamboyant dresses were noticed by Isabella Blow, a fashion editor of British Vogue, who quickly became an ardent admirer; on graduating he set up his own company, which debuted at London Fashion Week; his all-black first collection for Givenchy was announced in July 2001; his Star range for Debenhams was launched in 2004; in August 2004 the University of Wales, Newport, made him an Honorary Fellow for his contribution to UK fashion.",
          "Ganed ym Merthyr Tudful ar 19 Mawrth 1972; ac yntau’n fyfyriwr, sylwodd Isabella Blow, golygydd ffasiwn gyda British Vogue, ar ei ffrogiau lliwgar a daeth yn edmygydd brwd ar unwaith; wedi graddio sefydlodd ei gwmni ei hun, a ymddangosodd gyntaf yn Wythnos Ffasiwn Llundain; cyhoeddwyd ei gasgliad cyntaf i Givenchy, mewn du i gyd, ym mis Gorffennaf 2001; lansiwyd ei gasgliad Star i Debenhams yn 2004; ym mis Awst 2004 gwnaeth Prifysgol Cymru, Casnewydd, ef yn Gymrawd er Anrhydedd am ei gyfraniad i ffasiwn y DU."),
    url="https://www.bbc.co.uk/wales/arts/sites/julien-macdonald/index.shtml", lang="en")
CITES["p3d-brighton-jmac"] = dict(short=("University of Brighton", "Prifysgol Brighton"),
    t="From Art School to University: Art and Design at Brighton 1859–2009",
    by=("University of Brighton, Faculty of Arts (archived copy)", "Prifysgol Brighton, Cyfadran y Celfyddydau (copi wedi’i archifo)"),
    note=("The exhibition celebrating 150 years since the founding of Brighton’s School of Art included a crystal-mesh couture dress by Julien Macdonald.",
          "Roedd yr arddangosfa i ddathlu 150 mlynedd ers sefydlu Ysgol Gelf Brighton yn cynnwys ffrog couture o rwyll grisial gan Julien Macdonald."),
    url="https://web.archive.org/web/20120612085348/http://arts.brighton.ac.uk/whats-on/student-shows/past-shows-and-events/celebrating-150-years-of-art-and-design", lang="en")
ADD["julien-macdonald"] = dict(en=[
    "## Glamour from Merthyr",
    "Julien was born on 19 March 1972. While he was still a student, his dresses caught the eye of Isabella Blow, a fashion editor of British Vogue, who became an ardent admirer. His first collection for Givenchy, all in black, was shown in July 2001, and in 2004 he launched his Star range for Debenhams. That August the University of Wales, Newport, made him an Honorary Fellow.[[cite:p3d-bbcw-jmac]]",
    "When the University of Brighton marked 150 years of its school of art in 2009, one of his crystal-mesh couture dresses was on show.[[cite:p3d-brighton-jmac]] Today he tells young designers they can build a business at home: “You can create your own business in Wales. If it’s made in Wales it’s even better.”[[cite:g67-bbc-jmac-2026]]",
], cy=[
    "## Hudoliaeth o Ferthyr",
    "Ganed Julien ar 19 Mawrth 1972. Ac yntau’n dal yn fyfyriwr, daliodd ei ffrogiau lygad Isabella Blow, golygydd ffasiwn gyda British Vogue, a ddaeth yn edmygydd brwd. Dangoswyd ei gasgliad cyntaf i Givenchy, mewn du i gyd, ym mis Gorffennaf 2001, ac yn 2004 lansiodd ei gasgliad Star i Debenhams. Fis Awst y flwyddyn honno gwnaeth Prifysgol Cymru, Casnewydd, ef yn Gymrawd er Anrhydedd.[[cite:p3d-bbcw-jmac]]",
    "Pan ddathlodd Prifysgol Brighton 150 mlynedd ei hysgol gelf yn 2009, roedd un o’i ffrogiau couture o rwyll grisial yn cael ei dangos.[[cite:p3d-brighton-jmac]] Heddiw mae’n dweud wrth ddylunwyr ifanc y gallant adeiladu busnes gartref: “Gallwch greu eich busnes eich hun yng Nghymru. Os yw wedi’i wneud yng Nghymru, gorau oll.”[[cite:g67-bbc-jmac-2026]]",
])

# ---------------------------------------------------------------- Carbery Pryse
CITES["p3d-dwb-mackworth"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
    t="MACKWORTH, Sir HUMPHREY (1657-1727), industrialist and politician",
    by=("David Williams, Dictionary of Welsh Biography, National Library of Wales", "David Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
    note=("Mackworth published A Settlement of the Mines, late of Sir Carbery Pryse (London, 1698), renewing the old lease ‘in order to raise a stock of twenty thousand pounds’; in 1706 his company provided £20 a year towards a charity school at the Esgair Hir mine in Cardiganshire and £30 a year for a minister there.",
          "Cyhoeddodd Mackworth A Settlement of the Mines, late of Sir Carbery Pryse (Llundain, 1698), gan adnewyddu’r hen les ‘er mwyn codi stoc o ugain mil o bunnau’; yn 1706 darparodd ei gwmni £20 y flwyddyn tuag at ysgol elusennol yng ngwaith Esgair Hir yng Ngheredigion a £30 y flwyddyn i weinidog yno."),
    url="https://biography.wales/article/s-MACK-HUM-1657", url_cy="https://bywgraffiadur.cymru/article/s-MACK-HUM-1657")
CITES["p3d-aber-gogerddan"] = dict(short=("Aberystwyth University, history", "Prifysgol Aberystwyth, hanes"),
    t="History of the University",
    by=("Aberystwyth University", "Prifysgol Aberystwyth"),
    note=("1950: Plas Gogerddan, ancestral home of the Pryse family, is purchased and becomes the permanent home of the Welsh Plant Breeding Station; 1955: on 8 August Queen Elizabeth II officially opens the Welsh Plant Breeding Station at Plas Gogerddan.",
          "1950: prynir Plas Gogerddan, hen gartref teulu’r Prysiaid, a daw’n gartref parhaol i Fridfa Blanhigion Cymru; 1955: ar 8 Awst mae’r Frenhines Elizabeth II yn agor Bridfa Blanhigion Cymru ym Mhlas Gogerddan yn swyddogol."),
    url="https://www.aber.ac.uk/en/about-us/history/history/", lang="en")
ADD["carbery-pryse"] = dict(en=[
    "## His name on the mines",
    "The Pryses of Gogerddan were an old family of Genau’r Glyn, descended from the fifteenth-century gentleman poet Ieuan ap Rhydderch, who wrote an awdl to Mary weaving Latin and Welsh together in perfect cynghanedd.[[cite:g46-dwb-ieuanrh]]",
    "Sir Carbery’s name lived on in the mines. In 1698 Mackworth published A Settlement of the Mines, late of Sir Carbery Pryse, to raise a stock of twenty thousand pounds, and by 1706 the company was paying £20 a year towards a charity school at the Esgair Hir mine and £30 a year for a minister there.[[cite:p3d-dwb-mackworth]]",
    "In 1950 Plas Gogerddan, the old home of the Pryse family, became the home of the Welsh Plant Breeding Station, which Queen Elizabeth II opened there on 8 August 1955.[[cite:p3d-aber-gogerddan]]",
], cy=[
    "## Ei enw ar y gweithfeydd",
    "Hen deulu o Genau’r Glyn oedd Prysiaid Gogerddan, a ddisgynnai o’r uchelwr a’r bardd Ieuan ap Rhydderch yn y bymthegfed ganrif, a ganodd awdl i Fair yn plethu Lladin a Chymraeg mewn cynghanedd berffaith.[[cite:g46-dwb-ieuanrh]]",
    "Parhaodd enw Syr Carbery ar y gweithfeydd. Yn 1698 cyhoeddodd Mackworth A Settlement of the Mines, late of Sir Carbery Pryse, i godi stoc o ugain mil o bunnau, ac erbyn 1706 roedd y cwmni’n talu £20 y flwyddyn tuag at ysgol elusennol yng ngwaith Esgair Hir a £30 y flwyddyn i weinidog yno.[[cite:p3d-dwb-mackworth]]",
    "Yn 1950 daeth Plas Gogerddan, hen gartref teulu’r Prysiaid, yn gartref i Fridfa Blanhigion Cymru, a agorwyd yno gan y Frenhines Elizabeth II ar 8 Awst 1955.[[cite:p3d-aber-gogerddan]]",
])

# ---------------------------------------------------------------- Jade Jones
CITES["p3d-dp-jjon"] = dict(short=("Daily Post", "Daily Post"),
    t="Flint post box painted gold in honour of Jade Jones to stay",
    by=("Daily Post (North Wales Live), 2012", "Daily Post (North Wales Live), 2012"),
    note=("All 110 post boxes painted gold for the Olympic winners of 2012 would stay gold, with plaques naming the athlete and their achievement; the Royal Mail believed it was the first time it had permanently changed the colour of its red post boxes; the day after Jade’s win hundreds of people in Flint watched the box being painted and queued at the post office for their Jade Jones stamps.",
          "Byddai pob un o’r 110 blwch post a baentiwyd yn aur i enillwyr Olympaidd 2012 yn aros yn aur, gyda phlac yn enwi’r athletwr a’i gamp; credai’r Post Brenhinol mai dyma’r tro cyntaf iddo newid lliw ei flychau post coch am byth; y diwrnod wedi buddugoliaeth Jade gwyliodd cannoedd o bobl y Fflint y blwch yn cael ei baentio a chiwio yn swyddfa’r post am eu stampiau Jade Jones."),
    url="https://www.dailypost.co.uk/news/local-news/flint-post-box-painted-gold-2645440", lang="en")
CITES["p3d-bbc-jjon-world"] = dict(short=("BBC Sport, 2019", "BBC Sport, 2019"),
    t="World Taekwondo Championships: Jade Jones wins first world title",
    by=("BBC Sport, May 2019", "BBC Sport, Mai 2019"),
    note=("Jones, 26, beat the defending champion Lee Ah-reum 14–7 in Manchester; she had won world silver in 2011; she said she was targeting a third Olympic gold in a row at Tokyo 2020, which no one had ever won.",
          "Curodd Jones, 26 oed, y bencampwraig Lee Ah-reum o 14–7 ym Manceinion; enillodd fedal arian y byd yn 2011; dywedodd mai ei nod oedd trydedd fedal aur Olympaidd yn olynol yn Tokyo 2020, camp nad oedd neb erioed wedi’i chyflawni."),
    url="https://www.bbc.co.uk/sport/taekwondo/48324632", lang="en")
ADD["jade-jones"] = dict(en=[
    "## A post box that stayed gold",
    "Flint’s post box was one of 110 painted gold across Britain for the champions of 2012, and the Royal Mail decided that all of them would stay gold, each with a plaque naming its winner; it believed it was the first time it had ever changed the colour of its red post boxes for good. The day Flint’s box was painted, people queued at the post office for their Jade Jones stamps.[[cite:p3d-dp-jjon]]",
    "When she won her world title in Manchester in 2019, at twenty-six and eight years after a world silver, she set her sights on Tokyo and a third Olympic gold, which no one had ever won in a row.[[cite:p3d-bbc-jjon-world]]",
], cy=[
    "## Blwch post a arhosodd yn aur",
    "Roedd blwch post y Fflint yn un o 110 a baentiwyd yn aur ledled Prydain i bencampwyr 2012, a phenderfynodd y Post Brenhinol y byddai pob un yn aros yn aur, gyda phlac yn enwi’r enillydd; credai mai dyma’r tro cyntaf iddo newid lliw ei flychau post coch am byth. Y diwrnod y paentiwyd blwch y Fflint, bu pobl yn ciwio yn swyddfa’r post am eu stampiau Jade Jones.[[cite:p3d-dp-jjon]]",
    "Pan enillodd deitl y byd ym Manceinion yn 2019, yn chwech ar hugain oed ac wyth mlynedd wedi medal arian y byd, rhoddodd ei bryd ar Tokyo a thrydedd fedal aur Olympaidd, camp nad oedd neb erioed wedi’i chyflawni’n olynol.[[cite:p3d-bbc-jjon-world]]",
])

# ---------------------------------------------------------------- Charlotte Church
CITES["p3d-bbc-kjnk"] = dict(short=("BBC News, 2005", "BBC News, 2005"),
    t="The rise of Katherine Jenkins",
    by=("BBC News Wales, December 2005", "BBC News Cymru, Rhagfyr 2005"),
    note=("Katherine Jenkins sang at Wales rugby matches alongside Aled Jones, Bryn Terfel and Charlotte Church, and in 2005 starred with Dame Shirley Bassey and Charlotte Church at the Royal Variety Performance in the Wales Millennium Centre, Cardiff.",
          "Canodd Katherine Jenkins mewn gemau rygbi Cymru ochr yn ochr ag Aled Jones, Bryn Terfel a Charlotte Church, ac yn 2005 ymddangosodd gyda’r Fonesig Shirley Bassey a Charlotte Church yn y Royal Variety Performance yng Nghanolfan Mileniwm Cymru, Caerdydd."),
    url="https://news.bbc.co.uk/2/hi/uk_news/wales/4581953.stm", lang="en")
CITES["p3d-bbc-czj"] = dict(short=("BBC News, 2003", "BBC News, 2003"),
    t="Zeta Jones’ many talents",
    by=("BBC News, 2003", "BBC News, 2003"),
    note=("Catherine Zeta Jones’s recent appearances in the UK included joining the singer Charlotte Church and the cricketer Ian Botham on the final leg of a round-Wales fundraising walk for a children’s hospital.",
          "Ymhlith ymddangosiadau diweddar Catherine Zeta Jones yn y DU roedd ymuno â’r gantores Charlotte Church a’r cricedwr Ian Botham ar gymal olaf taith gerdded o amgylch Cymru i godi arian i ysbyty plant."),
    url="https://news.bbc.co.uk/2/hi/uk_news/wales/2656615.stm", lang="en")
ADD["charlotte-church"] = dict(en=[
    "## A voice for Wales",
    "Like Aled Jones, Bryn Terfel and Katherine Jenkins, she sang for the crowds at Wales rugby matches, and in 2005 she sang with Dame Shirley Bassey and Katherine Jenkins at the Royal Variety Performance, held that year in the Wales Millennium Centre in Cardiff.[[cite:p3d-bbc-kjnk]]",
    "She gave her time to good causes too. With Catherine Zeta Jones and the cricketer Ian Botham she walked the final leg of a fundraising walk around Wales for a children’s hospital.[[cite:p3d-bbc-czj]]",
], cy=[
    "## Llais dros Gymru",
    "Fel Aled Jones, Bryn Terfel a Katherine Jenkins, canodd i’r torfeydd mewn gemau rygbi Cymru, ac yn 2005 canodd gyda’r Fonesig Shirley Bassey a Katherine Jenkins yn y Royal Variety Performance, a gynhaliwyd y flwyddyn honno yng Nghanolfan Mileniwm Cymru yng Nghaerdydd.[[cite:p3d-bbc-kjnk]]",
    "Rhoddodd o’i hamser i achosion da hefyd. Gyda Catherine Zeta Jones a’r cricedwr Ian Botham cerddodd gymal olaf taith gerdded o amgylch Cymru i godi arian i ysbyty plant.[[cite:p3d-bbc-czj]]",
])

# ---------------------------------------------------------------- Clive Sullivan
CITES["p3d-yp-boston"] = dict(short=("The Yorkshire Post", "The Yorkshire Post"),
    t="Sir Billy Boston obituary",
    by=("The Yorkshire Post", "The Yorkshire Post"),
    note=("In December 2020 Billy Boston was selected alongside Gus Risman and Hull’s Welsh hero Clive Sullivan to adorn a statue in the heart of the Cardiff Bay area, representing the players who headed north to star in the 13-man code; it is known as the Cardiff Bay Codebreakers.",
          "Ym mis Rhagfyr 2020 dewiswyd Billy Boston, gyda Gus Risman ac arwr Cymreig Hull, Clive Sullivan, ar gyfer cerflun yng nghanol Bae Caerdydd i gynrychioli’r chwaraewyr a aeth i’r gogledd i ddisgleirio yn y gêm dri ar ddeg; ei enw yw Torwyr Côd Bae Caerdydd."),
    url="https://www.yorkshirepost.co.uk/sport/rugby-league/sir-billy-boston-obituary-the-rugby-league-legend-who-became-the-sports-first-knight-8947229", lang="en")
ADD["clive-sullivan"] = dict(en=[
    "## Three World Cups and a statue",
    "Sully played seventeen times for Great Britain and in three World Cups, in 1968 and 1972 for Great Britain and in 1975 for Wales, and he later played for Oldham and Doncaster. In 1973 he was the subject of This Is Your Life.[[cite:pm-csul-dwb]]",
    "Cardiff honours him still. In December 2020 he was chosen, with Billy Boston of Butetown and Gus Risman, for a statue in the heart of Cardiff Bay, the Codebreakers, honouring the Welsh players who went north to star in rugby league.[[cite:p3d-yp-boston]]",
], cy=[
    "## Tri Chwpan y Byd a cherflun",
    "Chwaraeodd Sully ddwy ar bymtheg o weithiau i Brydain Fawr ac mewn tri Chwpan y Byd, yn 1968 a 1972 i Brydain Fawr ac yn 1975 i Gymru, ac yn ddiweddarach chwaraeodd i Oldham a Doncaster. Yn 1973 roedd yn destun This Is Your Life.[[cite:pm-csul-dwb]]",
    "Nid yw Caerdydd wedi’i anghofio. Ym mis Rhagfyr 2020 fe’i dewiswyd, gyda Billy Boston o Butetown a Gus Risman, ar gyfer cerflun yng nghanol Bae Caerdydd, y Torwyr Côd, i anrhydeddu’r chwaraewyr o Gymru a aeth i’r gogledd i ddisgleirio yn y gêm rygbi tri ar ddeg.[[cite:p3d-yp-boston]]",
])
