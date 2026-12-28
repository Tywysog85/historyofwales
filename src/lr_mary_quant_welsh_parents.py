"""Mary Quant, daughter of Kidwelly and Merthyr: a long read (story-mary-quant-welsh-parents.html, /en/long-reads/mary-quant-welsh-parents,
/cy/erthyglau/mary-quant-rhieni-o-gymru). For 11 February (born 11 February 1930, Blackheath, London; died 13 April 2023).

Read for this page (no Wikipedia): the transcript of the film Quant (2021) at PBS, with her own voice on Pembrokeshire; The Independent's life of her
(Linda Watson, on Yahoo News, 13 April 2023), the only open source found for her parents' towns; Goldsmiths' history blog and its honorands page, which
quote both her autobiographies; Women in World History and the Encyclopedia of World Biography (both quoting Quant by Quant, 1966); obituaries in
the Guardian, Irish Times, New York Times (NZ Herald), BBC, LBC and The Week; the V&A, two articles; Yahoo News on the plaque, 2019.
Refused, and left alone: ITV Wales, SCMP, the Industry.Fashion, IMDb, IWM. ODNB has no open entry. The autobiographies themselves were not read.
Sources differ:
- Year of birth: 1930 in the Guardian, New York Times, BBC, V&A, Goldsmiths, LBC; 1934 in The Independent's piece and two encyclopedias. 1930 here.
  Because of that, the ages the 1934 books give her (sixteen at Goldsmiths) are left out.
- Her parents' university: Cardiff, with firsts (Independent, GoodTo); the BBC obituary says Cambridge, and calls her mother Mary. Cardiff and Mildred here.
- The diploma: she says herself that she failed it; the V&A says that she graduated in 1953. Her own word here.
- A note at the National Library of Wales, quoted by Goldsmiths, says 'Born in Wales': she was not, and the page says so plainly.
- The second Bazaar: 1957 on the King's Road (V&A), Knightsbridge 1957 (Women in World History) or 1963 (Independent): no date or place given.
Left out as private or coarse: her husband's drinking and affairs, and what he told the press about her.
"""
from lrkit import CC0, PD, SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-mq-")
_PBS = "https://www.pbs.org/video/quant-ciafcf/"
_IND = "https://sg.news.yahoo.com/mary-quant-mother-mini-skirt-125519644.html"
_GOL = "https://sites.gold.ac.uk/goldsmithshistory/?p=3798"
_HON = "https://www.gold.ac.uk/honorands/mary-quant/"
_WWH = "https://www.encyclopedia.com/women/encyclopedias-almanacs-transcripts-and-maps/quant-mary-1934"
_EWB = "https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/mary-quant"
_GUA = "https://www.theguardian.com/fashion/2023/apr/13/dame-mary-quant-obituary"
_NYT = "https://www.nzherald.co.nz/viva/fashion/mary-quant-british-fashion-revolutionary-dies-at-93/7EUBVSTAYFCEDNGCOU27JFLAKU"
_BBC = "https://www.bbc.co.uk/news/entertainment-arts-18151227"
_BB2 = "https://www.bbc.co.uk/news/entertainment-arts-65265531"
_LBC = "https://www.lbc.co.uk/article/fashion-designer-miniskirt-dame-mary-quant-DWzWhf_2/"
_WEE = "https://theweek.com/news/people/960549/mary-quant-obituary-pioneering-designer-who-created-the-1960s-look"
_VAM = "https://www.vam.ac.uk/articles/introducing-mary-quant"
_MIN = "https://www.vam.ac.uk/articles/the-miniskirt-myth"
_PLA = "https://uk.news.yahoo.com/mary-quant-plaque-unveiled-her-151836945.html"

FIGS = {
    "mq-quant": fig("Mary Quant (1966).jpg", "Jack de Nijs for Anefo", CC0,
        "Mary Quant arriving at Schiphol airport, Amsterdam, on 16 December 1966",
        "Mary Quant yn cyrraedd maes awyr Schiphol, Amsterdam, ar 16 Rhagfyr 1966", 801, 1068),
    "mq-kidwelly": fig("Approach to Kidwelly Castle - geograph.org.uk - 1155131.jpg", "Rose and Trev Clough", SA2,
        "The approach to the castle at Kidwelly, the town where Mary Quant’s mother was born",
        "Y ffordd at y castell yng Nghydweli, y dref lle ganed mam Mary Quant", 640, 480),
    "mq-pembs": fig("Evacuees From London in Pembrokeshire, Wales, 1940 D976.jpg", "Ministry of Information", PD,
        "Evacuees from London in Pembrokeshire, 1940. Mary Quant and her brother came to the county in the war too",
        "Faciwîs o Lundain yn Sir Benfro, 1940. Daeth Mary Quant a’i brawd i’r sir yn ystod y rhyfel hefyd", 800, 584),
    "mq-plaque": fig("Dame Mary Quant fashion designer plaque - 138a King's Road Chelsea London SW3 4XB.jpg", "Spudgun67", CC0,
        "The plaque at 138a King’s Road, Chelsea, with her daisy on it",
        "Y plac yn 138a King’s Road, Chelsea, a’i llygad y dydd arno", 500, 667),
}

CITES = dict([
    _src("pbs", "Quant, the film, 2021", "Quant, y ffilm, 2021", "Quant (documentary), full transcript", "Sadie Frost (director); transcript at PBS", "Sadie Frost (cyfarwyddwr); trawsgrifiad gan PBS",
         "Mary Quant’s own voice on Pembrokeshire, her clothes and the King’s Road.", "Llais Mary Quant ei hun ar Sir Benfro, ei dillad a’r King’s Road.", _PBS),
    _src("ind", "The Independent, 13 April 2023", "The Independent, 13 Ebrill 2023", "Mary Quant: Mother of the miniskirt", "Linda Watson, The Independent (on Yahoo News)", "Linda Watson, The Independent (ar Yahoo News)",
         "Her mother of Kidwelly, her father of Merthyr, and their degrees at Cardiff.", "Ei mam o Gydweli, ei thad o Ferthyr, a’u graddau yng Nghaerdydd.", _IND),
    _src("gol", "Goldsmiths, history blog, 2023", "Goldsmiths, blog hanes, 2023", "Mary Quant: the entrepreneurial fashion legend whose genius was inspired by her time at Goldsmiths", "Goldsmiths History Project, University of London", "Prosiect Hanes Goldsmiths, Prifysgol Llundain",
         "Long passages from both her autobiographies, and her speech of 1993.", "Darnau hir o’i dau hunangofiant, a’i haraith yn 1993.", _GOL),
    _src("hon", "Goldsmiths, honorands", "Goldsmiths, cymrodyr er anrhydedd", "Mary Quant, Honorary Fellow", "Goldsmiths, University of London", "Goldsmiths, Prifysgol Llundain",
         "Her own memories of the college, tights and PVC.", "Ei hatgofion ei hun am y coleg, teits a PVC.", _HON),
    _src("wwh", "Women in World History", "Women in World History", "Quant, Mary", "Bonnie Hurren, Women in World History: A Biographical Encyclopedia", "Bonnie Hurren, Women in World History: A Biographical Encyclopedia",
         "The Pembrokeshire boats, the gingham dresses, and Auntie Frances.", "Cychod Sir Benfro, y ffrogiau gingham, a Modryb Frances.", _WWH),
    _src("ewb", "Encyclopedia of World Biography", "Encyclopedia of World Biography", "Mary Quant", "Encyclopedia of World Biography, at Encyclopedia.com", "Encyclopedia of World Biography, ar Encyclopedia.com",
         "Quotes Quant by Quant (1966) on the war, her parents and the shop.", "Yn dyfynnu Quant by Quant (1966) ar y rhyfel, ei rhieni a’r siop.", _EWB),
    _src("gua", "The Guardian, 13 April 2023", "The Guardian, 13 Ebrill 2023", "Dame Mary Quant obituary", "Veronica Horwell, The Guardian", "Veronica Horwell, The Guardian",
         "Her dates, the shop, the paints and the honours.", "Ei dyddiadau, y siop, y paent a’r anrhydeddau.", _GUA),
    _src("nyt", "The New York Times, April 2023", "The New York Times, Ebrill 2023", "Mary Quant, British Fashion Revolutionary, Dies at 93", "The New York Times, in the New Zealand Herald", "The New York Times, yn y New Zealand Herald",
         "The Welsh teachers from mining families, and the crowds in America.", "Yr athrawon o Gymru o deuluoedd glofaol, a’r torfeydd yn America.", _NYT),
    _src("bbc", "BBC News, obituary", "BBC News, ysgrif goffa", "Dame Mary Quant: The 60s high street fashion trailblazer", "BBC News", "BBC News",
         "Mining families of south Wales, scholarships, and thirteen schools.", "Teuluoedd glofaol y de, ysgoloriaethau, a thair ysgol ar ddeg.", _BBC),
    _src("bb2", "BBC News, 13 April 2023", "BBC News, 13 Ebrill 2023", "Dame Mary Quant: Fashion designer dies aged 93", "BBC News", "BBC News",
         "The umbrellas on the window, and the tributes.", "Yr ymbarelau ar y ffenestr, a’r teyrngedau.", _BB2),
    _src("lbc", "LBC, 13 April 2023", "LBC, 13 Ebrill 2023", "Fashion designer and champion of the miniskirt Dame Mary Quant dies aged 93", "LBC", "LBC",
         "The family’s statement and the honours.", "Datganiad y teulu a’r anrhydeddau.", _LBC),
    _src("wee", "The Week, 2023", "The Week, 2023", "Mary Quant obituary: pioneering designer who created the 1960s look", "The Week", "The Week",
         "The Cavaliers, the Mini and the customers.", "Y Cafaliriaid, y Mini a’r cwsmeriaid.", _WEE),
    _src("vam", "Victoria and Albert Museum", "Amgueddfa Victoria ac Albert", "Introducing Mary Quant", "Victoria and Albert Museum", "Amgueddfa Victoria ac Albert",
         "The daughter of two Welsh schoolteachers, and how Bazaar worked.", "Merch dau athro ysgol o Gymru, a sut y gweithiai Bazaar.", _VAM),
    _src("min", "Victoria and Albert Museum, the miniskirt", "Amgueddfa Victoria ac Albert, y sgert fini", "The miniskirt myth", "Victoria and Albert Museum", "Amgueddfa Victoria ac Albert",
         "How skirts grew short, year by year.", "Sut yr aeth sgertiau’n fyr, fesul blwyddyn.", _MIN),
    _src("pla", "Yahoo News, September 2019", "Yahoo News, Medi 2019", "Mary Quant plaque unveiled on site of her original boutique", "Yahoo News UK", "Yahoo News UK",
         "The words on the plaque.", "Y geiriau ar y plac.", _PLA),
])

TITLE = "Mary Quant: The Welsh Family Behind the Miniskirt"
TITLE_CY = "Mary Quant: y Teulu o Gymru y tu ôl i’r Sgert Fini"

_BOTH = [
 ("In the war there were two children in Pembrokeshire who would take the morning off from school, and sometimes the whole of the summer. The boy ran wild on the cliffs and studied the birds. The girl went with him, climbed trees and stole apples, and altered her school uniform to make the skirt shorter.[[pbs,wwh]]",
  "Yn ystod y rhyfel roedd dau o blant yn Sir Benfro a gymerai’r bore i ffwrdd o’r ysgol, ac weithiau’r haf ar ei hyd. Rhedai’r bachgen yn wyllt ar y clogwyni ac astudiai’r adar. Âi’r ferch gydag ef, yn dringo coed ac yn dwyn afalau, a byddai’n newid ei gwisg ysgol i wneud y sgert yn fyrrach.[[pbs,wwh]]"),
 ("She was Mary Quant. Twenty years later the short skirt was known all over the world, and so was her name. ‘You were brought up in Wales, in Pembrokeshire,’ an interviewer said to her. ‘What sort of childhood did you have?’ ‘Oh blissful,’ said Mary Quant, ‘because I loved Pembrokeshire.’[[pbs]]",
  "Mary Quant oedd hi. Ugain mlynedd wedyn roedd y sgert fer yn hysbys drwy’r byd, a’i henw hithau gyda hi. Holodd cyfwelydd hi am ei magwraeth yng Nghymru, yn Sir Benfro. Sut blentyndod a gafodd? Un dedwydd dros ben, meddai Mary Quant, am ei bod wrth ei bodd â Sir Benfro.[[pbs]]"),
 ("|| Born | Blackheath, London, 11 February 1930", "|| Ganed | Blackheath, Llundain, 11 Chwefror 1930"),
 ("|| Mother | Mildred Jones, born in Kidwelly", "|| Mam | Mildred Jones, a aned yng Nghydweli"),
 ("|| Father | Jack Quant, born in Merthyr", "|| Tad | Jack Quant, a aned ym Merthyr"),
 ("|| Shop | Bazaar, King’s Road, Chelsea, 1955", "|| Siop | Bazaar, King’s Road, Chelsea, 1955"),
 ("|| Honours | OBE 1966, Dame 2015, Companion of Honour 2023", "|| Anrhydeddau | OBE 1966, y Fonesig 2015, Cydymaith Anrhydedd 2023"),
 ("|| Died | Surrey, 13 April 2023, aged 93", "|| Bu farw | Surrey, 13 Ebrill 2023, yn 93 oed"),
 ("## Kidwelly and Merthyr", "## Cydweli a Merthyr"),
 ("Her mother was Mildred Jones, and she was born in Kidwelly, the castle town on the Carmarthenshire coast. Her father was John Quant, called Jack, and he was born in Merthyr.[[ind,nyt]] Both of them came from mining families.[[nyt,bbc]]",
  "Mildred Jones oedd ei mam, ac yng Nghydweli y ganed hi, tref y castell ar arfordir Sir Gaerfyrddin. John Quant oedd ei thad, Jack ar lafar, ac ym Merthyr y ganed ef.[[ind,nyt]] O deuluoedd glofaol y dôi’r ddau.[[nyt,bbc]]"),
 ("!! mq-kidwelly", "!! mq-kidwelly"),
 ("They got out by way of books. Each won a scholarship to the grammar school.[[bbc]] Each went on to the university in Cardiff, and each came away with a first.[[ind,gol]] Then they went to London to teach, and settled at Blackheath in the south-east of the city.[[bbc,vam]]",
  "Drwy lyfrau y daethant oddi yno. Enillodd y ddau ysgoloriaeth i’r ysgol ramadeg.[[bbc]] Aeth y ddau ymlaen i’r brifysgol yng Nghaerdydd, a daeth y ddau oddi yno â gradd dosbarth cyntaf.[[ind,gol]] Yna aethant i Lundain i ddysgu plant, ac ymgartrefu yn Blackheath, yn ne-ddwyrain y ddinas.[[bbc,vam]]"),
 ("-> town-kidwelly.html | Kidwelly, the castle town", "-> town-kidwelly.html | Cydweli, tref y castell"),
 ("-> town-merthyr-tydfil.html | Merthyr Tydfil, the iron town", "-> town-merthyr-tydfil.html | Merthyr Tudful, tref yr haearn"),
 ("Barbara Mary Quant was born there on 11 February 1930. She had one brother, Tony.[[nyt,gua]] So she was a Londoner by birth and Welsh on both sides of the family.[[ind]]",
  "Yno y ganed Barbara Mary Quant ar 11 Chwefror 1930. Roedd ganddi un brawd, Tony.[[nyt,gua]] Un o Lundain oedd hi o ran ei geni, felly, a Chymraes o ran ei thad a’i mam.[[ind]]"),
 ("It was a house where people worked. ‘It was made absolutely clear to both of us from the start that we would have to earn our own livings,’ she wrote. Her parents did not treat the girl any differently. ‘My parents never even considered the possibility that marriage might be a way out for girls. I was made terribly aware that it was entirely my own responsibility to make a success of my life.’[[ewb]]",
  "Tŷ lle y gweithiai pobl oedd hwnnw. Dywedwyd yn gwbl glir wrth y ddau o’r cychwyn, ysgrifennodd, y byddai’n rhaid iddynt ennill eu bywoliaeth. Ni châi’r ferch ei thrin yn wahanol. Ni feddyliodd ei rhieni erioed y gallai priodas fod yn ffordd allan i ferched. Gwnaed iddi ddeall mai ei chyfrifoldeb hi, a neb arall, oedd llwyddo yn ei bywyd.[[ewb]]"),
 ("She took that in. She also took in what the little girls were wearing. When she was about six she had measles, and she sat up in bed one night and cut up the bedspread with a pair of nail scissors, because she could see that the wild colour of it ‘would make a super dress’.[[ewb]] Her first real success with a needle was a pillowcase. She embroidered it for her mother at Christmas.[[ind]]",
  "Dysgodd y wers honno. Sylwodd hefyd ar yr hyn a wisgai’r merched bach. A hithau tua chwech oed cafodd y frech goch, ac un noson cododd ar ei heistedd yn y gwely a thorri’r cwrlid â siswrn ewinedd, am y gwelai y gwnâi ei liw llachar ffrog ardderchog.[[ewb]] Cas gobennydd oedd ei llwyddiant cyntaf go iawn â nodwydd. Brodiodd ef i’w mam at y Nadolig.[[ind]]"),
 ("There was one girl whom she never forgot. The girl did tap dancing. She had a skinny black sweater, a short black pleated skirt, long black tights, white ankle socks and black patent shoes with a strap. ‘How I envied her!’ said Mary.[[ewb]] It was a look that she would sell all over the world.",
  "Roedd un ferch nas anghofiodd fyth. Dawnsio tap a wnâi honno. Roedd ganddi siwmper ddu dynn, sgert ddu fer â phletiau, teits hir du, sanau gwyn at y fferau ac esgidiau du gloyw â strap. Eiddigeddai Mary wrthi.[[ewb]] Byddai’n gwerthu’r wisg honno ledled y byd ryw ddydd."),
 ("## Thirteen Schools", "## Tair Ysgol ar Ddeg"),
 ("Then the war came. ‘Almost my first clear memory is the day we were evacuated from Blackheath to a village in Kent,’ she wrote. The village lay under the path of the German bombers. The children had no idea of what it meant, and thought it ‘tremendous fun’. They went through the wrecks of crashed aeroplanes and carried off all that they could.[[ewb]]",
  "Yna daeth y rhyfel. Bron nad ei hatgof clir cyntaf, ysgrifennodd, oedd y diwrnod y symudwyd hwy o Blackheath i bentref yng Nghaint. Gorweddai’r pentref dan lwybr awyrennau bomio’r Almaen. Nid oedd gan y plant syniad beth oedd ystyr hynny, a hwyl fawr oedd y cyfan iddynt. Aent drwy weddillion awyrennau a gwympodd a chario ymaith bopeth a allent.[[ewb]]"),
 ("Jack and Mildred were moved from school to school as teachers, and the children moved with them. Mary went to thirteen schools.[[wwh,bbc]] One was a boarding school near Tunbridge Wells, and she hated it. ‘Very proper, very correct, absolutely heartless’, she called it.[[ewb]] In an examination there she was asked to choose between the Roundheads and the Cavaliers. ‘I came down strongly on the side of the Cavaliers,’ she said, ‘as they were more chic.’[[wee,ind]]",
  "Symudid Jack a Mildred o ysgol i ysgol i ddysgu, a’r plant gyda hwy. Bu Mary mewn tair ysgol ar ddeg.[[wwh,bbc]] Ysgol breswyl ger Tunbridge Wells oedd un, ac roedd yn gas ganddi’r lle. Ysgol weddus iawn, gywir iawn a chwbl ddigalon, meddai.[[ewb]] Mewn arholiad yno gofynnwyd iddi ddewis rhwng y Pengrynion a’r Cafaliriaid. Dewisodd y Cafaliriaid yn bendant, meddai, am eu bod yn fwy chic.[[wee,ind]]"),
 ("## Pembrokeshire", "## Sir Benfro"),
 ("After that her father was given a post in west Wales, and the family could be together again.[[wwh]] They lived close to a beach in Pembrokeshire. Mary had come with two or three blue and white gingham dresses, the uniform of the school that she had hated. She took them to pieces, stitch by stitch, and made them up again as short flared skirts. She wore them with long white socks, and told everybody that it was what they wore at her last school.[[wwh]]",
  "Wedi hynny cafodd ei thad swydd yng ngorllewin Cymru, a châi’r teulu fod gyda’i gilydd eto.[[wwh]] Yn ymyl traeth yn Sir Benfro yr oeddent yn byw. Daethai Mary â dwy neu dair o ffrogiau gingham glas a gwyn gyda hi, gwisg yr ysgol yr oedd yn gas ganddi. Datododd hwy, bwyth wrth bwyth, a’u gwneud o’r newydd yn sgertiau byr llydan. Gwisgai hwy â sanau hir gwyn, a dweud wrth bawb mai dyna a wisgid yn ei hysgol ddiwethaf.[[wwh]]"),
 ("!! mq-pembs", "!! mq-pembs"),
 ("‘My brother more or less ran wild, you know, with the cliffs and studying of birds and scrambling,’ she said. The interviewer said that this did not sound like the daughter of Welsh Baptist schoolteachers. ‘Well, a war was on,’ said Mary. They were being ‘shunted from one school to another’, and they managed to escape for whole summers on end.[[pbs]]",
  "Rhedai ei brawd yn wyllt fwy neu lai, meddai, ar y clogwyni, yn astudio adar ac yn dringo. Nid oedd hynny’n swnio fel merch i athrawon ysgol o Fedyddwyr o Gymru, meddai’r cyfwelydd. Wel, roedd rhyfel ymlaen, meddai Mary. Caent eu gwthio o’r naill ysgol i’r llall, a llwyddent i ddianc am hafau cyfan.[[pbs]]"),
 ("They were their parents’ children all the same, for they found work. People with money used to come down to that coast with small boats, and a good many of them could not sail. The Quant children learned the rudiments from the local seamen. Their Welsh school friends knew every cove and rock for miles. So Mary and Tony set up in business. They had a scale of charges. They gave advice on finding a way through those waters and lessons in sailing, and before long they were taking visitors round the coast in a diesel boat of their own. At the end of the season they hosed the boats down and sent them home to their owners by train.[[wwh]]",
  "Plant eu rhieni oeddent er hynny, oherwydd cawsant waith. Dôi pobl ag arian i lawr i’r arfordir hwnnw â chychod bach, ac ni allai llawer ohonynt hwylio. Dysgodd plant Quant yr elfennau gan forwyr y fro. Adwaenai eu ffrindiau ysgol o Gymry bob cilfach a chraig am filltiroedd. Felly aeth Mary a Tony i fusnes. Roedd ganddynt restr brisiau. Rhoddent gyngor ar lywio drwy’r dyfroedd hynny a gwersi hwylio, a chyn hir roeddent yn mynd ag ymwelwyr o amgylch yr arfordir mewn cwch disel o’u heiddo eu hunain. Ar ddiwedd y tymor golchent y cychod a’u hanfon adref at eu perchnogion ar y trên.[[wwh]]"),
 ("When the weather was too bad for boats she stayed in and sewed. ‘I think I always knew that what I wanted to do most of all was to make clothes,’ she wrote, ‘clothes that would be fun to wear.’[[ewb]]",
  "Pan fyddai’r tywydd yn rhy ddrwg i gychod arhosai yn y tŷ i wnïo. Gwyddai erioed, ysgrifennodd, mai gwneud dillad yr oedd am ei wneud yn fwy na dim, dillad y byddai’n hwyl eu gwisgo.[[ewb]]"),
 ("-> event-the-evacuees-arrive.html | The evacuees arrive in Wales", "-> event-the-evacuees-arrive.html | Y faciwîs yn cyrraedd Cymru"),
 ("## No Future in Fashion", "## Dim Dyfodol mewn Ffasiwn"),
 ("The family went back to Blackheath, and Mary to the high school there.[[wwh,gua]] Her father’s sister, Auntie Frances, came to live with them. Aunt and niece shared a bedroom and talked far into the night. Frances was a spiritualist and a medium. She told Mary that she would design clothes, and travel the world, and end up very rich.[[wwh]]",
  "Aeth y teulu’n ôl i Blackheath, a Mary i’r ysgol uwchradd yno.[[wwh,gua]] Daeth chwaer ei thad, Modryb Frances, i fyw atynt. Rhannai’r fodryb a’r nith ystafell wely a siarad ymhell i’r nos. Ysbrydegydd a chyfryngydd oedd Frances. Dywedodd wrth Mary y byddai’n cynllunio dillad, yn teithio’r byd ac yn gyfoethog iawn yn y diwedd.[[wwh]]"),
 ("Her mother and father wanted her to teach. They had climbed a long way by examinations and a safe profession, and she was asking to go and make frocks. ‘There is no future in fashion, they said, and from their perspective they were probably right,’ she wrote.[[gol]] She won a scholarship to Goldsmiths’ College to study art. They let her take it on one condition, that she worked for the Art Teacher’s Diploma.[[ewb,nyt]]",
  "Am iddi fod yn athrawes yr oedd ei mam a’i thad. Roeddent hwy wedi dringo ymhell drwy arholiadau a galwedigaeth ddiogel, a dyma hithau’n gofyn am gael mynd i wneud ffrogiau. Nid oes dyfodol mewn ffasiwn, meddent, ac o’u safbwynt hwy roeddent yn iawn, mae’n debyg, ysgrifennodd.[[gol]] Enillodd ysgoloriaeth i astudio celf yng Ngholeg Goldsmiths. Caniatasant iddi ei derbyn ar un amod, ei bod yn gweithio at Ddiploma’r Athro Celf.[[ewb,nyt]]"),
 ("She was always glad of it afterwards. A fashion school would have taken her to Paris and taught her to copy.[[gol]] At Goldsmiths nobody told her anything. ‘You grabbed a table for yourself and put your things there and just got on with your work,’ she said.[[hon]] She helped to stitch a great hanging for the Festival of Britain.[[gol]]",
  "Bu’n falch o hynny byth wedyn. Byddai ysgol ffasiwn wedi mynd â hi i Baris a’i dysgu i gopïo.[[gol]] Yn Goldsmiths ni ddywedai neb ddim wrthi. Bachu bwrdd, rhoi eich pethau arno a bwrw ymlaen â’r gwaith oedd hi yno, meddai.[[hon]] Helpodd i bwytho croglen fawr ar gyfer Gŵyl Prydain.[[gol]]"),
 ("And there was a tall young man called Alexander Plunket Greene, who had long hair and wore his mother’s gold silk pyjamas as a shirt. He came to college late in the afternoon, when he came at all. She had never met anybody who gave his life to pleasure. ‘At first it was a shock even to me,’ she wrote. ‘To my parents, such a thing was incomprehensible.’[[gol,ewb]]",
  "Ac roedd yno ddyn ifanc tal o’r enw Alexander Plunket Greene, a chanddo wallt hir, a wisgai byjamas sidan aur ei fam yn grys. Yn hwyr y prynhawn y dôi i’r coleg, pan ddôi o gwbl. Nid oedd hi erioed wedi cwrdd â neb a roddai ei fywyd i bleser. Bu’n sioc iddi hithau ar y dechrau, ysgrifennodd, ac i’w rhieni roedd y fath beth y tu hwnt i bob deall.[[gol,ewb]]"),
 ("In one of the voices in the film about her life, she was ‘a nice Welsh country girl really. Come up to London and she meets Alexander.’[[pbs]] They married in 1957.[[gua,nyt]]",
  "Merch neis o gefn gwlad Cymru oedd hi yn y bôn, medd un o’r lleisiau yn y ffilm am ei bywyd, wedi dod i fyny i Lundain a chwrdd ag Alexander.[[pbs]] Priodasant yn 1957.[[gua,nyt]]"),
 ("She failed the diploma. There were rows at home that never ended. But she was determined not to be a teacher, and she found a job with a milliner in Brook Street at £2 10s a week.[[gol]] It took days to make one hat for one woman to wear to Ascot, and then it would rain. That was no way to clothe people, she thought. It ought to be done by machine, for everybody.[[pbs,ind]]",
  "Methodd y diploma. Roedd ffraeo diddiwedd gartref. Ond roedd yn benderfynol na fyddai’n athrawes, a chafodd waith gyda gwneuthurwr hetiau yn Brook Street am £2 10s yr wythnos.[[gol]] Cymerai ddyddiau i wneud un het i un fenyw ei gwisgo i Ascot, ac yna byddai’n bwrw glaw. Nid fel yna yr oedd dilladu pobl, ym marn Mary. Â pheiriant y dylid ei wneud, i bawb.[[pbs,ind]]"),
 ("## The Shop on the King’s Road", "## Y Siop ar y King’s Road"),
 ("When Alexander was twenty-one he came into £5,000. A friend of theirs, Archie McNair, who had been a solicitor and kept a coffee bar, put in as much again. They bought a house on the King’s Road in Chelsea for £8,000. In 1955 they opened a restaurant in the basement, and on the ground floor a shop called Bazaar, with Mary to run it.[[nyt,ind,gua]]",
  "Pan oedd Alexander yn un ar hugain daeth £5,000 i’w ran. Rhoes cyfaill iddynt, Archie McNair, a fu’n gyfreithiwr ac a gadwai far coffi, gymaint eto. Prynasant dŷ ar y King’s Road yn Chelsea am £8,000. Yn 1955 agorasant fwyty yn yr islawr, ac ar y llawr gwaelod siop o’r enw Bazaar, a Mary’n ei rhedeg.[[nyt,ind,gua]]"),
 ("On the first day there was a queue. ‘Nobody said you can’t do it,’ she said. ‘We just did it.’[[pbs]] The makers would not sell her what she wanted, so she made it herself. She bought her cloth over the counter at Harrods because she did not know that there was any other way. She sat up at night in her bed-sitting room with a sewing machine and the paper patterns, and her Siamese cats ate the patterns. What was sold in the day paid for the cloth for the next.[[wwh,nyt,vam]]",
  "Ar y diwrnod cyntaf roedd ciw. Ni ddywedodd neb na allent ei wneud, meddai, felly fe’i gwnaethant.[[pbs]] Ni werthai’r gwneuthurwyr iddi’r hyn a oedd arni ei eisiau, felly gwnaeth ef ei hun. Prynai ei brethyn dros y cownter yn Harrods am na wyddai ddim am brynu gan gyfanwerthwyr. Arhosai ar ei thraed y nos yn ei hystafell â pheiriant gwnïo a’r patrymau papur, a bwytâi ei chathod Siám y patrymau. Yr hyn a werthid yn y dydd a dalai am y brethyn at y dydd nesaf.[[wwh,nyt,vam]]"),
 ("It was a poor grey time to be young. ‘Before, there were ten years of gloom and despair, when London was a bomb site,’ she said. ‘And then suddenly the next lot of young people said, Enough of this, we’re going to do it, and they did it themselves.’[[bbc]]",
  "Amser tlawd a llwyd i fod yn ifanc oedd hwnnw. Bu deng mlynedd o dywyllwch ac anobaith, meddai, a Llundain yn dir bomiau. Yna’n sydyn dywedodd y to nesaf o bobl ifanc fod digon wedi bod, a’u bod hwy am ei wneud, ac fe’i gwnaethant eu hunain.[[bbc]]"),
 ("Women had been expected to dress like their mothers. Mary made pinafore dresses, skinny sweaters, and tunics out of men’s pinstriped suiting. She asked the firms that made tights for the theatre to make them in the colours of her clothes: plum, ginger, mustard, purple.[[pbs,hon,vam]] ‘We don’t want to look like a duchess,’ she said. ‘I wanted to design clothes for real life people.’[[pbs]]",
  "Disgwylid i fenywod wisgo fel eu mamau. Gwnâi Mary ffrogiau pinaffor, siwmperi tynn, a thiwnigau o frethyn rhesog siwtiau dynion. Gofynnodd i’r cwmnïau a wnâi deits i’r theatr eu gwneud yn lliwiau ei dillad hi: eirin, sinsir, mwstard, porffor.[[pbs,hon,vam]] Nid edrych fel duges oedd y nod, meddai. Roedd am gynllunio dillad i bobl o gig a gwaed.[[pbs]]"),
 ("!! mq-plaque", "!! mq-plaque"),
 ("Men in bowler hats beat on the window with their umbrellas and shouted ‘Immoral!’ and ‘Disgusting!’, and the customers poured in.[[bb2]]",
  "Curai dynion mewn hetiau bowler ar y ffenestr â’u hymbarelau a gweiddi ei fod yn anfoesol ac yn ffiaidd, a llifai’r cwsmeriaid i mewn.[[bb2]]"),
 ("Then she was asked to a fashion show at St Moritz in the Alps, with the grand designers. She arrived with influenza, and with her clothes in cardboard boxes. She told the models to do as they liked. The band changed to jazz, and the girls came running and dancing down the great staircase of the hotel. The audience gasped, and then it clapped.[[wwh]]",
  "Yna gwahoddwyd hi i sioe ffasiwn yn St Moritz yn yr Alpau, gyda’r cynllunwyr mawr. Cyrhaeddodd â’r ffliw arni, a’i dillad mewn bocsys cardbord. Dywedodd wrth y modelau am wneud fel y mynnent. Trodd y band at jazz, a daeth y merched dan redeg a dawnsio i lawr grisiau mawr y gwesty. Ebychodd y gynulleidfa, ac yna curodd ei dwylo.[[wwh]]"),
 ("## Shorter, Shorter", "## Yn Fyrrach, yn Fyrrach"),
 ("Skirts had been creeping up since the late 1950s, and in Paris André Courrèges showed short ones in April 1964.[[min]] But it was at Bazaar that ordinary girls could get them. Mary never said that she had thought of it alone. ‘It was the girls on the King’s Road who invented the mini,’ she said. ‘I wore them very short and the customers would say, Shorter, shorter.’[[bbc]] She called it after her favourite car, the Mini.[[wee,bb2]]",
  "Bu sgertiau’n codi’n raddol er diwedd y 1950au, ac ym Mharis dangosodd André Courrèges rai byr ym mis Ebrill 1964.[[min]] Ond yn Bazaar y gallai merched cyffredin eu cael. Ni ddywedodd Mary erioed mai hi a feddyliodd am y peth ar ei phen ei hun. Merched y King’s Road a ddyfeisiodd y mini, meddai. Gwisgai hi hwy’n fyr iawn, a gofynnai’r cwsmeriaid amdanynt yn fyrrach, fyrrach.[[bbc]] Enwodd hi’r sgert ar ôl ei hoff gar, y Mini.[[wee,bb2]]"),
 ("She had her own reason for liking them short. It went back to school. ‘I liked my skirt short, mainly because I wanted to run and catch the bus,’ she said.[[pbs]] In these clothes you could run and dance and jump, and that was the point of them.[[bbc,pbs]]",
  "Roedd ganddi ei rheswm ei hun dros eu hoffi’n fyr. Âi hwnnw’n ôl i’r ysgol. Hoffai ei sgert yn fyr, meddai, yn bennaf am ei bod am redeg i ddal y bws.[[pbs]] Yn y dillad hyn gellid rhedeg a dawnsio a neidio, a dyna oedd eu diben.[[bbc,pbs]]"),
 ("Then it all went very fast. An American chain, J.C. Penney, took her on in 1962, and she designed four collections a year for them. In 1963 she brought out a cheaper line, the Ginger Group.[[wwh,vam,min]] That year too she made raincoats in shiny PVC, which would not go through an ordinary sewing machine until special needles were found for it.[[ind,hon]] When she toured America there were such crowds of young people that she needed the police to look after her.[[nyt]]",
  "Yna aeth popeth yn gyflym iawn. Cyflogwyd hi gan gadwyn o siopau yn America, J.C. Penney, yn 1962, a chynlluniai bedwar casgliad y flwyddyn iddynt. Yn 1963 daeth â chyfres ratach allan, y Ginger Group.[[wwh,vam,min]] Y flwyddyn honno hefyd gwnaeth gotiau glaw o PVC gloyw, na ellid ei wnïo’n iawn nes cael nodwyddau arbennig ato.[[ind,hon]] Pan aeth ar daith drwy America roedd y fath dorfeydd o bobl ifanc nes bod angen yr heddlu i ofalu amdani.[[nyt]]"),
 ("!! mq-quant", "!! mq-quant"),
 ("In 1966 she turned to the face. The clothes had changed, she said, and now ‘the face was wrong’. She had watched the models at work with brushes and greasepaint, and she sold her colours like an artist’s, in a paintbox with everything in it, because she could never find the right brush herself.[[pbs,gua]] On the packets was the daisy that she used to doodle on her drawings.[[gua]]",
  "Yn 1966 trodd at yr wyneb. Roedd y dillad wedi newid, meddai, a’r wyneb bellach oedd o’i le. Buasai’n gwylio’r modelau wrth eu gwaith â brwshys a phaent theatr, a gwerthai ei lliwiau fel rhai arlunydd, mewn blwch paent a phopeth ynddo, am na allai hi ei hun byth gael hyd i’r brwsh iawn.[[pbs,gua]] Ar y pecyn roedd y llygad y dydd y byddai’n ei dwdlan ar ei darluniau.[[gua]]"),
 ("That year she went to Buckingham Palace for the OBE in a cream jersey minidress of her own.[[lbc,min]] She was very shy. She had sleepless nights before she was photographed, her husband said. Once, when the cameras were waiting for her at Washington, she locked herself in the lavatory of the aeroplane until they had gone.[[pbs,wwh]]",
  "Y flwyddyn honno aeth i Balas Buckingham i dderbyn yr OBE mewn ffrog fini jersi lliw hufen o’i gwaith ei hun.[[lbc,min]] Un swil iawn oedd hi. Collai gwsg cyn cael tynnu ei llun, meddai ei gŵr. Unwaith, a’r camerâu’n aros amdani yn Washington, cloiodd ei hun yn nhŷ bach yr awyren nes iddynt fynd.[[pbs,wwh]]"),
 ("Wales had not lost sight of her. In 1966 the reporter John Pepper interviewed her for Welsh television, and that film is kept in the ITV Wales archive at the National Library of Wales. She told him that the short skirt gave a young woman grace when she moved, and that it was her answer to the stiff clothes of her parents’ day.[[gol]]",
  "Nid oedd Cymru wedi colli golwg arni. Yn 1966 holodd y gohebydd John Pepper hi ar gyfer teledu Cymru, a chedwir y ffilm honno yn archif ITV Cymru yn Llyfrgell Genedlaethol Cymru. Dywedodd wrtho fod y sgert fer yn rhoi gosgeiddrwydd i ferch ifanc wrth iddi symud, ac mai dyna ei hateb hi i ddillad anystwyth oes ei rhieni.[[gol]]"),
 ("-> person-laura-ashley.html | Laura Ashley of Dowlais, who made dresses for the world too", "-> person-laura-ashley.html | Laura Ashley o Ddowlais, a wnâi ffrogiau i’r byd hithau"),
 ("## Dame Mary", "## Y Fonesig Mary"),
 ("She went on to things for the house. The child who had cut up a bedspread at six was designing bedding for the shops by the 1970s, along with curtains, paint, stationery and a doll called Daisy.[[nyt,wwh]] A boy, Orlando, was born in 1970. Alexander died in 1990.[[ind,wwh]] Japan loved her most of all, and there came to be more than two hundred of her shops there.[[wwh,hon]]",
  "Aeth ymlaen at bethau i’r cartref. Roedd y ferch a dorrodd gwrlid yn chwech oed yn cynllunio dillad gwely i’r siopau erbyn y 1970au, ynghyd â llenni, paent, papur ysgrifennu a dol o’r enw Daisy.[[nyt,wwh]] Ganed bachgen, Orlando, yn 1970. Bu farw Alexander yn 1990.[[ind,wwh]] Japan a’i carai fwyaf oll, a daeth i fod dros ddau gant o’i siopau yno.[[wwh,hon]]"),
 ("Goldsmiths, where she had failed her diploma, made her an Honorary Fellow in 1993. She told the students to be flexible and to seize their opportunities.[[gol]] The Royal Mail put one of her dresses on a stamp in 2009. In 2012 she wrote her life a second time. ‘I think to myself, you lucky woman,’ she said, ‘how did you have all this fun?’[[ind]] She was made a Dame in 2015, for services to British fashion.[[nyt,lbc]]",
  "Gwnaeth Goldsmiths, lle y methodd ei diploma, hi’n Gymrawd er Anrhydedd yn 1993. Dywedodd wrth y myfyrwyr am fod yn hyblyg ac am gipio’u cyfle.[[gol]] Rhoes y Post Brenhinol un o’i ffrogiau ar stamp yn 2009. Yn 2012 ysgrifennodd hanes ei bywyd am yr eildro. Meddyliai mor lwcus y bu, meddai, a sut yn y byd y cafodd yr holl hwyl.[[ind]] Gwnaed hi’n Fonesig yn 2015, am ei gwasanaeth i ffasiwn Prydain.[[nyt,lbc]]"),
 ("In 2019 the Victoria and Albert Museum held a great exhibition of her work. It asked women to look in their wardrobes, and thousands wrote in about the Quant clothes that they had kept, and what they had been doing when they wore them: going to a first job, or out to meet somebody for the first time.[[nyt]] That September her son unveiled a plaque where the shop had been. It has the daisy on it.[[pla]] In the New Year Honours of 2023 she was made a Companion of Honour, and on 13 April she died at home in Surrey, aged ninety-three.[[lbc,gua]]",
  "Yn 2019 cynhaliodd Amgueddfa Victoria ac Albert arddangosfa fawr o’i gwaith. Gofynnodd i fenywod chwilio yn eu cypyrddau dillad, ac ysgrifennodd miloedd am y dillad Quant a gadwasant, ac am yr hyn yr oeddent yn ei wneud pan wisgent hwy: mynd i swydd gyntaf, neu allan i gwrdd â rhywun am y tro cyntaf.[[nyt]] Y mis Medi hwnnw dadorchuddiodd ei mab blac lle bu’r siop. Mae’r llygad y dydd arno.[[pla]] Yn Anrhydeddau’r Flwyddyn Newydd 2023 gwnaed hi’n Gydymaith Anrhydedd, ac ar 13 Ebrill bu farw gartref yn Surrey, yn dair ar ddeg a phedwar ugain oed.[[lbc,gua]]"),
 ("Her mother and father had told her that she must earn her own living and that nobody would do it for her. It was a lesson out of the mining families of Kidwelly and Merthyr, and she did as she was told, though not in a classroom.[[ewb,ind,nyt]] She gave a generation of girls a skirt that they could run in. She had made her first ones in Pembrokeshire, out of an old school uniform, for a summer on the cliffs.[[pbs,wwh]]",
  "Dywedasai ei mam a’i thad wrthi fod yn rhaid iddi ennill ei thamaid ei hun ac na wnâi neb hynny drosti. Gwers o deuluoedd glofaol Cydweli a Merthyr oedd honno, ac ufuddhaodd hithau, er nad mewn ystafell ddosbarth.[[ewb,ind,nyt]] Rhoes i genhedlaeth o ferched sgert y gallent redeg ynddi. Yn Sir Benfro y gwnaethai ei rhai cyntaf, o hen wisg ysgol, ar gyfer haf ar y clogwyni.[[pbs,wwh]]"),
]
P_EN = _own([a for a, _ in _BOTH])
P_CY = _own([b for _, b in _BOTH])

STORY = dict(id="mary-quant-welsh-parents", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-kidwelly.html", "Kidwelly", "Cydweli"), ("town-merthyr-tydfil.html", "Merthyr Tydfil", "Merthyr Tudful")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Mary Quant’s mother was from Kidwelly and her father from Merthyr, two teachers from mining families. She was born in London, ran wild in Pembrokeshire in the war, and made short skirts out of her old school uniform long before she sold them on the King’s Road.",
  sumCy="O Gydweli y dôi mam Mary Quant ac o Ferthyr ei thad, dau athro o deuluoedd glofaol. Ganed hi yn Llundain, rhedodd yn wyllt yn Sir Benfro yn y rhyfel, a gwnaeth sgertiau byr o’i hen wisg ysgol ymhell cyn eu gwerthu ar y King’s Road.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"mary-quant-welsh-parents": dict(cy_slug="mary-quant-rhieni-o-gymru", picture="c:Mary Quant (1966).jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Sadie Frost (director)", "Quant", "2021; transcript at PBS",
       "Her own voice on her childhood in Pembrokeshire.", "Ei llais ei hun ar ei phlentyndod yn Sir Benfro.", _PBS),
      (_O, "Linda Watson", "Mary Quant: Mother of the miniskirt", "The Independent, 13 April 2023",
       "Her parents, Kidwelly, Merthyr and Cardiff.", "Ei rhieni, Cydweli, Merthyr a Chaerdydd.", _IND),
      (_O, "Goldsmiths History Project", "Mary Quant: the entrepreneurial fashion legend whose genius was inspired by her time at Goldsmiths", "Goldsmiths, University of London, 2023",
       "With long passages from her two autobiographies.", "Gyda darnau hir o’i dau hunangofiant.", _GOL),
      (_O, "Bonnie Hurren", "Quant, Mary", "Women in World History: A Biographical Encyclopedia",
       "The boats, the dresses and the shop.", "Y cychod, y ffrogiau a’r siop.", _WWH),
      (_O, "Veronica Horwell", "Dame Mary Quant obituary", "The Guardian, 13 April 2023",
       "Her life and work.", "Ei bywyd a’i gwaith.", _GUA),
      (_O, "Victoria and Albert Museum", "Introducing Mary Quant", "V&A, London",
       "Her clothes, and how the shop worked.", "Ei dillad, a sut y gweithiai’r siop.", _VAM),
    ])}
