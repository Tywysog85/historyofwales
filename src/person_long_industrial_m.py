"""The fuller person pages of the Blue Books long read (src/bluebooks.py, 19 November 2026): Ieuan Gwynedd, Jane Williams
(Ysgafell) and R. J. Derfel, asked for by Ifan ("Yes they get their own pages"). See src/person_long.py for the format.
Every source was read before it went in (EDITORIAL.md, "Sources beside the claims"): biography.wales, library.wales,
peoplescollection.wales, nation.cymru and cardiff.ac.uk through web search (the cloud cannot open them); the bb-* and g32-*
chips are in src/bluebooks.py and src/proper_g32.py. Nothing negative about the figures of Welsh history; no Wikipedia.
Left out because no good source was found: the titles of Derfel's early books of verse, Ieuan Gwynedd's reason for leaving
Tredegar, and a title of Jane Williams's often given as a children's book of 1856. Her book of verse fables (1862) is left
out because of its title (the site never calls the Welsh Celtic).
"""
from refs import JOHN_DAVIES
from refs2 import DWB
from bluebooks import FIGS as _BF, PFIGS as _PF

CITES = {}
LONG = {}

_TYSON = ("b", "Gwyneth Tyson Roberts", "The Language of the Blue Books: The Perfect Instrument of Empire", "University of Wales Press, 1998",
          "The reports, their witnesses and the Welsh replies.", "Yr adroddiadau, eu tystion ac atebion y Cymry.")
_BRAD = ("b", "Prys Morgan (ed.)", "Brad y Llyfrau Gleision: Ysgrifau ar Hanes Cymru", "Gwasg Gomer, 1991",
         "Essays in Welsh on the Blue Books and the stir they caused.", "Ysgrifau ar y Llyfrau Gleision a’r cynnwrf a achoswyd ganddynt.")
_JANE = ("b", "Gwyneth Tyson Roberts", "Jane Williams (Ysgafell)", "University of Wales Press, 2020",
         "The first full study of her life and work.", "Yr astudiaeth lawn gyntaf o’i bywyd a’i gwaith.")
_CWYN = ("b", "R. J. Derfel, ed. D. Ben Rees", "Cwyn y Gweithwyr a Cherddi Eraill", "Melin Bapur, 2025",
         "His poems in print again, the first such book for over a century.", "Ei gerddi mewn print eto, y llyfr cyntaf o’r fath ers dros ganrif.")


def _c(key, short, t, by, en, cy, url, url_cy=None):
    d = dict(short=short, t=t, by=by, note=(en, cy), url=url)
    if url_cy:
        d["url_cy"] = url_cy
    else:
        d["lang"] = "en"
    CITES[key] = d


_DWB = ("Dictionary of Welsh Biography", "Y Bywgraffiadur")
_NLWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_c("pg-dwb-ieuan-life", _DWB, "JONES, EVAN (Ieuan Gwynedd; 1820 - 1852), Independent minister, and journalist", _NLWB,
   "Born 5 September 1820 at Bryn Tynoriad near Dolgellau, one of the six children of Evan and Catherine Jones; he entered Brecon College in 1841 and was ordained minister of Saron Independent chapel, Tredegar, in July 1845; in March 1848 he went to Cardiff to edit The Principality, but resigned in September because he and the publisher differed on accepting government grants for schools, and the next month joined The Standard of Freedom in London, published by John Cassell; he edited Y Gymraes and the quarterly Adolygydd; he died at Cardiff on 23 February 1852 and was buried at Groes-wen.",
   "Ganed 5 Medi 1820 ym Mryn Tynoriad ger Dolgellau, yn un o chwech o blant Evan a Catherine Jones; aeth i Goleg Aberhonddu yn 1841 ac fe’i hordeiniwyd yn weinidog capel Annibynnol Saron, Tredegar, ym mis Gorffennaf 1845; ym mis Mawrth 1848 aeth i Gaerdydd i olygu The Principality, ond ymddiswyddodd ym mis Medi am fod ef a’r cyhoeddwr yn anghytuno ar dderbyn grantiau’r llywodraeth i ysgolion, a’r mis wedyn ymunodd â The Standard of Freedom yn Llundain, a gyhoeddid gan John Cassell; golygodd Y Gymraes a’r Adolygydd chwarterol; bu farw yng Nghaerdydd ar 23 Chwefror 1852 a’i gladdu yn y Groes-wen.",
   "https://biography.wales/article/s-JONE-EVA-1820", "https://bywgraffiadur.cymru/article/c-JONE-EVA-1820")
_c("pg-pcw-ieuan", ("People’s Collection Wales", "Casgliad y Werin Cymru"), "Evan Jones (Ieuan Gwynedd)", ("People’s Collection Wales", "Casgliad y Werin Cymru"),
   "In the great temperance revival he signed the pledge and was an early member of the society at Brithdir; he was an avid supporter of temperance and a dedicated Nonconformist; he took a leading part in the protest against what the vicar of Aberdare had told the commissioners of 1847; he was pastor of the Welsh Congregational church at Tredegar from 1845.",
   "Yn y diwygiad dirwest mawr llofnododd yr ardystiad ac roedd yn un o aelodau cyntaf y gymdeithas ym Mrithdir; roedd yn gefnogwr brwd i ddirwest ac yn Anghydffurfiwr selog; cymerodd ran flaenllaw yn y brotest yn erbyn yr hyn a ddywedodd ficer Aberdâr wrth gomisiynwyr 1847; bu’n weinidog eglwys Gynulleidfaol Gymraeg Tredegar o 1845.",
   "https://www.peoplescollection.wales/items/2042316")
_c("pg-nlw-facts", ("National Library of Wales", "Llyfrgell Genedlaethol Cymru"), "Facts, Figures and Statements in Illustration of the Dissent and Morality of Wales: an Appeal to the English People",
   ("National Library of Wales, digital exhibition: the Blue Books reports", "Llyfrgell Genedlaethol Cymru, arddangosfa ddigidol: adroddiadau’r Llyfrau Gleision"),
   "Ieuan Gwynedd’s pamphlet of 1849, addressed to the people of England, answering the reports of 1847 with facts and figures on the chapels and the morals of Wales.",
   "Pamffled Ieuan Gwynedd yn 1849, at bobl Lloegr, yn ateb adroddiadau 1847 â ffeithiau a ffigurau am gapeli a moesau Cymru.",
   "https://www.library.wales/discover-learn/digital-exhibitions/books/the-blue-books-reports/facts-figures-and-statements-of-illustration-of-the-dissent-and-morality-of-wales-an-appeal-to-the-english-people")
_c("pg-dwb-jane-life", _DWB, "WILLIAMS, JANE (Ysgafell; 1806 - 1885), Welsh historian and miscellaneous writer", _NLWB,
   "Born in Chelsea, the daughter of a naval office official; because of weak health she spent the first half of her life at Neuadd Felen near Talgarth; from 1856 she lived in London; she died on 15 March 1885 and was buried in Brompton cemetery; she edited the Literary Remains of Carnhuanawc and wrote a history of Wales.",
   "Ganed yn Chelsea, yn ferch i swyddog yn swyddfa’r llynges; oherwydd gwendid ei hiechyd treuliodd hanner cyntaf ei hoes yn Neuadd Felen ger Talgarth; o 1856 bu’n byw yn Llundain; bu farw ar 15 Mawrth 1885 a’i chladdu ym mynwent Brompton; golygodd Literary Remains Carnhuanawc ac ysgrifennodd hanes Cymru.",
   "https://biography.wales/article/s-WILL-JAN-1806", "https://bywgraffiadur.cymru/article/c-WILL-JAN-1806")
_c("pg-dwb-betsi", _DWB, "DAVIS, ELIZABETH (BETSI CADWALADR) (1789 - 1860), nurse and traveller", _NLWB,
   "Nearly all that is known in detail of her life comes from the Autobiography of Elizabeth Davis, a Balaclava Nurse (two volumes, London, 1857), compiled by Jane Williams (Ysgafell) from notes of her conversation.",
   "Daw bron y cyfan a wyddys yn fanwl am ei bywyd o’r Autobiography of Elizabeth Davis, a Balaclava Nurse (dwy gyfrol, Llundain, 1857), a luniwyd gan Jane Williams (Ysgafell) o nodiadau o’i sgwrs.",
   "https://biography.wales/article/s12-DAVI-ELI-1789")
_c("pg-orlando-jane", ("Orlando, Cambridge", "Orlando, Caergrawnt"), "Jane Williams", ("Orlando: Women’s Writing in the British Isles, Cambridge University Press", "Orlando: Women’s Writing in the British Isles, Gwasg Prifysgol Caergrawnt"),
   "Her Miscellaneous Poems came out privately in 1824; her poetry, a reply to the Blue Books, the autobiography of Betsi Cadwaladr, a history of Wales, a life of Carnhuanawc, and The Literary Women of England (Saunders, Otley, 1861), with a biographical epitome of all the most eminent to the year 1700.",
   "Cyhoeddwyd ei Miscellaneous Poems yn breifat yn 1824; ei barddoniaeth, ateb i’r Llyfrau Gleision, hunangofiant Betsi Cadwaladr, hanes Cymru, buchedd Carnhuanawc, a The Literary Women of England (Saunders, Otley, 1861), gydag epitome bywgraffyddol o’r holl rai amlycaf hyd 1700.",
   "https://orlando.cambridge.org/index.php/profiles/willja")
_c("pg-uwp-jane", ("University of Wales Press", "Gwasg Prifysgol Cymru"), "Jane Williams (Ysgafell)", ("Gwyneth Tyson Roberts, University of Wales Press, 2020", "Gwyneth Tyson Roberts, Gwasg Prifysgol Cymru, 2020"),
   "The first full-length study of her life and work: poetry, fiction, a riposte to the 1847 Blue Books, the ‘autobiography’ of Betsi Cadwaladr, a history of Wales, a biography of the historian and patriot Carnhuanawc, and a history of women’s writing in English.",
   "Yr astudiaeth hyd llawn gyntaf o’i bywyd a’i gwaith: barddoniaeth, ffuglen, ateb i Lyfrau Gleision 1847, ‘hunangofiant’ Betsi Cadwaladr, hanes Cymru, bywgraffiad yr hanesydd a’r gwladgarwr Carnhuanawc, a hanes ysgrifennu menywod yn Saesneg.",
   "https://www.uwp.co.uk/book/jane-williams-ysgafell")
_c("pg-dwb-derfel-life", _DWB, "DERFEL, ROBERT JONES (1824 - 1905), poet and socialist", _NLWB,
   "Born Robert Jones on 24 July 1824 between Llandderfel and Bethel, Merioneth; a travelling salesman for a Manchester firm, he was a lay preacher among the Baptists; about 1865, when he gave up preaching, he used his savings to buy a Welsh bookshop in Manchester with a printing press attached; under the influence of Robert Owen’s books he became a socialist; one of the founders in 1890 of the Manchester and District Fabian Society; he published some 800 poems in Welsh, 500 in English and more than 50 other works; he died in Manchester on 17 December 1905, aged 81.",
   "Ganed Robert Jones ar 24 Gorffennaf 1824 rhwng Llandderfel a Bethel, Meirionnydd; yn drafaeliwr i gwmni ym Manceinion, bu’n bregethwr lleyg gyda’r Bedyddwyr; tua 1865, pan roes y gorau i bregethu, defnyddiodd ei gynilion i brynu siop lyfrau Gymraeg ym Manceinion a gwasg argraffu ynghlwm wrthi; dan ddylanwad llyfrau Robert Owen daeth yn sosialydd; un o sefydlwyr Cymdeithas Ffabiaid Manceinion a’r Cylch yn 1890; cyhoeddodd tua 800 o gerddi yn Gymraeg, 500 yn Saesneg a mwy na 50 o weithiau eraill; bu farw ym Manceinion ar 17 Rhagfyr 1905, yn 81 oed.",
   "https://biography.wales/article/s-DERF-JON-1824", "https://bywgraffiadur.cymru/article/c-DERF-JON-1824")
_c("pg-nation-derfel", ("Nation.Cymru, 2025", "Nation.Cymru, 2025"), "The Exiled Radical: the poetry of R. J. Derfel", ("Nation.Cymru, 2 August 2025", "Nation.Cymru, 2 Awst 2025"),
   "His poetry matters above all for what it says; most of it is in rhyming couplets, and his influence can be traced in later poets; his hymn ‘Dragwyddol Hollalluog Iôr’ carries his message in a religious setting; Melin Bapur’s Cwyn y Gweithwyr a Cherddi Eraill, with an introduction by D. Ben Rees, is the first book of his verse for over a century.",
   "Mae ei farddoniaeth yn bwysig yn anad dim am yr hyn a ddywed; cwpledi odl yw’r rhan fwyaf ohoni, a gellir olrhain ei ddylanwad ar feirdd diweddarach; mae ei emyn ‘Dragwyddol Hollalluog Iôr’ yn cario ei neges mewn cyd-destun crefyddol; Cwyn y Gweithwyr a Cherddi Eraill gan Melin Bapur, gyda rhagymadrodd gan D. Ben Rees, yw’r llyfr cyntaf o’i gerddi ers dros ganrif.",
   "https://nation.cymru/feature/the-exiled-radical-the-poetry-of-rj-derfel/")
_c("pg-cardiff-derfel", ("Cardiff University", "Prifysgol Caerdydd"), "Uncovered: the lost pioneers of Welsh socialism", ("Cardiff University news (research by Dr Martin Wright)", "Newyddion Prifysgol Caerdydd (ymchwil Dr Martin Wright)"),
   "From Manchester R. J. Derfel wrote pamphlets and newspaper articles in Welsh to win his countrymen to socialism, and he was among the first Welsh socialists to think about how Welsh nationhood and socialism belong together.",
   "O Fanceinion ysgrifennodd R. J. Derfel bamffledi ac erthyglau papur newydd yn Gymraeg i ennill ei gyd-wladwyr i sosialaeth, ac roedd ymhlith y sosialwyr Cymreig cyntaf i ystyried sut y perthyn cenedligrwydd Cymru a sosialaeth i’w gilydd.",
   "https://www.cardiff.ac.uk/news/view/688810-uncovered-the-lost-pioneers-of-welsh-socialism")

_c("pg-dwb-mjw", _DWB, "WILLIAMS, MARIA JANE (Llinos; 1795 - 1873), musician and collector of folk songs", _NLWB,
   "Maria Jane Williams of Aberpergwm, Glamorgan (1795–1873), singer and collector of the folk songs of Glamorgan; often confused with her contemporary Jane Williams (Ysgafell).",
   "Maria Jane Williams o Aberpergwm, Morgannwg (1795–1873), cantores a chasglwr caneuon gwerin Morgannwg; fe’i cymysgir yn aml â’i chyfoes Jane Williams (Ysgafell).",
   "https://biography.wales/article/s12-WILL-JAN-1795")
_c("pg-nlw-derfel-mss", ("National Library of Wales", "Llyfrgell Genedlaethol Cymru"), "Robert Jones Derfel manuscripts (NLW MSS 23440–23462)", ("National Library of Wales Archives and Manuscripts", "Archifau a Llawysgrifau Llyfrgell Genedlaethol Cymru"),
   "The papers of R. J. Derfel (1824–1905), poet and socialist, in the National Library of Wales, NLW MSS 23440–23462.",
   "Papurau R. J. Derfel (1824–1905), bardd a sosialydd, yn Llyfrgell Genedlaethol Cymru, LlGC Llsgr. 23440–23462.",
   "https://archives.library.wales/index.php/robert-jones-derfel-mss")

# ---------------------------------------------------------------- Ieuan Gwynedd
LONG["ieuan-gwynedd"] = dict(
    en=[
        "Evan Jones, known to Wales by his bardic name Ieuan Gwynedd, lived only thirty-one years. In that short life he became the first and bravest defender of his country against the Blue Books of 1847, answering their charges fact by fact, and he gave the women of Wales a magazine of their own. He is one of the quiet heroes of the history of Wales.",
        "|| Born | 5 September 1820, Bryn Tynoriad, near Dolgellau[[cite:pg-dwb-ieuan-life]]",
        "|| Work | Independent minister, journalist and poet[[cite:g32-dwb-ieuan]]",
        "|| Great work | His defence of Wales against the Blue Books, 1847–49[[cite:g32-dwb-ieuan]]",
        "|| Founded | Y Gymraes, a Welsh monthly for women, January 1850[[cite:bb-dnb-ieuan]]",
        "|| Died | 23 February 1852, Cardiff; buried at Groes-wen[[cite:pg-dwb-ieuan-life]]",
        "## A boy from Meirionnydd",
        "Evan Jones was born on 5 September 1820 at Bryn Tynoriad, a farm near Dolgellau, one of the six children of Evan and Catherine Jones.[[cite:pg-dwb-ieuan-life]] He grew up among the hills of Meirionnydd, in a Welsh-speaking home and a Welsh-speaking chapel, and his bardic name, Ieuan Gwynedd, carried the name of the old kingdom of the north.",
        "!! home",
        "As a young man he was swept up in the great temperance revival that ran through Wales. He signed the pledge and was one of the first members of the temperance society at Brithdir, and all his life he spoke up for sober homes and for the chapels that built them.[[cite:pg-pcw-ieuan]]",
        "## Brecon and Tredegar",
        "He felt the call to preach. In September 1841 he entered the Independent college at Brecon, and in July 1845 he was ordained minister of Saron, the Welsh Independent chapel at Tredegar.[[cite:pg-dwb-ieuan-life,pg-pcw-ieuan]] Tredegar was an iron town, crowded with families who had come from every corner of Wales to work at the furnaces, and the chapel was the heart of its Welsh life. When he left the pastorate, the people of Saron held a meeting to thank him, sorry to see him go.[[cite:pg-pcw-ieuan]]",
        "## The answer to the Blue Books",
        "In 1847 the government’s commissioners published their reports on education in Wales, the Blue Books. They called the Welsh ignorant and immoral, blamed the chapels and the language, and slandered the women of Wales.[[cite:g32-bbc-langedu,wn-nlw-bluebooks]] Ieuan Gwynedd answered them more fully than anyone. The Dictionary of Welsh Biography calls his defence of Welsh Nonconformity the outstanding work of his life.[[cite:g32-dwb-ieuan]]",
        "The inquiry had been asked for by William Williams, the Welsh-born MP for Coventry, and carried out by three young English barristers, Lingen, Symons and Johnson, Anglicans who spoke no Welsh. Much of their evidence came from the Anglican clergy, in a country where most people worshipped in Welsh in the chapels.[[cite:g32-dwb-wwilliams,wn-nlw-bluebooks,g32-bbc-langedu]] To a young chapel minister who knew the Sunday schools from the inside, the reports read like a portrait of a country he did not recognise.",
        "He did not answer with anger alone. He gathered facts. He wrote for the Shrewsbury Chronicle, Yr Amserau, The Nonconformist, John Bull and the Monmouthshire Merlin, so that readers in England as well as Wales would hear the other side, and every article rested on a careful study of the facts.[[cite:g32-dwb-ieuan]] He took a leading part in the protest against what the vicar of Aberdare had told the commissioners about his own parish.[[cite:pg-pcw-ieuan]]",
        "In 1848 he published A Vindication of the Educational and Moral Condition of Wales, in answer to William Williams, the Welsh MP whose motion had begun the inquiry. In 1849 came Facts, Figures, and Statements in Illustration of the Dissent and Morality of Wales, an appeal to the people of England, setting out in numbers what the chapels had done for the country.[[cite:g32-dwb-ieuan,pg-nlw-facts]]",
        "William Williams had written a Letter to Lord John Russell, the prime minister, in 1848, and it was that letter Ieuan Gwynedd answered.[[cite:g32-dwb-wwilliams]] He answered it with respect, as one Welshman to another, but firmly: Wales did not need to be made English to be made good. Williams himself never stopped caring for his country, and in later years promised £1,000 towards a university for Wales.[[cite:g32-dwb-wwilliams]]",
        "!! evils",
        "## Cardiff and London",
        "He was a journalist as well as a minister. In March 1848 he went to Cardiff to edit The Principality. He left it that September on a point of principle: he and the publisher could not agree whether schools should take grants from the government, and Ieuan believed the chapels should keep their schools free of the state. The next month he joined the staff of The Standard of Freedom in London, published by John Cassell.[[cite:pg-dwb-ieuan-life]]",
        "## Y Gymraes",
        "Ieuan Gwynedd knew that the women of Wales had been the worst slandered of all, and that they had no paper of their own in which to answer. In January 1850, under the patronage of Lady Llanover, he began Y Gymraes, ‘The Welshwoman’, a monthly magazine for the women of Wales, and he edited it himself.[[cite:bb-dnb-ieuan,g32-dwb-ieuan]] He also edited the quarterly Adolygydd.[[cite:pg-dwb-ieuan-life]]",
        "Neither paper made money, and both were taken over within two years by D. Rees of Llanelli, who would have kept Ieuan on as joint editor.[[cite:pg-dwb-ieuan-life]] But Y Gymraes had shown the way. Later magazines for Welsh women, and the long tradition of Welsh women writing for one another, owe something to the young minister from Dolgellau.",
        "His patron, Lady Llanover, Gwenynen Gwent, was the great champion of Welsh music, dress and language in Gwent, and her help gave the magazine a start that a poor minister could never have given it alone.[[cite:bb-dnb-ieuan]] Together they answered the worst slander in the Blue Books in the best way possible: by letting the women of Wales read and write for themselves, in their own language.",
        "## A short life, a long memory",
        "Ieuan Gwynedd had been ill with consumption for years, and he worked on through it. He died at Cardiff on 23 February 1852, only thirty-one years old, and he was buried at Groes-wen, the old chapel on the hillside above Caerphilly.[[cite:pg-dwb-ieuan-life]] The women of Wales did not forget what he had done for them. They gave their pennies for the monument raised over his grave.[[cite:bb-dnb-ieuan]]",
        "!! grave",
        "His name lives on. His writings were gathered after his death, and his story is told again in my long read on the Blue Books, where he stands beside Jane Williams (Ysgafell), Thomas Phillips and R. J. Derfel as one of the voices that answered the commissioners. When the reports called Wales ignorant, a minister from Meirionnydd answered them with facts, and when they slandered the women of Wales, he gave those women a voice of their own.",
        "I think his life is a lesson in how to answer an insult. He did not shout. He counted, he checked and he printed, in English as well as Welsh, so that no fair-minded reader could say Wales had not been heard. And when he had answered the charge against the women of Wales, he went one better, and gave them a magazine of their own.",
    ],
    cy=[
        "Bu Evan Jones, a adwaenir gan Gymru wrth ei enw barddol Ieuan Gwynedd, fyw am ddim ond un mlynedd ar ddeg ar hugain. Yn y bywyd byr hwnnw daeth yn amddiffynnwr cyntaf a dewraf ei wlad rhag Llyfrau Gleision 1847, gan ateb eu cyhuddiadau ffaith wrth ffaith, a rhoes i ferched Cymru gylchgrawn o’u heiddo eu hunain. Mae’n un o arwyr tawel hanes Cymru.",
        "|| Ganed | 5 Medi 1820, Bryn Tynoriad, ger Dolgellau[[cite:pg-dwb-ieuan-life]]",
        "|| Gwaith | Gweinidog gyda’r Annibynwyr, newyddiadurwr a bardd[[cite:g32-dwb-ieuan]]",
        "|| Prif waith | Amddiffyn Cymru rhag y Llyfrau Gleision, 1847–49[[cite:g32-dwb-ieuan]]",
        "|| Sefydlodd | Y Gymraes, cylchgrawn misol Cymraeg i ferched, Ionawr 1850[[cite:bb-dnb-ieuan]]",
        "|| Bu farw | 23 Chwefror 1852, Caerdydd; claddwyd yn y Groes-wen[[cite:pg-dwb-ieuan-life]]",
        "## Bachgen o Feirionnydd",
        "Ganed Evan Jones ar 5 Medi 1820 ym Mryn Tynoriad, fferm ger Dolgellau, yn un o chwech o blant Evan a Catherine Jones.[[cite:pg-dwb-ieuan-life]] Fe’i magwyd ymhlith bryniau Meirionnydd, ar aelwyd Gymraeg ac mewn capel Cymraeg, a dygai ei enw barddol, Ieuan Gwynedd, enw hen deyrnas y gogledd.",
        "!! home",
        "Yn ŵr ifanc fe’i cipiwyd gan y diwygiad dirwest mawr a ysgubodd drwy Gymru. Llofnododd yr ardystiad ac roedd yn un o aelodau cyntaf y gymdeithas ddirwest ym Mrithdir, a thrwy gydol ei oes safodd dros aelwydydd sobr a thros y capeli a’u cododd.[[cite:pg-pcw-ieuan]]",
        "## Aberhonddu a Thredegar",
        "Teimlodd yr alwad i bregethu. Ym mis Medi 1841 aeth i goleg yr Annibynwyr yn Aberhonddu, ac ym mis Gorffennaf 1845 fe’i hordeiniwyd yn weinidog Saron, capel Annibynnol Cymraeg Tredegar.[[cite:pg-dwb-ieuan-life,pg-pcw-ieuan]] Tref haearn oedd Tredegar, yn llawn teuluoedd a ddaethai o bob cwr o Gymru i weithio wrth y ffwrneisi, a’r capel oedd calon ei bywyd Cymraeg. Pan adawodd yr eglwys, cynhaliodd pobl Saron gyfarfod i ddiolch iddo, yn flin o’i weld yn mynd.[[cite:pg-pcw-ieuan]]",
        "## Yr ateb i’r Llyfrau Gleision",
        "Yn 1847 cyhoeddodd comisiynwyr y llywodraeth eu hadroddiadau ar addysg yng Nghymru, y Llyfrau Gleision. Galwasant y Cymry’n anwybodus ac anfoesol, beiasant y capeli a’r iaith, a phardduo merched Cymru.[[cite:g32-bbc-langedu,wn-nlw-bluebooks]] Atebodd Ieuan Gwynedd hwy’n llawnach na neb. Geilw’r Bywgraffiadur ei amddiffyniad o Anghydffurfiaeth Cymru yn brif waith ei fywyd.[[cite:g32-dwb-ieuan]]",
        "Gofynnwyd am yr ymchwiliad gan William Williams, yr AS dros Coventry a aned yng Nghymru, ac fe’i cynhaliwyd gan dri bargyfreithiwr ifanc o Saeson, Lingen, Symons a Johnson, Anglicaniaid heb air o Gymraeg. Daeth llawer o’u tystiolaeth gan y clerigwyr Anglicanaidd, mewn gwlad lle’r addolai’r rhan fwyaf o’r bobl yn Gymraeg yn y capeli.[[cite:g32-dwb-wwilliams,wn-nlw-bluebooks,g32-bbc-langedu]] I weinidog ifanc a adwaenai’r ysgolion Sul o’r tu mewn, darllenai’r adroddiadau fel darlun o wlad nad adwaenai.",
        "Nid â dicter yn unig yr atebodd. Casglodd ffeithiau. Ysgrifennodd i’r Shrewsbury Chronicle, Yr Amserau, The Nonconformist, John Bull a’r Monmouthshire Merlin, er mwyn i ddarllenwyr yn Lloegr yn ogystal â Chymru glywed yr ochr arall, a seiliwyd pob erthygl ar astudiaeth ofalus o’r ffeithiau.[[cite:g32-dwb-ieuan]] Cymerodd ran flaenllaw yn y brotest yn erbyn yr hyn a ddywedodd ficer Aberdâr wrth y comisiynwyr am ei blwyf ei hun.[[cite:pg-pcw-ieuan]]",
        "Yn 1848 cyhoeddodd A Vindication of the Educational and Moral Condition of Wales, yn ateb i William Williams, yr AS o Gymro y dechreuodd ei gynnig yr ymchwiliad. Yn 1849 daeth Facts, Figures, and Statements in Illustration of the Dissent and Morality of Wales, apêl at bobl Lloegr, yn gosod allan mewn rhifau yr hyn a wnaethai’r capeli dros y wlad.[[cite:g32-dwb-ieuan,pg-nlw-facts]]",
        "Roedd William Williams wedi ysgrifennu Llythyr at yr Arglwydd John Russell, y prif weinidog, yn 1848, a’r llythyr hwnnw a atebodd Ieuan Gwynedd.[[cite:g32-dwb-wwilliams]] Atebodd ef â pharch, fel un Cymro wrth un arall, ond yn gadarn: nid oedd rhaid gwneud Cymru’n Seisnig i’w gwneud yn dda. Ni pheidiodd Williams ei hun â gofalu am ei wlad, ac mewn blynyddoedd diweddarach addawodd £1,000 tuag at brifysgol i Gymru.[[cite:g32-dwb-wwilliams]]",
        "!! evils",
        "## Caerdydd a Llundain",
        "Roedd yn newyddiadurwr yn ogystal â gweinidog. Ym mis Mawrth 1848 aeth i Gaerdydd i olygu The Principality. Gadawodd ef y mis Medi hwnnw ar fater o egwyddor: ni allai ef a’r cyhoeddwr gytuno a ddylai ysgolion dderbyn grantiau gan y llywodraeth, a chredai Ieuan y dylai’r capeli gadw eu hysgolion yn rhydd o’r wladwriaeth. Y mis wedyn ymunodd â staff The Standard of Freedom yn Llundain, a gyhoeddid gan John Cassell.[[cite:pg-dwb-ieuan-life]]",
        "## Y Gymraes",
        "Gwyddai Ieuan Gwynedd mai merched Cymru a bardduwyd waethaf oll, ac nad oedd ganddynt bapur o’u heiddo eu hunain i ateb ynddo. Ym mis Ionawr 1850, dan nawdd Arglwyddes Llanofer, dechreuodd Y Gymraes, cylchgrawn misol i ferched Cymru, a’i olygu ei hun.[[cite:bb-dnb-ieuan,g32-dwb-ieuan]] Golygodd hefyd yr Adolygydd chwarterol.[[cite:pg-dwb-ieuan-life]]",
        "Ni wnaeth y naill bapur na’r llall elw, a chymerwyd y ddau drosodd o fewn dwy flynedd gan D. Rees o Lanelli, a fyddai wedi cadw Ieuan yn gyd-olygydd.[[cite:pg-dwb-ieuan-life]] Ond roedd Y Gymraes wedi dangos y ffordd. Mae cylchgronau diweddarach i ferched Cymru, a’r traddodiad hir o ferched Cymru’n ysgrifennu i’w gilydd, yn ddyledus i’r gweinidog ifanc o Ddolgellau.",
        "Ei noddwraig, Arglwyddes Llanofer, Gwenynen Gwent, oedd hyrwyddwraig fawr cerddoriaeth, gwisg ac iaith Cymru yng Ngwent, a rhoes ei chymorth gychwyn i’r cylchgrawn na allai gweinidog tlawd byth fod wedi’i roi ar ei ben ei hun.[[cite:bb-dnb-ieuan]] Gyda’i gilydd atebasant sarhad gwaethaf y Llyfrau Gleision yn y ffordd orau bosibl: drwy adael i ferched Cymru ddarllen ac ysgrifennu drostynt eu hunain, yn eu hiaith eu hunain.",
        "## Bywyd byr, cof hir",
        "Bu Ieuan Gwynedd yn wael o’r ddarfodedigaeth ers blynyddoedd, a gweithiodd drwy’r cyfan. Bu farw yng Nghaerdydd ar 23 Chwefror 1852, yn ddim ond un ar ddeg ar hugain oed, a’i gladdu yn y Groes-wen, yr hen gapel ar y llethr uwchben Caerffili.[[cite:pg-dwb-ieuan-life]] Nid anghofiodd merched Cymru yr hyn a wnaethai drostynt. Rhoesant eu ceiniogau at y gofeb a godwyd uwch ei fedd.[[cite:bb-dnb-ieuan]]",
        "!! grave",
        "Mae ei enw’n fyw. Casglwyd ei weithiau wedi ei farw, ac adroddir ei hanes eto yn fy erthygl ar y Llyfrau Gleision, lle saif ochr yn ochr â Jane Williams (Ysgafell), Thomas Phillips ac R. J. Derfel yn un o’r lleisiau a atebodd y comisiynwyr. Pan alwodd yr adroddiadau Gymru’n anwybodus, atebodd gweinidog o Feirionnydd hwy â ffeithiau, a phan bardduwyd merched Cymru, rhoes iddynt lais o’u heiddo eu hunain.",
        "Credaf fod ei fywyd yn wers ar sut i ateb sarhad. Ni waeddodd. Cyfrifodd, gwiriodd ac argraffodd, yn Saesneg yn ogystal â Chymraeg, fel na allai unrhyw ddarllenydd teg ddweud na chlywyd Cymru. A phan atebasai’r cyhuddiad yn erbyn merched Cymru, aeth gam ymhellach, a rhoi iddynt gylchgrawn o’u heiddo eu hunain.",
    ],
    figs={"home": _PF["bryntynoriad"], "evils": _BF["evils"], "grave": _PF["groeswen"]},
    refs=[_TYSON, _BRAD, DWB, JOHN_DAVIES],
)

# ---------------------------------------------------------------- Jane Williams (Ysgafell)
LONG["jane-williams-ysgafell"] = dict(
    en=[
        "Jane Williams wrote under the name of her family’s old home, Ysgafell, near Newtown. A Londoner by birth and a Welshwoman by choice, she learnt the language, wrote a history of Wales, answered the Blue Books in a whole book of her own, and wrote down the life of Betsi Cadwaladr, the nurse of Balaclava, in Betsi’s own words. Without her, most of what is known of Betsi would be lost.",
        "|| Born | 1 February 1806, Chelsea[[cite:bb-dwb-jane]]",
        "|| Family home | Ysgafell, near Newtown, Montgomeryshire[[cite:bb-dwb-jane]]",
        "|| Grew up | Neuadd Felen, near Talgarth[[cite:bb-dwb-jane]]",
        "|| Answer to the Blue Books | Artegall, 1848[[cite:bb-dwb-jane,bb-jackson-jane]]",
        "|| Died | 15 March 1885; buried at Brompton[[cite:pg-dwb-jane-life]]",
        "## From Chelsea to Talgarth",
        "Jane Williams was born on 1 February 1806 in Riley Street, Chelsea, the daughter of David and Eleanor Williams. Her father worked in the naval office in London, but the family came from Montgomeryshire: they descended from Henry Williams of Ysgafell, near Newtown, and it was from that house that Jane later took her pen name.[[cite:bb-dwb-jane,pg-dwb-jane-life]]",
        "Her health was weak, and for the first half of her life she lived not in London but at Neuadd Felen, near Talgarth in Brecknockshire. There, among the hills of the Black Mountains, she learnt Welsh and came to love its poetry and its history.[[cite:bb-dwb-jane]] A volume of her poems was printed privately in 1824, when she was eighteen.[[cite:pg-orlando-jane]]",
        "## Carnhuanawc",
        "In Brecknockshire lived Thomas Price, Carnhuanawc, the vicar of Cwm-du, historian, harpist and champion of the Welsh language, and Jane Williams admired him greatly. After his death she edited his Literary Remains (1854–55), keeping his work for the generations after him, and she wrote his life.[[cite:bb-dwb-jane,pg-uwp-jane]]",
        "Carnhuanawc was born in 1787 near Builth, became vicar of Llanfihangel Cwm-du in 1825, wrote often for the Welsh periodicals and was the star speaker of the eisteddfodau of his day, winning prizes for his essays at Welshpool, Liverpool and Abergavenny.[[cite:pi-carn-dwb]] In keeping his writings together, Jane Williams kept alive the work of one of the great Welsh patriots of the age, and the life she wrote of him is still read.[[cite:pg-uwp-jane]]",
        "## Artegall: her answer to the Blue Books",
        "When the Blue Books came out in 1847, Jane Williams answered them at length. Her book, Artegall; or, Remarks on the Reports of the Commissioners of Inquiry into the State of Education in Wales, was published at Llandovery and London in 1848.[[cite:bb-dwb-jane,bb-jackson-jane]] She named it after Artegall, the knight of justice in Spenser’s Faerie Queene, and justice for Wales was what she asked for.",
        "The reports had gone far beyond the schools. The commissioners had called the Welsh untruthful and idle, blamed the chapels, and taken the old courting custom, caru ar y gwely, as proof that the women of Wales were unchaste.[[cite:g32-bbc-langedu,wn-nlw-bluebooks]] For a woman who had spent half her life among the farms and chapels of Brecknockshire, that was not to be borne.",
        "She took the commissioners’ methods apart and the sweeping verdicts they had drawn, and above all she stood up for the women of Wales, whom the reports had slandered.[[cite:bb-jackson-jane,pg-uwp-jane]] She answered as a scholar, calmly and with the facts, and her book is still read by everyone who studies the Blue Books.",
        "Artegall stood beside the other great answers to the Blue Books: Ieuan Gwynedd’s Vindication of the same year and his Facts, Figures, and Statements of 1849, and Thomas Phillips’s Wales, also of 1849, written by the former mayor of Newport after he had travelled the country to test the reports.[[cite:g32-dwb-ieuan,bb-dwb-phillips]] Between them they showed that Wales could answer for itself, in English as well as in Welsh.",
        "!! evils",
        "## Betsi Cadwaladr, the Balaclava nurse",
        "In 1856 Jane Williams moved to London.[[cite:pg-dwb-jane-life]] There she met an old Welshwoman, Elizabeth Davis, known to Wales as Betsi Cadwaladr, born at Bala in 1789, who had travelled the world and at the age of sixty-five had gone out to nurse the soldiers of the Crimean War. Jane sat with her, listened, and wrote down her story from her own conversation.",
        "The result was The Autobiography of Elizabeth Davis, a Balaclava Nurse, in two volumes, published in London in 1857. The Dictionary of Welsh Biography says that nearly all that is known in detail of Betsi’s life comes from that book.[[cite:pg-dwb-betsi]] Every time Betsi Cadwaladr is remembered today, in a hospital board named after her, in books and on this site, it is Jane Williams who made it possible.",
        "It is a remarkable story, and Jane let Betsi tell it. Born at Penrhiw near Bala in 1789, the daughter of a Methodist preacher who was a friend of Thomas Charles, Betsi went into service in Liverpool, sailed the world from 1820 as maid to captains’ wives, to the West Indies, South America, Australia and the East, and learnt nursing and midwifery on the way. She worked for a year at Guy’s Hospital, and in the autumn of 1854, reading of the battle of the Alma, she insisted on going out at once to care for the wounded.[[cite:pi-betsi-dwb]]",
        "Jane’s book has been printed again in our own time, by Honno, the Welsh women’s press, in 1987 and 2015, so that Betsi’s voice, written down by Jane, can still be heard.[[cite:pi-betsi-dwb]]",
        "## A History of Wales",
        "Her greatest work was a history of her country. A History of Wales Derived from Authentic Sources came out in 1869, a full story of Wales from the earliest times, written from the old sources by a woman who had taught herself to read them.[[cite:bb-dwb-jane]] In 1861 she had also published The Literary Women of England, a history of women’s writing with lives of the most eminent writers up to the year 1700.[[cite:pg-orlando-jane]]",
        "!! portrait",
        "## Remembered",
        "Jane Williams died on 15 March 1885 and was buried in Brompton cemetery in London.[[cite:pg-dwb-jane-life]] For a long time she was half forgotten, and often confused with another Welsh writer of almost the same name, Maria Jane Williams of Aberpergwm (1795–1873), the collector of the folk songs of Glamorgan.[[cite:pg-dwb-mjw]] The two women lived at the same time and loved the same country, but their work was quite different. In 2020 Gwyneth Tyson Roberts published the first full study of her life and work, and she is now read again as one of the women who spoke up for Wales when it was most needed.[[cite:pg-uwp-jane]]",
        "Her part in answering the Blue Books is told in my long read on them, alongside Ieuan Gwynedd, Thomas Phillips and R. J. Derfel. A woman born in Chelsea who chose Wales, learnt its language and wrote its history: I think she deserves to be far better known.",
    ],
    cy=[
        "Ysgrifennai Jane Williams dan enw hen gartref ei theulu, Ysgafell, ger y Drenewydd. Yn Llundeinwraig o ran ei geni ac yn Gymraes o ddewis, dysgodd yr iaith, ysgrifennodd hanes Cymru, atebodd y Llyfrau Gleision mewn llyfr cyfan o’i heiddo ei hun, a chofnododd fywyd Betsi Cadwaladr, nyrs Balaclava, yng ngeiriau Betsi ei hun. Hebddi hi, collid y rhan fwyaf o’r hyn a wyddys am Betsi.",
        "|| Ganed | 1 Chwefror 1806, Chelsea[[cite:bb-dwb-jane]]",
        "|| Cartref y teulu | Ysgafell, ger y Drenewydd, Sir Drefaldwyn[[cite:bb-dwb-jane]]",
        "|| Magwyd | Neuadd Felen, ger Talgarth[[cite:bb-dwb-jane]]",
        "|| Ateb i’r Llyfrau Gleision | Artegall, 1848[[cite:bb-dwb-jane,bb-jackson-jane]]",
        "|| Bu farw | 15 Mawrth 1885; claddwyd yn Brompton[[cite:pg-dwb-jane-life]]",
        "## O Chelsea i Dalgarth",
        "Ganed Jane Williams ar 1 Chwefror 1806 yn Riley Street, Chelsea, yn ferch i David ac Eleanor Williams. Gweithiai ei thad yn swyddfa’r llynges yn Llundain, ond o Sir Drefaldwyn y daeth y teulu: hanent o Henry Williams o Ysgafell, ger y Drenewydd, ac o’r tŷ hwnnw y cymerodd Jane ei henw llenyddol yn ddiweddarach.[[cite:bb-dwb-jane,pg-dwb-jane-life]]",
        "Roedd ei hiechyd yn wan, ac am hanner cyntaf ei hoes nid yn Llundain y bu’n byw ond yn Neuadd Felen, ger Talgarth ym Mrycheiniog. Yno, ymhlith bryniau’r Mynydd Du, dysgodd Gymraeg a dod i garu ei barddoniaeth a’i hanes.[[cite:bb-dwb-jane]] Argraffwyd cyfrol o’i cherddi’n breifat yn 1824, pan oedd yn ddeunaw oed.[[cite:pg-orlando-jane]]",
        "## Carnhuanawc",
        "Ym Mrycheiniog trigai Thomas Price, Carnhuanawc, ficer Cwm-du, hanesydd, telynor a hyrwyddwr y Gymraeg, ac edmygai Jane Williams ef yn fawr. Wedi ei farw golygodd ei Literary Remains (1854–55), gan gadw ei waith i’r cenedlaethau ar ei ôl, ac ysgrifennodd ei fuchedd.[[cite:bb-dwb-jane,pg-uwp-jane]]",
        "Ganed Carnhuanawc yn 1787 ger Llanfair-ym-Muallt, daeth yn ficer Llanfihangel Cwm-du yn 1825, ysgrifennai’n aml i gylchgronau Cymraeg ac ef oedd prif areithiwr eisteddfodau ei ddydd, gan ennill gwobrau am ei draethodau yn y Trallwng, Lerpwl a’r Fenni.[[cite:pi-carn-dwb]] Drwy gadw ei ysgrifeniadau ynghyd, cadwodd Jane Williams waith un o wladgarwyr Cymreig mawr yr oes yn fyw, a darllenir y fuchedd a ysgrifennodd ohono o hyd.[[cite:pg-uwp-jane]]",
        "## Artegall: ei hateb i’r Llyfrau Gleision",
        "Pan ddaeth y Llyfrau Gleision allan yn 1847, atebodd Jane Williams hwy’n helaeth. Cyhoeddwyd ei llyfr, Artegall; or, Remarks on the Reports of the Commissioners of Inquiry into the State of Education in Wales, yn Llanymddyfri a Llundain yn 1848.[[cite:bb-dwb-jane,bb-jackson-jane]] Fe’i henwodd ar ôl Artegall, marchog cyfiawnder yn Faerie Queene Spenser, a chyfiawnder i Gymru oedd yr hyn a geisiai.",
        "Roedd yr adroddiadau wedi mynd ymhell y tu hwnt i’r ysgolion. Galwasai’r comisiynwyr y Cymry’n anonest ac yn ddiog, beio’r capeli, a chymryd yr hen arfer caru, caru ar y gwely, yn brawf fod merched Cymru’n anniwair.[[cite:g32-bbc-langedu,wn-nlw-bluebooks]] I fenyw a dreuliasai hanner ei hoes ymhlith ffermydd a chapeli Brycheiniog, ni ellid goddef hynny.",
        "Datgymalodd ddulliau’r comisiynwyr a’r dyfarniadau ysgubol a dynnwyd ganddynt, ac uwchlaw popeth safodd dros ferched Cymru, a bardduwyd gan yr adroddiadau.[[cite:bb-jackson-jane,pg-uwp-jane]] Atebodd fel ysgolhaig, yn bwyllog ac â’r ffeithiau, ac fe ddarllenir ei llyfr o hyd gan bawb sy’n astudio’r Llyfrau Gleision.",
        "Safai Artegall ochr yn ochr ag atebion mawr eraill i’r Llyfrau Gleision: Vindication Ieuan Gwynedd o’r un flwyddyn a’i Facts, Figures, and Statements yn 1849, a Wales Thomas Phillips, hefyd o 1849, a ysgrifennwyd gan gyn-faer Casnewydd wedi iddo deithio’r wlad i brofi’r adroddiadau.[[cite:g32-dwb-ieuan,bb-dwb-phillips]] Rhyngddynt dangosasant y gallai Cymru ateb drosti ei hun, yn Saesneg yn ogystal ag yn Gymraeg.",
        "!! evils",
        "## Betsi Cadwaladr, nyrs Balaclava",
        "Yn 1856 symudodd Jane Williams i Lundain.[[cite:pg-dwb-jane-life]] Yno cyfarfu â hen Gymraes, Elizabeth Davis, a adwaenid yng Nghymru fel Betsi Cadwaladr, a aned yn y Bala yn 1789, a fu’n teithio’r byd ac a aethai, yn bump a thrigain oed, i nyrsio milwyr Rhyfel y Crimea. Eisteddodd Jane gyda hi, gwrandawodd, a chofnododd ei hanes o’i sgwrs ei hun.",
        "Y canlyniad oedd The Autobiography of Elizabeth Davis, a Balaclava Nurse, mewn dwy gyfrol, a gyhoeddwyd yn Llundain yn 1857. Dywed y Bywgraffiadur mai o’r llyfr hwnnw y daw bron y cyfan a wyddys yn fanwl am fywyd Betsi.[[cite:pg-dwb-betsi]] Bob tro y cofir Betsi Cadwaladr heddiw, mewn bwrdd iechyd a enwyd ar ei hôl, mewn llyfrau ac ar y wefan hon, Jane Williams a’i gwnaeth yn bosibl.",
        "Mae’n hanes rhyfeddol, a gadawodd Jane i Betsi ei adrodd. Fe’i ganed ym Mhenrhiw ger y Bala yn 1789, yn ferch i bregethwr Methodist a oedd yn gyfaill i Thomas Charles; aeth Betsi i weini yn Lerpwl, hwyliodd y byd o 1820 yn forwyn i wragedd capteiniaid, i India’r Gorllewin, De America, Awstralia a’r Dwyrain, a dysgu nyrsio a bydwreigiaeth ar y ffordd. Gweithiodd am flwyddyn yn Ysbyty Guy’s, ac yn hydref 1854, wedi darllen am frwydr yr Alma, mynnodd fynd allan ar unwaith i ofalu am y clwyfedigion.[[cite:pi-betsi-dwb]]",
        "Argraffwyd llyfr Jane eto yn ein hoes ni, gan Honno, gwasg menywod Cymru, yn 1987 a 2015, fel y gellir clywed llais Betsi, a gofnodwyd gan Jane, o hyd.[[cite:pi-betsi-dwb]]",
        "## Hanes Cymru",
        "Ei gwaith mwyaf oedd hanes ei gwlad. Daeth A History of Wales Derived from Authentic Sources allan yn 1869, hanes llawn Cymru o’r dechrau, wedi’i ysgrifennu o’r hen ffynonellau gan fenyw a ddysgasai ei hun i’w darllen.[[cite:bb-dwb-jane]] Yn 1861 roedd hefyd wedi cyhoeddi The Literary Women of England, hanes ysgrifennu menywod gyda bucheddau’r awduron amlycaf hyd y flwyddyn 1700.[[cite:pg-orlando-jane]]",
        "!! portrait",
        "## Ei chofio",
        "Bu farw Jane Williams ar 15 Mawrth 1885 a’i chladdu ym mynwent Brompton yn Llundain.[[cite:pg-dwb-jane-life]] Am amser hir bu hanner yn angof, ac fe’i cymysgid yn aml ag awdures Gymreig arall o enw tebyg iawn, Maria Jane Williams o Aberpergwm (1795–1873), casglwr caneuon gwerin Morgannwg.[[cite:pg-dwb-mjw]] Bu’r ddwy fyw yr un pryd a charu’r un wlad, ond roedd eu gwaith yn dra gwahanol. Yn 2020 cyhoeddodd Gwyneth Tyson Roberts yr astudiaeth lawn gyntaf o’i bywyd a’i gwaith, ac fe’i darllenir eto heddiw yn un o’r menywod a safodd dros Gymru pan oedd fwyaf o angen.[[cite:pg-uwp-jane]]",
        "Adroddir ei rhan yn ateb y Llyfrau Gleision yn fy erthygl arnynt, ochr yn ochr ag Ieuan Gwynedd, Thomas Phillips ac R. J. Derfel. Menyw a aned yn Chelsea a ddewisodd Gymru, a ddysgodd ei hiaith ac a ysgrifennodd ei hanes: credaf ei bod yn haeddu bod yn llawer mwy adnabyddus.",
    ],
    figs={"evils": _BF["evils"], "portrait": _BF["jane"]},
    refs=[_JANE, _TYSON, DWB, JOHN_DAVIES],
)

# ---------------------------------------------------------------- R. J. Derfel
LONG["r-j-derfel"] = dict(
    en=[
        "Robert Jones, who took the name Derfel from his home parish of Llandderfel, gave the Blue Books of 1847 the name Wales has called them ever since: Brad y Llyfrau Gleision, the Treachery of the Blue Books. A poet, preacher, bookseller and one of the first Welsh socialists, he spent most of his life in Manchester and never stopped writing for the people of Wales.",
        "|| Born | 24 July 1824, between Llandderfel and Bethel, Meirionnydd[[cite:pg-dwb-derfel-life]]",
        "|| Work | Poet, travelling salesman, Baptist preacher, bookseller[[cite:pg-dwb-derfel-life]]",
        "|| Named | Brad y Llyfrau Gleision, 1854[[cite:g32-dwb-derfel]]",
        "|| Wrote | Some 800 poems in Welsh, 500 in English and over 50 other works[[cite:pg-dwb-derfel-life]]",
        "|| Died | 17 December 1905, Manchester[[cite:pg-dwb-derfel-life]]",
        "## Llandderfel",
        "He was born Robert Jones on 24 July 1824, on a farm between Llandderfel and Bethel in Meirionnydd, near Bala.[[cite:pg-dwb-derfel-life]] Llandderfel takes its name from Derfel Gadarn, the warrior saint said to have fought at Camlan with Arthur, and when Robert Jones became a poet he took the name of his parish and its saint, and was known ever after as R. J. Derfel.",
        "Derfel Gadarn, ‘the Mighty’, was remembered by the medieval poets Lewys Glyn Cothi and Hywel Swrdwal for his valour, and is said to have been at Camlan in 537 and to have distinguished himself there before he turned to the life of a saint. He is the patron saint of Llandderfel.[[cite:sp-derfel-lbs]] For a young poet who would spend his life fighting for Wales with words, it was a fitting name to take.",
        "## Manchester",
        "Like thousands of young Welsh people of his day, he went to England for work. In Manchester he became a travelling salesman for a firm of the city, and Manchester became his home for the rest of his life.[[cite:pg-dwb-derfel-life]] It was a city with a great Welsh community, with Welsh chapels, Welsh societies and Welsh printers, and Derfel was at the heart of it.",
        "## Brad y Llyfrau Gleision",
        "When the Blue Books came out in 1847, Derfel answered them as a poet. He sent parts of a long poem on the reports to the Welsh paper Yr Amserau. When the paper would not print the rest, he published the whole of it himself in 1854, under the title Brad y Llyfrau Gleision, the Treachery of the Blue Books.[[cite:g32-dwb-derfel]]",
        "The reports had been written by three English barristers who spoke no Welsh, and they had called the Welsh people ignorant and immoral and blamed the chapels and the language.[[cite:wn-nlw-bluebooks,g32-bbc-langedu]] Derfel, a chapel man from the heart of Welsh-speaking Meirionnydd, knew the country they described was not the one he came from, and he decided to answer them in a way every Welsh reader could enjoy.",
        "It is a play in verse, and a satire. The devils plot together to ruin Wales, but they find it so godly a country, so full of chapels and Sunday schools and prayer, that they can hardly bear to set foot in it, the very opposite of the land the commissioners had described.[[cite:bb-nlw-derfel]] The joke was on the commissioners, and every Welsh reader saw it.",
        "!! portrait",
        "The title was the stroke of genius. Every reader knew the story of Brad y Cyllyll Hirion, the Treachery of the Long Knives, when Hengist invited the leaders of the Britons to a feast and his men drew their hidden knives at a signal and killed them.[[cite:bb-hb-46]] Derfel was saying that Wales had been betrayed once more, not with knives but with blue books. The name stuck, and it has been the Welsh name for the reports for more than a hundred and seventy years.",
        "## Preacher and bookseller",
        "Derfel was a man of faith as well as of words. He preached among the Baptists as a lay preacher and wrote for their papers, Y Tyst Apostolaidd and Y Greal. About 1865, when he gave up preaching, he put his savings into a Welsh bookshop in Manchester, with a printing press attached, so that he could print and sell Welsh books himself.[[cite:pg-dwb-derfel-life]] The venture did not last, but it shows how much the written word meant to him.",
        "He wrote all his life, in both languages: some 800 poems in Welsh, 500 in English and more than fifty other publications.[[cite:pg-dwb-derfel-life]] Most of his verse is in plain rhyming couplets, written to be understood by working people, and its strength lies in what it says. One of his hymns, ‘Dragwyddol Hollalluog Iôr’, is still known.[[cite:pg-nation-derfel]]",
        "## A Welsh socialist",
        "In Manchester Derfel read the books of Robert Owen, the reformer from Newtown, and they changed his life. He became a socialist.[[cite:pg-dwb-derfel-life]] In 1890 he was one of the founders of the Manchester and District Fabian Society, and from Manchester he wrote pamphlets and newspaper articles in Welsh to bring the ideas of socialism to his own people.[[cite:pg-dwb-derfel-life,pg-cardiff-derfel]]",
        "Robert Owen, born at Newtown in Montgomeryshire in 1771, had made his own start in the cotton mills of Manchester before building his great experiment in community life at New Lanark. The Dictionary of Welsh Biography calls him the pioneer of factory reform, the father of co-operation and the founder of nursery schools.[[cite:pi-owen-dwb]] For Derfel, a Welshman in the same mill city, Owen showed that a Welshman could change the thinking of the world.",
        "He was among the very first Welsh socialists to ask how a love of Wales and its language could go hand in hand with the hope of a fairer world for working people everywhere. Historians of Welsh socialism now count him one of its lost pioneers.[[cite:pg-cardiff-derfel]]",
        "!! young",
        "## Remembered",
        "R. J. Derfel died in Manchester on 17 December 1905, aged eighty-one.[[cite:pg-dwb-derfel-life]] His papers, more than twenty volumes of them, are kept at the National Library of Wales.[[cite:pg-nlw-derfel-mss]] In 2025 Melin Bapur published a new selection of his poems, Cwyn y Gweithwyr a Cherddi Eraill, with an introduction by D. Ben Rees, the first book of his verse for more than a century.[[cite:pg-nation-derfel]]",
        "The title of that book, Cwyn y Gweithwyr, ‘The Workers’ Complaint’, says what his poetry was for. He wrote for the men and women of the mills, the quarries and the pits, in words they could read at the end of a long day, and he believed that Welsh, the language of the chapel and the hearth, was just as fit to carry new ideas about work and justice as any other tongue.[[cite:pg-nation-derfel,pg-cardiff-derfel]]",
        "His great gift to Wales was a name. Whenever a Welsh person speaks of Brad y Llyfrau Gleision, they are using the words of a poet from Llandderfel who answered an insult to his country with a laugh, and with three words that no one has forgotten. His part in that story is told in my long read on the Blue Books.",
    ],
    cy=[
        "Rhoes Robert Jones, a gymerodd yr enw Derfel o’i blwyf genedigol, Llandderfel, i Lyfrau Gleision 1847 yr enw y mae Cymru wedi’u galw byth oddi ar hynny: Brad y Llyfrau Gleision. Yn fardd, pregethwr, llyfrwerthwr ac yn un o’r sosialwyr Cymreig cyntaf, treuliodd y rhan fwyaf o’i oes ym Manceinion ac ni pheidiodd byth ag ysgrifennu i bobl Cymru.",
        "|| Ganed | 24 Gorffennaf 1824, rhwng Llandderfel a Bethel, Meirionnydd[[cite:pg-dwb-derfel-life]]",
        "|| Gwaith | Bardd, trafaeliwr, pregethwr gyda’r Bedyddwyr, llyfrwerthwr[[cite:pg-dwb-derfel-life]]",
        "|| Enwodd | Brad y Llyfrau Gleision, 1854[[cite:g32-dwb-derfel]]",
        "|| Ysgrifennodd | Tua 800 o gerddi yn Gymraeg, 500 yn Saesneg a thros 50 o weithiau eraill[[cite:pg-dwb-derfel-life]]",
        "|| Bu farw | 17 Rhagfyr 1905, Manceinion[[cite:pg-dwb-derfel-life]]",
        "## Llandderfel",
        "Fe’i ganed yn Robert Jones ar 24 Gorffennaf 1824, ar fferm rhwng Llandderfel a Bethel ym Meirionnydd, ger y Bala.[[cite:pg-dwb-derfel-life]] Mae Llandderfel yn cymryd ei henw oddi wrth Dderfel Gadarn, y sant rhyfelgar y dywedir iddo ymladd yng Nghamlan gydag Arthur, a phan ddaeth Robert Jones yn fardd cymerodd enw ei blwyf a’i sant, ac fe’i hadwaenid byth wedyn fel R. J. Derfel.",
        "Cofid Derfel Gadarn gan feirdd yr Oesoedd Canol, Lewys Glyn Cothi a Hywel Swrdwal, am ei wrhydri, a dywedir iddo fod yng Nghamlan yn 537 a rhagori yno cyn troi at fywyd sant. Ef yw nawddsant Llandderfel.[[cite:sp-derfel-lbs]] I fardd ifanc a fyddai’n treulio’i oes yn ymladd dros Gymru â geiriau, roedd yn enw addas i’w gymryd.",
        "## Manceinion",
        "Fel miloedd o Gymry ifanc ei ddydd, aeth i Loegr i chwilio am waith. Ym Manceinion daeth yn drafaeliwr i un o gwmnïau’r ddinas, a Manceinion fu ei gartref am weddill ei oes.[[cite:pg-dwb-derfel-life]] Roedd yn ddinas â chymuned Gymreig fawr, â chapeli Cymraeg, cymdeithasau Cymraeg ac argraffwyr Cymraeg, ac roedd Derfel yn ei chanol.",
        "## Brad y Llyfrau Gleision",
        "Pan ddaeth y Llyfrau Gleision allan yn 1847, atebodd Derfel hwy fel bardd. Anfonodd rannau o gerdd hir ar yr adroddiadau i’r papur Cymraeg Yr Amserau. Pan wrthododd y papur argraffu’r gweddill, cyhoeddodd y cyfan ei hun yn 1854, dan y teitl Brad y Llyfrau Gleision.[[cite:g32-dwb-derfel]]",
        "Tri bargyfreithiwr o Saeson heb air o Gymraeg a luniodd yr adroddiadau, a galwasant y Cymry’n anwybodus ac anfoesol a beio’r capeli a’r iaith.[[cite:wn-nlw-bluebooks,g32-bbc-langedu]] Gwyddai Derfel, gŵr capel o galon Meirionnydd Gymraeg, nad y wlad a ddisgrifiwyd ganddynt oedd y wlad y daeth ef ohoni, a phenderfynodd eu hateb mewn ffordd y gallai pob darllenydd Cymraeg ei mwynhau.",
        "Drama mewn mydr ydyw, a dychan. Mae’r cythreuliaid yn cynllwynio gyda’i gilydd i ddifetha Cymru, ond cânt hi’n wlad mor dduwiol, mor llawn o gapeli ac ysgolion Sul a gweddi, fel mai prin y gallant oddef troedio ynddi, yr union wrthwyneb i’r wlad a ddisgrifiodd y comisiynwyr.[[cite:bb-nlw-derfel]] Ar draul y comisiynwyr yr oedd y jôc, a gwelodd pob darllenydd Cymraeg hynny.",
        "!! portrait",
        "Y teitl oedd yr ergyd athrylithgar. Gwyddai pob darllenydd am hanes Brad y Cyllyll Hirion, pan wahoddodd Hengist arweinwyr y Brythoniaid i wledd a’i ddynion, ar arwydd, yn tynnu eu cyllyll cudd a’u lladd.[[cite:bb-hb-46]] Dweud yr oedd Derfel fod Cymru wedi’i bradychu unwaith eto, nid â chyllyll ond â llyfrau gleision. Glynodd yr enw, a bu’n enw Cymraeg ar yr adroddiadau am fwy na chant a saith deg o flynyddoedd.",
        "## Pregethwr a llyfrwerthwr",
        "Roedd Derfel yn ŵr ffydd yn ogystal â geiriau. Pregethai gyda’r Bedyddwyr fel pregethwr lleyg ac ysgrifennai i’w cylchgronau, Y Tyst Apostolaidd a’r Greal. Tua 1865, pan roes y gorau i bregethu, rhoes ei gynilion mewn siop lyfrau Gymraeg ym Manceinion, a gwasg argraffu ynghlwm wrthi, er mwyn argraffu a gwerthu llyfrau Cymraeg ei hun.[[cite:pg-dwb-derfel-life]] Ni pharhaodd y fenter, ond dengys gymaint a olygai’r gair ysgrifenedig iddo.",
        "Ysgrifennodd ar hyd ei oes, yn y ddwy iaith: tua 800 o gerddi yn Gymraeg, 500 yn Saesneg a mwy na hanner cant o gyhoeddiadau eraill.[[cite:pg-dwb-derfel-life]] Cwpledi odl syml yw’r rhan fwyaf o’i farddoniaeth, wedi’u hysgrifennu i’w deall gan weithwyr, a’i chryfder yw’r hyn a ddywed. Mae un o’i emynau, ‘Dragwyddol Hollalluog Iôr’, yn adnabyddus o hyd.[[cite:pg-nation-derfel]]",
        "## Sosialydd o Gymro",
        "Ym Manceinion darllenodd Derfel lyfrau Robert Owen, y diwygiwr o’r Drenewydd, a newidiasant ei fywyd. Daeth yn sosialydd.[[cite:pg-dwb-derfel-life]] Yn 1890 roedd yn un o sefydlwyr Cymdeithas Ffabiaid Manceinion a’r Cylch, ac o Fanceinion ysgrifennodd bamffledi ac erthyglau papur newydd yn Gymraeg i ddwyn syniadau sosialaeth at ei bobl ei hun.[[cite:pg-dwb-derfel-life,pg-cardiff-derfel]]",
        "Roedd Robert Owen, a aned yn y Drenewydd yn Sir Drefaldwyn yn 1771, wedi dechrau ym melinau cotwm Manceinion cyn codi ei arbrawf mawr mewn bywyd cymunedol yn New Lanark. Geilw’r Bywgraffiadur ef yn arloeswr diwygio ffatrïoedd, yn dad cydweithrediad ac yn sylfaenydd ysgolion meithrin.[[cite:pi-owen-dwb]] I Dderfel, Cymro yn yr un ddinas felinau, dangosodd Owen y gallai Cymro newid meddwl y byd.",
        "Roedd ymhlith y sosialwyr Cymreig cyntaf oll i ofyn sut y gallai cariad at Gymru a’i hiaith fynd law yn llaw â’r gobaith am fyd tecach i weithwyr ym mhob man. Mae haneswyr sosialaeth Gymreig bellach yn ei gyfrif yn un o’i harloeswyr coll.[[cite:pg-cardiff-derfel]]",
        "!! young",
        "## Ei gofio",
        "Bu farw R. J. Derfel ym Manceinion ar 17 Rhagfyr 1905, yn bedwar ugain ac un oed.[[cite:pg-dwb-derfel-life]] Cedwir ei bapurau, mwy nag ugain cyfrol ohonynt, yn Llyfrgell Genedlaethol Cymru.[[cite:pg-nlw-derfel-mss]] Yn 2025 cyhoeddodd Melin Bapur ddetholiad newydd o’i gerddi, Cwyn y Gweithwyr a Cherddi Eraill, gyda rhagymadrodd gan D. Ben Rees, y llyfr cyntaf o’i farddoniaeth ers dros ganrif.[[cite:pg-nation-derfel]]",
        "Mae teitl y llyfr hwnnw, Cwyn y Gweithwyr, yn dweud i beth y bu ei farddoniaeth. Ysgrifennai i ddynion a menywod y melinau, y chwareli a’r pyllau, mewn geiriau y gallent eu darllen ar ddiwedd diwrnod hir, a chredai fod y Gymraeg, iaith y capel a’r aelwyd, yr un mor addas i gario syniadau newydd am waith a chyfiawnder ag unrhyw iaith arall.[[cite:pg-nation-derfel,pg-cardiff-derfel]]",
        "Ei rodd fawr i Gymru oedd enw. Pryd bynnag y sonia Cymro neu Gymraes am Frad y Llyfrau Gleision, defnyddio geiriau bardd o Landderfel y maent, bardd a atebodd sarhad ar ei wlad â chwerthin, ac â thri gair nas anghofiwyd gan neb. Adroddir ei ran yn yr hanes hwnnw yn fy erthygl ar y Llyfrau Gleision.",
    ],
    figs={"portrait": _BF["derfel"], "young": _PF["derfel75"]},
    refs=[_CWYN, _BRAD, DWB, JOHN_DAVIES],
)
