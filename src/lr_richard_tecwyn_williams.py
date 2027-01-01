"""Richard Tecwyn Williams of Abertillery, who found out what the body does to a medicine: a long read (story-richard-tecwyn-williams.html,
/en/long-reads/richard-tecwyn-williams, /cy/erthyglau/richard-tecwyn-williams).

Read for this page (no Wikipedia): John Caldwell’s history of drug metabolism, British Journal of Pharmacology, 2006, in full (he worked in the same
laboratory); the title and summary of the Royal Society memoir by Neuberger and Smith, 1982; the summaries of A. W. Jones, 2015, and Mitchell and Waring,
2026; the summaries of his own papers on thalidomide (1967) and amphetamine (1970), and the headings of those of 1933 and 1938 (Europe PMC); Wellcome
Collection; Science Museum; ISSX; FDA; and, already on the site, Cadw, the Dictionary of Welsh Biography on David Brunt, and Cwmtillery reservoir.
Refused, so left alone: the full text of the Royal Society memoir, of Jones and of Mitchell and Waring, the BMJ obituary of 1980, and Tillery Online.
So not on the page: his father and mother, his schools, his family, and the year he was elected to the Royal Society. The Dictionary of Welsh Biography
search page is static now, and no entry for him was found.
"""
from lrkit import PD, SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("rtw-")
_CL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC1760745/"
_RS = "https://doi.org/10.1098/rsbm.1982.0026"
_JN = "https://europepmc.org/article/MED/26610047"
_MW = "https://europepmc.org/article/MED/41951409"
_PG = "https://europepmc.org/article/PMC/PMC1253009"
_PH = "https://europepmc.org/article/PMC/PMC1264120"
_RA = "https://europepmc.org/article/PMC/PMC1270621"
_RB = "https://europepmc.org/article/PMC/PMC1270622"
_AM = "https://doi.org/10.1042/bj1160425"
_WL = "https://wellcomecollection.org/concepts/hhvyf4gz"
_SM = "https://www.sciencemuseum.org.uk/objects-and-stories/medicine/thalidomide"
_IX = "https://learn.issx.org/products/the-2025-rt-williams-distinguished-scientific-achievement-award-presentation"
_FD = "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/safety-testing-drug-metabolites"

FIGS = {
    "rtw-abertillery": fig("Grays Colliery, Abertillery (4641438).jpg", "Martin Ridley Collection", PD,
        "Gray’s Colliery, Abertillery, about 1905. Tecwyn Williams was born in the town in 1909",
        "Glofa Gray, Abertyleri, tua 1905. Yn y dref yn 1909 y ganed Tecwyn Williams", 1135, 743),
    "rtw-school": fig("The Intermediate School, Abertillery (4641628).jpg", "Martin Ridley Collection", PD,
        "The Intermediate School, Abertillery, about 1905. David Brunt, the great student of the weather, had been a pupil there",
        "Yr Ysgol Ganolraddol, Abertyleri, tua 1905. Bu David Brunt, y meteorolegydd mawr, yn ddisgybl yno", 1200, 905),
    "rtw-newport-road": fig("Cardiff University Queen's Buildings, Newport Road.jpg", "Philip Halling", SA2,
        "The tower on Newport Road, Cardiff, opened in 1921 for the Institute of Physiology. Tecwyn Williams did his first research there",
        "Y tŵr ar Heol Casnewydd, Caerdydd, a agorwyd yn 1921 i’r Sefydliad Ffisioleg. Yno y gwnaeth Tecwyn Williams ei ymchwil gyntaf", 330, 440),
}

CITES = dict([
    _src("cl", "John Caldwell, 2006", "John Caldwell, 2006", "Drug metabolism and pharmacogenetics: the British contribution to fields of international significance", "John Caldwell, British Journal of Pharmacology, 2006, PubMed Central", "John Caldwell, British Journal of Pharmacology, 2006, PubMed Central",
         "His life and work, by one who led the same laboratory after him.", "Ei fywyd a’i waith, gan un a fu’n arwain yr un labordy ar ei ôl.", _CL),
    _src("rs", "Royal Society memoir, 1982", "Cofiant y Gymdeithas Frenhinol, 1982", "Richard Tecwyn Williams, 20 February 1909 – 29 December 1979", "Albert Neuberger and R. L. Smith, Biographical Memoirs of Fellows of the Royal Society, 1982 (summary)", "Albert Neuberger ac R. L. Smith, Biographical Memoirs of Fellows of the Royal Society, 1982 (crynodeb)",
         "The dates of his life, and how the science began.", "Dyddiadau ei fywyd, a sut y dechreuodd y wyddoniaeth.", _RS),
    _src("jn", "A. W. Jones, 2015", "A. W. Jones, 2015", "Profiles in drug metabolism and toxicology: Richard Tecwyn Williams (1909–1979)", "A. W. Jones, Drug Metabolism Reviews, 2015 (summary)", "A. W. Jones, Drug Metabolism Reviews, 2015 (crynodeb)",
         "A Welshman and a pioneer; close to 400 papers.", "Cymro ac arloeswr; bron i 400 o bapurau.", _JN),
    _src("mw", "Mitchell and Waring, 2026", "Mitchell a Waring, 2026", "Richard Tecwyn Williams: the Birmingham years (1934–1942)", "S. Mitchell and R. Waring, Xenobiotica, 2026 (summary)", "S. Mitchell ac R. Waring, Xenobiotica, 2026 (crynodeb)",
         "How he found his subject.", "Sut y daeth o hyd i’w bwnc.", _MW),
    _src("pg", "Pryde and Williams, 1933", "Pryde a Williams, 1933", "The structure of glucuronic acid of animal origin", "J. Pryde and R. T. Williams, The Biochemical Journal, 1933", "J. Pryde ac R. T. Williams, The Biochemical Journal, 1933",
         "Sent from the Physiology Institute, Newport Road, Cardiff.", "Anfonwyd o’r Physiology Institute, Heol Casnewydd, Caerdydd.", _PG),
    _src("ph", "Studies in Detoxication, 1938", "Studies in Detoxication, 1938", "Studies in detoxication: the influence of dose on the sulphate detoxication of phenol", "R. T. Williams, The Biochemical Journal, 1938", "R. T. Williams, The Biochemical Journal, 1938",
         "The first year of the long series, from Birmingham.", "Blwyddyn gyntaf y gyfres hir, o Birmingham.", _PH),
    _src("ra", "The fate of thalidomide, 1967", "Tynged thalidomid, 1967", "The fate of [14C]thalidomide in the pregnant rabbit", "The Biochemical Journal, 1967 (summary)", "The Biochemical Journal, 1967 (crynodeb)",
         "The drug and seven of its products, more than a day after one dose.", "Y cyffur a saith o’i gynhyrchion, fwy na diwrnod ar ôl un dos.", _RA),
    _src("rb", "The hydrolysis products, 1967", "Y cynhyrchion, 1967", "The fate of the hydrolysis products of thalidomide in the pregnant rabbit", "The Biochemical Journal, 1967 (summary)", "The Biochemical Journal, 1967 (crynodeb)",
         "The harm seemed to come from thalidomide itself.", "Ymddangosai mai o thalidomid ei hun y dôi’r niwed.", _RB),
    _src("am", "Dring, Smith and Williams, 1970", "Dring, Smith a Williams, 1970", "The metabolic fate of amphetamine in man and other species", "L. G. Dring, R. L. Smith and R. T. Williams, The Biochemical Journal, 1970 (summary)", "L. G. Dring, R. L. Smith ac R. T. Williams, The Biochemical Journal, 1970 (crynodeb)",
         "One drug in seven kinds of creature.", "Un cyffur mewn saith math o greadur.", _AM),
    _src("wl", "Wellcome Collection", "Casgliad Wellcome", "Richard Tecwyn Williams: Detoxication Mechanisms and other books", "Wellcome Collection catalogue", "Catalog Casgliad Wellcome",
         "The book, 288 pages, and the meetings that he edited.", "Y llyfr, 288 tudalen, a’r cyfarfodydd a olygodd.", _WL),
    _src("sm", "Science Museum", "Science Museum", "Thalidomide", "Science Museum, London", "Science Museum, Llundain",
         "The drug, the families, and the laws that followed.", "Y cyffur, y teuluoedd, a’r deddfau a ddilynodd.", _SM),
    _src("ix", "ISSX", "ISSX", "R.T. Williams Distinguished Scientific Achievement Award, 2025", "International Society for the Study of Xenobiotics", "International Society for the Study of Xenobiotics",
         "The award that is named after him.", "Y wobr a enwyd ar ei ôl.", _IX),
    _src("fd", "FDA", "FDA", "Safety Testing of Drug Metabolites", "Food and Drug Administration, United States", "Food and Drug Administration, yr Unol Daleithiau",
         "Why what a drug turns into must be tested too.", "Pam y mae’n rhaid profi’r hyn a wna’r corff o gyffur hefyd.", _FD),
])

TITLE = "Tecwyn Williams of Abertillery: Where Does a Medicine Go?"
TITLE_CY = "Tecwyn Williams o Abertyleri: I Ble’r Aiff Moddion?"

P_EN = _own([
    "A man swallows a tablet with a glass of water, and an hour afterwards his head has stopped aching. He does not ask what became of the tablet. It has done its work and it has gone.",
    "But it has to go somewhere. The body did not ask for it, and cannot burn it for food. So it takes hold of the thing and changes it, and joins it to something else, and sends it out.[[cl]] Sometimes what it makes is harmless. Sometimes it is better than the medicine was, and sometimes it is worse.[[cl]] Nobody can say that a medicine is safe until they know.",
    "In his own time one man did more than any other to turn that into a science. His name was Richard Tecwyn Williams, and he was a Welsh speaker from Abertillery.[[cl,jn]]",
    "|| Born | Abertillery, 20 February 1909",
    "|| Education | Chemistry at Cardiff, 1929; doctorate at Cardiff, 1932",
    "|| Birmingham | 1934–42",
    "|| Liverpool | 1942–48",
    "|| London | First Professor of Biochemistry at St Mary’s Hospital Medical School, until 1976",
    "|| Book | Detoxication Mechanisms, 1947; second edition 1959",
    "|| Honour | Fellow of the Royal Society",
    "|| Died | 29 December 1979, aged 70",
    "## Abertillery",
    "He was born on 20 February 1909.[[rs]] Abertillery was a town in a hurry. There had been about six thousand people in the district in 1876. There were 10,788 in 1893, and by 1912 there were more than forty thousand.[[cite:gf-otb]] They had come for the coal.",
    "!! rtw-abertillery",
    "The town could hardly find water for them all. It had built a reservoir in the hills at Cwmtillery, and that was soon too small. In November of the year that he was born the engineers drew their plans for another, far off at the head of the Grwyne Fawr in the Black Mountains.[[cite:gf-otb,gf-acts]]",
    "-> place-grwyne-fawr.html | Grwyne Fawr, the reservoir that was built for Abertillery",
    "It was a place that had sent out a scientist before. David Brunt’s father was a miner at Llanhilleth, down the valley. In 1899 the boy came first of all the scholars going into the school at Abertillery, and he went on to Cambridge, and became one of the great students of the weather.[[cite:pm-dbru-dwb]]",
    "!! rtw-school",
    "-> person-david-brunt.html | David Brunt, the miner’s son who explained the weather",
    "Tecwyn Williams spoke Cymraeg (Welsh), and years afterwards in London it was still a bond between him and another Welsh speaker in the same trade.[[cl]] To other scientists he was only RT. Everybody called him that.[[cl]]",
    "## Newport Road",
    "He went down to Cardiff to study chemistry, and took his degree in 1929.[[cl]] Then he went to work with John Pryde at the Physiology Institute in Newport Road.[[cl,pg]] It was nearly new. It had been opened in 1921, and it has a tall tower of Bath stone, with statues on it, and a great arch for a door.[[cite:uni-med-cadw-queens]]",
    "!! rtw-newport-road",
    "-> place-welsh-national-school-of-medicine.html | The Welsh National School of Medicine, and its tower on Newport Road",
    "Chemists had known since the 1840s that the body does strange things with a substance that it has no use for. A doctor in London called Alexander Ure had tried benzoic acid for the gout. It was no cure for the gout, but in the body it had turned into something else, and he said so in 1841.[[cl]] The Germans took it up. By 1900 they had found nearly all the ways that the body has of changing such things, and they had a word for it, Entgiftung, the taking away of poison.[[cl,rs]]",
    "Then it was left. In Britain hardly anybody had touched it until the 1920s.[[cl]]",
    "What Williams was given to do was a small part of it. If a dog is fed camphor, it does not come out as camphor. It has been joined to a kind of acid that is made out of sugar, and that carries it away. It is called glucuronic acid, and nobody had ever properly made out what it was. Williams got it from what the dogs passed, and purified it, and worked it out.[[cl]] That was his thesis, in 1932. He was twenty-three.",
    "He and Pryde wrote it up in a row of papers for the Biochemical Journal. The address at the foot is the Physiology Institute, Newport Road, Cardiff.[[pg]]",
    "## Birmingham",
    "In 1934 he went to Birmingham as a lecturer.[[cl]] It was there that he found his life’s work, though he came to it slowly. He had been looking at the acid that did the carrying. Little by little he began to look at the things that were carried.[[mw]] What does the body do with this one? And with this one?",
    "He took the phenols, and the oils that give a plant its smell, menthol and the rest of them. Then he took the sulphonamides.[[mw,ph]] They were the new drugs of the 1930s, and they fought infection, and there was a riddle in them. The first of them was not the medicine at all. It did nothing until the body had broken it, and it was one of the pieces that did the good.[[cl]] When that was understood the chemists could go straight to the piece, and better drugs came quickly.[[cl]]",
    "In 1938 he began to number his papers. Studies in Detoxication, he called them. He went on for twenty years, and he was the senior author of seventy-seven. They only came to an end because the Journal would not take numbered papers any longer. Hardly anybody else had ever got past number two.[[cl]]",
    "## A Book in the War",
    "He moved to Liverpool in 1942.[[cl]] The war was on. Towards the end of it he began to write a book.[[cl]]",
    "There were a hundred years of papers by then, scattered about, and many of them had hardly been noticed. He put them in order.[[mw,cl]] ‘My object’, he said in the preface, was ‘to gather together in orderly fashion the available information’.[[cl]] He went through all the kinds of substances, from the simplest to the hardest, a chapter for each, and set down what the body does with every one.[[cl]]",
    "It was published in London in 1947, and it had 288 pages. He called it Detoxication Mechanisms.[[wl]] It made him the most influential man in his subject.[[cl]]",
    "When it was all set out in order he saw something larger. The body nearly always does its work in two steps. First it opens the thing up, by adding oxygen to it, or taking it away, or splitting it with water. That makes a kind of handle. Then it takes hold of the handle and joins on something of its own, and out it goes. He called them phase one and phase two, and everyone who studies medicines has learned them since.[[cl,jn]]",
    "## St Mary’s",
    "He was the first Professor of Biochemistry that St Mary’s Hospital Medical School ever had.[[cl]] The hospital is at Paddington in London. It was the same hospital where Alexander Ure, who had tried the benzoic acid, was one of the first doctors.[[cl]]",
    "He was there until 1976, and it became the place to go.[[cl]] Young chemists came to him and went away again to be professors. Dennis Parke went from him to the chair at Surrey. Ken Dodgson, who had been his student at Liverpool, was at Cardiff, and came to be head of the department. So for more than thirty years they were doing the same work in the city where Williams had begun it.[[cl]]",
    "One of the old puzzles was solved in those years, and he was there to hear it. Two men in Edinburgh, Geoffrey Dutton and Ian Storey, wanted to know how the body does the joining. On 21 February 1950 they found something in liver from a slaughterhouse that made it happen in a glass vessel. They told the Biochemical Society about it that November. Williams knew at once what it was worth. They had found ‘a big thing’, he said.[[cl]] It was the same joining that he had worked on at Cardiff with the camphor and the dogs.",
    "He brought people together as well. Between 1949 and 1954 there was one meeting after another in London and Liverpool, on the nerves, on the colours of animals, on the chemistry of fish, and he saw the talks through the press as books.[[wl]]",
    "He knew that the title of his book was not quite right. Detoxication means taking the poison out, and it is not always so. The body does not know what it has been given. It does the same things to a poison as to a medicine, and now and then it takes something harmless and makes it dangerous.[[cl]] He said so in the last paragraph of the second edition, in 1959. If the thing was quite strange to the body, he wrote, it was ‘largely a matter of chance’ whether the body was protected from it or not.[[cl]]",
    "## Thalidomide",
    "Thalidomide was a German drug to make people sleep. It was sold in Britain from 1958, and one of its names was Distaval. It was given for colds and for the sickness that women have early in pregnancy. The advertisement said that it could be given ‘with complete safety to pregnant women’.[[sm]]",
    "The makers had tried it on animals, and they had found that they could hardly give enough of it to kill one. They took that to mean that it was harmless. It went on sale in Germany without a doctor’s prescription, and in time it was sold in forty-six countries under thirty-seven names.[[sm]]",
    "But no tests had been done with women who were expecting a child.[[sm]] In 1961 an Australian doctor, William McBride, wrote to the Lancet, and on 2 December it was taken off sale in Britain.[[sm]] More than ten thousand babies across the world had been harmed by it before they were born. About half of them died within months. A single tablet was enough.[[sm]]",
    "The families had to fight for years to have it put right. They founded the Thalidomide Society in 1962, and it is still at work.[[sm]]",
    "Somebody had to find out how a tablet could do such a thing, and Williams put his laboratory to it. Robert Smith came back from America in 1962 to a post at St Mary’s, and Williams gave him thalidomide to work on.[[cl]]",
    "The question was the one that he had been asking since Newport Road. Where does it go, and what does it turn into? Thalidomide falls to pieces very easily. It makes a whole family of other substances. Was it the drug that did the harm, or was it one of those?[[ra,rb]]",
    "They marked it with radioactive carbon, so that they could follow it, and gave it to rabbits that were carrying young. They found it in the unborn, together with seven of the things that it breaks down to, more than a day after a single dose.[[ra]] Next they gave the pieces by themselves. Those reached the unborn too.[[rb]] They thought it over, and what they wrote in 1967 was that the harm seemed to come from thalidomide itself, and not from any of the things that it breaks down to.[[rb]]",
    "John Caldwell, who later had charge of the same laboratory, says that the work on thalidomide did a great deal to raise the whole subject to the place that it has now.[[cl]]",
    "## Why a Medicine Is Studied",
    "The law was changed. Thalidomide led to the Medicines Act of 1968 and, four years earlier, to the Yellow Card Scheme. Doctors could use it to report suspected side effects. Today anyone can make a report.[[sm]]",
    "And there was a thing to be learned about animals. A drug may be tried on a rat, and do the rat no harm. But a rat does not change the drug in the way that a man does. In 1970 Williams and two others gave amphetamine to men, to monkeys, greyhounds, rats, rabbits, mice and guinea pigs, and looked to see what became of it. The greyhound was like the man. The rabbit was not like anything else, and neither was the rat.[[am]] His laboratory published more than thirty papers of that kind. They gave people a reason for choosing one animal and not another when a new medicine has to be tested.[[cl]]",
    "The question has never gone away. In the United States, the Food and Drug Administration asks drug makers to look for substances the human body makes from a drug that test animals do not make, or make in smaller amounts. If one of those substances raises a safety concern, it may need testing of its own.[[fd]]",
    "People are not all alike either. They used to try things on themselves at St Mary’s. One day in May 1975 five of them took a drug for blood pressure. Four felt very little. Robert Smith went dizzy, and could not stand up. His body had hardly changed the drug at all.[[cl]] They tried it on ninety-four people, and found eight who were like him.[[cl]] It runs in families. For help with that they went to David Price Evans of Liverpool, who had shown it with another drug years before. He was the other Welsh speaker, and Williams’s friend.[[cl]] Doctors who choose a medicine now to suit a patient’s genes are following on from work like that.[[cl]]",
    "## RT",
    "He retired in 1976, and he had only three years.[[cl]] He died on 29 December 1979. He was seventy.[[rs]] There were nearly four hundred papers with his name on them.[[jn]] His life was written for the Royal Society by Albert Neuberger, and by Robert Smith, the one who had gone dizzy.[[rs,cl]]",
    "There is a society now for people who study what the body does with foreign substances. It gives a prize to the best of them, and that is the R. T. Williams award.[[ix]] It went to Scott Obach in 2025.[[ix]]",
    "He wrote his name R. Tecwyn Williams on the front of the book, with the Welsh name in full.[[wl]] He was born in a coal town that had to send over the mountains for its water, and he began in Cardiff with one acid that nobody had looked at properly. He asked the same plain question for more than forty years. The people who make medicines have to ask it still. Where does it go, and what does it turn into?[[cl,fd]]",
])

P_CY = _own([
    "Mae dyn yn llyncu tabled gyda gwydraid o ddŵr, ac ymhen awr mae ei ben wedi peidio â brifo. Nid yw’n gofyn beth a ddaeth o’r dabled. Mae hi wedi gwneud ei gwaith ac wedi mynd.",
    "Ond mae’n rhaid iddi fynd i rywle. Ni ofynnodd y corff amdani, ac ni all ei llosgi’n fwyd. Felly mae’n cydio yn y peth ac yn ei newid, ac yn ei gysylltu â rhywbeth arall, ac yn ei anfon allan.[[cl]] Weithiau mae’r hyn a wna yn ddiniwed. Weithiau mae’n well nag yr oedd y moddion, ac weithiau mae’n waeth.[[cl]] Ni all neb ddweud bod moddion yn ddiogel nes gwybod hynny.",
    "Yn ei oes ei hun gwnaeth un dyn fwy na neb arall i droi hynny’n wyddoniaeth. Richard Tecwyn Williams oedd ei enw, a Chymro Cymraeg o Abertyleri oedd ef.[[cl,jn]]",
    "|| Ganed | Abertyleri, 20 Chwefror 1909",
    "|| Addysg | Cemeg yng Nghaerdydd, 1929; doethuriaeth yng Nghaerdydd, 1932",
    "|| Birmingham | 1934–42",
    "|| Lerpwl | 1942–48",
    "|| Llundain | Athro Biocemeg cyntaf Ysgol Feddygol Ysbyty St Mary’s, hyd 1976",
    "|| Llyfr | Detoxication Mechanisms, 1947; ail argraffiad 1959",
    "|| Anrhydedd | Cymrawd o’r Gymdeithas Frenhinol",
    "|| Bu farw | 29 Rhagfyr 1979, yn 70 oed",
    "## Abertyleri",
    "Ganed ef ar 20 Chwefror 1909.[[rs]] Tref ar frys oedd Abertyleri. Roedd tua chwe mil o bobl yn yr ardal yn 1876. Roedd 10,788 yn 1893, ac erbyn 1912 roedd dros ddeugain mil.[[cite:gf-otb]] Am y glo y daethant.",
    "!! rtw-abertillery",
    "Prin y gallai’r dref gael dŵr iddynt i gyd. Roedd wedi codi cronfa yn y bryniau yng Nghwmtyleri, a buan yr aeth honno’n rhy fach. Ym mis Tachwedd y flwyddyn y ganed ef tynnodd y peirianwyr eu cynlluniau ar gyfer un arall, ymhell ym mlaen y Grwyne Fawr yn y Mynyddoedd Duon.[[cite:gf-otb,gf-acts]]",
    "-> place-grwyne-fawr.html | Grwyne Fawr, y gronfa a godwyd ar gyfer Abertyleri",
    "Roedd y lle wedi anfon gwyddonydd allan o’r blaen. Glöwr yn Llanhiledd, i lawr y cwm, oedd tad David Brunt. Yn 1899 daeth y bachgen yn gyntaf o’r holl ysgolheigion a âi i’r ysgol yn Abertyleri, ac aeth ymlaen i Gaergrawnt, a dod yn un o fawrion astudio’r tywydd.[[cite:pm-dbru-dwb]]",
    "!! rtw-school",
    "-> person-david-brunt.html | David Brunt, mab y glöwr a esboniodd y tywydd",
    "Cymraeg a siaradai Tecwyn Williams, a flynyddoedd wedyn yn Llundain roedd yr iaith yn dal yn gwlwm rhyngddo a Chymro Cymraeg arall yn yr un maes.[[cl]] I wyddonwyr eraill nid oedd ond RT. Dyna a alwai pawb ef.[[cl]]",
    "## Heol Casnewydd",
    "Aeth i lawr i Gaerdydd i astudio cemeg, a chymryd ei radd yn 1929.[[cl]] Yna aeth i weithio gyda John Pryde yn y Sefydliad Ffisioleg yn Heol Casnewydd.[[cl,pg]] Roedd hwnnw bron yn newydd. Yn 1921 yr agorwyd ef, ac mae iddo dŵr tal o garreg Caerfaddon, a cherfluniau arno, a bwa mawr yn ddrws.[[cite:uni-med-cadw-queens]]",
    "!! rtw-newport-road",
    "-> place-welsh-national-school-of-medicine.html | Ysgol Feddygol Genedlaethol Cymru, a’i thŵr ar Heol Casnewydd",
    "Gwyddai cemegwyr ers yr 1840au fod y corff yn gwneud pethau rhyfedd â sylwedd nad oes ganddo ddefnydd iddo. Roedd meddyg yn Llundain, Alexander Ure, wedi rhoi cynnig ar asid bensöig at y gowt. Nid oedd yn gwella’r gowt, ond yn y corff roedd wedi troi’n rhywbeth arall, a dywedodd hynny yn 1841.[[cl]] Yr Almaenwyr a aeth â’r gwaith ymlaen. Erbyn 1900 roeddent wedi darganfod bron bob ffordd sydd gan y corff o newid pethau o’r fath, ac roedd ganddynt air am y peth, Entgiftung, sef tynnu’r gwenwyn ymaith.[[cl,rs]]",
    "Yna gadawyd ef. Ym Mhrydain prin yr oedd neb wedi cyffwrdd ag ef tan yr 1920au.[[cl]]",
    "Rhan fach o’r maes a roddwyd i Williams. Os rhoddir camffor i gi, nid yn gamffor y daw allan. Bydd wedi’i gysylltu â math o asid a wneir o siwgr, a hwnnw sy’n ei gario ymaith. Asid glwcwronig yw’r enw arno, ac nid oedd neb erioed wedi gweithio allan yn iawn beth ydoedd. Cafodd Williams ef o ddŵr y cŵn, a’i buro, a’i ddatrys.[[cl]] Hwnnw oedd ei draethawd, yn 1932. Tair ar hugain oed oedd ef.",
    "Ysgrifennodd Pryde ac yntau’r hanes mewn rhes o bapurau i’r Biochemical Journal. Y cyfeiriad arnynt yw’r Physiology Institute, Newport Road, Cardiff.[[pg]]",
    "## Birmingham",
    "Yn 1934 aeth i Birmingham yn ddarlithydd.[[cl]] Yno y daeth o hyd i waith ei fywyd, er mai’n araf y daeth ato. Bu’n edrych ar yr asid a wnâi’r cario. Fesul tipyn dechreuodd edrych ar y pethau a gariwyd.[[mw]] Beth a wna’r corff â hwn? Ac â hwn?",
    "Cymerodd y ffenolau, a’r olewau sy’n rhoi ei arogl i blanhigyn, menthol a’r lleill. Yna cymerodd y swlffonamidau.[[mw,ph]] Hwy oedd cyffuriau newydd yr 1930au, yn ymladd haint, ac roedd pos ynddynt. Nid y cyntaf ohonynt ei hun oedd y moddion. Ni wnâi ddim nes i’r corff ei dorri, ac un o’r darnau a wnâi’r lles.[[cl]] Pan ddeallwyd hynny gallai’r cemegwyr fynd yn syth at y darn, a daeth gwell cyffuriau’n gyflym.[[cl]]",
    "Yn 1938 dechreuodd rifo ei bapurau. Studies in Detoxication a alwai hwy. Daliodd ati am ugain mlynedd, ac ef oedd prif awdur saith a thrigain a deg ohonynt. Daethant i ben yn unig am na fynnai’r Journal ragor o bapurau wedi’u rhifo. Prin yr oedd neb arall erioed wedi mynd heibio i rif dau.[[cl]]",
    "## Llyfr yn y Rhyfel",
    "Symudodd i Lerpwl yn 1942.[[cl]] Roedd y rhyfel ymlaen. Tua’i ddiwedd dechreuodd ysgrifennu llyfr.[[cl]]",
    "Roedd can mlynedd o bapurau erbyn hynny, ar wasgar, a llawer ohonynt heb gael fawr o sylw. Rhoddodd ef drefn arnynt.[[mw,cl]] Ei nod, meddai yn y rhagair, oedd casglu ynghyd yn drefnus yr wybodaeth oedd ar gael.[[cl]] Aeth drwy bob math o sylwedd, o’r symlaf i’r anoddaf, pennod i bob un, a nodi beth a wna’r corff â phob un ohonynt.[[cl]]",
    "Cyhoeddwyd ef yn Llundain yn 1947, ac roedd ynddo 288 tudalen. Detoxication Mechanisms oedd ei deitl.[[wl]] Y llyfr hwnnw a’i gwnaeth yn wyddonydd mwyaf dylanwadol ei oes yn y maes hwn.[[cl]]",
    "Pan oedd y cyfan wedi’i osod mewn trefn gwelodd rywbeth mwy. Mewn dau gam y gwna’r corff ei waith bron bob amser. Yn gyntaf mae’n agor y peth, drwy ychwanegu ocsigen ato, neu ei dynnu oddi arno, neu ei hollti â dŵr. Mae hynny’n gwneud math o ddolen. Yna mae’n cydio yn y ddolen ac yn cysylltu rhywbeth o’i eiddo’i hun, ac allan ag ef. Cam un a cham dau oedd ei enwau arnynt, ac mae pawb sy’n astudio moddion wedi’u dysgu byth er hynny.[[cl,jn]]",
    "## St Mary’s",
    "Ef oedd yr Athro Biocemeg cyntaf a fu gan Ysgol Feddygol Ysbyty St Mary’s erioed.[[cl]] Yn Paddington, Llundain, y mae’r ysbyty. Hwn oedd yr un ysbyty lle’r oedd Alexander Ure, a roddodd gynnig ar yr asid bensöig, yn un o’r meddygon cyntaf.[[cl]]",
    "Bu yno hyd 1976, ac i’r lle hwnnw yr oedd pawb am fynd.[[cl]] Dôi cemegwyr ifanc ato ac âi’r rheini i ffwrdd yn athrawon. Aeth Dennis Parke oddi wrtho i’r gadair yn Surrey. Roedd Ken Dodgson, a fu’n fyfyriwr iddo yn Lerpwl, yng Nghaerdydd, a daeth yn bennaeth yr adran. Felly am dros ddeng mlynedd ar hugain roeddent yn gwneud yr un gwaith yn y ddinas lle’r oedd Williams wedi’i ddechrau.[[cl]]",
    "Datryswyd un o’r hen bosau yn y blynyddoedd hynny, ac roedd yntau yno i glywed. Roedd dau ddyn yng Nghaeredin, Geoffrey Dutton ac Ian Storey, am wybod sut y mae’r corff yn gwneud y cysylltu. Ar 21 Chwefror 1950 cawsant rywbeth mewn iau o ladd-dy a barai iddo ddigwydd mewn llestr gwydr. Dywedasant hynny wrth y Gymdeithas Fiocemegol fis Tachwedd. Gwyddai Williams ar unwaith beth oedd ei werth. Roeddent wedi cael hyd i beth mawr, meddai.[[cl]] Yr un cysylltu ydoedd ag y bu ef yn gweithio arno yng Nghaerdydd gyda’r camffor a’r cŵn.",
    "Dôi â phobl at ei gilydd hefyd. Rhwng 1949 ac 1954 bu cyfarfod ar ôl cyfarfod yn Llundain a Lerpwl, ar y nerfau, ar liwiau anifeiliaid, ar gemeg pysgod, a llywiodd yntau’r darlithoedd drwy’r wasg yn llyfrau.[[wl]]",
    "Gwyddai nad oedd teitl ei lyfr yn hollol gywir. Tynnu’r gwenwyn allan yw ystyr dadwenwyno, ac nid felly y mae bob amser. Nid yw’r corff yn gwybod beth a roddwyd iddo. Mae’n gwneud yr un pethau i wenwyn ag i foddion, ac ambell dro mae’n cymryd rhywbeth diniwed ac yn ei wneud yn beryglus.[[cl]] Dywedodd hynny ym mharagraff olaf yr ail argraffiad, yn 1959. Os oedd y peth yn hollol ddieithr i’r corff, ysgrifennodd, mater o siawns i raddau helaeth oedd a gâi’r corff ei amddiffyn rhagddo ai peidio.[[cl]]",
    "## Thalidomid",
    "Cyffur o’r Almaen i beri i bobl gysgu oedd thalidomid. Fe’i gwerthwyd ym Mhrydain o 1958, a Distaval oedd un o’i enwau. Fe’i rhoddid at annwyd ac at y cyfog a gaiff merched yn gynnar mewn beichiogrwydd. Dywedai’r hysbyseb y gellid ei roi’n gwbl ddiogel i ferched beichiog.[[sm]]",
    "Roedd y gwneuthurwyr wedi rhoi cynnig arno ar anifeiliaid, a chael mai prin y gallent roi digon ohono i ladd un. Cymerasant fod hynny’n golygu ei fod yn ddiniwed. Gwerthwyd ef yn yr Almaen heb bapur meddyg, ac ymhen amser fe’i gwerthid mewn 46 o wledydd dan 37 o enwau.[[sm]]",
    "Ond nid oedd dim profion wedi’u gwneud gyda merched beichiog.[[sm]] Yn 1961 ysgrifennodd meddyg o Awstralia, William McBride, at y Lancet, ac ar 2 Rhagfyr tynnwyd ef oddi ar y farchnad ym Mhrydain.[[sm]] Roedd dros ddeng mil o fabanod ledled y byd wedi cael niwed ganddo cyn eu geni. Bu farw tua’u hanner o fewn misoedd. Roedd un dabled yn ddigon.[[sm]]",
    "Bu’n rhaid i’r teuluoedd ymladd am flynyddoedd i gael iawn. Sefydlasant y Thalidomide Society yn 1962, ac mae’n dal wrth ei gwaith.[[sm]]",
    "Roedd yn rhaid i rywun ddarganfod sut y gallai tabled wneud y fath beth, a rhoddodd Williams ei labordy ar waith. Daeth Robert Smith yn ôl o America yn 1962 i swydd yn St Mary’s, a rhoddodd Williams thalidomid iddo i weithio arno.[[cl]]",
    "Y cwestiwn oedd yr un y bu’n ei ofyn ers Heol Casnewydd. I ble’r aiff, ac yn beth y try? Mae thalidomid yn chwalu’n hawdd iawn. Gwna deulu cyfan o sylweddau eraill. Ai’r cyffur a wnâi’r niwed, ynteu un o’r rheini?[[ra,rb]]",
    "Rhoesant farc arno â charbon ymbelydrol, fel y gallent ei ddilyn, a’i roi i gwningod a oedd yn cario rhai bach. Cawsant hyd iddo yn y rhai heb eu geni, ynghyd â saith o’r pethau y mae’n chwalu iddynt, fwy na diwrnod ar ôl un dos.[[ra]] Wedyn rhoesant y darnau ar eu pennau eu hunain. Cyrhaeddodd y rheini’r rhai heb eu geni hefyd.[[rb]] Pwysasant y peth, a’r hyn a ysgrifennwyd ganddynt yn 1967 oedd yr ymddangosai mai o thalidomid ei hun y dôi’r niwed, ac nid o’r un o’r pethau y mae’n chwalu iddynt.[[rb]]",
    "Dywed John Caldwell, a fu â gofal yr un labordy’n ddiweddarach, i’r gwaith ar thalidomid wneud llawer iawn i godi’r holl bwnc i’r lle sydd iddo heddiw.[[cl]]",
    "## Pam yr Astudir Moddion",
    "Newidiwyd y gyfraith. Arweiniodd thalidomid at Ddeddf Meddyginiaethau 1968 ac, bedair blynedd ynghynt, at Gynllun y Cerdyn Melyn. Gallai meddygon ei ddefnyddio i roi gwybod am sgil-effeithiau posibl. Heddiw gall unrhyw un gyflwyno adroddiad.[[sm]]",
    "Ac roedd rhywbeth i’w ddysgu am anifeiliaid. Gellir rhoi cynnig ar gyffur ar lygoden fawr, heb iddo wneud dim niwed iddi. Ond nid yw llygoden fawr yn newid y cyffur yn y ffordd y gwna dyn. Yn 1970 rhoddodd Williams a dau arall amffetamin i ddynion, i fwncïod, milgwn, llygod mawr, cwningod, llygod a moch cwta, ac edrych beth a ddaeth ohono. Roedd y milgi’n debyg i’r dyn. Nid oedd y gwningen yn debyg i ddim arall, na’r llygoden fawr chwaith.[[am]] Cyhoeddodd ei labordy dros ddeg ar hugain o bapurau o’r math hwnnw. Rhoesant reswm i bobl dros ddewis un anifail ac nid un arall pan fydd yn rhaid profi moddion newydd.[[cl]]",
    "Nid yw’r cwestiwn erioed wedi diflannu. Yn yr Unol Daleithiau, mae’r Weinyddiaeth Bwyd a Chyffuriau yn gofyn i wneuthurwyr cyffuriau chwilio am sylweddau y mae’r corff dynol yn eu gwneud o gyffur ond nad yw’r anifeiliaid prawf yn eu gwneud, neu y maent yn eu gwneud mewn symiau llai. Os oes pryder ynghylch diogelwch un o’r sylweddau hynny, efallai y bydd angen ei brofi ar wahân.[[fd]]",
    "Nid yw pobl i gyd yr un fath chwaith. Byddent yn rhoi cynnig ar bethau arnynt eu hunain yn St Mary’s. Un diwrnod ym mis Mai 1975 cymerodd pump ohonynt gyffur at bwysedd gwaed. Ychydig iawn a deimlodd pedwar. Aeth Robert Smith yn benysgafn, ac ni allai sefyll. Prin yr oedd ei gorff wedi newid y cyffur o gwbl.[[cl]] Rhoesant gynnig arno ar bedwar ar ddeg a phedwar ugain o bobl, a chael wyth oedd yr un fath ag ef.[[cl]] Mae’n rhedeg mewn teuluoedd. Am help gyda hynny aethant at David Price Evans o Lerpwl, a oedd wedi dangos y peth â chyffur arall flynyddoedd ynghynt. Ef oedd y Cymro Cymraeg arall, a chyfaill Williams.[[cl]] Dilyn gwaith fel hwnnw y mae’r meddygon sydd bellach yn dewis moddion i weddu i enynnau’r claf.[[cl]]",
    "## RT",
    "Ymddeolodd yn 1976, a thair blynedd yn unig a gafodd.[[cl]] Bu farw ar 29 Rhagfyr 1979. Deg a thrigain oed oedd ef.[[rs]] Roedd ei enw ar bron i bedwar cant o bapurau.[[jn]] Ysgrifennwyd ei hanes i’r Gymdeithas Frenhinol gan Albert Neuberger, a chan Robert Smith, yr un a aethai’n benysgafn.[[rs,cl]]",
    "Mae cymdeithas bellach i’r bobl sy’n astudio beth a wna’r corff â sylweddau dieithr. Mae’n rhoi gwobr i’r goreuon ohonynt, a gwobr R. T. Williams yw honno.[[ix]] I Scott Obach yr aeth yn 2025.[[ix]]",
    "R. Tecwyn Williams a ysgrifennodd ar flaen y llyfr, a’r enw Cymraeg yn llawn.[[wl]] Ganed ef mewn tref lo a oedd yn gorfod anfon dros y mynyddoedd am ei dŵr, a dechreuodd yng Nghaerdydd ag un asid nad oedd neb wedi edrych arno’n iawn. Gofynnodd yr un cwestiwn plaen am dros ddeugain mlynedd. Mae’r bobl sy’n gwneud moddion yn gorfod ei ofyn o hyd. I ble’r aiff, ac yn beth y try?[[cl,fd]]",
])

STORY = dict(id="richard-tecwyn-williams", era="modern", art="book", mins=12, figs=FIGS, people=[], places=[],
  links=[("place-welsh-national-school-of-medicine.html", "Welsh National School of Medicine", "Ysgol Feddygol Genedlaethol Cymru"),
         ("person-david-brunt.html", "David Brunt", "David Brunt"), ("topic-science.html", "Science in Wales", "Gwyddoniaeth yng Nghymru")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Tecwyn Williams was born at Abertillery in 1909. He asked what the body does with a medicine once it has been swallowed, and he turned the answer into a science. After thalidomide his laboratory in London had to find out how one tablet could do such harm.",
  sumCy="Yn Abertyleri yn 1909 y ganed Tecwyn Williams. Gofynnodd beth a wna’r corff â moddion ar ôl eu llyncu, a throdd yr ateb yn wyddoniaeth. Wedi thalidomid bu’n rhaid i’w labordy yn Llundain ddarganfod sut y gallai un dabled wneud y fath niwed.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"richard-tecwyn-williams": dict(cy_slug="richard-tecwyn-williams", picture="c:Grays Colliery, Abertillery (4641438).jpg",
    related=["sir-william-james-thomas"], subjects=["modern"], dwb=[],
    refs=[
      (_O, "John Caldwell", "Drug metabolism and pharmacogenetics: the British contribution to fields of international significance", "British Journal of Pharmacology, 2006",
       "The best free account of his work.", "Yr hanes rhydd gorau o’i waith.", _CL),
      (_O, "Albert Neuberger and R. L. Smith", "Richard Tecwyn Williams, 20 February 1909 – 29 December 1979", "Biographical Memoirs of Fellows of the Royal Society, 1982",
       "His life, by two who knew the work.", "Ei fywyd, gan ddau a adwaenai’r gwaith.", _RS),
      (_O, "A. W. Jones", "Profiles in drug metabolism and toxicology: Richard Tecwyn Williams (1909–1979)", "Drug Metabolism Reviews, 2015",
       "The summary, free to read.", "Y crynodeb, am ddim i’w ddarllen.", _JN),
      (_O, "S. Mitchell and R. Waring", "Richard Tecwyn Williams: the Birmingham years (1934–1942)", "Xenobiotica, 2026",
       "How he found his subject.", "Sut y daeth o hyd i’w bwnc.", _MW),
      (_B, "R. Tecwyn Williams", "Detoxication Mechanisms", "Chapman & Hall, London, 1947; second edition 1959",
       "The book itself.", "Y llyfr ei hun.", _WL),
      (_W, "Science Museum", "Thalidomide", "Science Museum, London",
       "The drug, the families and the change in the law.", "Y cyffur, y teuluoedd a’r newid yn y gyfraith.", _SM),
    ])}
