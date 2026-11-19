"""The fuller person page of Rowland Jones (1722–1774), lawyer and scholar of language (src/rowlandjones.py), written
19 November 2026 for Ifan ("I want a page on him and his books"). See src/person_long.py for the format.
Sources read before they went in: the Dictionary of Welsh Biography (William Rowlands, 1959, English and Welsh, with
P. H. Lawson's note on his age), the Dictionary of National Biography (vol. 30, 1892, with the errata of 1904), both
saved by the PC as the cloud cannot open them; and his own books, read in the archive.org scans and the Project
Gutenberg text of Hieroglyfic. Every quotation was checked in two scans or the proofread text.
Left out because the sources differ: who his wife was (a "rich woman", a "young Welsh heiress" or Elizabeth Brown of
London), the day his son died (24 November or 2 December 1856) and the year of the Postscript (1765 or 1767). The
Chancery suit of 1859 over Broom Hall is left out (nothing negative about the figures of Welsh history). His word
"Celtic" is given once, as his own name for the first language; the site never calls the Welsh Celts.
"""
from refs import P as _P, B as _B, W as _W
from refs2 import DWB
from rowlandjones import FIGS as _F, BOOKS as _BK

CITES = {}
LONG = {}


def _c(key, short, t, by, en, cy, url, url_cy=None):
    d = dict(short=short, t=t, by=by, note=(en, cy), url=url)
    if url_cy:
        d["url_cy"] = url_cy
    else:
        d["lang"] = "en"
    CITES[key] = d


_c("rj-dwb", ("Dictionary of Welsh Biography", "Y Bywgraffiadur"), "JONES, ROWLAND (1722–1774), philologist",
   ("William Rowlands, Dictionary of Welsh Biography, National Library of Wales, 1959", "William Rowlands, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959"),
   "Christened at Llannor in 1722, son of John Williams of Bachellyn, Llanbedrog, a prosperous farmer and an able lawyer with his office at Bachellyn; educated at Llannor school and Botwnnog grammar school and trained in law in his father’s office; a solicitor in London, admitted to the Inner Temple on 26 October 1751; through his father’s estate and his marriage he became very rich and held Y Weirglodd Fawr (Broom Hall) in the parish of Aber-erch; three children; in his day an eminent scholar and philologist, well versed in Latin and Greek; he held that all words come from roots of one syllable; a great influence on William Owen Pughe, especially his dictionary. P. H. Lawson notes he was admitted attorney on 27 November 1741.",
   "Bedyddiwyd yn Llannor yn 1722, mab John Williams, Bachellyn, Llanbedrog, amaethwr cefnog a chyfreithiwr galluog a gadwai ei swyddfa ym Machellyn; addysg yn ardal Llannor ac yn ysgol Botwnnog, a’i ddwyn i fyny’n gyfreithiwr yn swyddfa ei dad; cyfreithiwr yn Llundain ac aelod o’r Inner Temple; trwy dir ei dad a phriodas daeth yn gyfoethog iawn ac yn berchen stad y Weirglodd Fawr (Broom Hall) ym mhlwyf Abererch; tri o blant; yn ei ddydd ystyrid ef yn ysgolhaig mawr ac yn ieithydd o fri, yn hyddysg mewn Lladin a Groeg; daliai y gellid tarddu geiriau o wreiddiau unsillafog; dylanwad mawr ar William Owen Pughe, a chredir mai ei eiriadur ef oedd sail geiriadur Cymraeg Pughe.",
   "https://biography.wales/article/s-JONE-ROW-1722", "https://bywgraffiadur.cymru/article/c-JONE-ROW-1722")
_c("rj-dnb", ("Dictionary of National Biography", "Dictionary of National Biography"), "Jones, Rowland (1722–1774), philologist",
   ("Rees M. Jenkin Jones, Dictionary of National Biography, vol. 30 (1892)", "Rees M. Jenkin Jones, Dictionary of National Biography, cyf. 30 (1892)"),
   "Born at Bachellyn, Llanbedrog, in 1722; a clerk in his father’s office, then in London; enrolled at the Inner Temple on 26 October 1751; usually described as of Broom Hall near Pwllheli; died in Hamilton Street, Hanover Square, London, early in 1774, aged 52; he left two daughters, Elizabeth and Ann, and a son, Rowland, who died a bachelor in 1856, aged 84, and was buried at Llanbedrog; in The Origin of Language and Nations he set out to prove that Welsh was the first language; the full titles of his books.",
   "Ganed ym Machellyn, Llanbedrog, yn 1722; clerc yn swyddfa ei dad, yna yn Llundain; aelod o’r Inner Temple ar 26 Hydref 1751; fe’i disgrifir fel arfer fel un o Broom Hall ger Pwllheli; bu farw yn Hamilton Street, Hanover Square, Llundain, yn gynnar yn 1774, yn 52 oed; gadawodd ddwy ferch, Elizabeth ac Ann, a mab, Rowland, a fu farw’n ddibriod yn 1856, yn 84 oed, ac a gladdwyd yn Llanbedrog; yn The Origin of Language and Nations ceisiodd brofi mai’r Gymraeg oedd yr iaith gyntaf; teitlau llawn ei lyfrau.",
   "https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/Jones,_Rowland")
_c("rj-origin", ("The Origin of Language and Nations, 1764", "The Origin of Language and Nations, 1764"), "The Origin of Language and Nations, Hieroglyfically, Etymologically, and Topografically Defined and Fixed",
   ("Rowland Jones, of the Inner Temple (London: J. Hughs, 1764), archive.org scan", "Rowland Jones, o’r Inner Temple (Llundain: J. Hughs, 1764), sgan archive.org"),
   "His preface, a grammar, and a lexicon of English, Welsh, Greek and Latin words with a historical lexicon of names; the Welsh people ‘call themselves Cumbri’, and a native of Caernarfonshire or Merionethshire could prove ‘that the ancient Brigians, now Britains, are the first and most ancient nation upon earth’; among his authorities he names Henry Rowlands’s Mona Antiqua and Pezron.",
   "Ei ragair, gramadeg, a geiriadur o eiriau Saesneg, Cymraeg, Groeg a Lladin gyda geiriadur hanesyddol o enwau; mae’r Cymry ‘call themselves Cumbri’, a gallai brodor o Sir Gaernarfon neu Sir Feirionnydd brofi ‘that the ancient Brigians, now Britains, are the first and most ancient nation upon earth’; ymhlith ei awdurdodau mae’n enwi Mona Antiqua Henry Rowlands a Pezron.",
   _BK[0][4])
_c("rj-hiero", ("Hieroglyfic, 1768", "Hieroglyfic, 1768"), "Hieroglyfic: or, a Grammatical Introduction to an Universal Hieroglyfic Language",
   ("Row. Jones (London: John Hughs, 1768); proofread text, Project Gutenberg ebook 59501", "Row. Jones (Llundain: John Hughs, 1768); testun wedi’i brawfddarllen, e-lyfr Project Gutenberg 59501"),
   "A grammar of signs and sounds, with a definition of the parts of the English, Welsh, Greek and Latin languages; his preface hopes for ‘the restoration of the first universal language of mankind’ and speaks of his zeal for ‘Britons of all denominations’; it holds that Gomer and the Druids kept the old secret letters.",
   "Gramadeg arwyddion a seiniau, gyda diffiniad o rannau’r ieithoedd Saesneg, Cymraeg, Groeg a Lladin; mae ei ragair yn gobeithio am ‘the restoration of the first universal language of mankind’ ac yn sôn am ei sêl dros ‘Britons of all denominations’; dywed mai Gomer a’r derwyddon a gadwodd yr hen lythrennau cyfrin.",
   "https://www.gutenberg.org/ebooks/59501")
_c("rj-phil", ("The Philosophy of Words, 1769", "The Philosophy of Words, 1769"), "The Philosophy of Words, in Two Dialogues between the Author and Crito",
   ("Rowland Jones (London, 1769), archive.org scan", "Rowland Jones (Llundain, 1769), sgan archive.org"),
   "Two dialogues with a friend, Crito, on the first language and the names of the Bible and of nations; it holds that the names in Geoffrey of Monmouth’s history stand for nations and ‘really support Monmouth’s history’, against Camden.",
   "Dwy ddeialog gyda chyfaill, Crito, ar yr iaith gyntaf ac enwau’r Beibl a’r cenhedloedd; dywed fod yr enwau yn hanes Sieffre o Fynwy yn sefyll dros genhedloedd ac yn ‘really support Monmouth’s history’, yn erbyn Camden.",
   _BK[2][4])
_c("rj-circles", ("The Circles of Gomer, 1771", "The Circles of Gomer, 1771"), "The Circles of Gomer; or, an Essay towards an Investigation and Introduction of the English as an Universal Language",
   ("Rowland Jones (London, 1771), archive.org scan of the University of California copy", "Rowland Jones (Llundain, 1771), sgan archive.org o gopi Prifysgol California"),
   "The names of places in Britain and Europe explained from first principles, A to Z, then an English grammar and the essay on the circles of Gomer.",
   "Enwau lleoedd ym Mhrydain ac Ewrop wedi’u hesbonio o egwyddorion cyntaf, A hyd Y, yna gramadeg Saesneg a’r ysgrif ar gylchoedd Gomer.",
   _BK[3][4])
_c("rj-io", ("The Io-Triads, 1773", "The Io-Triads, 1773"), "The Io-Triads; or, the Tenth Muse",
   ("Row. Jones (London, 1773), archive.org scan", "Row. Jones (Llundain, 1773), sgan archive.org"),
   "His last book, written after ‘many years intense study, at a considerable expence’: the origin of symbols and letters, ‘the Druids, whose doctrine and language began in Britain, and to whom the Gauls usually repaired for education, according to Caesar’, a list of names explained, and a table of the languages of the west.",
   "Ei lyfr olaf, a ysgrifennwyd wedi ‘many years intense study, at a considerable expence’: tarddiad symbolau a llythrennau, ‘the Druids, whose doctrine and language began in Britain, and to whom the Gauls usually repaired for education, according to Caesar’, rhestr o enwau wedi’u hesbonio, a thabl ieithoedd y gorllewin.",
   _BK[4][4])

LONG["rowland-jones"] = dict(
    en=[
        "Rowland Jones was a lawyer from Llŷn who gave his life’s learning to one great question: what was the first language spoken by mankind? His answer, set out in five books printed in London between 1764 and 1773, was that the old speech of the first people lives on in Welsh. In his own day he was counted a great scholar, and his ideas shaped the Welsh dictionary of William Owen Pughe. I think he deserves to be far better known.",
        "|| Christened | Llannor, near Pwllheli, 1722[[cite:rj-dwb]]",
        "|| Home | Bachellyn, in the parish of Llanbedrog, Llŷn[[cite:rj-dwb,rj-dnb]]",
        "|| Work | Lawyer, of the Inner Temple, London, from 1751[[cite:rj-dwb,rj-dnb]]",
        "|| Great work | Five books on the first language, 1764–1773[[cite:rj-dnb]]",
        "|| Died | Hamilton Street, Hanover Square, London, 1774[[cite:rj-dnb]]",
        "## A lawyer’s son from Llŷn",
        "Rowland Jones was christened at Llannor, near Pwllheli, in 1722. His father, John Williams of Bachellyn in the parish of Llanbedrog, was a prosperous farmer and an able lawyer who kept his office at the farm itself.[[cite:rj-dwb]] So the boy grew up among the fields of Llŷn, in a Welsh-speaking country, with the law books of his father’s office close at hand.",
        "!! bachellyn",
        "He went to school at Llannor and then to the grammar school at Botwnnog, the old school of Llŷn, where boys learnt their Latin and Greek. He learnt them well. The Dictionary of Welsh Biography says he was well versed in languages, especially Latin and Greek.[[cite:rj-dwb]] Then he was trained in the law in his father’s office at Bachellyn.[[cite:rj-dwb,rj-dnb]]",
        "!! botwnnog",
        "His dates are not quite certain. The scholar P. H. Lawson found that Rowland Jones was admitted as an attorney in November 1741, which would make him older than the date of 1722 suggests, and the Caernarfonshire historian Myrddin Fardd gave his age at death as 57.[[cite:rj-dwb]] Either way, he was a man of Llŷn through and through.",
        "## London and the Inner Temple",
        "Early in life he went to London, like many able young Welshmen of his time. He worked there as a solicitor for some years, and on 26 October 1751 he was admitted a member of the Inner Temple, one of the great inns of court.[[cite:rj-dwb,rj-dnb]] He married a wife of fortune, and with his father’s estate and his marriage he became a very rich man.[[cite:rj-dwb]]",
        "Wealth gave him the one thing a scholar needs most, which is time. He wrote that his discoveries had cost him many years of intense study and a considerable expense.[[cite:rj-io]] And his heart stayed in Wales. He held the estate of Y Weirglodd Fawr, Broom Hall, in the parish of Aber-erch, near Pwllheli, and he is usually described as Rowland Jones of Broom Hall.[[cite:rj-dwb,rj-dnb]]",
        "!! broomhall",
        "## The first language of mankind",
        "In the eighteenth century, learned men all over Europe asked where language came from. Many believed, as the Bible tells, that all mankind once spoke one tongue, until it was broken at the tower of Babel. Rowland Jones set out to find that first tongue again.",
        "His great idea was that every word can be traced back to small roots of one syllable, and that each letter and each root first meant something plain: motion, earth, water, the sun.[[cite:rj-dwb]] Build the roots together, and you can read the meaning of any word, in any language. And the language that kept those roots most clearly, he believed, was Welsh.",
        "He followed the old account of the nations told in Genesis. Noah’s son Japheth had a son called Gomer, and the Welsh writers before him, like Theophilus Evans in Drych y Prif Oesoedd, held that the Cymry came down from Gomer.[[cite:g12-drych-1740]] Rowland Jones took that story and made it the backbone of a whole science of language. The speech of Gomer’s people, he believed, was the first speech of Europe, and the Welsh still spoke it.[[cite:rj-dnb,rj-origin]]",
        "He had his own name for that first tongue. He called it ‘Celtic’, a word found in the books he read, such as those of the Breton scholar Paul-Yves Pezron, whom he names among his authorities, and he used it for the first language of Europe, which he held Welsh to be. For the people themselves he used the name they used: he wrote that the Welsh people ‘call themselves Cumbri’, the Cymry.[[cite:rj-origin]]",
        "## The Origin of Language and Nations (1764)",
        "His first book came out in London in 1764 under a long title: The Origin of Language and Nations, Hieroglyfically, Etymologically, and Topografically Defined and Fixed. It has a long historical preface, a grammar, and then a great lexicon in which English, Welsh, Greek and Latin words stand side by side, each traced back to its roots, followed by a lexicon of the names of the ancient peoples and places of Europe.[[cite:rj-dnb,rj-origin]]",
        "In the preface he wrote with pride of his own people.",
        "> the Welsh people, who continue to speak this language in great perfection, call themselves Cumbri | Rowland Jones, The Origin of Language and Nations (1764)",
        "Every Welsh word in his lexicon, he wrote, could be found in the living speech of Wales, and you could prove it by asking a native of Caernarfonshire or Merionethshire who spoke no other language. That, he said, would show ‘that the ancient Brigians, now Britains, are the first and most ancient nation upon earth’.[[cite:rj-origin]]",
        "!! llannor",
        "## Hieroglyfic (1768) and The Philosophy of Words (1769)",
        "In Hieroglyfic, printed in 1768, he went further. He believed that the very shapes of the letters were first drawn from things, so that each letter was a picture with a meaning, like the sacred writing of Egypt. He offered his work, he wrote, towards ‘the restoration of the first universal language of mankind’.[[cite:rj-hiero]]",
        "He knew his ideas were new, and he asked only for a fair hearing. If he had made mistakes, he wrote, let them be put down to ‘the intensity of his zeal for the service of mankind, more particularly Britons of all denominations’.[[cite:rj-hiero]] In the same book he held that Gomer and the Druids, the leaders of the western peoples, had always kept the old secret letters.[[cite:rj-hiero]]",
        "The Philosophy of Words followed in 1769, written as two conversations between the author and a friend called Crito.[[cite:rj-dwb,rj-phil]] In it he stood up for Geoffrey of Monmouth’s history of the kings of Britain. The old names in that history, he argued, are the names of nations, and read in that way ‘they really support Monmouth’s history’; and he took the English antiquary William Camden to task for twisting the old names of persons and places to suit his own case.[[cite:rj-phil]]",
        "## The Circles of Gomer (1771) and The Io-Triads (1773)",
        "In The Circles of Gomer, in 1771, he turned to the names of places. Page after page, from A to Z, he took the names of rivers, hills and towns across Britain and Europe and read their meaning from the first roots. He added an English grammar, for he hoped that English, cleansed and brought back to its first principles, could become a universal language for all nations.[[cite:rj-dwb,rj-circles]]",
        "His last book, The Io-Triads, or the Tenth Muse, came out in 1773, the year before he died. It tells of the first symbols and letters, and it gives the Druids a place of honour: ‘the Druids, whose doctrine and language began in Britain, and to whom the Gauls usually repaired for education, according to Caesar’.[[cite:rj-io]] It ends with a table of the languages of the west, with Welsh among them.",
        "## His family and his last years",
        "Rowland Jones died in Hamilton Street, near Hanover Square in London, early in 1774. He left two daughters, Elizabeth and Ann, and a son, also called Rowland.[[cite:rj-dnb]] The son kept Broom Hall for more than eighty years. He never married, and when he died in 1856 he was buried at Llanbedrog, the parish of Bachellyn, where his father’s story had begun.[[cite:rj-dwb,rj-dnb]]",
        "!! llanbedrog",
        "## What he gave Wales",
        "In his own day Rowland Jones was counted an eminent scholar.[[cite:rj-dwb]] Scholars today read language in a different way, and other historians may see his roots and letters differently. But his work mattered. His belief that Welsh keeps the oldest speech of Europe gave heart to the Welsh scholars who came after him, and he had a great influence on the ideas of William Owen Pughe, above all on Pughe’s great Welsh dictionary. The Dictionary of Welsh Biography says it is believed that Rowland Jones’s dictionary was the ground on which Pughe built his.[[cite:rj-dwb]]",
        "He wrote in English, for the learned of all Europe, but he wrote as a Welshman who was proud that his country’s language was among the oldest in the world. Every one of his five books can still be read today in the free scans listed at the foot of this page.",
    ],
    cy=[
        "Cyfreithiwr o Lŷn oedd Rowland Jones a roddodd ddysg ei oes i un cwestiwn mawr: beth oedd yr iaith gyntaf a siaradwyd gan ddynolryw? Ei ateb, a osododd allan mewn pum llyfr a argraffwyd yn Llundain rhwng 1764 a 1773, oedd fod hen iaith y bobl gyntaf yn byw yn y Gymraeg. Yn ei ddydd ei hun fe’i cyfrifid yn ysgolhaig mawr, a lluniodd ei syniadau eiriadur Cymraeg William Owen Pughe. Credaf ei fod yn haeddu bod yn llawer mwy adnabyddus.",
        "|| Bedyddiwyd | Llannor, ger Pwllheli, 1722[[cite:rj-dwb]]",
        "|| Cartref | Bachellyn, ym mhlwyf Llanbedrog, Llŷn[[cite:rj-dwb,rj-dnb]]",
        "|| Gwaith | Cyfreithiwr, o’r Inner Temple, Llundain, o 1751[[cite:rj-dwb,rj-dnb]]",
        "|| Prif waith | Pum llyfr ar yr iaith gyntaf, 1764–1773[[cite:rj-dnb]]",
        "|| Bu farw | Hamilton Street, Hanover Square, Llundain, 1774[[cite:rj-dnb]]",
        "## Mab i gyfreithiwr o Lŷn",
        "Bedyddiwyd Rowland Jones yn Llannor, ger Pwllheli, yn 1722. Roedd ei dad, John Williams o Fachellyn ym mhlwyf Llanbedrog, yn amaethwr cefnog ac yn gyfreithiwr galluog a gadwai ei swyddfa ar y fferm ei hun.[[cite:rj-dwb]] Felly fe’i magwyd ymhlith caeau Llŷn, mewn gwlad Gymraeg, gyda llyfrau cyfraith swyddfa ei dad wrth law.",
        "!! bachellyn",
        "Aeth i’r ysgol yn Llannor ac yna i’r ysgol ramadeg ym Motwnnog, hen ysgol Llŷn, lle dysgai bechgyn eu Lladin a’u Groeg. Fe’u dysgodd yn dda. Dywed y Bywgraffiadur ei fod yn hyddysg mewn ieithoedd, yn enwedig Lladin a Groeg.[[cite:rj-dwb]] Yna fe’i dygwyd i fyny’n gyfreithiwr yn swyddfa ei dad ym Machellyn.[[cite:rj-dwb,rj-dnb]]",
        "!! botwnnog",
        "Nid yw ei ddyddiadau’n gwbl sicr. Canfu’r ysgolhaig P. H. Lawson i Rowland Jones gael ei dderbyn yn atwrnai ym mis Tachwedd 1741, a fyddai’n ei wneud yn hŷn nag y mae’r dyddiad 1722 yn ei awgrymu, a rhoddodd Myrddin Fardd, hanesydd Sir Gaernarfon, ei oed adeg ei farw yn 57.[[cite:rj-dwb]] Y naill ffordd neu’r llall, roedd yn ŵr o Lŷn i’r carn.",
        "## Llundain a’r Inner Temple",
        "Yn gynnar yn ei oes aeth i Lundain, fel llawer o Gymry ifanc galluog ei gyfnod. Bu’n gweithio yno fel cyfreithiwr am rai blynyddoedd, ac ar 26 Hydref 1751 fe’i derbyniwyd yn aelod o’r Inner Temple, un o ysbytai mawr y gyfraith.[[cite:rj-dwb,rj-dnb]] Priododd wraig gyfoethog, a thrwy stad ei dad a’i briodas daeth yn ŵr cyfoethog iawn.[[cite:rj-dwb]]",
        "Rhoddodd cyfoeth iddo’r un peth y mae ar ysgolhaig ei angen fwyaf, sef amser. Ysgrifennodd fod ei ddarganfyddiadau wedi costio iddo flynyddoedd lawer o astudio dwys a thraul sylweddol.[[cite:rj-io]] Ac arhosodd ei galon yng Nghymru. Ef oedd piau stad y Weirglodd Fawr, Broom Hall, ym mhlwyf Abererch, ger Pwllheli, ac fe’i disgrifir fel arfer fel Rowland Jones o Broom Hall.[[cite:rj-dwb,rj-dnb]]",
        "!! broomhall",
        "## Iaith gyntaf dynolryw",
        "Yn y ddeunawfed ganrif holai dysgedigion ar draws Ewrop o ble y daeth iaith. Credai llawer, fel y dywed y Beibl, fod dynolryw i gyd unwaith yn siarad un iaith, nes ei chwalu wrth dŵr Babel. Aeth Rowland Jones ati i ddod o hyd i’r iaith gyntaf honno eto.",
        "Ei syniad mawr oedd y gellir olrhain pob gair yn ôl i wreiddiau bychain o un sillaf, a bod pob llythyren a phob gwreiddyn yn golygu rhywbeth syml ar y dechrau: symud, daear, dŵr, yr haul.[[cite:rj-dwb]] Rhowch y gwreiddiau at ei gilydd, a gallwch ddarllen ystyr unrhyw air, mewn unrhyw iaith. A’r iaith a gadwodd y gwreiddiau hynny gliriaf, yn ei farn ef, oedd y Gymraeg.",
        "Dilynodd yr hen hanes am y cenhedloedd a adroddir yn Genesis. Roedd gan Jaffeth fab Noa fab o’r enw Gomer, a daliai’r awduron Cymreig o’i flaen, fel Theophilus Evans yn Drych y Prif Oesoedd, fod y Cymry’n disgyn o Gomer.[[cite:g12-drych-1740]] Cymerodd Rowland Jones yr hanes hwnnw a’i wneud yn asgwrn cefn i wyddor iaith gyfan. Iaith pobl Gomer, yn ei farn ef, oedd iaith gyntaf Ewrop, ac roedd y Cymry’n dal i’w siarad.[[cite:rj-dnb,rj-origin]]",
        "Roedd ganddo ei enw ei hun ar yr iaith gyntaf honno. Fe’i galwai’n ‘Celtic’, gair a geir yn y llyfrau a ddarllenai, fel rhai’r ysgolhaig o Lydaw Paul-Yves Pezron, y mae’n ei enwi ymhlith ei awdurdodau, a’i ddefnyddio am iaith gyntaf Ewrop, a gredai ef mai’r Gymraeg oedd hi. Am y bobl eu hunain defnyddiai’r enw a ddefnyddient hwy: ysgrifennodd fod y Cymry’n ‘call themselves Cumbri’, y Cymry.[[cite:rj-origin]]",
        "## The Origin of Language and Nations (1764)",
        "Daeth ei lyfr cyntaf allan yn Llundain yn 1764 dan deitl hir: The Origin of Language and Nations, Hieroglyfically, Etymologically, and Topografically Defined and Fixed. Mae ynddo ragair hanesyddol hir, gramadeg, ac yna eiriadur mawr lle saif geiriau Saesneg, Cymraeg, Groeg a Lladin ochr yn ochr, pob un wedi’i olrhain yn ôl i’w wreiddiau, a geiriadur o enwau hen bobloedd a lleoedd Ewrop ar ei ôl.[[cite:rj-dnb,rj-origin]]",
        "Yn y rhagair ysgrifennodd yn falch am ei bobl ei hun.",
        "> mae’r Cymry, sy’n parhau i siarad yr iaith hon yn berffaith iawn, yn eu galw eu hunain yn Cumbri | Rowland Jones, The Origin of Language and Nations (1764), yn fy Nghymraeg i",
        "Gellid dod o hyd i bob gair Cymraeg yn ei eiriadur, meddai, yn iaith fyw Cymru, a gellid profi hynny drwy holi brodor o Sir Gaernarfon neu Sir Feirionnydd na siaradai’r un iaith arall. Byddai hynny, meddai, yn dangos mai’r hen Frigiaid, y Brythoniaid yn awr, yw’r genedl gyntaf a hynaf ar y ddaear.[[cite:rj-origin]]",
        "!! llannor",
        "## Hieroglyfic (1768) a The Philosophy of Words (1769)",
        "Yn Hieroglyfic, a argraffwyd yn 1768, aeth ymhellach. Credai fod siapiau’r llythrennau eu hunain wedi’u tynnu gyntaf oddi wrth bethau, fel bod pob llythyren yn llun ag ystyr iddo, fel ysgrifen gysegredig yr Aifft. Cynigiodd ei waith, meddai, tuag at adfer iaith gyffredinol gyntaf dynolryw.[[cite:rj-hiero]]",
        "Gwyddai fod ei syniadau’n newydd, ac ni ofynnodd ond am wrandawiad teg. Os gwnaeth gamgymeriadau, meddai, rhodder hwy i lawr i angerdd ei sêl dros les dynolryw, ac yn enwedig dros Frythoniaid o bob enw.[[cite:rj-hiero]] Yn yr un llyfr daliai mai Gomer a’r derwyddon, arweinwyr pobloedd y gorllewin, a gadwodd yr hen lythrennau cyfrin erioed.[[cite:rj-hiero]]",
        "Dilynodd The Philosophy of Words yn 1769, wedi’i ysgrifennu fel dwy sgwrs rhwng yr awdur a chyfaill o’r enw Crito.[[cite:rj-dwb,rj-phil]] Ynddo safodd dros hanes Sieffre o Fynwy am frenhinoedd Prydain. Enwau cenhedloedd, dadleuodd, yw’r hen enwau yn yr hanes hwnnw, ac o’u darllen felly maent yn wir yn cefnogi hanes Sieffre; a cheryddodd yr hynafiaethydd o Sais William Camden am droi hen enwau pobl a lleoedd i siwtio ei achos ei hun.[[cite:rj-phil]]",
        "## The Circles of Gomer (1771) a The Io-Triads (1773)",
        "Yn The Circles of Gomer, yn 1771, trodd at enwau lleoedd. Dudalen ar ôl tudalen, o A hyd Y, cymerodd enwau afonydd, bryniau a threfi ar draws Prydain ac Ewrop a darllen eu hystyr o’r gwreiddiau cyntaf. Ychwanegodd ramadeg Saesneg, oherwydd gobeithiai y gallai’r Saesneg, wedi’i glanhau a’i dwyn yn ôl at ei hegwyddorion cyntaf, ddod yn iaith gyffredinol i’r holl genhedloedd.[[cite:rj-dwb,rj-circles]]",
        "Daeth ei lyfr olaf, The Io-Triads, or the Tenth Muse, allan yn 1773, y flwyddyn cyn ei farw. Mae’n adrodd am y symbolau a’r llythrennau cyntaf, ac yn rhoi lle anrhydeddus i’r derwyddon: y derwyddon, y dechreuodd eu dysgeidiaeth a’u hiaith ym Mhrydain, ac yr âi’r Galiaid atynt fel arfer am eu haddysg, yn ôl Cesar.[[cite:rj-io]] Mae’n gorffen â thabl o ieithoedd y gorllewin, a’r Gymraeg yn eu plith.",
        "## Ei deulu a’i flynyddoedd olaf",
        "Bu farw Rowland Jones yn Hamilton Street, ger Hanover Square yn Llundain, yn gynnar yn 1774. Gadawodd ddwy ferch, Elizabeth ac Ann, a mab, a elwid hefyd yn Rowland.[[cite:rj-dnb]] Cadwodd y mab Broom Hall am fwy na phedwar ugain mlynedd. Ni phriododd erioed, a phan fu farw yn 1856 fe’i claddwyd yn Llanbedrog, plwyf Bachellyn, lle dechreuodd hanes ei dad.[[cite:rj-dwb,rj-dnb]]",
        "!! llanbedrog",
        "## Yr hyn a roddodd i Gymru",
        "Yn ei ddydd ei hun cyfrifid Rowland Jones yn ysgolhaig o fri.[[cite:rj-dwb]] Mae ysgolheigion heddiw yn darllen iaith mewn ffordd wahanol, a gall haneswyr eraill weld ei wreiddiau a’i lythrennau’n wahanol. Ond roedd ei waith yn bwysig. Rhoddodd ei gred fod y Gymraeg yn cadw iaith hynaf Ewrop galon i’r ysgolheigion Cymreig a ddaeth ar ei ôl, a bu iddo ddylanwad mawr ar syniadau William Owen Pughe, yn anad dim ar eiriadur Cymraeg mawr Pughe. Dywed y Bywgraffiadur y credir mai geiriadur Rowland Jones oedd sail geiriadur Pughe.[[cite:rj-dwb]]",
        "Ysgrifennodd yn Saesneg, i ddysgedigion Ewrop gyfan, ond ysgrifennodd fel Cymro a oedd yn falch fod iaith ei wlad ymhlith yr hynaf yn y byd. Gellir darllen pob un o’i bum llyfr heddiw yn y sganiau rhad ac am ddim a restrir ar waelod y dudalen hon.",
    ],
    figs={k: _F[k] for k in ("bachellyn", "botwnnog", "broomhall", "llannor", "llanbedrog")},
    refs=[(_P, "Rowland Jones", f"{t} ({y})", "Free scan of the first printing" if k != "hieroglyfic" else "Free scan of the first printing; proofread text at Project Gutenberg",
           f"His {['first', 'second', 'third', 'fourth', 'last'][i]} book, in full, in the scan.", f"Ei {['lyfr cyntaf', 'ail lyfr', 'trydydd llyfr', 'pedwerydd llyfr', 'lyfr olaf'][i]}, yn llawn, yn y sgan.", u)
          for i, (k, t, y, _cy, u) in enumerate(_BK)]
         + [DWB],
    dwb=["rowland-jones"],
)
