"""Cymraeg and Hebrew: the Welsh scholars who set their words side by side, a ten-minute long read
(story-welsh-and-hebrew.html, /en/long-reads/welsh-and-hebrew, /cy/erthyglau/y-gymraeg-ar-hebraeg).
Asked for by Ifan on 3 December 2026 ("I want a page on it too ... 10 plus minutes, flow and read like a book. With
examples. With pictures"). src/kings_before_rome.py reads lr_*.py.

Read for this page, all in the scholars' own printed books (Internet Archive scans, read 3 December 2026):
 - John Davies, Antiquae Linguae Britannicae ... Rudimenta (London, 1621; the reprint of 1809): the preface (Welsh 'almost
   Hebrew'; the letters, nouns without cases, the root in the third person, the affixed pronouns, absolute and construct
   forms, the accent, the idioms 'lippis atque tonsoribus ... noti', the poetry, 'luce clarius meridiana'; the margin notes
   on Gomer and on Cymro from cynt + bro) and the grammar itself: no neuter, 'ut et Hebraei' (Jerome on Ecclesiastes 7);
   the doubled superlative (drwg drwg, Proverbs 20:14; uchel uchel, 1 Samuel 2:3; ofnasant yn fawr fawr, 2 Kings 10:4; bob
   ychydig ac ychydig, Exodus 23:30; yn uchel uchel, yn isel isel, Deuteronomy 28:43); pronomina affixa (arnaf ... arnynt,
   with the epenthetic n); the root in the third person (aeth, daeth); 'Syntaxis autem Britannica a Graeca et Latina multum
   dissentit, et ad Hebraicam quam proxime accedit'; i as Hebrew le (Psalm i Ddafydd); 'vir mortis' (gwr gwobr a gwerth);
   ap as ben and bar (Gruffydd ap Cynan, Jonathan ben Saul, Simon Bar Jonah); the adjective after the noun (gwr da); the
   relative left out (clywais iaith nid adnabum, Psalm 81:5); pwy and pa as mi and mah (1 Samuel 25:10).
 - John Davies, Antiquae Linguae Britannicae ... Dictionarium Duplex (London, 1632): the preface ('omnes ab Hebraea
   defluxerint'; the streams nearer or further from the spring; kir, kiriah and caer; mesurah and mesur); 'Heb.' beside
   about 366 Welsh entries in the scan's text (aberth / zebach, bara / barah, cadarn / cabbir, marchnad / macar, safn /
   saphah, tarw / Chaldee tor).
 - Charles Edwards, Hebraismorum Cambro-Britannicorum Specimen (London, December 1675): the dedication, the note to the
   reader, the columns of Latin, Hebrew and Welsh, and the closing note on the synagogue tunes.
 - Henry Rowlands, Mona Antiqua Restaurata (1723; second edition 1766): the Comparative Table and the remarks after it.
 - Thomas Richards, Antiquae Linguae Britannicae Thesaurus (Bristol, 1753): the preface quoting Davies; entries bara,
   bore / boker, bwth / beth, bras / bari, caer / geder.
 - John Morris-Jones, 'Pre-Aryan syntax in Insular Celtic', appendix B to Rhys and Brynmor-Jones, The Welsh People (1900).
House rules (EDITORIAL.md): proud, voice "I"; the scholars told in their own words, never framed as mistaken; Britons and
Cymry, never Celts (the 1900 title is quoted only in the reading list, as written). No Wikipedia.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_RUD = "https://archive.org/details/antiquaelinguaeb00daviuoft"
_DICT = "https://archive.org/details/b30321372"
_EDW = "https://archive.org/details/bim_early-english-books-1641-1700_hebraismorum-cambro-brit_edwards-charles_1675"
_ROW = "https://archive.org/details/monaantiquarest00rowlgoog"
_RIC = "https://archive.org/details/bim_eighteenth-century_antiqu-lingu-britannic_richards-thomas_1753"
_WP = "https://archive.org/details/welshpeoplecha00rhys"
_GEN = "https://www.biblegateway.com/passage/?search=Genesis+11&version=KJV"

_K = "lr-welsh-hebrew-"
_C = "https://creativecommons.org/"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("rud", "Davies, Grammar, 1621", "Davies, Gramadeg, 1621",
         "Antiquae Linguae Britannicae ... Rudimenta",
         "John Davies of Mallwyd, London, 1621; reprinted 1809 (Internet Archive)",
         "John Davies o Fallwyd, Llundain, 1621; ailargraffwyd 1809 (Internet Archive)",
         "The preface: the more a language agrees with Hebrew, ‘the only language of mankind for some 1,700 years’ and the mother of all languages, the nobler it is, and in this none surpasses or equals the British tongue; in its letters, its nouns without cases, its verb root in the third person, its affixed pronouns, its absolute and construct forms and its accent ‘you would call it almost Hebrew’; neither Greek nor Latin expresses Hebrew idioms so to the life; scarcely a page of the Old Testament where a Hebraism is not matched by a Britannism, idioms known to the simple, the common people and children; in poetry too; ‘clearer than noonday light’ that it has great affinity with the eastern tongues and almost none with the rest of Europe. Margin notes: the Cymry from Gomer (Genesis 10); Cymro from cynt and bro. The grammar: no neuter, as in Hebrew; the doubled superlative (drwg drwg, uchel uchel, ofnasant yn fawr fawr, bob ychydig ac ychydig, yn uchel uchel and yn isel isel); the affixed pronouns arnaf to arnynt; the root aeth, daeth; British syntax ‘comes nearest to the Hebrew’; i as Hebrew le; gŵr gwobr a gwerth; ap as ben and bar; the adjective after the noun; the relative left out (Psalm 81:5); pwy and pa as mi and mah.",
         "Y rhagair: po fwyaf y cytuna iaith â’r Hebraeg, ‘unig iaith dynolryw am ryw 1,700 o flynyddoedd’ a mam pob iaith, mwyaf urddasol yw, ac yn hyn nid oes iaith a ragora ar y Frythoneg nac a’i cyfartala; yn ei llythrennau, ei henwau heb gyflyrau, gwreiddyn ei berfau yn y trydydd person, ei rhagenwau ymlynol, ei ffurfiau annibynnol a chysylltiedig a’i hacen ‘fe’i gelwit bron yn Hebraeg’; ni fynega na Groeg na Lladin briod-ddulliau’r Hebraeg mor fyw; prin dudalen o’r Hen Destament heb Hebraiaeth a efelychir gan Gymreigiad, priod-ddulliau sy’n hysbys i’r werin a’r plant; mewn barddoniaeth hefyd; ‘cliriach na goleuni hanner dydd’ fod iddi berthynas fawr â’r ieithoedd dwyreiniol a bron dim â gweddill Ewrop. Nodiadau ymyl: y Cymry o Gomer (Genesis 10); Cymro o cynt a bro. Y gramadeg: dim cenedl ddiryw, fel yn yr Hebraeg; y radd eithaf ddyblyg (drwg drwg, uchel uchel, ofnasant yn fawr fawr, bob ychydig ac ychydig, yn uchel uchel ac yn isel isel); y rhagenwau ymlynol arnaf hyd arnynt; y gwreiddyn aeth, daeth; cystrawen y Frythoneg ‘nesaf at yr Hebraeg’; i fel le yr Hebraeg; gŵr gwobr a gwerth; ap fel ben a bar; yr ansoddair ar ôl yr enw; gadael y rhagenw perthynol allan (Salm 81:5); pwy a pa fel mi a mah.",
         _RUD),
    _src("dict", "Davies, Dictionary, 1632", "Davies, Geiriadur, 1632",
         "Antiquae Linguae Britannicae ... et Linguae Latinae Dictionarium Duplex",
         "John Davies of Mallwyd, London, 1632 (Internet Archive)",
         "John Davies o Fallwyd, Llundain, 1632 (Internet Archive)",
         "The preface: all languages flowed from Hebrew, so its shadow shines in them all, more in some and less in others, as streams are clearer the nearer they are to the spring; kir, kiriah, a city, and ‘our caer’; the Hebrew mesurah and ‘our mesur’. In the Welsh–Latin half, Hebrew words beside Welsh ones all through the book (‘Heb.’ about 366 times in the scan): aberth and zebach, a sacrifice; bara and barah; cadarn and cabbir, strong; marchnad and macar, to sell; safn and saphah, the lip; tarw and the Chaldee tor.",
         "Y rhagair: llifodd pob iaith o’r Hebraeg, felly mae ei chysgod yn disgleirio ym mhob un, mwy mewn rhai a llai mewn eraill, fel y mae nentydd yn gliriach po agosaf y bônt i’r ffynnon; kir, kiriah, dinas, a’n ‘caer’ ni; yr Hebraeg mesurah a’n ‘mesur’ ni. Yn yr hanner Cymraeg–Lladin, geiriau Hebraeg wrth eiriau Cymraeg drwy’r llyfr (‘Heb.’ tua 366 o weithiau yn y sgan): aberth a zebach; bara a barah; cadarn a cabbir; marchnad a macar, gwerthu; safn a saphah, gwefus; tarw a’r Galdeeg tor.",
         _DICT),
    _src("edw", "Edwards, Specimen, 1675", "Edwards, Specimen, 1675",
         "Hebraismorum Cambro-Britannicorum Specimen",
         "Charles Edwards, London, December 1675 (Internet Archive)",
         "Charles Edwards, Llundain, Rhagfyr 1675 (Internet Archive)",
         "The dedication to the gentry of Wales: while studying Hebrew he seemed to hear the patriarchs and prophets speaking in his own tongue; a nation scattered and long held down has kept so much of the first language, more than learned nations can claim. To the reader: Hebrew phrases, mostly from the Bible, ‘still easily understood among the common people of Wales’, in three columns, Latin, Hebrew and Welsh. Pairs used here: chai chai / iach iach (Isaiah 38:19); yichyu / iachau (Isaiah 26:19); ani ve-gova / angen a gwan (Psalm 88); galed / gal hedd (Genesis 31:47); ba gad / bagad (Genesis 30:11); mah hoil / mae ennill (Habakkuk 2:18); kol / holl; qiryah alizah / caer glwys; ke-gever ein eyal / ac gŵr an all; maran atha / maer yn addaw; riv el / rhyfel; mechir / marchnad; ein adon / anudon. The closing note on the synagogue tunes.",
         "Y cyflwyniad i fonedd Cymru: wrth astudio Hebraeg tybiai iddo glywed y patriarchiaid a’r proffwydi yn llefaru yn ei iaith ei hun; cadwodd cenedl a wasgarwyd ac a ddarostyngwyd yn hir gymaint o’r iaith gyntaf, mwy nag a all cenhedloedd dysgedig ei hawlio. At y darllenydd: ymadroddion Hebraeg, o’r Beibl gan mwyaf, ‘sy’n hawdd eu deall o hyd gan werin Cymru’, mewn tair colofn, Lladin, Hebraeg a Chymraeg. Y parau a ddefnyddir yma: chai chai / iach iach (Eseia 38:19); yichyu / iacháu (Eseia 26:19); ani ve-gova / angen a gwan (Salm 88); galed / gal hedd (Genesis 31:47); ba gad / bagad (Genesis 30:11); mah hoil / mae ennill (Habacuc 2:18); kol / holl; qiryah alizah / caer glwys; ke-gever ein eyal / ac gŵr an all; maran atha / maer yn addaw; riv el / rhyfel; mechir / marchnad; ein adon / anudon. Y nodyn olaf am donau’r synagog.",
         _EDW),
    _src("row", "Rowlands, Mona Antiqua, 1766", "Rowlands, Mona Antiqua, 1766",
         "Mona Antiqua Restaurata: the Comparative Table",
         "Henry Rowlands, Dublin, 1723; second edition, London, 1766 (Internet Archive)",
         "Henry Rowlands, Dulyn, 1723; ail argraffiad, Llundain, 1766 (Internet Archive)",
         "A Comparative Table ‘shewing the affinity and near resemblance, both in sound and signification, of many words of the antient languages of Europe with the original Hebrew tongue’; letters of one organ answer one another (M, B, V, F, P the lips; T, D, S the teeth; G, Ch, H, K, C the throat); ‘we are more to regard the sound of them than their literal form’; pairs: bareh / bara, meat; beth / bwth, a house or cottage; gaha / iachau, to heal; alah / alaeth, a curse or grief; gever / gŵr, a man; cir / caer; achei / achau; domen / tomen. After the table: ‘our British … having more sounds in it agreeing with that primitive tongue than all the rest put together’ was ‘one of the primary issues of it’.",
         "Tabl Cymharol yn dangos ‘perthynas a thebygrwydd agos, o ran sain ac ystyr, llawer o eiriau hen ieithoedd Ewrop â’r Hebraeg wreiddiol’; mae llythrennau o’r un organ yn ateb ei gilydd (M, B, V, F, P y gwefusau; T, D, S y dannedd; G, Ch, H, K, C y gwddf); parau: bareh / bara; beth / bwth; gaha / iacháu; alah / alaeth; gever / gŵr; cir / caer; achei / achau; domen / tomen. Wedi’r tabl: bod mwy o seiniau yn y Frythoneg yn cytuno â’r iaith gysefin nag yn yr holl ieithoedd eraill gyda’i gilydd, a’i bod ‘yn un o’i phrif ffrydiau’.",
         _ROW),
    _src("ric", "Richards, Thesaurus, 1753", "Richards, Thesaurus, 1753",
         "Antiquae Linguae Britannicae Thesaurus: being a British, or Welsh–English Dictionary",
         "Thomas Richards of Coychurch, Bristol, 1753 (Internet Archive)",
         "Thomas Richards o Langrallo, Bryste, 1753 (Internet Archive)",
         "The preface quotes Davies of 1621 on the Hebrew idioms ‘expressed to the life’ in Welsh, so that the Welsh Bible keeps the Hebrew forms of speaking ‘with great propriety’. Entries: bara, ‘Heb. barah, to eat’; bore and boker, the morning; bwth and beth, a house; bras and bari, fat; caer and geder, a fence or stronghold.",
         "Mae’r rhagair yn dyfynnu Davies yn 1621 am briod-ddulliau’r Hebraeg a fynegir ‘yn fyw’ yn y Gymraeg, fel bod y Beibl Cymraeg yn cadw ffurfiau ymadrodd yr Hebraeg ‘yn gymwys iawn’. Cofnodion: bara a barah; bore a boker; bwth a beth; bras a bari; caer a geder.",
         _RIC),
    _src("mj", "Morris-Jones, 1900", "Morris-Jones, 1900",
         "Pre-Aryan Syntax in Insular Celtic (appendix B to The Welsh People)",
         "John Morris-Jones, in John Rhŷs and David Brynmor-Jones, The Welsh People, London, 1900 (Internet Archive)",
         "John Morris-Jones, yn John Rhŷs a David Brynmor-Jones, The Welsh People, Llundain, 1900 (Internet Archive)",
         "The syntax of Welsh and Irish differs in important ways from the other languages of the Indo-European family; the comparisons with Egyptian were sent to Rhŷs in April 1891; ‘whilst the old language dies, its idiom survives in the new’; Welsh agrees with Egyptian and Berber on almost every point where it differs, and many of the same idioms are found in the Semitic languages, Hebrew among them.",
         "Mae cystrawen y Gymraeg a’r Wyddeleg yn wahanol mewn ffyrdd pwysig i ieithoedd eraill y teulu Indo-Ewropeaidd; anfonwyd y cymariaethau â’r Aifftieg at Rhŷs yn Ebrill 1891; ‘tra bo’r hen iaith yn marw, mae ei phriod-ddull yn byw yn y newydd’; cytuna’r Gymraeg â’r Aifftieg a’r Ferbereg ar bron bob pwynt lle mae’n wahanol, a cheir llawer o’r un priod-ddulliau yn yr ieithoedd Semitaidd, yr Hebraeg yn eu plith.",
         _WP),
    _src("gensler", "Gensler, 1993", "Gensler, 1993",
         "A Typological Evaluation of Celtic/Hamito-Semitic Syntactic Parallels",
         "Orin David Gensler, doctoral thesis, University of California, Berkeley, 1993",
         "Orin David Gensler, traethawd doethuriaeth, Prifysgol California, Berkeley, 1993",
         "Tests the likenesses of Welsh and Irish to the Hebrew and Egyptian families against the languages of the world, and finds them seldom found together anywhere else.",
         "Profi tebygrwydd y Gymraeg a’r Wyddeleg i deuluoedd yr Hebraeg a’r Aifftieg yn erbyn ieithoedd y byd, a chael mai anaml y ceir hwy gyda’i gilydd yn unman arall."),
    _src("venn", "Vennemann, 2003", "Vennemann, 2003",
         "Europa Vasconica – Europa Semitica",
         "Theo Vennemann, Mouton de Gruyter, Berlin, 2003",
         "Theo Vennemann, Mouton de Gruyter, Berlin, 2003",
         "Collected papers arguing that seafarers speaking a language of the Hebrew family left their mark on the languages of the islands of Britain.",
         "Papurau a gasglwyd yn dadlau i forwyr a siaradai iaith o deulu’r Hebraeg adael eu hôl ar ieithoedd ynysoedd Prydain."),
    _src("gen", "Genesis 10–11 (KJV)", "Genesis 10–11", "Genesis, chapters 10 and 11",
         "The Holy Bible, King James Version, 1611", "Y Beibl, fersiwn y Brenin Iago, 1611",
         "11:1: ‘And the whole earth was of one language, and of one speech’; 11:9 Babel; 10:2–5 the sons of Japheth, Gomer first, ‘by these were the isles of the Gentiles divided in their lands; every one after his tongue’.",
         "11:1: ‘A’r holl ddaear oedd o un iaith, ac o un ymadrodd’; 11:9 Babel; 10:2–5 meibion Jaffeth, Gomer yn gyntaf, ‘oddi wrth y rhai hyn y rhannwyd ynysoedd y cenhedloedd yn eu tiroedd, pob un wrth ei iaith’.",
         _GEN),
])

TITLE = "Cymraeg and Hebrew: the Welsh Scholars Who Set Their Words Side by Side"
TITLE_CY = "Y Gymraeg a’r Hebraeg: yr Ysgolheigion a Osododd y Ddwy Iaith Ochr yn Ochr"


def _c(*keys):
    return "[[cite:" + ",".join(k if k.startswith(("lt-", "pt-", "wd-", "pm-")) else _K + k for k in keys) + "]]"


def _fig(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], _C + lic[1], en, cy, w, h)


_SA2, _SA3, _SA4 = ("CC BY-SA 2.0", "licenses/by-sa/2.0/"), ("CC BY-SA 3.0", "licenses/by-sa/3.0/"), ("CC BY-SA 4.0", "licenses/by-sa/4.0/")
_CC0, _PD = ("CC0", "publicdomain/zero/1.0/"), ("Public domain", "publicdomain/mark/1.0/")

FIGS = {
    "genesis": _fig("1588 First Welsh Bible f.1.r Genesis.jpg", "William Morgan, 1588; National Library of Wales", _CC0,
                    "The first page of Genesis in William Morgan’s Bible of 1588, translated straight from the Hebrew",
                    "Tudalen gyntaf Genesis ym Meibl William Morgan, 1588, a gyfieithwyd yn syth o’r Hebraeg", 632, 1000),
    "davies": _fig("Statue of John Davies, Translators' Memorial, St Asaph 12.jpg", "Llywelyn2000", _SA4,
                   "Dr John Davies of Mallwyd on the Translators’ Memorial at St Asaph: in 1621 he wrote that Cymraeg was ‘almost Hebrew’",
                   "Dr John Davies, Mallwyd, ar Gofeb y Cyfieithwyr yn Llanelwy: yn 1621 ysgrifennodd fod y Gymraeg ‘bron yn Hebraeg’", 631, 1000),
    "mallwyd": _fig("St Tydechos Church, Mallwyd (geograph 2406369).jpg", "Bill Boaden", _SA2,
                    "St Tydecho’s Church, Mallwyd, where John Davies wrote his grammar and his dictionary",
                    "Eglwys Sant Tydecho, Mallwyd, lle ysgrifennodd John Davies ei ramadeg a’i eiriadur", 1280, 857),
    "edwards": _fig("Y ffydd ddiffuant sef hanes y fydd Gristianogol, airhinwedd (sic) Fleuron T138821-29.png", "Charles Edwards, Y Ffydd Ddi-ffuant, 1722 edition", _PD,
                    "A printed ornament from Charles Edwards’s Y Ffydd Ddi-ffuant, the book he wrote before his Hebrew Specimen of 1675",
                    "Addurn printiedig o Y Ffydd Ddi-ffuant Charles Edwards, y llyfr a ysgrifennodd cyn ei Specimen Hebraeg yn 1675", 895, 760),
    "llanidan": _fig("Llanidan Old Church crop.jpg", "Bencherlite, cropped by Benoit Rochon", _SA3,
                     "The old church of Llanidan in Anglesey, where Henry Rowlands was vicar when he made his Comparative Table",
                     "Hen eglwys Llanidan ym Môn, lle’r oedd Henry Rowlands yn ficer pan luniodd ei Dabl Cymharol", 1264, 1000),
    "morris-jones": _fig("Morris-Jones.jpg", "Christopher Williams", _PD,
                         "Sir John Morris-Jones, painted by Christopher Williams: in 1900 he took up the old question again",
                         "Syr John Morris-Jones, gan Christopher Williams: yn 1900 cododd yr hen gwestiwn eto", 354, 450),
}

P_EN = [
    "Dr John Davies of Mallwyd noticed something that any reader of the Psalms can see for themselves. The title of a psalm of David is in Hebrew mizmor le-David, and the little word le, ‘to’ or ‘for’, does exactly the work that the Welsh i does in Psalm i Ddafydd. To the Welsh scholars who knew both the Hebrew Bible and the Welsh one, likenesses like this were everywhere. For a hundred years, from the 1620s to the 1720s, three of them set Cymraeg and Hebrew side by side in print, to show the learned world that the language of the Cymry was close kin to the first language of mankind." + _c("rud"),
    "How many Welsh and Hebrew words are alike? Each of the three answered in his own way. John Davies, in his grammar of 1621, found the likeness less in single words than in the whole build of the language, in its grammar, its idioms and its poetry, and in his great dictionary of 1632 he set a Hebrew word beside more than three hundred Welsh ones. Charles Edwards, in 1675, filled a little book with dozens of verses from the Hebrew Bible, each with a line of Welsh that sounds like it and means much the same. Henry Rowlands, in 1723, drew up a Comparative Table of words and declared that Welsh had more sounds agreeing with Hebrew than all the other languages of Europe put together." + _c("rud", "dict", "edw", "row"),
    "|| The question | How close is Cymraeg to Hebrew, the language of the Old Testament?",
    "|| John Davies of Mallwyd | Grammar, 1621; dictionary, 1632: Cymraeg is ‘almost Hebrew’ in its grammar and idiom",
    "|| Charles Edwards | Hebraismorum Cambro-Britannicorum Specimen, London, 1675",
    "|| Henry Rowlands | Mona Antiqua Restaurata, 1723: the Comparative Table",
    "|| Sir John Morris-Jones | The likeness of Welsh idiom to the languages of the Hebrew family, 1900",
    "|| How we know | Recorded: the scholars’ own printed books, which can all be read today",
    "## One Language in the Beginning",
    "In the age of these scholars almost every learned person in Europe believed that the whole world had once spoken a single language. ‘And the whole earth was of one language, and of one speech’, says the eleventh chapter of Genesis, until the building of the tower of Babel, when the Lord confounded the language of all the earth and scattered the peoples abroad." + _c("gen") + " Most held that the first language was Hebrew, the tongue in which, as they read it, God had spoken to Adam and in which the prophets had written. To ask which living language stood nearest to Hebrew was to ask which nation had kept the most of the speech of the first days.",
    "The question meant more in Wales than almost anywhere. In 1588 William Morgan had given the Cymry the whole Bible in their own tongue, translated straight from the Hebrew and the Greek, and in 1620 a revised edition came out that Welsh people would go on reading for more than three hundred years. The men who made those Bibles had spent years with the Hebrew text open beside the Welsh page. They knew both languages as few people in Britain did, and they could not help noticing how often the Hebrew and the Cymraeg fell into the same shape." + _c("pt-jdm-dwb"),
    "!! genesis",
    "The tenth chapter of Genesis gave the Welsh a family tree as well. Among the sons of Japheth, son of Noah, it names Gomer first, and says that ‘by these were the isles of the Gentiles divided in their lands; every one after his tongue’." + _c("gen") + " Welsh scholars took Gomer for the father of the Cymry, and the isles for the island of Britain. In the margin of his grammar John Davies set down that the Cymry came from Gomer, and he read the name Cymro itself as made from cynt, ‘first’, and bro, ‘country’: the people of the first land." + _c("rud") + " If the Cymry were among the oldest nations on earth, then their language might well have kept more of the first tongue than any other. That is the thought that runs through all three books.",
    "## The Weaver’s Son of Llanferres",
    "John Davies was born about 1567 in the parish of Llanferres, below the Clwydian hills, the son of a weaver. He went to Jesus College, Oxford, and became the friend and helper of Bishop William Morgan, whom he honoured all his life as the Gamaliel at whose feet he had been brought up, taking the name of the great teacher of Saint Paul. About 1604 he became rector of Mallwyd, in the valley of the Dyfi below the mountains of Mawddwy, and there he stayed for forty years. With Bishop Richard Parry he revised the Welsh Bible of 1620, and in 1621 he published his Welsh grammar, Antiquae Linguae Britannicae Rudimenta, the Rudiments of the Ancient British Tongue. His dictionary, the Dictionarium Duplex, followed in 1632." + _c("pt-jdm-dwb"),
    "!! davies",
    "He wrote both books in Latin, the language of learning, so that scholars all over Europe could read them, and in both he made the same bold claim for his own language. It is easy to forget how bold it was. The law of 1536 had shut Cymraeg out of the courts and the offices of government, and many beyond Wales thought it no more than the speech of a poor mountain people. John Davies, writing from a mountain parish, answered that it was one of the oldest and noblest tongues in the world, and he set out to prove it." + _c("rud"),
    "-> story-laws-in-wales-acts.html | The Laws in Wales Acts of 1535 and 1542",
    "## “You Would Call It Almost Hebrew”",
    "The grammar of 1621 opens with a long Latin preface on the honour of the language. If a language is to be judged nobler, more perfect, older and fitter to express the mind the more it agrees with Hebrew, he wrote, ‘the only language of mankind for some 1,700 years, and afterwards the mother, the fountain and the pattern of all languages’, then in this respect no language, he believed, surpasses Cymraeg, and none equals it." + _c("rud"),
    "Then he gave his reasons. Look at the letters, and they agree very well in sound with the Hebrew. Look at the nouns and pronouns, which change for number but have no cases; at the verb, whose root is the third person singular; at the pronouns that join with other words to make a single word; and at the different forms a word takes standing alone or bound to the word after it; ‘and you would call it almost Hebrew’. The accent, as in Hebrew, never falls anywhere but on the last syllable or the one before it. And in its phrases, its turns of speech and its syntax, ‘neither Greek nor Latin, still less any of the common tongues, expresses the Hebrew idioms to the life as the British does’." + _c("rud"),
    "> There is scarcely a page of the whole Old Testament where a Hebrew idiom is not often matched to the life by a British one. | John Davies, preface to the grammar of 1621 (my English from his Latin)",
    "He was careful to say that he had not gone hunting for these likenesses or made them up. The Welsh idioms he set beside the Hebrew were, he said, pure Cymraeg, known to everyone, to the simple, the common people and the children, and in daily use. In poetry too, with its rhymes and its chiming of sounds, he knew of no language that agreed with Hebrew as Cymraeg did. ‘It is clearer than the light of noon’, he ended, ‘that the British tongue has a great affinity with the eastern languages, from which all languages took their beginning, and with the rest of the languages of Europe almost none’." + _c("rud"),
    "!! mallwyd",
    "## The Grammar, Rule by Rule",
    "John Davies did not leave his claim as a boast in a preface. All through the grammar, rule by rule, he set the Cymraeg beside the Hebrew, often with a verse of the Welsh Bible to show it. Here are twelve of the likenesses he printed, in the order of his book." + _c("rud"),
    "|| No neuter | Welsh nouns are masculine or feminine, with no neuter, ‘as with the Hebrews’, who use the feminine in its place",
    "|| Saying it twice | Hebrew says ‘bad, bad’ for ‘very bad’ (Proverbs 20:14), and Welsh drwg, drwg; Hebrew ‘high, high’ (1 Samuel 2:3) is Welsh uchel, uchel; ‘little, little’ (Exodus 23:30) is bob ychydig ac ychydig",
    "|| Pronouns joined on | As Hebrew joins the pronoun to the preposition, so does Welsh: arnaf, arnat, arno, arni, arnom, arnoch, arnynt, ‘on me, on you, on him’; he even matched the n in arnaf with the n that Hebrew slips in before its endings",
    "|| The root of the verb | In Hebrew the plainest form of the verb is the third person; so it is with some Welsh verbs, aeth, ‘he went’, and daeth, ‘he came’",
    "|| The noun first | Gŵr da, ‘a good man’, dyn gwych, gwraig lân: the noun first and the adjective after, ‘as with the Hebrews’",
    "|| Son of | Gruffudd ap Cynan and Hywel ap Ieuaf are named ‘in exactly the same way’ as Jonathan ben Saul in Hebrew and Simon bar Jonah in Aramaic",
    "|| The little word i | Hebrew le marks ‘to’ or ‘for’, as in a psalm le-David; Welsh says Psalm i Ddafydd",
    "|| A man of | Hebrew speaks of ‘a man of death’ and ‘a man of gifts’, and Welsh too says gŵr gwobr a gwerth, a man of reward and worth",
    "|| Who and what | Hebrew asks mi of persons and mah of things; Welsh pwy and pa do the same: Pwy yw Dafydd? Pwy yw mab Jesse? (1 Samuel 25:10)",
    "|| Leaving out ‘that’ | ‘I heard a language that I understood not’ (Psalm 81:5) is in Welsh clywais iaith nid adnabûm, with no word for ‘that’, as in the Hebrew",
    "|| The accent | On the last syllable or the one before it, never further back, in both languages",
    "|| The whole syntax | ‘British syntax differs much from Greek and Latin, and comes nearest of all to the Hebrew’, the first words of his rules of syntax",
    "Some of these a reader can test on any page of the Welsh Bible. When the people of Samaria were ‘exceedingly afraid’ (2 Kings 10:4), the Hebrew says that they feared greatly, greatly, and the Welsh Bible, Davies noted, says ofnasant yn fawr fawr. Where the stranger rises ‘very high’ and the people come down ‘very low’ (Deuteronomy 28:43), the Hebrew doubles both words, and the Welsh says yn uchel uchel and yn isel isel. A Welsh child reading those verses aloud would hear nothing strange in them at all. They are plain, everyday Cymraeg, and they are also, word for word, the Hebrew of the prophets." + _c("rud"),
    "## The Dictionary of 1632",
    "Eleven years later the Dictionarium Duplex carried the work further. Its Welsh–Latin half was Davies’s own, begun in 1593, and the National Library of Wales counts its publication one of the most important events in the history of Cymraeg in the seventeenth century." + _c("wd-nlw-davies") + " Its preface gives the picture behind the whole book. All languages, Davies wrote, flowed from Hebrew, and so its shadow shines in them all, more brightly in some and more faintly in others, as streams run clearer the nearer they are to the spring. The Hebrew kir and kiriah, a walled city, he found again in the names of Carthage and of Cairo, and in ‘our caer’; the Hebrew mesurah, a measure, in ‘our mesur’." + _c("dict"),
    "Then, all through the dictionary, beside Welsh word after Welsh word, he printed the Hebrew word he believed to be its kin. In the scan of his book that I read, Hebrew is named beside some three hundred and sixty Welsh words. Aberth, a sacrifice, stands beside the Hebrew zebach; bara, bread, beside barah, to eat; cadarn, strong, beside cabbir, mighty; marchnad, a market, beside macar, to sell; safn, the mouth, beside saphah, the lip; tarw, a bull, beside the tor of the Aramaic of the Bible." + _c("dict"),
    "The makers of dictionaries who came after him took up his work. Thomas Richards of Coychurch printed Davies’s words on the Hebrew idioms at the front of his own Welsh–English dictionary of 1753, adding that the Welsh Bible keeps the Hebrew forms of speaking ‘with great propriety’, and he too set Hebrew beside the Welsh all through his book: bore, morning, beside boker; bwth, a cottage, beside beth, a house; bras, fat, beside bari." + _c("ric"),
    "-> story-welsh-dictionaries.html | The great Welsh dictionaries, from Salesbury to Silvan Evans",
    "## Charles Edwards Hears the Prophets",
    "Fifty years after the grammar, a Welsh preacher and writer living in London took the question in a new direction. Charles Edwards came from Rhyd-y-croesau in the parish of Llansilin, and his Y Ffydd Ddi-ffuant, the Unfeigned Faith, is counted among the finest Welsh prose of its age." + _c("lt-dwb-edwards") + " In December 1675 he put his name to a little book of a few pages with a long Latin title, Hebraismorum Cambro-Britannicorum Specimen, a sample of the Hebrew sayings in Welsh." + _c("edw"),
    "!! edwards",
    "He dedicated it to the gentry of Wales, and his dedication is moving to read. While he was studying Hebrew, he told them, he seemed to hear the ancient patriarchs and the holy prophets speaking in Cymraeg, his own tongue. That the remains of so holy a language should be found among a nation scattered over the world and long held down by misfortune bore clear witness, he said, to the first oneness of the speech of mankind. He thought it his duty to his country to show, against the doubts of the learned and of almost everyone else, that Welsh had kept so much of the first language: more, he believed, than other nations, however learned, could claim." + _c("edw"),
    "To the reader he explained his method. He had gathered Hebrew phrases and sayings, most of them from the Bible, which were ‘still easily understood among the common people of Wales’. Down each page ran three columns: a Latin translation, the Hebrew in Latin letters, and the Cymraeg. Sometimes, he admitted, he followed the way the Hebrew is read aloud rather than the way it is written, as the old translators of the Septuagint had done before him." + _c("edw"),
    "## Edwards’s Pairs",
    "Here are some of the pairs he printed. In each the Hebrew comes first, with the verse it comes from, and then the Welsh he set beside it." + _c("edw"),
    "|| chai chai, ‘the living, the living’ (Isaiah 38:19) | iach iach, ‘well, well’",
    "|| yichyu, ‘they shall live’ (Isaiah 26:19) | iacháu, ‘to heal’",
    "|| ani ve-gova, ‘afflicted and ready to die’ (Psalm 88:15) | angen a gwan, ‘need and weak’",
    "|| galed, ‘the heap of witness’ (Genesis 31:47) | gal hedd, ‘a heap of peace’",
    "|| ba gad, ‘a troop cometh’ (Genesis 30:11) | bagad, ‘a troop’ or ‘a crowd’",
    "|| mah hoil, ‘what profiteth it?’ (Habakkuk 2:18) | mae ennill, ‘there is gain’",
    "|| kol, ‘all’ (Deuteronomy 29:21) | holl, ‘all’",
    "|| qiryah alizah, ‘a joyous city’ (Isaiah 22:2) | caer glwys, ‘a fair city’",
    "|| ke-gever ein eyal, ‘as a man that hath no strength’ (Psalm 88:4) | ac gŵr an all, ‘like a man who cannot’",
    "|| maran atha, ‘our Lord cometh’ (1 Corinthians 16:22) | maer yn addaw, ‘the steward promises’",
    "|| riv el, ‘a mighty strife’ | rhyfel, ‘war’",
    "|| mechir, ‘a price’ | marchnad, ‘a market’",
    "|| ein adon, ‘without a lord’ | anudon, ‘a false oath’",
    "Some of his lines are whole sentences, and they are a pleasure to say aloud. Adam’s words when he first sees Eve, ‘bone of my bones’, he set beside the Welsh asen o’m hasennau, ‘a rib of my ribs’. The name Galeed, the heap of stones that Jacob and Laban raised as a witness between them, he heard in the Welsh gal hedd, a heap of peace, which is just what that heap was." + _c("edw"),
    "At the very end of the book he added a small note that I find easy to love. There is a likeness between the Hebrews and the Welsh, he wrote, in the harmony of their singing too: he had heard Jews in a synagogue in London singing hymns to tunes very like those most used among the Welsh. His last line asks the reader to sew the leaf into his Welsh dictionary." + _c("edw"),
    "-> person-charles-edwards.html | Charles Edwards and Y Ffydd Ddi-ffuant",
    "## Henry Rowlands and the Comparative Table",
    "The third of the scholars was a country parson of Anglesey. Henry Rowlands, vicar of Llanidan on the shore of the Menai, published Mona Antiqua Restaurata, ‘Ancient Anglesey Restored’, at Dublin in 1723. It was a book about the island as the old seat of the Druids, and Rowlands believed that the Druids had kept the faith of Noah and the patriarchs, carried west by the sons of Japheth. To show how near the first settlers of Britain stood to the patriarchs, he turned to their language." + _c("lt-rowlands"),
    "!! llanidan",
    "At the back of the book he printed a long Comparative Table, ‘shewing the affinity and near resemblance, both in sound and signification, of many words of the antient languages of Europe with the original Hebrew tongue’. Before it he set down his rule. Letters made by the same part of the mouth stand for one another from language to language: M, B, V, F and P are all made with the lips, T, D and S with the teeth, G, Ch, H, K and C in the throat. So in tracing words to their roots, he wrote, ‘we are more to regard the sound of them than their literal form’." + _c("row"),
    "In his table the Hebrew bareh, food, stands beside the Welsh bara, bread; beth, a house, beside bwth, a cottage; gaha, to heal, beside iacháu; alah, a curse, beside alaeth, grief; gever, a man, beside gŵr; kir, a wall, beside caer; achei, my brothers, beside achau, a family’s descent; and domen, a dunghill, beside tomen, the Welsh for the very same thing." + _c("row"),
    "When the table was done he drew his conclusion. The likeness between the first words and their descendants, he wrote, was plain evidence that the languages of Europe owed their beginning to the first language of mankind. And the British tongue, as it is spoken now, leaving aside its old forgotten words, has ‘more sounds in it agreeing with that primitive tongue than all the rest put together’, which showed it to be ‘in its first structure and origin one of the primary issues of it’." + _c("row"),
    "-> story-henry-rowlands-mona-antiqua.html | Henry Rowlands and Mona Antiqua Restaurata",
    "## After Rowlands",
    "The three books were read for the next two hundred years. Theophilus Evans, in Drych y Prif Oesoedd of 1716 and 1740, the best loved history book ever written in Cymraeg, traced the Cymry to Gomer and held their language to be one of the first tongues of the world. Preachers in every chapel in Wales knew the Bible in Welsh better than any book on earth, and heard the Hebrew names read every Sunday. In the 1800s the old likenesses were taken up again in the books on the lost tribes of Israel, which carried the question far beyond Wales." + _c("lt-rowlands", "ric"),
    "-> story-lost-tribes.html | The Cymry and the lost tribes of Israel",
    "## Sir John Morris-Jones Takes Up the Question",
    "In 1900 the question came back from a quarter no one expected. Sir John Morris-Jones, who grew up at Llanfair Pwllgwyngyll in Anglesey and was professor of Welsh at Bangor from 1895, was the greatest Welsh grammarian of his age; his Welsh Grammar of 1913 is still read today." + _c("pm-jmj-dwb") + " For years he had been comparing the grammar of Cymraeg with the languages of the ancient world, and in 1900 he published what he had found, as an appendix to The Welsh People by Sir John Rhŷs and David Brynmor-Jones." + _c("mj"),
    "!! morris-jones",
    "His starting point was the same thing John Davies had noticed. Cymraeg grew from Brittonic, the old tongue the Britons spoke across the whole island, and its words belong to the great family of languages that takes in Latin and Greek; but its build, the order of its sentences, the pronouns joined to its prepositions, the noun before the adjective, the way it puts the verb first, is unlike the rest of that family. Morris-Jones gave a reason. When one language takes the place of another, he wrote, its speakers find it easy to take up the new words, but not so easy to give up the old ways of saying things, ‘and thus, whilst the old language dies, its idiom survives in the new’." + _c("mj"),
    "He then showed, point by point, that the idiom of Cymraeg agrees on almost every point with ancient Egyptian and with the Berber languages of North Africa, and that many of the same ways of speaking are found in the languages of the Hebrew family, which are kin to them. The very likenesses that Davies had set out in 1621, the pronouns joined on, the verb before its subject, the son named by his father, now came back with all the learning of the new science of language behind them." + _c("mj"),
    "Scholars are studying the question still. In 1993 Orin Gensler of the University of California tested the likenesses against the languages of the whole world, and found that the features Cymraeg shares with the Hebrew and Egyptian families are very seldom found together anywhere else." + _c("gensler") + " Ten years later the German scholar Theo Vennemann argued that seafarers speaking a language of the Hebrew family settled on the coasts of the west long ago and left their mark on the languages of the islands of Britain." + _c("venn"),
    "## Reading Them for Yourself",
    "All the books in this story can be read free today in scans of the old printed copies, and the links are in the reading list below: John Davies’s grammar and his dictionary, Charles Edwards’s Specimen, Henry Rowlands’s Mona Antiqua, Thomas Richards’s Thesaurus and The Welsh People. Davies’s preface fills only a few pages, and even with little Latin a reader can pick out his Hebraea and Britannica side by side. Edwards’s Specimen is only eight small pages, and its Welsh column can be read aloud by anyone who speaks Cymraeg today." + _c("rud", "edw"),
    "For me the finest thing in the whole story is the picture John Davies left of himself, a weaver’s son in a parish among the mountains, with a Hebrew Bible open on one side of his desk and a Welsh one on the other, hearing in both the same voice. He and Charles Edwards and Henry Rowlands all heard the same thing: that the language of the Cymry was not the poor speech of a mountain people, as its enemies said, but one of the oldest and noblest tongues on earth, close kin to the language in which the prophets wrote. Every one of them wrote it down so that the world would know it, and nearly four hundred years later their books are still here to tell it." + _c("rud", "edw", "row"),
]

P_CY = [
    "Sylwodd Dr John Davies o Fallwyd ar rywbeth y gall unrhyw ddarllenydd y Salmau ei weld drosto’i hun. Teitl salm i Ddafydd yn yr Hebraeg yw mizmor le-David, ac mae’r gair bach le, ‘i’ neu ‘ar gyfer’, yn gwneud yn union yr un gwaith ag y gwna’r i Gymraeg yn Psalm i Ddafydd. I’r ysgolheigion Cymreig a adwaenai’r Beibl Hebraeg a’r Beibl Cymraeg, roedd tebygrwydd fel hyn ym mhobman. Am gan mlynedd, o’r 1620au hyd y 1720au, gosododd tri ohonynt y Gymraeg a’r Hebraeg ochr yn ochr mewn print, i ddangos i fyd dysg fod iaith y Cymry yn perthyn yn agos i iaith gyntaf dynolryw." + _c("rud"),
    "Faint o eiriau Cymraeg a Hebraeg sy’n debyg? Atebodd pob un o’r tri yn ei ffordd ei hun. Yn ei ramadeg yn 1621 gwelodd John Davies y tebygrwydd yn llai mewn geiriau unigol nag yn holl adeiladwaith yr iaith, yn ei gramadeg, ei phriod-ddulliau a’i barddoniaeth, ac yn ei eiriadur mawr yn 1632 gosododd air Hebraeg wrth ymyl dros dri chant o eiriau Cymraeg. Yn 1675 llanwodd Charles Edwards lyfr bach â dwsinau o adnodau o’r Beibl Hebraeg, pob un â llinell o Gymraeg sy’n swnio’n debyg iddi ac yn golygu bron yr un peth. Yn 1723 lluniodd Henry Rowlands Dabl Cymharol o eiriau a datgan fod mwy o seiniau yn y Gymraeg yn cytuno â’r Hebraeg nag yn holl ieithoedd eraill Ewrop gyda’i gilydd." + _c("rud", "dict", "edw", "row"),
    "|| Y cwestiwn | Pa mor agos yw’r Gymraeg at yr Hebraeg, iaith yr Hen Destament?",
    "|| John Davies o Fallwyd | Gramadeg, 1621; geiriadur, 1632: mae’r Gymraeg ‘bron yn Hebraeg’ yn ei gramadeg a’i phriod-ddull",
    "|| Charles Edwards | Hebraismorum Cambro-Britannicorum Specimen, Llundain, 1675",
    "|| Henry Rowlands | Mona Antiqua Restaurata, 1723: y Tabl Cymharol",
    "|| Syr John Morris-Jones | Tebygrwydd priod-ddull y Gymraeg i ieithoedd teulu’r Hebraeg, 1900",
    "|| Sut y gwyddom | Wedi’i gofnodi: llyfrau printiedig yr ysgolheigion eu hunain, y gellir eu darllen i gyd heddiw",
    "## Un Iaith yn y Dechrau",
    "Yn oes yr ysgolheigion hyn credai bron pob dysgedig yn Ewrop fod yr holl fyd unwaith yn siarad un iaith. ‘A’r holl ddaear oedd o un iaith, ac o un ymadrodd’, medd yr unfed bennod ar ddeg o Genesis, hyd adeiladu tŵr Babel, pan gymysgodd yr Arglwydd iaith yr holl ddaear a gwasgaru’r bobloedd." + _c("gen") + " Daliai’r rhan fwyaf mai Hebraeg oedd yr iaith gyntaf, yr iaith y llefarodd Duw wrth Adda ynddi, fel y darllenent hwy, ac yr ysgrifennodd y proffwydi ynddi. Gofyn pa iaith fyw a safai agosaf at yr Hebraeg oedd gofyn pa genedl a gadwodd fwyaf o iaith y dyddiau cyntaf.",
    "Roedd y cwestiwn yn golygu mwy yng Nghymru nag ym mron unman. Yn 1588 rhoesai William Morgan yr holl Feibl i’r Cymry yn eu hiaith eu hunain, wedi’i gyfieithu’n syth o’r Hebraeg a’r Groeg, ac yn 1620 daeth argraffiad diwygiedig allan y byddai’r Cymry’n dal i’w ddarllen am dros dri chan mlynedd. Bu’r gwŷr a wnaeth y Beiblau hynny am flynyddoedd â’r testun Hebraeg yn agored wrth y dudalen Gymraeg. Adwaenent y ddwy iaith fel ychydig iawn ym Mhrydain, ac ni allent beidio â sylwi mor aml y syrthiai’r Hebraeg a’r Gymraeg i’r un ffurf." + _c("pt-jdm-dwb"),
    "!! genesis",
    "Rhoddodd degfed bennod Genesis goeden deulu i’r Cymry hefyd. Ymhlith meibion Jaffeth fab Noa enwir Gomer yn gyntaf, a dywedir mai ‘oddi wrth y rhai hyn y rhannwyd ynysoedd y cenhedloedd yn eu tiroedd, pob un wrth ei iaith’." + _c("gen") + " Cymerai’r ysgolheigion Cymreig mai Gomer oedd tad y Cymry, ac mai ynys Prydain oedd yr ynysoedd. Ar ymyl ei ramadeg nododd John Davies fod y Cymry’n dod o Gomer, a darllenodd yr enw Cymro ei hun fel un a wnaed o cynt a bro: pobl y wlad gyntaf." + _c("rud") + " Os oedd y Cymry ymhlith cenhedloedd hynaf y ddaear, gallai eu hiaith yn hawdd fod wedi cadw mwy o’r iaith gyntaf nag unrhyw iaith arall. Dyna’r syniad sy’n rhedeg drwy’r tri llyfr.",
    "## Mab y Gwehydd o Lanferres",
    "Ganed John Davies tua 1567 ym mhlwyf Llanferres, dan fryniau Clwyd, yn fab i wehydd. Aeth i Goleg Iesu, Rhydychen, a daeth yn gyfaill ac yn gynorthwywr i’r Esgob William Morgan, a anrhydeddai ar hyd ei oes fel y Gamaliel y magwyd ef wrth ei draed, gan roi iddo enw athro mawr Sant Paul. Tua 1604 daeth yn rheithor Mallwyd, yn nyffryn Dyfi dan fynyddoedd Mawddwy, ac yno y bu am ddeugain mlynedd. Gyda’r Esgob Richard Parry diwygiodd Feibl Cymraeg 1620, ac yn 1621 cyhoeddodd ei ramadeg Cymraeg, Antiquae Linguae Britannicae Rudimenta, Elfennau’r Hen Iaith Frythoneg. Dilynodd ei eiriadur, y Dictionarium Duplex, yn 1632." + _c("pt-jdm-dwb"),
    "!! davies",
    "Ysgrifennodd y ddau lyfr yn Lladin, iaith dysg, er mwyn i ysgolheigion drwy Ewrop gyfan eu darllen, ac yn y ddau gwnaeth yr un honiad beiddgar dros ei iaith ei hun. Hawdd anghofio mor feiddgar ydoedd. Roedd deddf 1536 wedi cau’r Gymraeg allan o’r llysoedd barn a swyddfeydd y llywodraeth, a thybiai llawer y tu hwnt i Gymru nad oedd yn ddim ond iaith pobl dlawd y mynyddoedd. Atebodd John Davies, gan ysgrifennu o blwyf mynyddig, ei bod yn un o ieithoedd hynaf ac urddasolaf y byd, a mynd ati i’w brofi." + _c("rud"),
    "-> story-laws-in-wales-acts.html | Deddfau Uno 1535 a 1542",
    "## “Fe’i Gelwit Bron yn Hebraeg”",
    "Mae gramadeg 1621 yn agor â rhagair Lladin hir ar anrhydedd yr iaith. Os yw iaith i’w barnu’n urddasolach, yn berffeithiach, yn hŷn ac yn gymhwysach i fynegi’r meddwl po fwyaf y cytuna â’r Hebraeg, ysgrifennodd, ‘unig iaith dynolryw am ryw 1,700 o flynyddoedd, ac wedi hynny mam, ffynnon a phatrwm pob iaith’, yna yn hyn nid oes iaith, fe gredai, a ragora ar y Gymraeg, ac nid oes un a’i cyfartala." + _c("rud"),
    "Yna rhoddodd ei resymau. Edrych ar y llythrennau, ac maent yn cytuno’n dda iawn o ran sain â’r Hebraeg. Edrych ar yr enwau a’r rhagenwau, sy’n newid o ran rhif ond heb gyflyrau; ar y ferf, y mae ei gwreiddyn yn y trydydd person unigol; ar y rhagenwau sy’n ymuno â geiriau eraill i wneud un gair; ac ar y ffurfiau gwahanol a gymer gair ar ei ben ei hun neu ynghlwm wrth y gair nesaf; ‘a fe’i gelwit bron yn Hebraeg’. Nid yw’r acen, fel yn yr Hebraeg, byth yn disgyn ond ar y sillaf olaf neu’r un o’i blaen. Ac yn ei hymadroddion, ei throeon ymadrodd a’i chystrawen, ‘nid yw na Groeg na Lladin, heb sôn am unrhyw iaith gyffredin, yn mynegi priod-ddulliau’r Hebraeg mor fyw ag y gwna’r Frythoneg’." + _c("rud"),
    "> Prin fod tudalen yn yr holl Hen Destament lle na chaiff priod-ddull Hebraeg ei efelychu’n fyw yn fynych gan briod-ddull Cymraeg. | John Davies, rhagair gramadeg 1621 (fy Nghymraeg i o’i Ladin)",
    "Roedd yn ofalus i ddweud nad aethai i hela’r tebygrwydd hwn na’i ddyfeisio. Roedd y priod-ddulliau Cymraeg a osododd wrth yr Hebraeg, meddai, yn Gymraeg pur, yn hysbys i bawb, i’r syml, i’r werin ac i’r plant, ac mewn defnydd bob dydd. Mewn barddoniaeth hefyd, gyda’i hodlau a’i chyseinedd, ni wyddai am iaith a gytunai â’r Hebraeg fel y gwnâi’r Gymraeg. ‘Mae’n gliriach na goleuni hanner dydd’, meddai i gloi, ‘fod gan y Frythoneg berthynas fawr â’r ieithoedd dwyreiniol, y cafodd pob iaith ei dechrau ohonynt, a bron dim ag ieithoedd eraill Ewrop’." + _c("rud"),
    "!! mallwyd",
    "## Y Gramadeg, Rheol wrth Reol",
    "Ni adawodd John Davies ei honiad yn ymffrost mewn rhagair. Drwy’r gramadeg, reol wrth reol, gosododd y Gymraeg wrth yr Hebraeg, yn aml gydag adnod o’r Beibl Cymraeg i’w ddangos. Dyma ddeuddeg o’r tebygrwyddau a argraffodd, yn nhrefn ei lyfr." + _c("rud"),
    "|| Dim cenedl ddiryw | Mae enwau Cymraeg yn wrywaidd neu’n fenywaidd, heb genedl ddiryw, ‘fel gyda’r Hebreaid’, sy’n defnyddio’r fenywaidd yn ei lle",
    "|| Dweud ddwywaith | Dywed yr Hebraeg ‘drwg, drwg’ am ‘drwg iawn’ (Diarhebion 20:14), a’r Gymraeg drwg, drwg; ‘uchel, uchel’ yr Hebraeg (1 Samuel 2:3) yw uchel, uchel; ‘ychydig, ychydig’ (Exodus 23:30) yw bob ychydig ac ychydig",
    "|| Rhagenwau ynghlwm | Fel yr ymuna’r Hebraeg y rhagenw wrth yr arddodiad, felly’r Gymraeg: arnaf, arnat, arno, arni, arnom, arnoch, arnynt; cymharodd hyd yn oed yr n yn arnaf â’r n a rydd yr Hebraeg o flaen ei therfyniadau",
    "|| Gwreiddyn y ferf | Yn yr Hebraeg ffurf symlaf y ferf yw’r trydydd person; felly hefyd rai berfau Cymraeg, aeth a daeth",
    "|| Yr enw’n gyntaf | Gŵr da, dyn gwych, gwraig lân: yr enw’n gyntaf a’r ansoddair ar ei ôl, ‘fel gyda’r Hebreaid’",
    "|| Mab | Enwir Gruffudd ap Cynan a Hywel ap Ieuaf ‘yn union yr un ffordd’ â Jonathan ben Saul yn yr Hebraeg a Simon bar Jona yn yr Aramaeg",
    "|| Y gair bach i | Mae le yr Hebraeg yn golygu ‘i’ neu ‘ar gyfer’, fel mewn salm le-David; dywed y Gymraeg Psalm i Ddafydd",
    "|| Gŵr o | Sonia’r Hebraeg am ‘ŵr angau’ a ‘gŵr rhoddion’, a dywed y Gymraeg hefyd gŵr gwobr a gwerth",
    "|| Pwy a pa | Gofyn yr Hebraeg mi am bobl a mah am bethau; mae pwy a pa yn gwneud yr un peth: Pwy yw Dafydd? Pwy yw mab Jesse? (1 Samuel 25:10)",
    "|| Gadael ‘a’ allan | ‘Clywais iaith nid adnabûm’ (Salm 81:5), heb air am ‘a’ neu ‘y’, fel yn yr Hebraeg",
    "|| Yr acen | Ar y sillaf olaf neu’r un o’i blaen, byth ymhellach yn ôl, yn y ddwy iaith",
    "|| Yr holl gystrawen | ‘Mae cystrawen y Frythoneg yn wahanol iawn i’r Roeg a’r Lladin, ac yn nesaf oll at yr Hebraeg’, geiriau cyntaf ei reolau cystrawen",
    "Gall darllenydd brofi rhai o’r rhain ar unrhyw dudalen o’r Beibl Cymraeg. Pan ‘ofnodd’ pobl Samaria ‘yn ddirfawr’ (2 Brenhinoedd 10:4), dywed yr Hebraeg iddynt ofni’n fawr, fawr, a dywed y Gymraeg, nododd Davies, ofnasant yn fawr fawr. Lle mae’r dieithr yn codi ‘yn uchel uchel’ a’r bobl yn disgyn ‘yn isel isel’ (Deuteronomium 28:43), mae’r Hebraeg yn dyblu’r ddau air, a’r Gymraeg hefyd. Ni chlywai plentyn o Gymro a ddarllenai’r adnodau hynny’n uchel ddim byd dieithr ynddynt o gwbl. Cymraeg plaen, pob dydd ydynt, ac maent hefyd, air am air, yn Hebraeg y proffwydi." + _c("rud"),
    "## Geiriadur 1632",
    "Un mlynedd ar ddeg yn ddiweddarach aeth y Dictionarium Duplex â’r gwaith ymhellach. Gwaith Davies ei hun oedd yr hanner Cymraeg–Lladin, a ddechreuwyd yn 1593, ac mae Llyfrgell Genedlaethol Cymru’n cyfrif ei gyhoeddi yn un o ddigwyddiadau pwysicaf hanes y Gymraeg yn yr ail ganrif ar bymtheg." + _c("wd-nlw-davies") + " Mae ei ragair yn rhoi’r darlun y tu ôl i’r llyfr cyfan. Llifodd pob iaith, ysgrifennodd Davies, o’r Hebraeg, ac felly mae ei chysgod yn disgleirio ym mhob un, yn ddisgleiriach mewn rhai ac yn wannach mewn eraill, fel y rhed nentydd yn gliriach po agosaf y bônt i’r ffynnon. Cafodd kir a kiriah yr Hebraeg, dinas gaerog, eto yn enwau Carthago a Chairo, ac yn ‘ein caer ni’; a mesurah yr Hebraeg yn ‘ein mesur ni’." + _c("dict"),
    "Yna, drwy’r geiriadur, wrth air Cymraeg ar ôl gair Cymraeg, argraffodd y gair Hebraeg y credai ei fod yn perthyn iddo. Yn y sgan o’i lyfr a ddarllenais i, enwir yr Hebraeg wrth ryw dri chant chwe deg o eiriau Cymraeg. Saif aberth wrth zebach yr Hebraeg; bara wrth barah, bwyta; cadarn wrth cabbir, nerthol; marchnad wrth macar, gwerthu; safn wrth saphah, y wefus; tarw wrth tor Aramaeg y Beibl." + _c("dict"),
    "Cododd y geiriadurwyr a ddaeth ar ei ôl ei waith. Argraffodd Thomas Richards o Langrallo eiriau Davies am briod-ddulliau’r Hebraeg ar ddechrau ei eiriadur Cymraeg–Saesneg ei hun yn 1753, gan ychwanegu fod y Beibl Cymraeg yn cadw ffurfiau ymadrodd yr Hebraeg ‘yn gymwys iawn’, a gosododd yntau’r Hebraeg wrth y Gymraeg drwy ei lyfr: bore wrth boker; bwth wrth beth, tŷ; bras wrth bari." + _c("ric"),
    "-> story-welsh-dictionaries.html | Y geiriaduron Cymraeg mawr, o Salesbury i Silvan Evans",
    "## Charles Edwards yn Clywed y Proffwydi",
    "Hanner can mlynedd wedi’r gramadeg aeth pregethwr ac awdur o Gymro a oedd yn byw yn Llundain â’r cwestiwn i gyfeiriad newydd. Daeth Charles Edwards o Ryd-y-croesau ym mhlwyf Llansilin, a chyfrifir ei Ffydd Ddi-ffuant ymhlith rhyddiaith Gymraeg orau ei hoes." + _c("lt-dwb-edwards") + " Ym mis Rhagfyr 1675 rhoddodd ei enw wrth lyfr bach o ychydig dudalennau â theitl Lladin hir, Hebraismorum Cambro-Britannicorum Specimen, sampl o’r ymadroddion Hebraeg yn y Gymraeg." + _c("edw"),
    "!! edwards",
    "Cyflwynodd ef i fonedd Cymru, ac mae’n deimladwy ei ddarllen. Tra oedd yn astudio’r Hebraeg, meddai wrthynt, tybiai iddo glywed yr hen batriarchiaid a’r proffwydi sanctaidd yn llefaru yn ei Gymraeg ei hun. Roedd darganfod gweddillion iaith mor sanctaidd ymhlith cenedl a wasgarwyd dros y byd ac a ddarostyngwyd yn hir gan adfyd yn dystiolaeth eglur, meddai, i undod cyntaf iaith dynolryw. Credai mai ei ddyletswydd i’w wlad oedd dangos, yn erbyn amheuon y dysgedig a bron pawb arall, fod y Gymraeg wedi cadw cymaint o’r iaith gyntaf: mwy, fe gredai, nag y gallai cenhedloedd eraill, er mor ddysgedig, ei hawlio." + _c("edw"),
    "Wrth y darllenydd eglurodd ei ddull. Casglodd ymadroddion a dywediadau Hebraeg, o’r Beibl gan mwyaf, a oedd ‘yn hawdd eu deall o hyd gan werin Cymru’. I lawr pob tudalen rhedai tair colofn: cyfieithiad Lladin, yr Hebraeg mewn llythrennau Lladin, a’r Gymraeg. Weithiau, cyfaddefodd, dilynai’r ffordd y darllenir yr Hebraeg yn uchel yn hytrach na’r ffordd y’i hysgrifennir, fel y gwnaethai hen gyfieithwyr y Deg a Thrigain o’i flaen." + _c("edw"),
    "## Parau Charles Edwards",
    "Dyma rai o’r parau a argraffodd. Ym mhob un daw’r Hebraeg yn gyntaf, gyda’r adnod y daw ohoni, ac yna’r Gymraeg a osododd wrth ei hochr." + _c("edw"),
    "|| chai chai, ‘y byw, y byw’ (Eseia 38:19) | iach iach",
    "|| yichyu, ‘byddant fyw’ (Eseia 26:19) | iacháu",
    "|| ani ve-gova, ‘cystuddiedig a marwaidd’ (Salm 88:15) | angen a gwan",
    "|| galed, ‘carnedd y dystiolaeth’ (Genesis 31:47) | gal hedd, ‘carnedd heddwch’",
    "|| ba gad, ‘y mae torf yn dyfod’ (Genesis 30:11) | bagad, ‘torf’",
    "|| mah hoil, ‘pa lesâd?’ (Habacuc 2:18) | mae ennill",
    "|| kol, ‘oll’ (Deuteronomium 29:21) | holl",
    "|| qiryah alizah, ‘dinas hyfryd’ (Eseia 22:2) | caer glwys",
    "|| ke-gever ein eyal, ‘fel gŵr heb nerth’ (Salm 88:4) | ac gŵr an all, ‘fel gŵr na all’",
    "|| maran atha, ‘ein Harglwydd sydd yn dyfod’ (1 Corinthiaid 16:22) | maer yn addaw",
    "|| riv el, ‘ymryson nerthol’ | rhyfel",
    "|| mechir, ‘pris’ | marchnad",
    "|| ein adon, ‘heb arglwydd’ | anudon",
    "Mae rhai o’i linellau’n frawddegau cyfan, ac mae’n bleser eu dweud yn uchel. Geiriau Adda pan wêl Efa gyntaf, ‘asgwrn o’m hesgyrn’, a osododd wrth y Gymraeg asen o’m hasennau. Yr enw Galeed, y garnedd o gerrig a gododd Jacob a Laban yn dyst rhyngddynt, a glywodd yn y Gymraeg gal hedd, carnedd heddwch, sef yr union beth oedd y garnedd honno." + _c("edw"),
    "Ar ddiwedd y llyfr ychwanegodd nodyn bach sy’n hawdd i mi ei garu. Mae tebygrwydd rhwng yr Hebreaid a’r Cymry, ysgrifennodd, yng nghynghanedd eu canu hefyd: clywsai Iddewon mewn synagog yn Llundain yn canu emynau ar donau tebyg iawn i’r rhai a ddefnyddid fwyaf ymhlith y Cymry. Mae ei linell olaf yn gofyn i’r darllenydd wnïo’r ddalen i mewn i’w eiriadur Cymraeg." + _c("edw"),
    "-> person-charles-edwards.html | Charles Edwards a’r Ffydd Ddi-ffuant",
    "## Henry Rowlands a’r Tabl Cymharol",
    "Offeiriad gwlad o Fôn oedd y trydydd o’r ysgolheigion. Cyhoeddodd Henry Rowlands, ficer Llanidan ar lan y Fenai, Mona Antiqua Restaurata, ‘Môn Hynafol wedi’i Hadfer’, yn Nulyn yn 1723. Llyfr ydoedd am yr ynys fel hen gartref y Derwyddon, a chredai Rowlands i’r Derwyddon gadw ffydd Noa a’r patriarchiaid, a gludwyd tua’r gorllewin gan feibion Jaffeth. I ddangos mor agos y safai trigolion cyntaf Prydain at y patriarchiaid, trodd at eu hiaith." + _c("lt-rowlands"),
    "!! llanidan",
    "Yng nghefn y llyfr argraffodd Dabl Cymharol hir, yn dangos ‘perthynas a thebygrwydd agos, o ran sain ac ystyr, llawer o eiriau hen ieithoedd Ewrop â’r Hebraeg wreiddiol’. O’i flaen gosododd ei reol. Mae llythrennau a wneir gan yr un rhan o’r genau yn sefyll dros ei gilydd o iaith i iaith: gwneir M, B, V, F a P â’r gwefusau, T, D ac S â’r dannedd, G, Ch, H, K ac C yn y gwddf. Felly wrth olrhain geiriau i’w gwreiddiau, ysgrifennodd, rhaid ystyried eu sain yn fwy na’u ffurf ysgrifenedig." + _c("row"),
    "Yn ei dabl saif bareh yr Hebraeg, bwyd, wrth y Gymraeg bara; beth, tŷ, wrth bwth; gaha, iacháu, wrth iacháu; alah, melltith, wrth alaeth; gever, gŵr, wrth gŵr; kir, mur, wrth caer; achei, fy mrodyr, wrth achau; a domen, tomen dail, wrth tomen, y gair Cymraeg am yr union un peth." + _c("row"),
    "Wedi gorffen y tabl tynnodd ei gasgliad. Roedd y tebygrwydd rhwng y geiriau cyntaf a’u disgynyddion, ysgrifennodd, yn dystiolaeth amlwg fod ieithoedd Ewrop yn ddyledus am eu dechrau i iaith gyntaf dynolryw. Ac mae gan y Frythoneg, fel y’i siaredir yn awr, heb gyfrif ei hen eiriau anghofiedig, ‘fwy o seiniau ynddi yn cytuno â’r iaith gysefin honno na’r holl rai eraill gyda’i gilydd’, a dangosai hynny ei bod ‘yn ei gwneuthuriad a’i dechreuad cyntaf yn un o’i phrif ffrydiau’." + _c("row"),
    "-> story-henry-rowlands-mona-antiqua.html | Henry Rowlands a Mona Antiqua Restaurata",
    "## Wedi Rowlands",
    "Darllenwyd y tri llyfr am y ddau gan mlynedd nesaf. Olrheiniodd Theophilus Evans, yn Nrych y Prif Oesoedd yn 1716 a 1740, y llyfr hanes anwylaf a ysgrifennwyd erioed yn Gymraeg, y Cymry i Gomer, a daliodd fod eu hiaith yn un o ieithoedd cyntaf y byd. Adwaenai pregethwyr ym mhob capel yng Nghymru y Beibl Cymraeg yn well nag unrhyw lyfr ar y ddaear, a chlywent yr enwau Hebraeg yn cael eu darllen bob Sul. Yn y 1800au codwyd yr hen debygrwydd eto yn y llyfrau ar lwythau coll Israel, a aeth â’r cwestiwn ymhell y tu hwnt i Gymru." + _c("lt-rowlands", "ric"),
    "-> story-lost-tribes.html | Y Cymry a llwythau coll Israel",
    "## Syr John Morris-Jones yn Codi’r Cwestiwn",
    "Yn 1900 daeth y cwestiwn yn ôl o gyfeiriad na ddisgwyliai neb. Syr John Morris-Jones, a fagwyd yn Llanfair Pwllgwyngyll ym Môn ac a fu’n athro’r Gymraeg ym Mangor o 1895, oedd gramadegydd Cymraeg mwyaf ei oes; darllenir ei Welsh Grammar o 1913 hyd heddiw." + _c("pm-jmj-dwb") + " Am flynyddoedd bu’n cymharu gramadeg y Gymraeg ag ieithoedd yr hen fyd, ac yn 1900 cyhoeddodd yr hyn a gafodd, yn atodiad i The Welsh People gan Syr John Rhŷs a David Brynmor-Jones." + _c("mj"),
    "!! morris-jones",
    "Ei fan cychwyn oedd yr un peth ag y sylwodd John Davies arno. Tyfodd y Gymraeg o’r Frythoneg, yr hen iaith a siaradai’r Brythoniaid ar draws yr ynys gyfan, ac mae ei geiriau’n perthyn i’r teulu mawr o ieithoedd sy’n cynnwys Lladin a Groeg; ond mae ei hadeiladwaith, trefn ei brawddegau, y rhagenwau ynghlwm wrth ei harddodiaid, yr enw o flaen yr ansoddair, y ffordd y gesyd y ferf yn gyntaf, yn wahanol i weddill y teulu hwnnw. Rhoddodd Morris-Jones reswm. Pan ddaw un iaith yn lle un arall, ysgrifennodd, mae ei siaradwyr yn cael yn hawdd gymryd y geiriau newydd, ond nid mor hawdd rhoi’r gorau i’r hen ffyrdd o ddweud pethau, ‘ac felly, tra bo’r hen iaith yn marw, mae ei phriod-ddull yn byw yn y newydd’." + _c("mj"),
    "Yna dangosodd, bwynt wrth bwynt, fod priod-ddull y Gymraeg yn cytuno ar bron bob pwynt â hen Aifftieg ac ag ieithoedd Berber Gogledd Affrica, a bod llawer o’r un ffyrdd o ddweud i’w cael yn ieithoedd teulu’r Hebraeg, sy’n perthyn iddynt. Daeth yr union debygrwydd a osododd Davies allan yn 1621, y rhagenwau ynghlwm, y ferf o flaen ei goddrych, y mab a enwir wrth ei dad, yn ôl gyda holl ddysg gwyddor newydd iaith y tu ôl iddynt." + _c("mj"),
    "Mae ysgolheigion yn astudio’r cwestiwn o hyd. Yn 1993 profodd Orin Gensler o Brifysgol California y tebygrwydd yn erbyn ieithoedd yr holl fyd, a chael mai anaml iawn y ceir y nodweddion sydd gan y Gymraeg yn gyffredin â theuluoedd yr Hebraeg a’r Aifftieg gyda’i gilydd yn unman arall." + _c("gensler") + " Ddeng mlynedd yn ddiweddarach dadleuodd yr ysgolhaig Almaenig Theo Vennemann i forwyr a siaradai iaith o deulu’r Hebraeg ymsefydlu ar arfordiroedd y gorllewin ers talwm a gadael eu hôl ar ieithoedd ynysoedd Prydain." + _c("venn"),
    "## Eu Darllen Drosoch eich Hun",
    "Gellir darllen pob llyfr yn yr hanes hwn am ddim heddiw mewn sganiau o’r hen gopïau printiedig, ac mae’r dolenni yn y rhestr ddarllen isod: gramadeg a geiriadur John Davies, Specimen Charles Edwards, Mona Antiqua Henry Rowlands, Thesaurus Thomas Richards a The Welsh People. Dim ond ychydig dudalennau yw rhagair Davies, a hyd yn oed heb fawr o Ladin gall darllenydd weld ei Hebraea a’i Britannica ochr yn ochr. Dim ond wyth tudalen fach yw Specimen Edwards, a gall unrhyw un sy’n siarad Cymraeg heddiw ddarllen ei golofn Gymraeg yn uchel." + _c("rud", "edw"),
    "I mi, y peth gorau yn yr holl hanes yw’r darlun a adawodd John Davies ohono’i hun, mab gwehydd mewn plwyf ymhlith y mynyddoedd, â Beibl Hebraeg yn agored ar un ochr ei ddesg a Beibl Cymraeg ar y llall, yn clywed yn y ddau yr un llais. Clywodd ef a Charles Edwards a Henry Rowlands yr un peth: nad iaith dlawd pobl y mynyddoedd oedd iaith y Cymry, fel y dywedai ei gelynion, ond un o ieithoedd hynaf ac urddasolaf y ddaear, yn perthyn yn agos i’r iaith yr ysgrifennodd y proffwydi ynddi. Ysgrifennodd pob un ohonynt hynny er mwyn i’r byd ei wybod, a bron i bedwar can mlynedd yn ddiweddarach mae eu llyfrau yma o hyd i’w ddweud." + _c("rud", "edw", "row"),
]

STORY = dict(id="welsh-and-hebrew", era="tudor", art="book", mins=17, figs=FIGS,
  people=["john-davies-mallwyd", "charles-edwards", "theophilus-evans", "john-morris-jones", "william-morgan", "edward-lhuyd"],
  places=[],
  links=[("story-lost-tribes.html", "The Cymry and the lost tribes of Israel", "Y Cymry a llwythau coll Israel"),
         ("story-henry-rowlands-mona-antiqua.html", "Henry Rowlands and Mona Antiqua Restaurata", "Henry Rowlands a Mona Antiqua Restaurata"),
         ("story-welsh-dictionaries.html", "The great Welsh dictionaries, from Salesbury to Silvan Evans", "Y geiriaduron Cymraeg mawr, o Salesbury i Silvan Evans"),
         ("person-john-davies-mallwyd.html", "Dr John Davies of Mallwyd", "Dr John Davies, Mallwyd"),
         ("person-charles-edwards.html", "Charles Edwards", "Charles Edwards"),
         ("person-john-morris-jones.html", "Sir John Morris-Jones", "Syr John Morris-Jones"),
         ("story-nation-of-readers.html", "A nation of readers: how the Welsh Bible taught Wales to read", "Cenedl o ddarllenwyr: sut y dysgodd y Beibl Cymraeg Gymru i ddarllen")],
  en=TITLE, cy=TITLE_CY,
  sumEn="For a hundred years three Welsh scholars set Cymraeg and Hebrew side by side in print: John Davies of Mallwyd, who in 1621 called Cymraeg ‘almost Hebrew’ in its grammar and idiom, Charles Edwards, who in 1675 heard the prophets speaking Welsh, and Henry Rowlands of Anglesey with his Comparative Table of 1723; with their own examples, and the great grammarian who took up the question again in 1900.",
  sumCy="Am gan mlynedd gosododd tri ysgolhaig o Gymru y Gymraeg a’r Hebraeg ochr yn ochr mewn print: John Davies o Fallwyd, a alwodd y Gymraeg ‘bron yn Hebraeg’ yn ei gramadeg a’i phriod-ddull yn 1621, Charles Edwards, a glywodd y proffwydi’n siarad Cymraeg yn 1675, a Henry Rowlands o Fôn gyda’i Dabl Cymharol yn 1723; gyda’u henghreifftiau eu hunain, a’r gramadegydd mawr a gododd y cwestiwn eto yn 1900.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "welsh-and-hebrew": dict(cy_slug="y-gymraeg-ar-hebraeg", picture="g:trea-bible-1588",
        related=["lost-tribes", "henry-rowlands-mona-antiqua", "welsh-dictionaries", "nation-of-readers"],
        subjects=["language", "faith", "books"], dwb=["john-davies-mallwyd", "charles-edwards"],
        refs=[(_O, "John Davies of Mallwyd", "Antiquae Linguae Britannicae ... Rudimenta", "London, 1621; reprinted 1809",
               "The Welsh grammar in Latin, with the preface that calls Cymraeg ‘almost Hebrew’ and the Hebrew likenesses rule by rule. Free to read.",
               "Y gramadeg Cymraeg yn Lladin, gyda’r rhagair sy’n galw’r Gymraeg ‘bron yn Hebraeg’ a’r tebygrwydd Hebraeg reol wrth reol. I’w ddarllen am ddim.", _RUD),
              (_O, "John Davies of Mallwyd", "Antiquae Linguae Britannicae ... Dictionarium Duplex", "London, 1632",
               "The great Welsh–Latin dictionary, with Hebrew words set beside the Welsh all through it. Free to read.",
               "Y geiriadur Cymraeg–Lladin mawr, gyda geiriau Hebraeg wrth y Gymraeg drwyddo. I’w ddarllen am ddim.", _DICT),
              (_O, "Charles Edwards", "Hebraismorum Cambro-Britannicorum Specimen", "London, 1675",
               "Eight small pages of Hebrew verses with the Welsh that sounds like them. Free to read.",
               "Wyth tudalen fach o adnodau Hebraeg gyda’r Gymraeg sy’n swnio’n debyg iddynt. I’w darllen am ddim.", _EDW),
              (_O, "Henry Rowlands", "Mona Antiqua Restaurata", "Dublin, 1723; second edition, London, 1766",
               "Anglesey and the Druids, with the Comparative Table of Hebrew and Welsh words. Free to read.",
               "Môn a’r Derwyddon, gyda’r Tabl Cymharol o eiriau Hebraeg a Chymraeg. I’w ddarllen am ddim.", _ROW),
              (_O, "Thomas Richards", "Antiquae Linguae Britannicae Thesaurus", "Bristol, 1753",
               "The Welsh–English dictionary of Coychurch, with Davies’s words on the Hebrew idioms and Hebrew beside the Welsh. Free to read.",
               "Geiriadur Cymraeg–Saesneg Llangrallo, gyda geiriau Davies am briod-ddulliau’r Hebraeg a’r Hebraeg wrth y Gymraeg. I’w ddarllen am ddim.", _RIC),
              (_B, "John Rhŷs and David Brynmor-Jones", "The Welsh People", "London, 1900",
               "With John Morris-Jones’s appendix on the likeness of Welsh idiom to Egyptian, Berber and the Hebrew family. Free to read.",
               "Gydag atodiad John Morris-Jones ar debygrwydd priod-ddull y Gymraeg i’r Aifftieg, y Ferbereg a theulu’r Hebraeg. I’w ddarllen am ddim.", _WP),
              (_B, "Orin David Gensler", "A Typological Evaluation of Celtic/Hamito-Semitic Syntactic Parallels", "University of California, Berkeley, 1993",
               "The likenesses tested against the languages of the world.",
               "Y tebygrwydd wedi’i brofi yn erbyn ieithoedd y byd.", ""),
              (_B, "Theo Vennemann", "Europa Vasconica – Europa Semitica", "Mouton de Gruyter, 2003",
               "Seafarers of the Hebrew family and the languages of the islands of Britain.",
               "Morwyr teulu’r Hebraeg ac ieithoedd ynysoedd Prydain.", "")]),
}
