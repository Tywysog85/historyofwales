"""Fuller person pages of the two archaeologists of our own day who showed that the ancient Britons were never called
Celts: Simon James (The Atlantic Celts, 1999) and John Collis (The Celts: Origins, Myths and Inventions, 2003).
Asked for by Ifan on 20 November 2026 ("Have 5 plus minute pages on all these authors"). See src/person_long.py.
Sources read (through web search; the cloud cannot open sheffield.ac.uk or sites.google.com): the University of
Leicester and Sheffield staff pages, Cambridge Core records of Antiquity, Times Higher Education (4 June 1999), Patrick
Sims-Williams's review in the London Review of Books (28 October 1999), Socialism Today (September 1999), the
Archaeology Data Service and library records. Both books are modern copyright works: named and quoted only, never
printed. Left out as unconfirmed: James's PhD year and British Museum dates, Collis's digs in Germany and Spain and his
Time Team appearances. No Wikipedia.
"""
from refs import B
from person_long_common import src

CITES = {}
LONG = {}

# ---------------------------------------------------------------- Simon James
CITES["sj-leic"] = src("University of Leicester", "Prifysgol Caerlŷr", "Professor Simon James",
    "School of Archaeology and Ancient History, University of Leicester", "Ysgol Archaeoleg a Hanes yr Henfyd, Prifysgol Caerlŷr",
    "Trained in archaeology at the Institute of Archaeology, London, where he took his PhD; about ten years at the British Museum as an archaeological illustrator and then education officer for the prehistoric and Roman collections; Leverhulme fellowship at Durham; joined Leicester in January 2000; research leave 2010–2012, largely funded by the Leverhulme Trust, on the Roman military base at Dura-Europos in Syria.",
    "Hyfforddwyd mewn archaeoleg yn y Sefydliad Archaeoleg, Llundain, lle cafodd ei ddoethuriaeth; tua deng mlynedd yn yr Amgueddfa Brydeinig fel darlunydd archaeolegol ac yna swyddog addysg y casgliadau cynhanesyddol a Rhufeinig; cymrodoriaeth Leverhulme yn Durham; ymunodd â Chaerlŷr yn Ionawr 2000; cyfnod ymchwil 2010–2012, ar draul Ymddiriedolaeth Leverhulme yn bennaf, ar wersyll milwrol Rhufeinig Dura-Europos yn Syria.",
    url="https://le.ac.uk/people/simon-james")
CITES["sj-career"] = src("Simon James, career", "Simon James, ei yrfa", "Simon James, archaeologist: career so far",
    "Simon James’s own pages", "Tudalennau Simon James ei hun",
    "Joined the School of Archaeology and Ancient History, Leicester, in January 2000; Senior Lecturer 2002, Reader 2005, Professor (personal chair) April 2012; research at Dura-Europos, Syria, and the Ancient Akrotiri Project in Cyprus.",
    "Ymunodd ag Ysgol Archaeoleg a Hanes yr Henfyd, Caerlŷr, yn Ionawr 2000; Uwch Ddarlithydd 2002, Darllenydd 2005, Athro (cadair bersonol) Ebrill 2012; ymchwil yn Dura-Europos, Syria, a Phrosiect Akrotiri Hynafol yng Nghyprus.",
    url="https://sites.google.com/site/simonjamesarchaeologist/career-so-far")
CITES["sj-antiquity"] = src("Antiquity, 1998", "Antiquity, 1998", "Celts, politics and motivation in archaeology",
    "Simon James, Antiquity 72, no. 275 (March 1998), pp. 200–209", "Simon James, Antiquity 72, rhif 275 (Mawrth 1998), tt. 200–209",
    "Written from the Department of Archaeology, University of Durham; an answer to J. V. S. and M. R. Megaw, ‘Ancient Celts and modern ethnicity’, Antiquity 1996; the Megaws replied later in 1998.",
    "Ysgrifennwyd o Adran Archaeoleg Prifysgol Durham; ateb i J. V. S. ac M. R. Megaw, ‘Ancient Celts and modern ethnicity’, Antiquity 1996; atebodd y Megawiaid yn ddiweddarach yn 1998.",
    url="https://doi.org/10.1017/S0003598X00086415")
CITES["sj-atlantic"] = src("Simon James, The Atlantic Celts", "Simon James, The Atlantic Celts", "The Atlantic Celts: Ancient People or Modern Invention?",
    "Simon James (London: British Museum Press, 1999), 160 pages; also University of Wisconsin Press", "Simon James (Llundain: British Museum Press, 1999), 160 tudalen; hefyd University of Wisconsin Press",
    "Argues that the Greek and Roman writers never called the peoples of Britain and Ireland Celts, that there is no evidence they called themselves Celts, and that they are better called the Iron Age peoples of Britain and Ireland; the idea of Celtic speakers in Britain, Brittany and Ireland was first published in 1707, by Edward Lhuyd.",
    "Dadleua na alwodd awduron Groeg a Rhufain bobloedd Prydain ac Iwerddon yn Geltiaid erioed, nad oes tystiolaeth iddynt alw eu hunain yn Geltiaid, ac mai gwell eu galw’n bobloedd Oes yr Haearn Prydain ac Iwerddon; cyhoeddwyd y syniad o siaradwyr Celteg ym Mhrydain, Llydaw ac Iwerddon gyntaf yn 1707, gan Edward Lhuyd.",
    url="https://archive.org/details/atlanticceltsanc0000jame")
CITES["sj-lrb"] = src("London Review of Books, 1999", "London Review of Books, 1999", "How are you finding it here?",
    "Patrick Sims-Williams, London Review of Books 21, no. 21 (28 October 1999), pp. 30–31", "Patrick Sims-Williams, London Review of Books 21, rhif 21 (28 Hydref 1999), tt. 30–31",
    "Review of The Atlantic Celts: quotes James that the insular ‘Ancient Celts never existed’ and that the idea of Celtic speakers in the islands was ‘first published in 1707’; notes the press headlines, ‘Celts Were “Really Just a Scotch Myth”’ (the Independent) and ‘The Tribe that Never Was’ (the Guardian); agrees with James that Lhuyd was right that the Irish and British languages are related.",
    "Adolygiad o The Atlantic Celts: dyfynna James nad oedd ‘Ancient Celts’ yr ynysoedd ‘erioed wedi bodoli’ ac mai yn 1707 y ‘cyhoeddwyd gyntaf’ y syniad o siaradwyr Celteg yn yr ynysoedd; noda benawdau’r wasg, ‘Celts Were “Really Just a Scotch Myth”’ (yr Independent) a ‘The Tribe that Never Was’ (y Guardian); cytuna â James fod Lhuyd yn iawn fod ieithoedd Iwerddon a Phrydain yn perthyn.",
    url="https://www.lrb.co.uk/the-paper/v21/n21/patrick-sims-williams/how-are-you-finding-it-here")
CITES["sj-the"] = src("Times Higher Education, 1999", "Times Higher Education, 1999", "A lost civilisation?",
    "Simon James, Times Higher Education, 4 June 1999", "Simon James, Times Higher Education, 4 Mehefin 1999",
    "His own account of the book: the archaeology does not show waves of incoming ‘Celtic’ migrants; Iron Age Britain and Ireland held many small and varied societies; the book is no attack on anyone who calls themselves Celtic today.",
    "Ei esboniad ei hun o’r llyfr: nid yw’r archaeoleg yn dangos tonnau o fewnfudwyr ‘Celtaidd’; roedd ym Mhrydain ac Iwerddon Oes yr Haearn lawer o gymdeithasau bach ac amrywiol; nid ymosodiad ar neb sy’n galw’i hun yn Geltaidd heddiw yw’r llyfr.",
    url="https://www.timeshighereducation.com/features/a-lost-civilisation/146664.article")
CITES["sj-socialism"] = src("Socialism Today, 1999", "Socialism Today, 1999", "The Atlantic Celts: ancient people or modern invention?",
    "Geoff Jones, Socialism Today 41 (September 1999)", "Geoff Jones, Socialism Today 41 (Medi 1999)",
    "Review: James finds no evidence that the ancient islanders called themselves Celts or that Greek and Roman writers called them so; he holds that the modern idea of the island Celts grew in the eighteenth and nineteenth centuries, above all among scholars in Wales and Scotland, as an answer to an English-led British identity.",
    "Adolygiad: ni wêl James dystiolaeth i hen bobl yr ynysoedd alw eu hunain yn Geltiaid nac i awduron Groeg a Rhufain eu galw felly; daliai i’r syniad modern o Geltiaid yr ynysoedd dyfu yn y ddeunawfed a’r bedwaredd ganrif ar bymtheg, yn anad dim ymysg ysgolheigion yng Nghymru a’r Alban, fel ateb i hunaniaeth Brydeinig dan arweiniad Lloegr.",
    url="https://socialismtoday.org/archive/41/celts41.html")
CITES["sj-dura"] = src("Simon James, Dura-Europos", "Simon James, Dura-Europos", "The Excavations at Dura-Europos 1928–1937, Final Report VII: The Arms and Armour and other Military Equipment",
    "Simon James (London: British Museum Press, 2004)", "Simon James (Llundain: British Museum Press, 2004)",
    "The final report on the Roman and Persian arms and armour found by Yale University and the French Academy at Dura-Europos on the Euphrates; reviewed in Antiquity.",
    "Yr adroddiad terfynol ar arfau ac arfwisgoedd Rhufeinig a Phersiaidd a gafwyd gan Brifysgol Yale a’r Academi Ffrengig yn Dura-Europos ar lan yr Ewffrates; adolygwyd yn Antiquity.",
    url="https://www.cambridge.org/core/journals/antiquity/article/abs/simon-james-the-excavations-at-duraeuropos-conducted-by-yale-university-and-the-french-academy-of-inscriptions-and-lettres-1928-to-1937-final-report-vii-the-arms-and-armour-and-other-military-equipment-xxxii304-pages-141-figures-13-plates-4-tables-2004-london-british-museum-press-0714122483-hardback-95/7F143755DDDE9906CD1ADE25C0828374")

ATLANTIC = (B, "Simon James", "The Atlantic Celts: Ancient People or Modern Invention?", "British Museum Press, 1999",
            "The book that showed no ancient writer called the islanders Celts.", "Y llyfr a ddangosodd na alwodd yr un awdur hynafol bobl yr ynysoedd yn Geltiaid.")
ROMESWORD = (B, "Simon James", "Rome and the Sword: How Warriors and Weapons Shaped Roman History", "Thames & Hudson, 2011",
             "The Roman army and its weapons, from the early republic to the fall of the West.", "Byddin Rhufain a’i harfau, o’r weriniaeth gynnar hyd gwymp y Gorllewin.")

LONG["simon-james"] = dict(
    en=[
        "Simon James is an archaeologist of the Iron Age and of the Roman world, and a professor at the University of Leicester. In 1999 he asked a question that went to the heart of how the people of these islands are named: were the ancient Britons and Irish ever called Celts at all? His answer, set out in The Atlantic Celts, was no. No Greek or Roman writer called them Celts, there is no sign that they called themselves Celts, and the idea of ‘Celtic’ islanders came only with Edward Lhuyd’s book of 1707.[[cite:sj-atlantic,sj-lrb]]",
        "|| Born | 1957",
        "|| Trained | Institute of Archaeology, London (PhD)",
        "|| Posts | British Museum; Leverhulme fellow, Durham; University of Leicester from 2000, professor from 2012",
        "|| Great book | The Atlantic Celts: Ancient People or Modern Invention? (1999)",
        "|| Fieldwork | Dura-Europos, Syria; the Ancient Akrotiri Project, Cyprus",
        "## Learning the trade",
        "Simon James was born in 1957. He studied archaeology at the Institute of Archaeology in London, and took his doctorate there. For about ten years he worked at the British Museum, first as an archaeological illustrator, drawing the finds that come out of the ground, and then as the education officer for its prehistoric and Roman collections. It was a training in the real things of the past, the swords, brooches, pots and coins of the people who lived in Britain before and under Rome, and in explaining them to the public who came to see them.[[cite:sj-leic]]",
        "## The question of a name",
        "In the 1990s, holding a Leverhulme fellowship at the University of Durham, he turned to a question that most of his colleagues took for granted. Books, museums and television spoke of the ‘Ancient Celts’ of Britain and Ireland as if that were their own name. James went back to the evidence and asked where the name came from. In March 1998 he set out his first answer in the journal Antiquity, in an article called ‘Celts, politics and motivation in archaeology’, which answered the archaeologists Vincent and Ruth Megaw and began a debate that ran through the journal that year.[[cite:sj-antiquity]]",
        "## The Atlantic Celts",
        "The full answer came the next year. The British Museum Press published The Atlantic Celts: Ancient People or Modern Invention? in 1999, a short book of 160 pages that was printed in America by the University of Wisconsin Press as well.[[cite:sj-atlantic]] Its argument is plain. The Greek and Roman writers who described the peoples of Britain and Ireland never called them Celts; they called them Britons, Pretani, Caledonians and Hiberni, but the word Celt they kept for peoples on the mainland of Europe. Nor is there any sign that the islanders called themselves Celts. James suggested that they be called instead what they were: the Iron Age peoples of Britain and Ireland.[[cite:sj-atlantic,sj-socialism]]",
        "In his own words, as the scholar Patrick Sims-Williams quoted them in the London Review of Books, the ‘Ancient Celts’ of the islands ‘never existed’.[[cite:sj-lrb]]",
        "## Where the name came from",
        "If the ancients never used the name, who did? James traced it to one book. The idea of Celtic speakers in Britain, Brittany and Ireland, he wrote, was ‘first published in 1707’, in the Archaeologia Britannica of the Welsh scholar Edward Lhuyd, keeper of the Ashmolean Museum at Oxford.[[cite:sj-lrb]] Lhuyd had shown that Welsh, Cornish, Breton, Irish and Scottish Gaelic were sister tongues, and he chose the word ‘Celtic’ for that family of languages. James did not doubt that the languages are related; his reviewer agreed with him that Lhuyd was right about that. What he questioned was the step taken after Lhuyd, when a name for languages was stretched to the peoples who spoke them, and back across two thousand years to the Britons of the Iron Age.[[cite:sj-lrb]]",
        "He held that the modern idea of the island Celts grew up in the eighteenth and nineteenth centuries, and above all among scholars in Wales and Scotland, who were looking for a past of their own beside the England-led Britain of their day.[[cite:sj-socialism]] It is the same story this site tells in its long read on Edward Lhuyd and the name ‘Celtic’: for two thousand years the people of this island called themselves Britons and Cymry, and the word ‘Celt’ came to them from a book.",
        "## A storm in the newspapers",
        "The book made headlines. The Independent reported that the Celts were ‘really just a Scotch myth’, and the Guardian called them ‘the tribe that never was’.[[cite:sj-lrb]] In June 1999 James wrote his own account of the book for the Times Higher Education. The archaeology, he explained, does not show waves of ‘Celtic’ migrants sweeping into the islands; instead it shows many small and varied societies, each with its own ways, living in Britain and Ireland in the Iron Age. And he was careful to say that the book was no attack on anyone who feels a Celtic identity today; it was a question about the evidence for the past.[[cite:sj-the]]",
        "## What it means for Wales",
        "For Wales, James’s work gives the backing of modern archaeology to what the Welsh have always said about themselves. The old poets of the Cynfeirdd and the chroniclers called their people Brython and Cymry, the Britons and the fellow-countrymen, and never Celts. The Roman writers knew the tribes of Wales as Britons: the Silures, the Ordovices, the Demetae and the Deceangli. James’s book showed that the ancient writers agree with the Welsh tradition, and that the name ‘Celt’ is a newcomer of the last three hundred years.[[cite:sj-atlantic]]",
        "## Professor at Leicester",
        "In January 2000 he joined the School of Archaeology and Ancient History at the University of Leicester. He became Senior Lecturer in 2002, Reader in 2005, and in April 2012 he was given a personal chair as Professor of Archaeology.[[cite:sj-career,sj-leic]]",
        "## Rome and the sword",
        "His other great love is the Roman army. For many years he has studied Dura-Europos, the fortress city on the Euphrates in Syria, where the Romans and the Persians fought in the third century, and where the dry earth kept shields, armour and even painted wood. In 2004 the British Museum Press published his final report on the arms and armour found there by Yale University and the French Academy, and from 2010 to 2012 the Leverhulme Trust paid for much of his leave to study the Roman military base in the city.[[cite:sj-dura,sj-leic]] In 2011 he brought it all together in Rome and the Sword: How Warriors and Weapons Shaped Roman History. He has also led the Ancient Akrotiri Project in Cyprus.[[cite:sj-career]]",
        "## His place in the story",
        "Simon James stands in a long line. Before him, Sir William Betham in 1834 and R. W. Morgan in 1857 had already said that the Cymry were not Celts, from the evidence of language and of the Welsh tradition. James came to the same question from the ground, from the finds and the ancient writers, and in 2003 the archaeologist John Collis, working on his own, came to the same view. Together they changed how many scholars speak of the ancient Britons.[[cite:sj-atlantic]]",
    ],
    cy=[
        "Archaeolegydd Oes yr Haearn a’r byd Rhufeinig yw Simon James, ac athro ym Mhrifysgol Caerlŷr. Yn 1999 gofynnodd gwestiwn a aeth at galon y ffordd yr enwir pobl yr ynysoedd hyn: a gafodd y Brythoniaid a’r Gwyddelod hynafol eu galw’n Geltiaid erioed? Ei ateb, yn The Atlantic Celts, oedd na. Ni alwodd unrhyw awdur Groeg na Rhufeinig hwy’n Geltiaid, nid oes arwydd iddynt alw eu hunain yn Geltiaid, a dim ond gyda llyfr Edward Lhuyd yn 1707 y daeth y syniad o ynyswyr ‘Celtaidd’.[[cite:sj-atlantic,sj-lrb]]",
        "|| Ganed | 1957",
        "|| Hyfforddwyd | Y Sefydliad Archaeoleg, Llundain (PhD)",
        "|| Swyddi | Yr Amgueddfa Brydeinig; cymrawd Leverhulme, Durham; Prifysgol Caerlŷr o 2000, athro o 2012",
        "|| Ei lyfr mawr | The Atlantic Celts: Ancient People or Modern Invention? (1999)",
        "|| Gwaith maes | Dura-Europos, Syria; Prosiect Akrotiri Hynafol, Cyprus",
        "## Dysgu’r grefft",
        "Ganed Simon James yn 1957. Astudiodd archaeoleg yn y Sefydliad Archaeoleg yn Llundain, a chymerodd ei ddoethuriaeth yno. Am tua deng mlynedd bu’n gweithio yn yr Amgueddfa Brydeinig, yn gyntaf fel darlunydd archaeolegol, yn tynnu lluniau o’r pethau a ddaw o’r ddaear, ac yna fel swyddog addysg ei chasgliadau cynhanesyddol a Rhufeinig. Hyfforddiant oedd hwn ym mhethau go iawn y gorffennol, cleddyfau, tlysau, potiau a darnau arian y bobl a fu’n byw ym Mhrydain cyn Rhufain a than Rufain, ac mewn eu hesbonio i’r cyhoedd a ddeuai i’w gweld.[[cite:sj-leic]]",
        "## Cwestiwn enw",
        "Yn y 1990au, ac yntau’n gymrawd Leverhulme ym Mhrifysgol Durham, trodd at gwestiwn a gymerai’r rhan fwyaf o’i gydweithwyr yn ganiataol. Soniai llyfrau, amgueddfeydd a’r teledu am ‘Geltiaid Hynafol’ Prydain ac Iwerddon fel petai hwnnw’n enw iddynt hwy eu hunain. Aeth James yn ôl at y dystiolaeth a gofyn o ble y daeth yr enw. Ym Mawrth 1998 gosododd ei ateb cyntaf yn y cylchgrawn Antiquity, mewn erthygl o’r enw ‘Celts, politics and motivation in archaeology’, a atebai’r archaeolegwyr Vincent a Ruth Megaw ac a gychwynnodd ddadl a redodd drwy’r cylchgrawn y flwyddyn honno.[[cite:sj-antiquity]]",
        "## The Atlantic Celts",
        "Daeth yr ateb llawn y flwyddyn ddilynol. Cyhoeddodd Gwasg yr Amgueddfa Brydeinig The Atlantic Celts: Ancient People or Modern Invention? yn 1999, llyfr byr o 160 tudalen a argraffwyd yn America gan Wasg Prifysgol Wisconsin hefyd.[[cite:sj-atlantic]] Mae ei ddadl yn blaen. Ni alwodd yr awduron Groeg a Rhufeinig a ddisgrifiodd bobloedd Prydain ac Iwerddon hwy’n Geltiaid erioed; galwent hwy’n Frythoniaid, Pretani, Caledoniaid a Hiberni, ond cadwent y gair Celt i bobloedd ar dir mawr Ewrop. Nid oes arwydd chwaith i’r ynyswyr alw eu hunain yn Geltiaid. Awgrymodd James eu galw yn hytrach yr hyn oeddynt: pobloedd Oes yr Haearn Prydain ac Iwerddon.[[cite:sj-atlantic,sj-socialism]]",
        "Yn ei eiriau ei hun, fel y dyfynnodd yr ysgolhaig Patrick Sims-Williams hwy yn y London Review of Books, ‘ni fu erioed’ y fath beth â ‘Cheltiaid Hynafol’ yr ynysoedd.[[cite:sj-lrb]]",
        "## O ble y daeth yr enw",
        "Os na ddefnyddiodd yr hynafiaid yr enw, pwy a’i defnyddiodd? Olrheiniodd James ef i un llyfr. Cyhoeddwyd y syniad o siaradwyr Celteg ym Mhrydain, Llydaw ac Iwerddon, meddai, ‘gyntaf yn 1707’, yn Archaeologia Britannica yr ysgolhaig o Gymro Edward Lhuyd, ceidwad Amgueddfa Ashmole yn Rhydychen.[[cite:sj-lrb]] Roedd Lhuyd wedi dangos bod y Gymraeg, y Gernyweg, y Llydaweg, y Wyddeleg a Gaeleg yr Alban yn chwaer-ieithoedd, a dewisodd y gair ‘Celtaidd’ am y teulu hwnnw o ieithoedd. Nid amheuai James fod yr ieithoedd yn perthyn; cytunai ei adolygydd ag ef fod Lhuyd yn iawn am hynny. Yr hyn a gwestiynodd oedd y cam a gymerwyd ar ôl Lhuyd, pan estynnwyd enw ar ieithoedd at y bobloedd a’u siaradai, ac yn ôl ar draws dwy fil o flynyddoedd at Frythoniaid Oes yr Haearn.[[cite:sj-lrb]]",
        "Daliai mai yn y ddeunawfed a’r bedwaredd ganrif ar bymtheg y tyfodd y syniad modern o Geltiaid yr ynysoedd, yn anad dim ymysg ysgolheigion yng Nghymru a’r Alban, a oedd yn chwilio am orffennol iddynt eu hunain wrth ochr Prydain eu dydd dan arweiniad Lloegr.[[cite:sj-socialism]] Dyma’r un hanes ag a adroddir yn erthygl y wefan hon ar Edward Lhuyd a’r enw ‘Celtaidd’: am ddwy fil o flynyddoedd galwodd pobl yr ynys hon eu hunain yn Frythoniaid ac yn Gymry, ac o lyfr y daeth y gair ‘Celt’ atynt.",
        "## Storm yn y papurau newydd",
        "Gwnaeth y llyfr benawdau. Adroddodd yr Independent mai ‘chwedl Albanaidd yn unig’ oedd y Celtiaid, a’u galwodd y Guardian yn ‘llwyth na fu erioed’.[[cite:sj-lrb]] Ym Mehefin 1999 ysgrifennodd James ei esboniad ei hun o’r llyfr i’r Times Higher Education. Nid yw’r archaeoleg, eglurodd, yn dangos tonnau o fewnfudwyr ‘Celtaidd’ yn ysgubo i’r ynysoedd; yn hytrach mae’n dangos llawer o gymdeithasau bach ac amrywiol, pob un â’i ffyrdd ei hun, yn byw ym Mhrydain ac Iwerddon yn Oes yr Haearn. A bu’n ofalus i ddweud nad ymosodiad ar neb sy’n teimlo hunaniaeth Geltaidd heddiw oedd y llyfr; cwestiwn oedd am y dystiolaeth am y gorffennol.[[cite:sj-the]]",
        "## Beth mae’n ei olygu i Gymru",
        "I Gymru, mae gwaith James yn rhoi cefnogaeth archaeoleg fodern i’r hyn a ddywedodd y Cymry erioed amdanynt eu hunain. Galwai hen feirdd y Cynfeirdd a’r croniclwyr eu pobl yn Frython ac yn Gymry, y Brythoniaid a’r cydwladwyr, ac nid yn Geltiaid erioed. Adwaenai’r awduron Rhufeinig lwythau Cymru fel Brythoniaid: y Silwriaid, yr Ordofigiaid, y Demetae a’r Deceangli. Dangosodd llyfr James fod yr awduron hynafol yn cytuno â thraddodiad Cymru, ac mai newydd-ddyfodiad y tri chan mlynedd diwethaf yw’r enw ‘Celt’.[[cite:sj-atlantic]]",
        "## Athro yng Nghaerlŷr",
        "Yn Ionawr 2000 ymunodd ag Ysgol Archaeoleg a Hanes yr Henfyd ym Mhrifysgol Caerlŷr. Daeth yn Uwch Ddarlithydd yn 2002, yn Ddarllenydd yn 2005, ac yn Ebrill 2012 cafodd gadair bersonol fel Athro Archaeoleg.[[cite:sj-career,sj-leic]]",
        "## Rhufain a’r cleddyf",
        "Ei gariad mawr arall yw byddin Rhufain. Ers blynyddoedd lawer bu’n astudio Dura-Europos, y ddinas gaerog ar lan yr Ewffrates yn Syria, lle bu’r Rhufeiniaid a’r Persiaid yn ymladd yn y drydedd ganrif, a lle cadwodd y pridd sych darianau, arfwisgoedd a hyd yn oed bren wedi’i baentio. Yn 2004 cyhoeddodd Gwasg yr Amgueddfa Brydeinig ei adroddiad terfynol ar yr arfau a’r arfwisgoedd a gafwyd yno gan Brifysgol Yale a’r Academi Ffrengig, ac o 2010 hyd 2012 talodd Ymddiriedolaeth Leverhulme am ran fawr o’i gyfnod ymchwil ar wersyll milwrol Rhufeinig y ddinas.[[cite:sj-dura,sj-leic]] Yn 2011 dygodd y cyfan ynghyd yn Rome and the Sword: How Warriors and Weapons Shaped Roman History. Mae hefyd wedi arwain Prosiect Akrotiri Hynafol yng Nghyprus.[[cite:sj-career]]",
        "## Ei le yn yr hanes",
        "Saif Simon James mewn llinach hir. O’i flaen, roedd Syr William Betham yn 1834 ac R. W. Morgan yn 1857 eisoes wedi dweud nad Celtiaid oedd y Cymry, o dystiolaeth iaith a thraddodiad Cymru. Daeth James at yr un cwestiwn o’r ddaear, o’r darganfyddiadau a’r awduron hynafol, ac yn 2003 daeth yr archaeolegydd John Collis, yn gweithio ar ei ben ei hun, i’r un farn. Gyda’i gilydd newidiasant y ffordd y mae llawer o ysgolheigion yn sôn am y Brythoniaid hynafol.[[cite:sj-atlantic]]",
    ],
    refs=[ATLANTIC, ROMESWORD],
)

# ---------------------------------------------------------------- John Collis
CITES["jc-shef"] = src("University of Sheffield", "Prifysgol Sheffield", "Professor John Collis",
    "Department of Archaeology, University of Sheffield, staff page", "Adran Archaeoleg, Prifysgol Sheffield, tudalen staff",
    "Began in archaeology as a schoolboy in Winchester, his native city; his excavation at Owslebury was ‘one of the first large scale excavations of an Iron Age and Roman native settlement in this country’, with interim reports in the Antiquaries Journal in 1968 and 1970; major recent excavations in the Auvergne; holds that the Celts in Britain are a modern invention, and his book on them looks at how they were re-invented in the sixteenth and seventeenth centuries.",
    "Dechreuodd ym myd archaeoleg yn fachgen ysgol yng Nghaerwynt, ei ddinas enedigol; roedd ei gloddio yn Owslebury yn ‘un o’r cloddiadau mawr cyntaf ar anheddiad brodorol o Oes yr Haearn a’r cyfnod Rhufeinig yn y wlad hon’, gydag adroddiadau interim yn yr Antiquaries Journal yn 1968 a 1970; prif gloddiadau diweddar yn Auvergne; deil mai dyfais fodern yw’r Celtiaid ym Mhrydain, ac edrych ei lyfr arnynt ar sut yr ail-ddyfeisiwyd hwy yn yr unfed ganrif ar bymtheg a’r ail ganrif ar bymtheg.",
    url="https://sheffield.ac.uk/hpdh/people/history-staff/john-collis")
CITES["jc-prabook"] = src("Prabook", "Prabook", "John Collis, archaeologist",
    "Prabook biographical record", "Cofnod bywgraffyddol Prabook",
    "Born 19 May 1944 in Winchester; studied at Prague, Tübingen and Cambridge (Pembroke College), PhD Cambridge; joined the Department of Archaeology at Sheffield in 1972; professor 1990; emeritus professor from 2004.",
    "Ganed 19 Mai 1944 yng Nghaerwynt; astudiodd ym Mhrâg, Tübingen a Chaergrawnt (Coleg Penfro), PhD Caergrawnt; ymunodd ag Adran Archaeoleg Sheffield yn 1972; athro 1990; athro emeritws o 2004.",
    url="https://prabook.com/web/john.collis/2223321")
CITES["jc-ads"] = src("Archaeology Data Service", "Gwasanaeth Data Archaeoleg", "John Collis: publications",
    "Archaeology Data Service library", "Llyfrgell y Gwasanaeth Data Archaeoleg",
    "Among his writings: Winchester Excavations, volume II, 1949–60: Excavations in the Suburbs and Western Parts of the Town (1978); ‘Aulnat (Puy-de-Dôme) and urbanisation’ (1984).",
    "Ymhlith ei ysgrifau: Winchester Excavations, cyfrol II, 1949–60: Excavations in the Suburbs and Western Parts of the Town (1978); ‘Aulnat (Puy-de-Dôme) and urbanisation’ (1984).",
    url="https://archaeologydataservice.ac.uk/library/browse/personDetails.xhtml?personId=2197")
CITES["jc-codoa"] = src("Oxford Dictionary of Archaeology", "Geiriadur Archaeoleg Rhydychen", "Aulnat",
    "Timothy Darvill, The Concise Oxford Dictionary of Archaeology (Oxford University Press)", "Timothy Darvill, The Concise Oxford Dictionary of Archaeology (Gwasg Prifysgol Rhydychen)",
    "Aulnat, near Clermont-Ferrand in the Auvergne: an open settlement of the later Iron Age excavated by Robert Périchon from 1966, joined by a British team under John Collis from 1973; occupation began in the third century BC.",
    "Aulnat, ger Clermont-Ferrand yn Auvergne: anheddiad agored o ddiwedd Oes yr Haearn a gloddiwyd gan Robert Périchon o 1966, gyda thîm Prydeinig dan John Collis yn ymuno o 1973; dechreuodd pobl fyw yno yn y drydedd ganrif CC.",
    url=None)
CITES["jc-celts"] = src("John Collis, The Celts", "John Collis, The Celts", "The Celts: Origins, Myths and Inventions",
    "John Collis (Stroud: Tempus, 2003), 256 pages", "John Collis (Stroud: Tempus, 2003), 256 tudalen",
    "How the name ‘Celts’ was given and spread, from the Greek writers to the scholars of the sixteenth and later centuries who re-invented the Celts; the classical writers never called the inhabitants of the British Isles Celts, and to call ancient Britain Celtic is a modern invention; reviewed in the Archaeological Journal 161 (2004) and in Antiquity (2004).",
    "Sut y rhoddwyd ac y lledodd yr enw ‘Celtiaid’, o’r awduron Groeg hyd ysgolheigion yr unfed ganrif ar bymtheg a’r canrifoedd wedyn a ail-ddyfeisiodd y Celtiaid; ni alwodd yr awduron clasurol drigolion Ynysoedd Prydain yn Geltiaid erioed, a dyfais fodern yw galw Prydain hynafol yn Geltaidd; adolygwyd yn yr Archaeological Journal 161 (2004) ac yn Antiquity (2004).",
    url="https://www.tandfonline.com/doi/abs/10.1080/00665983.2004.11020583")
CITES["jc-megaw"] = src("Antiquity, 2004", "Antiquity, 2004", "Review of John Collis, The Celts: Origins, Myths and Inventions",
    "J. V. S. and M. R. Megaw, Antiquity 78 (September 2004)", "J. V. S. ac M. R. Megaw, Antiquity 78 (Medi 2004)",
    "The reviewers note that Collis had first argued about ten years before that the Celts, as a people, were a nineteenth-century invention, and had first argued too for giving up the usual ways of dividing up the past.",
    "Noda’r adolygwyr fod Collis wedi dadlau gyntaf tua deng mlynedd ynghynt mai dyfais y bedwaredd ganrif ar bymtheg oedd y Celtiaid fel pobl, ac wedi dadlau hefyd dros roi’r gorau i’r ffyrdd arferol o rannu’r gorffennol.",
    url="https://go.gale.com/ps/i.do?id=GALE%7CA123120572")
CITES["jc-politics"] = src("Celts and politics, 1996", "Celts and politics, 1996", "Celts and politics",
    "John Collis, in P. Graves-Brown, S. Jones and C. Gamble (eds), Cultural Identity and Archaeology (London: Routledge, 1996), pp. 167–178",
    "John Collis, yn P. Graves-Brown, S. Jones a C. Gamble (gol.), Cultural Identity and Archaeology (Llundain: Routledge, 1996), tt. 167–178",
    "His first full paper on how the name ‘Celts’ has been used, and on the politics behind it.",
    "Ei bapur llawn cyntaf ar sut y defnyddiwyd yr enw ‘Celtiaid’, a’r wleidyddiaeth y tu ôl iddo.",
    url=None)
CITES["jc-books"] = src("Cardiff University reading list", "Rhestr ddarllen Prifysgol Caerdydd", "Iron Age Europe: reading",
    "Cardiff University module reading list", "Rhestr ddarllen modiwl, Prifysgol Caerdydd",
    "John Collis, The European Iron Age (London: Batsford, 1984); John Collis, Oppida: Earliest Towns North of the Alps (Sheffield, 1984).",
    "John Collis, The European Iron Age (Llundain: Batsford, 1984); John Collis, Oppida: Earliest Towns North of the Alps (Sheffield, 1984).",
    url="https://data.cardiff.ac.uk/legacy/grails/module/HS2365/14A.html")
CITES["jc-digging"] = src("John Collis, Digging up the Past", "John Collis, Digging up the Past", "Digging up the Past: An Introduction to Archaeological Excavation",
    "John Collis (Stroud: Sutton, 2001)", "John Collis (Stroud: Sutton, 2001)",
    "His guide to how an excavation is planned, dug and recorded, drawn from forty years in the field.",
    "Ei arweiniad i sut y cynllunnir, y cloddir ac y cofnodir cloddiad, o ddeugain mlynedd yn y maes.",
    url="https://archive.org/details/digginguppastint0000coll")

CITES["jc-states"] = src("Celtic Chiefdom, Celtic State", "Celtic Chiefdom, Celtic State", "States without centres? The middle La Tène period in temperate Europe",
    "John Collis, in Bettina Arnold and D. Blair Gibson (eds), Celtic Chiefdom, Celtic State (Cambridge: Cambridge University Press, 1995), pp. 75–80",
    "John Collis, yn Bettina Arnold a D. Blair Gibson (gol.), Celtic Chiefdom, Celtic State (Caergrawnt: Gwasg Prifysgol Caergrawnt, 1995), tt. 75–80",
    "His paper on how the peoples of Iron Age Europe could be organised as states without great central towns, in the middle La Tène period, before the oppida were built.",
    "Ei bapur ar sut y gallai pobloedd Ewrop Oes yr Haearn fod wedi’u trefnu’n wladwriaethau heb drefi canolog mawr, yng nghanol cyfnod La Tène, cyn codi’r oppida.",
    url="https://searchworks.stanford.edu/view/3086499")

CELTSBOOK = (B, "John Collis", "The Celts: Origins, Myths and Inventions", "Tempus, 2003",
             "How the name was given, and how the Celts of Britain were invented in modern times.", "Sut y rhoddwyd yr enw, a sut y dyfeisiwyd Celtiaid Prydain yn y cyfnod modern.")
EUROIRON = (B, "John Collis", "The European Iron Age", "Batsford, 1984",
            "The Iron Age of Europe from the Mediterranean to the north.", "Oes yr Haearn yn Ewrop o Fôr y Canoldir i’r gogledd.")

LONG["john-collis"] = dict(
    en=[
        "John Collis is one of the leading archaeologists of the European Iron Age, and Emeritus Professor of Archaeology at the University of Sheffield. After forty years of digging the settlements and first towns of Iron Age Europe, from his native Winchester to the Auvergne in France, he wrote The Celts: Origins, Myths and Inventions (2003), which traced how the name ‘Celts’ came to be given to the ancient Britons, and concluded that the Celts of Britain are a modern invention.[[cite:jc-shef,jc-celts]]",
        "|| Born | 19 May 1944, Winchester",
        "|| Studied | Prague, Tübingen and Cambridge (PhD)",
        "|| Post | University of Sheffield from 1972; professor 1990; emeritus from 2004",
        "|| Great digs | Owslebury, Hampshire; Winchester; Aulnat, Auvergne",
        "|| Great book | The Celts: Origins, Myths and Inventions (2003)",
        "## A schoolboy in Winchester",
        "John Collis was born on 19 May 1944 in Winchester, the old capital of Wessex, and he began in archaeology there as a schoolboy, digging in the city where layer lies on layer, from the Iron Age through the Romans to the kings of the English.[[cite:jc-prabook,jc-shef]] Years later he would publish the excavations in the suburbs and western parts of the town carried out between 1949 and 1960, as the second volume of the Winchester Excavations, in 1978.[[cite:jc-ads]]",
        "## Prague, Tübingen and Cambridge",
        "He did not learn his trade in England alone. He studied in Prague and in Tübingen, in the heart of the lands where the great Iron Age finds of central Europe had been made, and at Pembroke College, Cambridge, where he took his doctorate.[[cite:jc-prabook]] It gave him what few British archaeologists of his day had: a knowledge of the Iron Age of the whole continent at first hand, in its own languages, and the habit of looking at Britain as one part of a wider Europe.",
        "## Owslebury",
        "His first great excavation was at Owslebury, near Winchester. There he uncovered a farming settlement of the native people of Britain that lasted from the Iron Age through the Roman centuries, and the University of Sheffield calls it ‘one of the first large scale excavations of an Iron Age and Roman native settlement in this country’. His interim reports appeared in the Antiquaries Journal in 1968 and 1970.[[cite:jc-shef]] Digging a whole settlement, rather than a trench through a hillfort rampart, showed how ordinary Britons lived, farmed and buried their dead across many generations.",
        "## Professor at Sheffield",
        "In 1972 he joined the Department of Archaeology at the University of Sheffield, and he stayed there for the rest of his career. He was made professor in 1990, served for a time as head of the department, and became Emeritus Professor in October 2004.[[cite:jc-prabook,jc-shef]] Generations of students learned from him how to dig, and in 2001 he set it all down in Digging up the Past: An Introduction to Archaeological Excavation.[[cite:jc-digging]]",
        "## Aulnat and the first towns",
        "From 1973 he led a British team at Aulnat, near Clermont-Ferrand in the Auvergne, joining the French archaeologist Robert Périchon, who had begun digging there in 1966. They found a large open settlement where people had lived and worked from the third century before Christ, a place of craftsmen and traders before the hill towns of the Gauls were built.[[cite:jc-codoa,jc-ads]] Out of this work came two books in 1984: The European Iron Age, a survey of the whole continent, and Oppida: Earliest Towns North of the Alps, on the great walled towns that the peoples of Gaul and Britain built in the last centuries before Rome.[[cite:jc-books]]",
        "He asked, too, how the peoples of that age were ruled. In a paper of 1995, ‘States without centres?’, written for a book of essays published by Cambridge University Press, he looked at the middle centuries of the Iron Age on the continent, before the great walled towns were built, and argued that peoples could be organised as states, with their own laws, coins and leaders, without a single great town at their heart. It is a picture that fits the Britons well, whose kingdoms, from the Silures to the Ordovices, were ruled from many hillforts and homesteads rather than from one capital.[[cite:jc-states]]",
        "## Celts and politics",
        "Knowing the Iron Age of Europe so well, Collis came to doubt the word that everyone used for it. In the 1990s he began to argue that the ‘Celts’, as one people spread across Europe and the British Isles, were an invention of the nineteenth century.[[cite:jc-megaw]] In 1996 he set out the case in a paper called ‘Celts and politics’, in a book on cultural identity and archaeology, looking at how the name had been used, and for what ends, since it was first applied to the peoples of these islands.[[cite:jc-politics]]",
        "## The Celts: Origins, Myths and Inventions",
        "In 2003 he brought the whole story together in The Celts: Origins, Myths and Inventions, a book of 256 pages published by Tempus.[[cite:jc-celts]] He went back to the Greek and Roman writers and showed that they never called the people of the British Isles Celts: the word was theirs for peoples on the mainland. Then he followed the name forward, and showed how scholars from the sixteenth century onwards re-invented the Celts and gave the name to the ancient Britons, a people who had never used it of themselves. His conclusion was that the Celts of Britain are a modern invention.[[cite:jc-shef,jc-celts]]",
        "## Two scholars, one answer",
        "Collis came to his view on his own, from the Iron Age of the continent, while Simon James came to the same answer from the evidence of Britain and Ireland in The Atlantic Celts of 1999. Their two books, read together, show the same thing from two sides: the Britons of the Iron Age were never called Celts by the writers who knew them.[[cite:jc-celts]] Not every archaeologist agreed, and the debate still runs in the journals, but the question they asked can no longer be ignored.[[cite:jc-megaw]]",
        "## What it means for Wales",
        "For Wales, Collis’s book is a scholar’s proof of what the Welsh have always known. The people of Wales called themselves Brython and Cymry; the Romans called them Britons, and named their tribes the Silures, the Ordovices, the Demetae and the Deceangli. The name ‘Celt’ came to them only in modern times, from Edward Lhuyd’s name for a family of languages in 1707 and from those who stretched it after him. As this site’s long read on Lhuyd tells, the Welsh are Britons and Cymry, and John Collis’s work stands with that.[[cite:jc-celts]]",
        "## Honoured by his colleagues",
        "Long after he retired, his colleagues and students from across Europe honoured him with a book of essays, Challenging Preconceptions of the European Iron Age, a fitting title for a man who spent his life asking whether what everyone believed was really so.[[cite:jc-shef]]",
    ],
    cy=[
        "Mae John Collis yn un o brif archaeolegwyr Oes yr Haearn yn Ewrop, ac yn Athro Emeritws Archaeoleg ym Mhrifysgol Sheffield. Ar ôl deugain mlynedd o gloddio aneddiadau a threfi cyntaf Ewrop Oes yr Haearn, o Gaerwynt ei ddinas enedigol hyd Auvergne yn Ffrainc, ysgrifennodd The Celts: Origins, Myths and Inventions (2003), a olrheiniodd sut y daethpwyd i roi’r enw ‘Celtiaid’ ar yr hen Frythoniaid, a dod i’r casgliad mai dyfais fodern yw Celtiaid Prydain.[[cite:jc-shef,jc-celts]]",
        "|| Ganed | 19 Mai 1944, Caerwynt",
        "|| Astudiodd | Prâg, Tübingen a Chaergrawnt (PhD)",
        "|| Swydd | Prifysgol Sheffield o 1972; athro 1990; emeritws o 2004",
        "|| Cloddiadau mawr | Owslebury, Hampshire; Caerwynt; Aulnat, Auvergne",
        "|| Ei lyfr mawr | The Celts: Origins, Myths and Inventions (2003)",
        "## Bachgen ysgol yng Nghaerwynt",
        "Ganed John Collis ar 19 Mai 1944 yng Nghaerwynt, hen brifddinas Wessex, a dechreuodd ym myd archaeoleg yno yn fachgen ysgol, yn cloddio yn y ddinas lle mae haen ar haen, o Oes yr Haearn drwy’r Rhufeiniaid hyd frenhinoedd y Saeson.[[cite:jc-prabook,jc-shef]] Flynyddoedd wedyn byddai’n cyhoeddi’r cloddiadau ym maestrefi a rhannau gorllewinol y dref a wnaed rhwng 1949 a 1960, fel ail gyfrol y Winchester Excavations, yn 1978.[[cite:jc-ads]]",
        "## Prâg, Tübingen a Chaergrawnt",
        "Nid yn Lloegr yn unig y dysgodd ei grefft. Astudiodd ym Mhrâg ac yn Tübingen, yng nghanol y tiroedd lle cafwyd darganfyddiadau mawr Oes yr Haearn canolbarth Ewrop, ac yng Ngholeg Penfro, Caergrawnt, lle cymerodd ei ddoethuriaeth.[[cite:jc-prabook]] Rhoddodd hyn iddo’r hyn nad oedd gan lawer o archaeolegwyr Prydain ei ddydd: gwybodaeth uniongyrchol am Oes yr Haearn y cyfandir cyfan, yn ei ieithoedd ei hun, a’r arfer o edrych ar Brydain fel un rhan o Ewrop ehangach.",
        "## Owslebury",
        "Ei gloddiad mawr cyntaf oedd yn Owslebury, ger Caerwynt. Yno dadorchuddiodd anheddiad ffermio o bobl frodorol Prydain a barhaodd o Oes yr Haearn drwy’r canrifoedd Rhufeinig, a geilw Prifysgol Sheffield ef yn ‘un o’r cloddiadau mawr cyntaf ar anheddiad brodorol o Oes yr Haearn a’r cyfnod Rhufeinig yn y wlad hon’. Ymddangosodd ei adroddiadau interim yn yr Antiquaries Journal yn 1968 a 1970.[[cite:jc-shef]] Drwy gloddio anheddiad cyfan, yn hytrach na ffos drwy ragfur bryngaer, dangoswyd sut roedd Brythoniaid cyffredin yn byw, yn ffermio ac yn claddu eu meirw dros genedlaethau lawer.",
        "## Athro yn Sheffield",
        "Yn 1972 ymunodd ag Adran Archaeoleg Prifysgol Sheffield, ac arhosodd yno weddill ei yrfa. Fe’i gwnaed yn athro yn 1990, bu’n bennaeth yr adran am gyfnod, a daeth yn Athro Emeritws yn Hydref 2004.[[cite:jc-prabook,jc-shef]] Dysgodd cenedlaethau o fyfyrwyr ganddo sut i gloddio, ac yn 2001 rhoddodd y cyfan ar bapur yn Digging up the Past: An Introduction to Archaeological Excavation.[[cite:jc-digging]]",
        "## Aulnat a’r trefi cyntaf",
        "O 1973 arweiniodd dîm Prydeinig yn Aulnat, ger Clermont-Ferrand yn Auvergne, gan ymuno â’r archaeolegydd Ffrengig Robert Périchon, a ddechreuasai gloddio yno yn 1966. Cawsant anheddiad agored mawr lle bu pobl yn byw ac yn gweithio o’r drydedd ganrif cyn Crist, lle i grefftwyr a masnachwyr cyn codi trefi bryniau’r Galiaid.[[cite:jc-codoa,jc-ads]] O’r gwaith hwn daeth dau lyfr yn 1984: The European Iron Age, arolwg o’r cyfandir cyfan, ac Oppida: Earliest Towns North of the Alps, ar y trefi caerog mawr a gododd pobloedd Gâl a Phrydain yn y canrifoedd olaf cyn Rhufain.[[cite:jc-books]]",
        "Gofynnodd hefyd sut y rheolid pobloedd yr oes honno. Mewn papur yn 1995, ‘States without centres?’, a ysgrifennwyd i lyfr o ysgrifau a gyhoeddwyd gan Wasg Prifysgol Caergrawnt, edrychodd ar ganrifoedd canol Oes yr Haearn ar y cyfandir, cyn codi’r trefi caerog mawr, a dadlau y gallai pobloedd fod wedi’u trefnu’n wladwriaethau, gyda’u cyfreithiau, eu darnau arian a’u harweinwyr eu hunain, heb un dref fawr yn eu calon. Mae’n ddarlun sy’n gweddu’n dda i’r Brythoniaid, y rheolid eu teyrnasoedd, o’r Silwriaid hyd yr Ordofigiaid, o lawer o fryngaerau a thyddynnod yn hytrach nag o un brifddinas.[[cite:jc-states]]",
        "## Y Celtiaid a gwleidyddiaeth",
        "Ac yntau’n adnabod Oes yr Haearn yn Ewrop mor dda, daeth Collis i amau’r gair a ddefnyddiai pawb amdani. Yn y 1990au dechreuodd ddadlau mai dyfais y bedwaredd ganrif ar bymtheg oedd y ‘Celtiaid’, fel un bobl ar wasgar ar draws Ewrop ac Ynysoedd Prydain.[[cite:jc-megaw]] Yn 1996 gosododd yr achos mewn papur o’r enw ‘Celts and politics’, mewn llyfr ar hunaniaeth ddiwylliannol ac archaeoleg, gan edrych ar sut y defnyddiwyd yr enw, ac i ba ddiben, ers ei roi gyntaf ar bobloedd yr ynysoedd hyn.[[cite:jc-politics]]",
        "## The Celts: Origins, Myths and Inventions",
        "Yn 2003 dygodd yr hanes cyfan ynghyd yn The Celts: Origins, Myths and Inventions, llyfr o 256 tudalen a gyhoeddwyd gan Tempus.[[cite:jc-celts]] Aeth yn ôl at yr awduron Groeg a Rhufeinig a dangos na alwasant bobl Ynysoedd Prydain yn Geltiaid erioed: eu gair hwy oedd hwnnw am bobloedd y tir mawr. Yna dilynodd yr enw ymlaen, a dangos sut yr ail-ddyfeisiodd ysgolheigion o’r unfed ganrif ar bymtheg ymlaen y Celtiaid a rhoi’r enw ar yr hen Frythoniaid, pobl na ddefnyddiodd mohono amdanynt eu hunain erioed. Ei gasgliad oedd mai dyfais fodern yw Celtiaid Prydain.[[cite:jc-shef,jc-celts]]",
        "## Dau ysgolhaig, un ateb",
        "Daeth Collis at ei farn ar ei ben ei hun, o Oes yr Haearn y cyfandir, tra daeth Simon James at yr un ateb o dystiolaeth Prydain ac Iwerddon yn The Atlantic Celts yn 1999. Mae eu dau lyfr, o’u darllen gyda’i gilydd, yn dangos yr un peth o ddwy ochr: ni alwyd Brythoniaid Oes yr Haearn yn Geltiaid erioed gan yr awduron a’u hadwaenai.[[cite:jc-celts]] Ni chytunodd pob archaeolegydd, ac mae’r ddadl yn dal i redeg yn y cylchgronau, ond ni ellir anwybyddu’r cwestiwn a ofynasant mwyach.[[cite:jc-megaw]]",
        "## Beth mae’n ei olygu i Gymru",
        "I Gymru, mae llyfr Collis yn brawf ysgolhaig o’r hyn a wyddai’r Cymry erioed. Galwai pobl Cymru eu hunain yn Frython ac yn Gymry; galwai’r Rhufeiniaid hwy’n Frythoniaid, ac enwi eu llwythau yn Silwriaid, Ordofigiaid, Demetae a Deceangli. Dim ond yn y cyfnod modern y daeth yr enw ‘Celt’ atynt, o enw Edward Lhuyd ar deulu o ieithoedd yn 1707 ac oddi wrth y rhai a’i hestynnodd ar ei ôl. Fel y dywed erthygl y wefan hon ar Lhuyd, Brythoniaid a Chymry yw’r Cymry, ac mae gwaith John Collis yn sefyll gyda hynny.[[cite:jc-celts]]",
        "## Anrhydedd gan ei gydweithwyr",
        "Ymhell wedi iddo ymddeol, anrhydeddodd ei gydweithwyr a’i fyfyrwyr o bob rhan o Ewrop ef â llyfr o ysgrifau, Challenging Preconceptions of the European Iron Age, teitl addas i ŵr a dreuliodd ei oes yn gofyn a oedd yr hyn a gredai pawb yn wir mewn gwirionedd.[[cite:jc-shef]]",
    ],
    refs=[CELTSBOOK, EUROIRON],
)
