"""Chaz Davies of Knighton, world champion on two wheels: a long read (story-chaz-davies-racer.html, /en/long-reads/chaz-davies-racer,
/cy/erthyglau/chaz-davies-rasiwr). For 10 February (born 10 February 1987, Knighton: motogp.com).

He is living: only his public work and what he has said of it in interviews are used. Left out on purpose: his partner and mother, who collected
the BBC award for him; the colourful things he said of his father's driving.
Read for this page (no Wikipedia): Crash.net (Q&A of 2003 and 2014, 'The long road to success' 2014, '10 minutes with' 2017, Daytona 2008,
retirement and look-back 2021, rider profile); WorldSBK.com (2011, 2015, 2019, 2021); MCN (2012, 2016, 2021); MCNews.com.au (Qatar 2016);
beIN Sports (Aragon 2018); Daily Post and Brecon & Radnor Express (2011); motogp.com; Visit Knighton; the Judge's Lodging.
Refused, and left alone: Motorsport.com, Roadracing World, GPone, IOL, Ultimate Motorcycling.
Sources differ: Knighton is his birthplace in his own words and at motogp.com; the Brecon & Radnor says 'Presteigne-born' and MCN calls Presteigne
his home town: 'born in Knighton, home town Presteigne' here. Starts in WorldSBK: 268 races (WorldSBK). First WorldSBK podium: Aragon (WorldSBK,
MCN, Crash 2021), not Miller (Crash profile).
"""
from lrkit import BY2, SA2, SA3, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-cz-")
_SBK = "https://www.worldsbk.com/en/news/"
_QA14 = "https://www.crash.net/wsbk/interview/199488/1/chaz-davies-qa"
_QA03 = "https://www.crash.net/motogp/interview/71810/1/qa-chaz-davies"
_ROAD = "https://www.crash.net/wsbk/feature/207261/1/chaz-davies-the-long-road-to-success"
_PRO = "https://www.crash.net/wsbk/racer/1165/chaz-davies"
_DAY = "https://www.crash.net/motogp/news/80271/1/chaz-wins-daytona-200"
_TEN = "https://www.crash.net/wsbk/interview/252381/1/10-minutes-with-chaz-davies"
_LOOK = "https://www.crash.net/wsbk/feature/994333/1/look-back-recently-retired-chaz-davies-decorated-worldsbk-career"
_MAG = _SBK + "2011/Chaz%20comes%20up%20trumps%20as%20Scassa%20wins%20again"
_SPK = _SBK + "2011/Chaz%20Davies%20speaks%20of%20Supersport%20Championship%20win"
_DRA = _SBK + "2011/Welsh%20dragon%20Davies%20breathes%20fire%20into%202011%20WSS%20season"
_ARA = _SBK + "2015/WorldSBK%20Aragon%20RAC2"
_KIN = _SBK + "2019/King%20of%20Aragon%20Davies%20set%20to%20confirm%20progress%20at%20happy%20hunting%20ground"
_LAG = _SBK + "2019/Comeback%20Kid%20Chaz%20Davies%20is%20king%20for%20a%20day%20at%20Laguna%20Seca"
_GLA = _SBK + "2021/Davies%20retires%20from%20WorldSBK%20a%20glance%20back%20at%20a%20glittering%20career"
_FAR = _SBK + "2021/Davies%20on%20his%20farewell%20round%20quotI%20think%20there%20was%20something%20in%20me%20that%20was%20saying%20just%20enjoy%20itquot"
_EXH = "https://motorcyclenews.com/news/2012/july/jul1012-chaz-davies-exhibition-"
_M16 = "https://motorcyclenews.com/sport/world-superbikes/2016/december/mcns-wsbk-rider-of-the-year-2nd-chaz-davies"
_M21 = "https://motorcyclenews.com/sport/world-superbikes/2021/september/chaz-davies-retirement"
_QAT = "https://mcnews.com.au/?p=156159"
_BEI = "https://www.beinsports.com/en-us/motorsports/sbk-super-bikes-fim-world-championship/articles-video/seventh-strike-aragon-master-davies-wins-agai"
_DP = "https://www.dailypost.co.uk/news/north-wales-news/chaz-davies-wins-bbc-wales-2675481"
_BR = "https://www.brecon-radnor.co.uk/news/champ-chaz-on-top-of-the-world-76351"
_GP = "https://www.motogp.com/en/riders/chaz-davies/0a1b87ca-3aae-4e68-8f97-c333ac3d9b36"
_KNI = "https://visitknighton.co.uk/"

FIGS = {
    "chaz-knighton": fig("Knighton - Broad Street - geograph.org.uk - 876640.jpg", "Whatlep", SA2,
        "Broad Street, Knighton, the town on Offa’s Dyke where Chaz Davies was born",
        "Stryd Lydan, Tref-y-Clawdd, y dref ar Glawdd Offa lle ganed Chaz Davies", 640, 480),
    "chaz-daytona": fig("Chaz Riding Daytona 2008.jpg", "David Pettit", SA3,
        "Chaz Davies on the Attack Kawasaki at the Daytona 200 in 2008, the race that he won",
        "Chaz Davies ar yr Attack Kawasaki yn y Daytona 200 yn 2008, y ras a enillodd", 500, 390),
}


def _crash(key, en, cy, t, note_en, note_cy, url):
    return _src(key, "Crash.net, " + en, "Crash.net, " + cy, t, "Crash.net", "Crash.net", note_en, note_cy, url)


def _sbk(key, year, t, note_en, note_cy, url):
    return _src(key, "WorldSBK, " + year, "WorldSBK, " + year, t, "WorldSBK.com, the championship’s own site", "WorldSBK.com, gwefan y bencampwriaeth ei hun", note_en, note_cy, url)


CITES = dict([
    _crash("qa14", "January 2014", "Ionawr 2014", "Chaz Davies Q&A",
           "Knighton, Cymraeg, the Welsh flag, his father and the kart track, in his own words.", "Tref-y-Clawdd, y Gymraeg, y Ddraig Goch, ei dad a’r trac cartio, yn ei eiriau ei hun.", _QA14),
    _crash("qa03", "March 2003", "Mawrth 2003", "Q&A: Chaz Davies",
           "The mini-bikes, the special leave to race at twelve, and the first Grand Prix season.", "Y beiciau bach, y caniatâd arbennig i rasio’n ddeuddeg oed, a’r tymor Grand Prix cyntaf.", _QA03),
    _crash("road", "August 2014", "Awst 2014", "Chaz Davies: The long road to success",
           "Spain, the poor teams, the call from America, and the way back.", "Sbaen, y timau tlawd, yr alwad o America, a’r ffordd yn ôl.", _ROAD),
    _crash("pro", "rider profile", "proffil y gyrrwr", "Chaz Davies: rider profile",
           "The career season by season to the end of 2012.", "Yr yrfa fesul tymor hyd ddiwedd 2012.", _PRO),
    _crash("day", "9 March 2008", "9 Mawrth 2008", "Chaz wins Daytona 200",
           "The first British winner of the race.", "Enillydd cyntaf y ras o wledydd Prydain.", _DAY),
    _crash("ten", "June 2017", "Mehefin 2017", "10 minutes with... Chaz Davies",
           "Winning for Ducati at Imola.", "Ennill i Ducati yn Imola.", _TEN),
    _crash("look", "December 2021", "Rhagfyr 2021", "A look back at recently retired Chaz Davies’ decorated WorldSBK career",
           "His standing among the riders of his time.", "Ei le ymhlith gyrwyr ei gyfnod.", _LOOK),
    _sbk("mag", "2011", "Chaz comes up trumps as Scassa wins again",
         "Magny-Cours, 2 October 2011: the race and the points.", "Magny-Cours, 2 Hydref 2011: y ras a’r pwyntiau.", _MAG),
    _sbk("spk", "2011 (interview)", "Chaz Davies speaks of Supersport Championship win",
         "What he said after winning the title.", "Yr hyn a ddywedodd wedi ennill y teitl.", _SPK),
    _sbk("dra", "2011 (season)", "Welsh dragon Davies breathes fire into 2011 WSS season",
         "The whole of the season of 2011.", "Tymor 2011 ar ei hyd.", _DRA),
    _sbk("ara", "2015", "WorldSBK Aragon RAC2",
         "The first win for the Panigale R, and the end of Ducati’s 58 races without one.", "Buddugoliaeth gyntaf y Panigale R, a diwedd 58 ras Ducati heb yr un.", _ARA),
    _sbk("kin", "2019 (Aragon)", "King of Aragon Davies set to confirm progress at happy hunting ground",
         "Seven wins at one circuit.", "Saith buddugoliaeth ar un trac.", _KIN),
    _sbk("lag", "2019 (Laguna Seca)", "Comeback Kid Chaz Davies is king for a day at Laguna Seca",
         "The win of July 2019, and what he said.", "Buddugoliaeth Gorffennaf 2019, a’r hyn a ddywedodd.", _LAG),
    _sbk("gla", "2021", "Davies retires from WorldSBK: a glance back at a glittering career",
         "The ten seasons, year by year, and the figures.", "Y deg tymor, fesul blwyddyn, a’r ffigurau.", _GLA),
    _sbk("far", "2021 (farewell)", "Davies on his farewell round",
         "The last weekend, in Indonesia, and the final totals.", "Y penwythnos olaf, yn Indonesia, a’r cyfansymiau terfynol.", _FAR),
    _src("exh", "MCN, July 2012", "MCN, Gorffennaf 2012", "Chaz Davies exhibition in home town Presteigne", "Motor Cycle News", "Motor Cycle News",
         "The exhibition at the Judge’s Lodging.", "Yr arddangosfa yn Llety’r Barnwr.", _EXH),
    _src("m16", "MCN, December 2016", "MCN, Rhagfyr 2016", "MCN’s WSBK rider of the year: 2nd Chaz Davies", "Motor Cycle News", "Motor Cycle News",
         "Seven wins in the last eight races.", "Saith buddugoliaeth yn yr wyth ras olaf.", _M16),
    _src("m21", "MCN, September 2021", "MCN, Medi 2021", "WSB Jerez: Chaz Davies to retire at the end of the 2021 season", "Motor Cycle News", "Motor Cycle News",
         "The announcement, the records, and what he said of Imola.", "Y cyhoeddiad, y recordiau, a’r hyn a ddywedodd am Imola.", _M21),
    _src("qat", "MCNews, October 2016", "MCNews, Hydref 2016", "Chaz Davies dominates Qatar WorldSBK but Jonathan Rea crowned King", "MCNews.com.au", "MCNews.com.au",
         "The last two wins of six in a row.", "Y ddwy fuddugoliaeth olaf o chwech yn olynol.", _QAT),
    _src("bei", "beIN Sports, April 2018", "beIN Sports, Ebrill 2018", "Seventh strike: Aragon master Davies wins again", "beIN Sports", "beIN Sports",
         "The last lap against Jonathan Rea.", "Y lap olaf yn erbyn Jonathan Rea.", _BEI),
    _src("dp", "Daily Post, December 2011", "Daily Post, Rhagfyr 2011", "Chaz Davies wins BBC Wales’ Sports Personality of the Year", "Daily Post, North Wales Live", "Daily Post, North Wales Live",
         "The public vote and the night at the Liberty Stadium.", "Pleidlais y cyhoedd a’r noson yn Stadiwm Liberty.", _DP),
    _src("br", "Brecon & Radnor Express, 14 December 2011", "Brecon & Radnor Express, 14 Rhagfyr 2011", "Champ Chaz on top of the world", "Brecon & Radnor Express", "Brecon & Radnor Express",
         "The local paper on his year.", "Y papur lleol ar ei flwyddyn.", _BR),
    _src("gp", "MotoGP.com, rider page", "MotoGP.com, tudalen y gyrrwr", "Chaz Davies", "MotoGP.com", "MotoGP.com",
         "His date and place of birth, and the return in 2024.", "Dyddiad a man ei eni, a’r dychwelyd yn 2024.", _GP),
    _src("kni", "Visit Knighton", "Visit Knighton", "Knighton, the town on the Dyke", "Knighton and District Tourism Group", "Grŵp Twristiaeth Tref-y-Clawdd a’r Cylch",
         "The town, its name and Offa’s Dyke.", "Y dref, ei henw a Chlawdd Offa.", _KNI),
])

TITLE = "Chaz Davies: The Knighton Boy Who Became World Champion"
TITLE_CY = "Chaz Davies: Bachgen Tref-y-Clawdd a ddaeth yn Bencampwr Byd"

_BOTH = [
 ("On the second of October 2011 a rider from mid Wales came sixth in a motorcycle race in the middle of France. It was the best sixth place of his life. When he crossed the line at Magny-Cours, Chaz Davies was the champion of the world.[[mag]]",
  "Ar yr ail o Hydref 2011 daeth gyrrwr o ganolbarth Cymru yn chweched mewn ras feiciau modur yng nghanol Ffrainc. Dyna’r chweched safle gorau a gafodd erioed. Pan groesodd y llinell ym Magny-Cours, roedd Chaz Davies yn bencampwr y byd.[[mag]]"),
 ("A week earlier, at Imola in Italy, he had been leading with five laps to go when the engine failed.[[spk,pro]] So this time he did just enough. Five years before that he had been at home in Wales, washing his push-bike, with no team and no races, and he had thought that it was all over.[[road,spk]]",
  "Wythnos ynghynt, yn Imola yn yr Eidal, roedd ar y blaen a phum lap i fynd pan fethodd yr injan.[[spk,pro]] Felly y tro hwn gwnaeth ddigon, a dim mwy. Bum mlynedd cyn hynny bu gartref yng Nghymru yn golchi ei feic gwthio, heb dîm a heb rasys, yn credu bod y cyfan ar ben.[[road,spk]]"),
 ("|| Born | Knighton, 10 February 1987", "|| Ganed | Tref-y-Clawdd, 10 Chwefror 1987"),
 ("|| Mini-bikes | British junior champion, 1996, 1997 and 1998", "|| Beiciau bach | Pencampwr iau Prydain, 1996, 1997 a 1998"),
 ("|| Grand Prix | 125cc and 250cc, 2002 to 2006; three MotoGP races, 2007", "|| Grand Prix | 125cc a 250cc, 2002 i 2006; tair ras MotoGP, 2007"),
 ("|| Daytona 200 | Winner, 2008", "|| Daytona 200 | Enillydd, 2008"),
 ("|| World Supersport | Champion, 2011", "|| Supersport y Byd | Pencampwr, 2011"),
 ("|| World Superbike | 2012 to 2021: 32 wins, second in the world three times", "|| Superbike y Byd | 2012 i 2021: 32 buddugoliaeth, ail yn y byd deirgwaith"),
 ("## The Town on the Dyke", "## Y Dref ar y Clawdd"),
 ("Knighton is a small market town on the very edge of Wales. Its Welsh name is Tref-y-Clawdd, the town on the Dyke, and it is the only town that stands on the line of Offa’s Dyke.[[kni]] Chaz Davies was born there on 10 February 1987.[[gp]]",
  "Tref farchnad fechan ar union ymyl Cymru yw Tref-y-Clawdd. Hi yw’r unig dref sy’n sefyll ar linell Clawdd Offa, a dyna a ddywed ei henw.[[kni]] Yno y ganed Chaz Davies ar 10 Chwefror 1987.[[gp]]"),
 ("!! chaz-knighton", "!! chaz-knighton"),
 ("When you live that close to the border, people ask. A reporter once put it to him straight: was he Welsh or British? ‘I was born in Knighton, Mid Wales, went to school and grew up in Wales,’ he said, ‘and even though where I live is close to the border with England, I do consider myself Welsh first.’[[qa14]]",
  "Wrth fyw mor agos at y ffin, bydd pobl yn holi. Gofynnodd gohebydd iddo unwaith yn blwmp ac yn blaen: ai Cymro ynteu Prydeiniwr oedd ef? Atebodd iddo gael ei eni yn Nhref-y-Clawdd, iddo fynd i’r ysgol a’i fagu yng Nghymru, ac er bod ei gartref yn agos at y ffin â Lloegr, mai Cymro oedd ef yn gyntaf.[[qa14]]"),
 ("He had learned Cymraeg at school. By then he had lost a good deal of it, he admitted, though a few phrases had stayed with him. ‘I’m proud to be Welsh,’ he said, ‘and it’s great to feel that there’s a whole country behind you when you’re on track.’[[qa14]]",
  "Roedd wedi dysgu Cymraeg yn yr ysgol. Roedd wedi colli llawer ohoni erbyn hynny, cyfaddefodd, er bod ambell ymadrodd wedi aros. Roedd yn falch o fod yn Gymro, meddai, a pheth gwych oedd teimlo bod gwlad gyfan y tu ôl iddo pan oedd ar y trac.[[qa14]]"),
 ("-> town-knighton.html | Knighton, the town on Offa’s Dyke", "-> town-knighton.html | Tref-y-Clawdd, y dref ar Glawdd Offa"),
 ("Racing was in the house already. His father had always wanted to be a top racer himself, and loved to go fast. There was a kart track at the family’s home. ‘I definitely got the buzz of racing through him,’ said Chaz, ‘but on the motivation side of things that’s all mine.’[[qa14]]",
  "Roedd rasio yn y tŷ yn barod. Bu ei dad â’i fryd erioed ar fod yn rasiwr o’r radd flaenaf, ac wrth ei fodd yn mynd yn gyflym. Roedd trac cartio yng nghartref y teulu. Drwy ei dad y cafodd y wefr, meddai Chaz, ond ef ei hun biau’r awydd i lwyddo.[[qa14]]"),
 ("## Special Leave", "## Caniatâd Arbennig"),
 ("He was seven and a half when he began on mini-bikes. The next year, 1996, he went in for the British championship in earnest, and he won the junior title three years running.[[qa03]]",
  "Saith a hanner oedd ef pan ddechreuodd ar feiciau bach. Y flwyddyn wedyn, 1996, aeth i mewn i bencampwriaeth Prydain o ddifrif, ac enillodd y teitl iau dair blynedd o’r bron.[[qa03]]"),
 ("In 1999 he wanted to race in the Aprilia Superteen championship, on a proper 125. The riders had to be between thirteen and twenty-one. He was twelve. So he was put on one of the bikes in front of a handful of experts, to show what he could do, and they gave him special leave to enter. By the end of the year he was the only rider who had finished in the points in every single race. He came sixth, and was named Superteen of the Year. In 2000 he came second, and set lap records at Oulton Park, Brands Hatch and Thruxton.[[qa03]]",
  "Yn 1999 roedd am rasio ym mhencampwriaeth Superteen Aprilia, ar feic 125 go iawn. Rhaid oedd i’r gyrwyr fod rhwng tair ar ddeg ac un ar hugain oed. Deuddeg oedd ef. Felly rhoddwyd ef ar un o’r beiciau o flaen dyrnaid o arbenigwyr, i ddangos beth a allai ei wneud, a chafodd ganiatâd arbennig i gystadlu. Erbyn diwedd y flwyddyn ef oedd yr unig yrrwr a orffennodd yn y pwyntiau ym mhob un ras. Daeth yn chweched, ac enwyd ef yn Superteen y Flwyddyn. Yn 2000 daeth yn ail, a gosododd record lap yn Oulton Park, Brands Hatch a Thruxton.[[qa03]]"),
 ("That autumn he went to a trial at Jerez in Spain. By his own account he was very slow there, and he did not even qualify for the race. He was bitterly disappointed. But Alberto Puig, who was choosing riders for a new team, said that he and the others had seen something in him that they liked. Chaz got the last place.[[qa14]] He was thirteen.[[road]]",
  "Yr hydref hwnnw aeth i dreial yn Jerez yn Sbaen. Araf iawn oedd ef yno, yn ôl ei air ei hun, ac ni chyrhaeddodd y ras hyd yn oed. Roedd yn siomedig dros ben. Ond roedd Alberto Puig yn dewis gyrwyr i dîm newydd, a dywedodd ei fod ef a’r lleill wedi gweld rhywbeth ynddo yr oeddent yn ei hoffi. Chaz a gafodd y lle olaf.[[qa14]] Tair ar ddeg oed oedd ef.[[road]]"),
 ("There were eight boys in the team. One was an Australian called Casey Stoner, who would be the champion of MotoGP. The two best riders were given the good engines, and the rest raced ordinary Hondas. So Chaz and his people carried their own gearbox out to Spain, from the bike that he rode in the British races, and fitted it there.[[road,day]]",
  "Roedd wyth o fechgyn yn y tîm. Awstraliad o’r enw Casey Stoner oedd un, a ddeuai’n bencampwr MotoGP. Y ddau yrrwr gorau a gâi’r peiriannau da, a Hondas cyffredin oedd gan y lleill. Felly byddai Chaz a’i bobl yn cario eu gerbocs eu hunain allan i Sbaen, o’r beic a yrrai yn rasys Prydain, ac yn ei osod yno.[[road,day]]"),
 ("In August 2001, at Thruxton, he won a race in the British championship. He was fourteen, and nobody so young had ever done it.[[qa03,exh]]",
  "Ym mis Awst 2001, yn Thruxton, enillodd ras ym mhencampwriaeth Prydain. Pedair ar ddeg oedd ef, ac ni wnaeth neb mor ifanc hynny erioed o’r blaen.[[qa03,exh]]"),
 ("## Used Tyres", "## Teiars Ail-law"),
 ("In 2002, at fifteen, he raced in the 125cc World Championship. He was the youngest rider who had ever done a full Grand Prix season.[[gla,m21]] It ought to have been a dream.[[road]]",
  "Yn 2002, yn bymtheg oed, rasiodd ym Mhencampwriaeth 125cc y Byd. Ef oedd yr ieuengaf erioed i yrru tymor Grand Prix cyfan.[[gla,m21]] Dylasai fod yn freuddwyd.[[road]]"),
 ("But the team had no money, and had been made to take him in place of a rider who would have paid. He was sent out to start races on tyres that had been used already.[[road]] At Brno the handlebar broke off at the end of the longest straight, and he had to lay the bike down in the gravel at 115 miles an hour. A helicopter took him to hospital.[[qa03]] He still finished eleventh at Estoril in Portugal, in the rain, and scored points in the World Championship.[[pro,qa03]]",
  "Ond nid oedd arian gan y tîm, a gorfodwyd ef i’w gymryd yn lle gyrrwr a fyddai wedi talu. Anfonid ef allan i gychwyn rasys ar deiars a ddefnyddiwyd yn barod.[[road]] Yn Brno torrodd y corn llywio i ffwrdd ym mhen draw’r darn syth hiraf, a bu’n rhaid iddo roi’r beic i lawr yn y graean ar 115 milltir yr awr. Hofrennydd a aeth ag ef i’r ysbyty.[[qa03]] Er hynny gorffennodd yn unfed ar ddeg yn Estoril ym Mhortiwgal, yn y glaw, a chael pwyntiau ym Mhencampwriaeth y Byd.[[pro,qa03]]"),
 ("There was a drawer at home with about three hundred letters in it. They were all from firms that he had asked for help, and they all said no.[[qa03]]",
  "Roedd drôr gartref a thua thri chant o lythyrau ynddi. Oddi wrth gwmnïau y gofynnodd iddynt am gymorth y daethant i gyd, a na oedd yr ateb ym mhob un.[[qa03]]"),
 ("A German team took him on in the 250s for three years. In South Africa in 2003 he became the youngest rider to score points in that class, and the next year he came fifth at Valencia.[[pro,m21]] In 2006 he joined a new team who promised him better machines. Their sponsor made one payment and no more. The bike was put together out of whatever was left over from the year before, and after a few races he had no ride at all.[[road,pro]]",
  "Cymerodd tîm o’r Almaen ef yn y dosbarth 250 am dair blynedd. Yn Ne Affrica yn 2003 ef oedd yr ieuengaf erioed i gael pwyntiau yn y dosbarth hwnnw, a’r flwyddyn wedyn daeth yn bumed yn Valencia.[[pro,m21]] Yn 2006 ymunodd â thîm newydd a addawodd beiriannau gwell iddo. Un taliad a wnaeth eu noddwr, a dim mwy. Rhoddwyd y beic at ei gilydd o ba beth bynnag a oedd dros ben ers y flwyddyn gynt, ac ar ôl ychydig rasys nid oedd ganddo feic i’w yrru o gwbl.[[road,pro]]"),
 ("## The Telephone Call", "## Yr Alwad Ffôn"),
 ("‘It was pretty much that my career was over,’ he said. ‘I was washing my push bike at home and I got a call from Jeremy McWilliams.’ McWilliams had raced Grands Prix himself. He knew an Irishman who ran a team in America, all off his own bat and for the love of it, and there was a spare bike for the last race of the season.[[road,qa14]]",
  "Roedd ei yrfa fwy neu lai ar ben, meddai. Golchi ei feic gwthio gartref yr oedd pan ffoniodd Jeremy McWilliams. Bu McWilliams yn rasio Grands Prix ei hun. Adwaenai Wyddel a redai dîm yn America, ar ei liwt ei hun ac o gariad at y peth, ac roedd ganddo feic dros ben ar gyfer ras olaf y tymor.[[road,qa14]]"),
 ("Chaz had to think about it. The tracks were said to be dangerous. But he had nothing else, so he went. He finished in the first five twice at Mid-Ohio, on a kind of bike that he had never ridden before, and it was the most enjoyable racing he had had for at least two years. The team kept him for the whole of 2007.[[road]]",
  "Bu’n rhaid i Chaz feddwl am y peth. Dywedid bod y traciau’n beryglus. Ond nid oedd ganddo ddim arall, felly aeth. Gorffennodd yn y pump cyntaf ddwywaith ym Mid-Ohio, ar fath o feic na yrrodd erioed o’r blaen, ac ni chawsai gymaint o fwynhad wrth rasio ers dwy flynedd o leiaf. Cadwodd y tîm ef drwy 2007 ar ei hyd.[[road]]"),
 ("That July MotoGP came to Laguna Seca in California. Alex Hofmann of the Ducati team was hurt in practice. Chaz was at the track already for his own race, and they asked him to get on the Ducati. It was the biggest motorcycle that he had ever sat on, and he had never done a lap of the place. He raced it.[[pro,road]] Ducati asked him back at the end of the year, and then offered him a steady job as their test rider.[[pro]]",
  "Y mis Gorffennaf hwnnw daeth MotoGP i Laguna Seca yng Nghaliffornia. Anafwyd Alex Hofmann o dîm Ducati wrth ymarfer. Roedd Chaz wrth y trac yn barod ar gyfer ei ras ei hun, a gofynnwyd iddo fynd ar y Ducati. Hwnnw oedd y beic modur mwyaf iddo eistedd arno erioed, ac nid oedd wedi gyrru’r un lap o’r lle. Fe’i rasiodd.[[pro,road]] Gofynnodd Ducati amdano eto ar ddiwedd y flwyddyn, ac yna cynnig gwaith sefydlog iddo yn yrrwr prawf.[[pro]]"),
 ("He said no. He wanted to race. ‘Turning down the Ducati test role was probably the hardest decision that I’ve ever had to make,’ he said.[[road]]",
  "Gwrthododd. Rasio yr oedd am ei wneud. Dyna, mae’n debyg, y penderfyniad anoddaf iddo orfod ei wneud erioed, meddai.[[road]]"),
 ("In March 2008 he rode a Kawasaki in the Daytona 200 in Florida, the great American race. Josh Hayes came home first, 32 seconds in front of him. Then the inspectors looked inside the winning engine, and Hayes was put out, because metal had been taken off the crankshaft. The race went to the rider from Knighton. He was twenty-one, and he was the first British winner that the Daytona 200 had ever had.[[day,pro]]",
  "Ym mis Mawrth 2008 gyrrodd Kawasaki yn y Daytona 200 yn Fflorida, y ras fawr Americanaidd. Josh Hayes a ddaeth adref gyntaf, 32 eiliad o’i flaen. Yna edrychodd yr archwilwyr y tu mewn i’r injan fuddugol, a diarddelwyd Hayes am fod metel wedi’i dynnu oddi ar y crancsiafft. I’r gyrrwr o Dref-y-Clawdd yr aeth y ras. Un ar hugain oed oedd ef, a’r enillydd cyntaf o wledydd Prydain a gafodd y Daytona 200 erioed.[[day,pro]]"),
 ("!! chaz-daytona", "!! chaz-daytona"),
 ("## The Year of the Dragon", "## Blwyddyn y Ddraig"),
 ("The way back to Europe opened at Imola in 2009. An Italian called Giuliano Rovelli had a team in the World Supersport Championship, and wanted a new rider for his Triumph. Chaz came fourth in his first race.[[spk,pro,qa14]] ‘It was a lifeline,’ he said, ‘and I worked hard to make the best of it.’[[qa14]] In 2010 he was on the podium four times.[[gla]]",
  "Yn Imola yn 2009 yr agorodd y ffordd yn ôl i Ewrop. Roedd gan Eidalwr o’r enw Giuliano Rovelli dîm ym Mhencampwriaeth Supersport y Byd, ac roedd arno eisiau gyrrwr newydd ar ei Triumph. Daeth Chaz yn bedwerydd yn ei ras gyntaf.[[spk,pro,qa14]] Rhaff achub oedd hi, meddai, a gweithiodd yn galed i wneud y gorau ohoni.[[qa14]] Yn 2010 bu ar y podiwm bedair gwaith.[[gla]]"),
 ("A month before the season of 2011, Triumph took its support away. The team had to find something else in a hurry, and what they found was a set of Yamahas that had not turned a wheel for more than a year.[[pro]] They were very quick. The first time that Chaz rode one, at Portimão, it reared up on its back wheel over a crest where his old bike never had, and he knew then that he had a chance.[[road]]",
  "Fis cyn tymor 2011 tynnodd Triumph ei gefnogaeth yn ôl. Bu’n rhaid i’r tîm gael hyd i rywbeth arall ar frys, a’r hyn a gawsant oedd set o Yamahas na throes olwyn ers mwy na blwyddyn.[[pro]] Rhai cyflym iawn oeddent. Y tro cyntaf i Chaz yrru un, yn Portimão, cododd ar ei olwyn ôl dros grib lle na wnaethai ei hen feic erioed, a gwyddai’r pryd hwnnw fod ganddo obaith.[[road]]"),
 ("He won at Assen. At Monza he was fastest in every practice, started first, set the fastest lap and won. He won at Aragon, at Silverstone and at the Nürburgring.[[pro]] Then the engine went at Imola with five laps left. ‘In Germany I felt like I had one hand on the championship,’ he said, ‘but I know, probably better than the most, it can change like that.’ And he snapped his fingers.[[spk]]",
  "Enillodd yn Assen. Ym Monza ef oedd y cyflymaf ym mhob ymarfer, cychwynnodd yn gyntaf, gosododd y lap cyflymaf ac enillodd. Enillodd yn Aragon, yn Silverstone ac ar y Nürburgring.[[pro]] Yna aeth yr injan yn Imola a phum lap ar ôl. Yn yr Almaen teimlai fod ganddo un llaw ar y bencampwriaeth, meddai, ond gwyddai, yn well na’r rhan fwyaf, y gall pethau newid fel yna. A chleciodd ei fysedd.[[spk]]"),
 ("The title came a week later at Magny-Cours, with one race still to go.[[mag,dra]] He went to Portugal and won that one as well. It made six wins in twelve races, and he was fifty points clear.[[pro,gla]] He was twenty-four, and the first Welshman to win a world title in the superbike classes.[[dp]] The championship’s own report called him the Welsh dragon.[[dra]]",
  "Wythnos wedyn ym Magny-Cours y daeth y teitl, gydag un ras yn weddill.[[mag,dra]] Aeth i Bortiwgal ac ennill honno hefyd. Dyna chwe buddugoliaeth mewn deuddeg ras, ac roedd hanner can pwynt ar y blaen.[[pro,gla]] Pedair ar hugain oed oedd ef, a’r Cymro cyntaf i ennill teitl byd yn y dosbarthiadau superbike.[[dp]] Y ddraig Gymreig oedd enw adroddiad y bencampwriaeth ei hun arno.[[dra]]"),
 ("That December the people of Wales voted him the BBC Cymru Wales Sports Personality of the Year. The award was announced at the Liberty Stadium in Swansea.[[dp]] The Brecon & Radnor Express said that he was used to going at breakneck speed, but that even he would admit it had been a whirlwind of a year.[[br]]",
  "Y mis Rhagfyr hwnnw pleidleisiodd pobl Cymru drosto yn Bersonoliaeth Chwaraeon y Flwyddyn BBC Cymru. Yn Stadiwm Liberty yn Abertawe y cyhoeddwyd y wobr.[[dp]] Roedd yn hen gyfarwydd â mynd ar wib wyllt, meddai’r Brecon & Radnor Express, ond byddai hyd yn oed ef yn cyfaddef iddi fod yn flwyddyn fel corwynt.[[br]]"),
 ("## Leathers in the Judge’s Lodging", "## Lledr yn Llety’r Barnwr"),
 ("His home town by then was Presteigne, a few miles down the border. In the summer of 2012 its museum, the Judge’s Lodging, put on an exhibition about him. It had his racing leathers in it, and photographs and artwork, and the trophies from the World Supersport and the Daytona 200, and it was free to go in.[[exh]]",
  "Llanandras oedd ei dref erbyn hynny, ychydig filltiroedd i lawr y ffin. Yn haf 2012 cynhaliodd amgueddfa’r dref, Llety’r Barnwr, arddangosfa amdano. Ynddi roedd ei ddillad lledr, a lluniau a gwaith celf, a thlysau Supersport y Byd a’r Daytona 200, ac ni chodid tâl am fynd i mewn.[[exh]]"),
 ("-> town-presteigne.html | Presteigne, and the Judge’s Lodging", "-> town-presteigne.html | Llanandras, a Llety’r Barnwr"),
 ("He was already in the bigger class. World Superbike is raced on machines built from the ones that people can buy, and it is the fastest championship of its kind.[[gla,ten]] He rode an Aprilia in 2012. After eight races he had six points. Then he was third at Aragon, and before the season was out he had won at the Nürburgring.[[gla]] In 2013 he rode for BMW. He won both races at Aragon and one more in Germany, and came fifth in the world.[[gla,kin,look]]",
  "Roedd eisoes yn y dosbarth mwy. Ar beiriannau wedi’u codi o’r rhai y gall pobl eu prynu y rasir Superbike y Byd, a hi yw’r bencampwriaeth gyflymaf o’i bath.[[gla,ten]] Aprilia a yrrodd yn 2012. Ar ôl wyth ras chwe phwynt oedd ganddo. Yna daeth yn drydydd yn Aragon, a chyn diwedd y tymor roedd wedi ennill ar y Nürburgring.[[gla]] Yn 2013 gyrrodd i BMW. Enillodd y ddwy ras yn Aragon ac un arall yn yr Almaen, a daeth yn bumed yn y byd.[[gla,kin,look]]"),
 ("On the podium they put up the Union Jack over his head. Some Welsh people told him that a Welsh flag would look better, and he went and asked for one. He was told that the one flag had to do for everybody. But there were more and more dragons in the crowd each year, and he was glad to see them. ‘It’s a great flag and really stands out,’ he said. ‘We’ve got the dragon on there and as flags go it’s a bit of a statement.’[[qa14]]",
  "Ar y podiwm Jac yr Undeb a godid uwch ei ben. Dywedodd rhai o’r Cymry wrtho y byddai baner Cymru’n edrych yn well, ac aeth yntau i ofyn am un. Yr ateb oedd bod yn rhaid i’r un faner wneud y tro i bawb. Ond roedd mwy a mwy o ddreigiau yn y dorf bob blwyddyn, ac roedd yn falch o’u gweld. Baner wych yw hi, meddai, ac mae’n tynnu’r llygad, a’r ddraig arni’n dweud ei dweud.[[qa14]]"),
 ("## The Red Bikes", "## Y Beiciau Coch"),
 ("In 2014 he went to Ducati, the firm that he had once said no to, and he stayed for seven years as a factory rider.[[gla]] The new bike, the Panigale, had never won a race. It took time. In April 2015, in the second race at Aragon, he led from the first corner to the last lap and won by three seconds. Ducati had gone 58 races without a win, and that was the end of it.[[ara]]",
  "Yn 2014 aeth at Ducati, y cwmni y dywedasai na wrtho unwaith, ac arhosodd saith mlynedd yn un o yrwyr y ffatri.[[gla]] Nid oedd y beic newydd, y Panigale, wedi ennill ras erioed. Cymerodd amser. Ym mis Ebrill 2015, yn yr ail ras yn Aragon, arweiniodd o’r gornel gyntaf hyd y lap olaf ac enillodd o dair eiliad. Bu Ducati 58 ras heb fuddugoliaeth, a dyna ddiwedd ar hynny.[[ara]]"),
 ("He won five times that year and came second in the world. In 2016 he won eleven, which was two more than the champion, Jonathan Rea.[[gla,m16]] He finished the season with six in a row, the last of them under the floodlights in Qatar. ‘I’ve kind of proved a point,’ he said. But he had failed to finish three races earlier on, and he came third.[[qat,m16,gla]]",
  "Enillodd bum gwaith y flwyddyn honno a dod yn ail yn y byd. Yn 2016 enillodd un ar ddeg, dwy’n fwy na’r pencampwr, Jonathan Rea.[[gla,m16]] Gorffennodd y tymor â chwech yn olynol, yr olaf ohonynt dan y llifoleuadau yn Qatar. Roedd wedi profi ei bwynt, meddai. Ond methasai â gorffen tair ras yn gynharach, a thrydydd oedd ef.[[qat,m16,gla]]"),
 ("Rea was from Northern Ireland and rode a Kawasaki. Again and again it was the two of them on the last lap.[[gla,bei]] In April 2018 at Aragon they came round it together. Rea ran wide, and Davies went through. It was his seventh win at that one circuit, and no one else had so many there.[[bei]] He was second in the world in 2017, and again in 2018.[[gla]]",
  "O Ogledd Iwerddon y dôi Rea, ac ar Kawasaki y rasiai. Dro ar ôl tro hwy ill dau fyddai wrthi ar y lap olaf.[[gla,bei]] Ym mis Ebrill 2018 yn Aragon daethant rownd gyda’i gilydd. Aeth Rea yn rhy lydan, ac aeth Davies drwodd. Dyna ei seithfed buddugoliaeth ar yr un trac hwnnw, ac nid oedd gan neb arall gynifer yno.[[bei]] Ail yn y byd oedd ef yn 2017, ac eto yn 2018.[[gla]]"),
 ("Best of all was to win at Imola. It is just down the road from Bologna, where the Ducatis are made, and the crowd would be there in force. He won both races there in 2016, and both again in 2017.[[gla,m21,ten]] ‘You’ve got to remember this,’ he used to tell himself, ‘because these are the days that are beyond sweet.’[[m21]] It was the place where his engine had failed him, and where he had been given his chance.[[spk]]",
  "Ennill yn Imola oedd y gorau oll. Ychydig i lawr y ffordd o Bologna, cartref Ducati, y mae, a byddai’r dorf yno yn ei llu. Enillodd y ddwy ras yno yn 2016, a’r ddwy eto yn 2017.[[gla,m21,ten]] Rhaid iti gofio hyn, dywedai wrtho’i hun, oherwydd dyma’r dyddiau sydd y tu hwnt i felys.[[m21]] Yno y methodd ei injan, ac yno y cawsai ei gyfle.[[spk]]"),
 ("In 2019 there was another new bike, and it did not suit him. It was July before he won a race. He led all the way at Laguna Seca, the same track where he had once climbed on a MotoGP bike without knowing the corners. ‘It was starting to get to the point of, hmm, can I still do this anymore?’ he said. ‘But we can.’[[lag,pro]]",
  "Yn 2019 roedd beic newydd arall, ac nid oedd yn gweddu iddo. Roedd hi’n fis Gorffennaf cyn iddo ennill ras. Bu ar y blaen o’r dechrau i’r diwedd yn Laguna Seca, ar yr union drac lle y dringasai unwaith ar feic MotoGP heb wybod y corneli. Roedd wedi dechrau gofyn iddo’i hun a allai ei wneud o hyd, meddai. Ond gallai.[[lag,pro]]"),
 ("## When You’re Done, You’re Done", "## Pan Ddaw’r Diwedd"),
 ("He won twice more in 2020 and was third in the world. In 2021, with a smaller Ducati team, he hurt his shoulder, and then broke two ribs at Barcelona. That September he went to Jerez, where he had once failed to qualify at thirteen, and said that it would be his last season.[[gla,m21,qa14]] ‘I’m a strong believer in when you’re done, you’re done,’ he said.[[m21]]",
  "Enillodd ddwywaith eto yn 2020 a bod yn drydydd yn y byd. Yn 2021, gyda thîm Ducati llai, anafodd ei ysgwydd, ac yna torri dwy asen yn Barcelona. Y mis Medi hwnnw aeth i Jerez, lle y methodd gyrraedd y ras yn dair ar ddeg oed, a dweud mai hwnnw fyddai ei dymor olaf.[[gla,m21,qa14]] Credai’n gryf, meddai, pan fydd rhywun wedi gorffen, ei fod wedi gorffen.[[m21]]"),
 ("He came back for the last two rounds. The very last was in Indonesia, and the last race was in the rain, and he told himself just to enjoy it.[[gla,far]] He had ridden 268 races in World Superbike. He had won 32 of them and been on the podium 99 times.[[far]] Only six riders had ever won more. For Ducati he had won 28, and only Carl Fogarty and Troy Bayliss stood above him.[[gla]]",
  "Daeth yn ôl ar gyfer y ddwy rownd olaf. Yn Indonesia yr oedd yr olaf un, ac yn y glaw yr oedd y ras olaf, a dywedodd wrtho’i hun am ei mwynhau, dyna i gyd.[[gla,far]] Roedd wedi gyrru 268 o rasys yn Superbike y Byd. Enillodd 32 ohonynt a bu ar y podiwm 99 o weithiau.[[far]] Chwe gyrrwr yn unig a enillodd fwy erioed. I Ducati enillodd 28, a dim ond Carl Fogarty a Troy Bayliss a safai uwch ei ben.[[gla]]"),
 ("In 2024 he put his leathers on again, at thirty-seven, for a season in MotoE, the world championship for electric motorcycles.[[gp]]",
  "Yn 2024 gwisgodd ei ledr eto, yn ddwy ar bymtheg ar hugain oed, am dymor ym MotoE, pencampwriaeth y byd i feiciau modur trydan.[[gp]]"),
 ("‘When I think about what makes me emotional,’ he said at the end, ‘is when I think back at the hard times.’ He named the years, 2002 and 2005.[[far]] Those were the years of the used tyres and the slow bikes, when a drawer at home was full of letters that said no.[[road,qa03]] ‘Those are the things that make me really emotional but also proud at the same time that we’ve managed to make a solid career in this sport.’[[far]] The boy from the town on the Dyke had needed special leave to start. He finished as the seventh most successful winner that World Superbike had known, and the first world champion that Wales had in his sport’s superbike classes.[[qa03,gla,dp]]",
  "Meddwl yn ôl am yr amseroedd caled a’i cyffyrddai, meddai ar y diwedd. Enwodd y blynyddoedd, 2002 a 2005.[[far]] Blynyddoedd y teiars ail-law a’r beiciau araf oedd y rheini, pan oedd drôr gartref yn llawn llythyrau’n dweud na.[[road,qa03]] Roedd yn falch hefyd, meddai, eu bod wedi llwyddo i wneud gyrfa gadarn yn y gamp.[[far]] Bu’n rhaid i’r bachgen o’r dref ar y Clawdd gael caniatâd arbennig i gychwyn. Gorffennodd yn seithfed ar restr enillwyr Superbike y Byd erioed, ac yn bencampwr byd cyntaf Cymru yn nosbarthiadau superbike ei gamp.[[qa03,gla,dp]]"),
]
P_EN = _own([a for a, _ in _BOTH])
P_CY = _own([b for _, b in _BOTH])

STORY = dict(id="chaz-davies-racer", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-parry-thomas-babs-pendine.html", "Parry Thomas and Babs at Pendine", "Parry Thomas a Babs ym Mhentywyn"),
         ("town-knighton.html", "Knighton", "Tref-y-Clawdd"), ("town-presteigne.html", "Presteigne", "Llanandras")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Chaz Davies was born in Knighton, on Offa’s Dyke, and was racing with special leave at twelve. At nineteen he thought that his career was over. At twenty-four he was champion of the world, and he went on to win 32 World Superbike races.",
  sumCy="Yn Nhref-y-Clawdd, ar Glawdd Offa, y ganed Chaz Davies, ac roedd yn rasio drwy ganiatâd arbennig yn ddeuddeg oed. Yn bedair ar bymtheg credai fod ei yrfa ar ben. Yn bedair ar hugain roedd yn bencampwr y byd, ac aeth ymlaen i ennill 32 o rasys Superbike y Byd.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"chaz-davies-racer": dict(cy_slug="chaz-davies-rasiwr", picture="c:Chaz Riding Daytona 2008.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Crash.net", "Chaz Davies Q&A", "16 January 2014",
       "Home, Wales and the flag, in his own words.", "Cartref, Cymru a’r faner, yn ei eiriau ei hun.", _QA14),
      (_O, "Crash.net", "Chaz Davies: The long road to success", "2 August 2014",
       "From Spain to America and back.", "O Sbaen i America ac yn ôl.", _ROAD),
      (_O, "Crash.net", "Q&A: Chaz Davies", "18 March 2003",
       "The schoolboy racer.", "Y rasiwr o fachgen ysgol.", _QA03),
      (_O, "WorldSBK", "Davies retires from WorldSBK: a glance back at a glittering career", "WorldSBK.com, 2021",
       "His ten seasons and his figures.", "Ei ddeg tymor a’i ffigurau.", _GLA),
      (_O, "Motor Cycle News", "Chaz Davies to retire at the end of the 2021 season", "24 September 2021",
       "The records, and the days at Imola.", "Y recordiau, a’r dyddiau yn Imola.", _M21),
      (_O, "Daily Post", "Chaz Davies wins BBC Wales’ Sports Personality of the Year", "North Wales Live, December 2011",
       "The vote of the people of Wales.", "Pleidlais pobl Cymru.", _DP),
    ])}
