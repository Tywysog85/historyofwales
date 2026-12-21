"""The fuller person page of Meredith Lloyd of Welshpool (born 1619), lawyer, antiquary and alchemist, from Ifan's outside
list of 19 December 2026 (brief /mnt/project-files/discoveries/brief-2026-12-21.md, item 6). Same format as
src/person_long.py; the P(...) entry is in src/people2zi.py, the In Brief box in src/inbrief_d21.py and the questions in
src/faq_d21.py.

Sources (prefix ml-): the Dictionary of Welsh Biography article by Walter Thomas Morgan (1959), read in English and in
Cymraeg; The Cambrian Register, vol. III (1818), read on archive.org: the Hengwrt catalogue's notes on Lloyd (nos 49 and
104), Robert Vaughan's letters on the Book of Llandaff (pp. 300–306) and his letter to Lloyd (pp. 310–312, the shared
chip td2711t-camreg); the publisher's page and the Indie Press Network page for Huw Ellis, The Alchemist of Welsh
Antiquity (Heritage Hunter, 15 December 2026; the book itself was not read, only its published description); the
National Library of Wales catalogue of Brogyntyn MS II.55 (the letter of 17 December 1652, folios as given in Ifan's
checked list of 19 December; the catalogue is blocked from the cloud); the Dictionary of Welsh Biography on Thomas
Vaughan (in the article on Henry Vaughan) and on Sir William Williams. Shared chips, checked by earlier threads: Robert
Vaughan (d3b-vaughan-dwb), William Maurice (f12c-dwb-maurice), Thomas Wiliems (wd-dwb-wiliems), Hanes Taliesin
(g38-hanes-taliesin, g64-wcd-gwionbach).
Left out: the Meredith Lloyd of Llanfair Caereinion named among the last defenders of Harlech in 1647 (no source ties
him to this Meredith Lloyd); Robert Owen's burgess list and the Neuadd-wen descent (the Dictionary found no support);
the Dictionary's words on whether Vaughan returned the Life of Cadog; Thomas Vaughan's loss of his living. The year of
John Vaughan's letter on the Book of Llandaff is unreadable in the scan and is not given. House rules (EDITORIAL.md):
proud; the alchemy told as the science of its day; voice "I"; English place names on English pages.
"""
from refs import B, P, W
from refs2 import DWB
from person_long_common import src

CITES, LONG = {}, {}

_BY = ("{a}, Dictionary of Welsh Biography, National Library of Wales", "{a}, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_CAMREG = "https://archive.org/details/B-001-003-176"
_HH = "https://heritagehunter.co.uk/product/the-alchemist-of-welsh-antiquity/"
_IPN = "https://indiepressnetwork.com/books/the-alchemist-of-welsh-antiquity/"
_BROG = "https://archives.library.wales/index.php/barddoniaeth-rhyddiaith-10"

CITES["ml-dwb"] = src("Dictionary of Welsh Biography", "Y Bywgraffiadur",
    "LLOYD, MEREDITH (fl. 1655-1677), lawyer and antiquary", _BY[0].format(a="Walter Thomas Morgan"), _BY[1].format(a="Walter Thomas Morgan"),
    "A native of Welshpool and a kinsman of Robert Vaughan of Hengwrt; a collector of manuscripts, said by the author of the Hengwrt catalogue in the Cambrian Register, iii, on the word of letters and papers from a descendant of Lloyd, ‘a gentleman of Radnorshire’, to have owned the manuscripts of Thomas Wiliems of Trefriw and given them to Robert Vaughan; owned the ‘Vita Sancti Cadoci’ (Peniarth MS 385), which he lent to Vaughan, who transcribed it (Peniarth MS 275); letters between Lloyd and Vaughan of 1655 printed in the Cambrian Register, iii, 301–2, 310–2, and The Cambro-Briton, i, 410–5, and two important letters of 1655 and 1658 bound with Peniarth MS 275; Vaughan held Lloyd in high esteem and often consulted him about his researches; Lloyd was entrusted with the negotiations for the loan of the ‘Liber Landavensis’ from John Vaughan of Trawsgoed in 1655; Vaughan had a high opinion of his scholarship and urged him to study the Old Welsh laws, for which his legal training and his knowledge of Old Welsh fitted him admirably; an intimate of the copyist John Jones of Gellilyfdy, whom he visited at the Fleet prison; a letter of 1677 (Wynnstay C. 102, National Library of Wales) from Lloyd to his kinsman William Maurice of Llansilin discusses the Hengwrt library and urges its sale to William Williams, later ‘Speaker Williams’.",
    "Brodor o’r Trallwng a pherthynas i Robert Vaughan o Hengwrt; casglwr llawysgrifau, a dywed awdur catalog llyfrgell Hengwrt yn y Cambrian Register, iii, ar sail papurau a llythyrau gan ddisgynnydd i Lloyd o Faesyfed, mai ef oedd biau llawysgrifau Thomas Wiliems o Drefriw ac iddo eu rhoi i Robert Vaughan; ef oedd biau’r ‘Vita Sancti Cadoci’ (Peniarth MS 385), a fenthyciodd i Vaughan, a’i copïodd (Peniarth MS 275); argraffwyd llythyrau rhwng Lloyd a Vaughan o 1655 yn y Cambrian Register, iii, 301–2, 310–2, ac yn y Cambro-Briton, i, 410–5, ac mae dau lythyr pwysig o 1655 a 1658 wedi’u rhwymo yn Peniarth MS 275; roedd Lloyd yn uchel ei barch gan Vaughan, a ymgynghorai’n fynych ag ef; ymddiriedwyd i Lloyd y gorchwyl o geisio benthyg ‘Llyfr Llandaf’ gan John Vaughan o’r Trawscoed yn 1655; roedd gan Vaughan feddwl uchel o’i ysgolheictod a’i cymhellodd i astudio’r hen gyfreithiau, gan fod ganddo wybodaeth o’r gyfraith ac o Hen Gymraeg; roedd yn gyfarwydd iawn â’r copïwr John Jones o Gellilyfdy, ac ymwelodd ag ef yng ngharchar y Fleet; mae llythyr o 1677 (Wynnstay C. 102, Llyfrgell Genedlaethol Cymru) gan Lloyd at ei berthynas William Maurice o Lansilin yn trafod llyfrgell Hengwrt ac yn awgrymu ei gwerthu i William Williams, ‘y Llefarydd Williams’ yn ddiweddarach.",
    "https://biography.wales/article/s-LLOY-MER-1655.html")
CITES["ml-dwb"]["url_cy"] = "https://bywgraffiadur.cymru/article/c-LLOY-MER-1655.html"

CITES["ml-ellis"] = src("Heritage Hunter, The Alchemist of Welsh Antiquity", "Heritage Hunter, The Alchemist of Welsh Antiquity",
    "The Alchemist of Welsh Antiquity: Meredith Lloyd (1619–fl. 1691) of Brynelen and the World of Early Modern Antiquarianism",
    "Huw Ellis, Heritage Hunter, 2026 (ISBN 9781905315475), the publisher’s description", "Huw Ellis, Heritage Hunter, 2026 (ISBN 9781905315475), disgrifiad y cyhoeddwr",
    "Meredith Lloyd (1619–fl. 1691) of Brynelen: antiquary, manuscript collector, specialist in Middle Welsh, etymologist, philologist, bard and genealogist; a lawyer with expertise in the Laws of Hywel Dda; a hearth-tax commissioner, alchemist, chemist and metallurgist; contemporaries relied on his expertise and used medieval manuscripts to recover Brittonic histories, traditions and antiquities; Welsh scholars were deeply fascinated by the Druids long before the Romantic era of Iolo Morganwg; in 1652 Lloyd sent a copy of Hanes Taliesin to the alchemist and natural philosopher Thomas Vaughan, addressing him as a ‘Master in the art of the Druids’, and asked whether the magical knowledge relating to Ceridwen’s cauldron applied to alchemy; the book brings together classical learning, medieval manuscripts, Druidic traditions, the poetic inspiration of awen and the alchemical imagination.",
    "Meredith Lloyd (1619–bl. 1691) o Frynelen: hynafiaethydd, casglwr llawysgrifau, arbenigwr mewn Cymraeg Canol, geirdarddwr, ieithegydd, bardd ac achyddwr; cyfreithiwr â gwybodaeth arbennig o Gyfreithiau Hywel Dda; comisiynydd treth yr aelwyd, alcemydd, cemegydd a metelegydd; roedd ei gyfoeswyr yn dibynnu ar ei arbenigedd ac yn defnyddio llawysgrifau canoloesol i adfer hanesion, traddodiadau a hynafiaethau’r Brythoniaid; roedd ysgolheigion Cymru wedi ymddiddori’n fawr yn y Derwyddon ymhell cyn oes ramantaidd Iolo Morganwg; yn 1652 anfonodd Lloyd gopi o Hanes Taliesin at yr alcemydd a’r athronydd naturiol Thomas Vaughan, gan ei gyfarch yn ‘Feistr yng nghelfyddyd y Derwyddon’, a gofyn a oedd y wybodaeth hudol am bair Ceridwen yn perthyn i alcemi; mae’r llyfr yn dwyn ynghyd ddysg glasurol, llawysgrifau canoloesol, traddodiadau’r Derwyddon, yr awen a’r dychymyg alcemegol.",
    _HH)

CITES["ml-ipn"] = src("Indie Press Network, The Alchemist of Welsh Antiquity", "Indie Press Network, The Alchemist of Welsh Antiquity",
    "The Alchemist of Welsh Antiquity, Huw Ellis", "Indie Press Network, book page", "Indie Press Network, tudalen y llyfr",
    "Published by Heritage Hunter; paperback, 284 pages; ISBN 9781905315475; non-fiction; publication date 15 December 2026.",
    "Cyhoeddwyd gan Heritage Hunter; clawr meddal, 284 tudalen; ISBN 9781905315475; ffeithiol; dyddiad cyhoeddi 15 Rhagfyr 2026.",
    _IPN)

CITES["ml-brog"] = src("National Library of Wales, Brogyntyn MS II.55", "Llyfrgell Genedlaethol Cymru, Llawysgrif Brogyntyn II.55",
    "Barddoniaeth a rhyddiaith (Brogyntyn MS II.55)", "National Library of Wales Archives and Manuscripts, catalogue",
    "Archifau a Llawysgrifau Llyfrgell Genedlaethol Cymru, catalog",
    "The catalogue keeps Meredith Lloyd’s address to Thomas Vaughan, written in London on 17 December 1652, and identifies the text sent with it as Hanes Taliesin (folios 1–3v and 5–10v). Read through Ifan’s checked list of 19 December 2026; the catalogue page itself cannot be opened from the cloud.",
    "Mae’r catalog yn cadw cyfarchiad Meredith Lloyd at Thomas Vaughan, a ysgrifennwyd yn Llundain ar 17 Rhagfyr 1652, ac yn enwi’r testun a anfonwyd gydag ef yn Hanes Taliesin (ffolios 1–3v a 5–10v).",
    _BROG)

CITES["ml-camreg-cat"] = src("Cambrian Register, the Hengwrt catalogue", "Cambrian Register, catalog Hengwrt",
    "A catalogue of the Hengwrt manuscripts, with notes, vol. III, pp. 286 and 299", "The Cambrian Register, vol. III (London, 1818)",
    "The Cambrian Register, cyf. III (Llundain, 1818)",
    "No. 49, ‘Collectanea ex Lib. Gwyn Hergest, pr. Thomas Williams’: ‘This, as well as all the other manuscripts, which once belonged to Sir Thomas ap William, were a present to Mr. Vaughan from Mr. Meredydd Lloyd, as I had it from a descendant of his.’ No. 104: ‘Mr. Meredydd Lloyd, who was an eminent lawyer, an intimate friend and correspondent of Mr. Robert Vaughan, and lived at Welsh Pool, in Montgomeryshire’, on the word of a descendant of his in Radnorshire.",
    "Rhif 49, ‘Collectanea ex Lib. Gwyn Hergest, pr. Thomas Williams’: roedd y llawysgrif hon a’r holl lawysgrifau eraill a fu’n eiddo i Syr Thomas ap William yn rhodd i Mr Vaughan gan Mr Meredydd Lloyd, yn ôl un o’i ddisgynyddion. Rhif 104: roedd Mr Meredydd Lloyd yn gyfreithiwr amlwg, yn gyfaill mynwesol ac yn ohebydd i Mr Robert Vaughan, ac yn byw yn y Trallwng, yn sir Drefaldwyn, ar air un o’i ddisgynyddion yn sir Faesyfed.",
    _CAMREG)

CITES["ml-camreg-llandaf"] = src("Cambrian Register, the Book of Llandaff letters", "Cambrian Register, llythyrau Llyfr Llandaf",
    "Robert Vaughan’s letters on the Liber Landavensis, vol. III, pp. 300–306", "The Cambrian Register, vol. III (London, 1818)",
    "The Cambrian Register, cyf. III (Llundain, 1818)",
    "No. 162, Liber Landavensis, ‘from Mr. Selden’s library’, which Robert Vaughan copied out ‘verbatim in the very same character with the prototype, and that on vellum parchment, A.D. 1660’. Vaughan to ‘Mr. Meredydd Lloyd, at Thos. Jones the Girdler’s Shop, under the King’s Head Tavern in Fleete Street, over-against the Temple’, ‘Loving Cousin’, dated ‘Fa. 3, 1654’: he asks Lloyd to seal and deliver a letter to Mr Vaughan of Trawsgoed and to apply all his endeavours for the loan of ‘the Booke of Landaffe (for it being long since conveyed to England, there is not a copy of it in any parte of Wales that I do know)’; failing that, to count its leaves and find ‘some honest man, well skilled in reading of manuscripts, that hath a fine and legible hand’; his cousin Peter Morris, in Serjeant Littleton’s lodgings in Serjeants’ Inn, may help to find a scribe; a copy by one ‘unskilfull in reading of an old manuscript’ would content him less, for the ‘old and obsolete names of men, places, meares, and bounds of lands … most commonly are written in it in the Brittish tongue’. The same letter asks Lloyd to learn from ‘Mr. Jno. Vaughan, our parliament man’, who had solicited the Lord Primate of Ireland on Vaughan’s behalf, where a tract of ‘Merlines Caledonius (cyted by John Leyland in his Assertio Arturi)’ might be had, and to borrow it to be written out: ‘whatsoever it will cost him or you I will repay with thanks’. Vaughan to John Vaughan of Trawsgoed, 20 May 1658: ‘it is the love of my countrey, and our ancestors, that drives me thus’. John Vaughan’s answer: the manuscript ‘now belongs to the publique library at Oxford, where Mr. Selden’s whole library is disposed’.",
    "Rhif 162, Liber Landavensis, ‘o lyfrgell Mr Selden’, a gopïodd Robert Vaughan air am air yn yr un llythrennau â’r gwreiddiol, ar femrwn, yn 1660. Vaughan at ‘Mr. Meredydd Lloyd’ yn siop Thomas Jones y gwregyswr, dan dafarn y King’s Head yn Fleet Street, gyferbyn â’r Temple, ‘Loving Cousin’, dyddiedig ‘Fa. 3, 1654’: mae’n gofyn i Lloyd selio a chyflwyno llythyr i Mr Vaughan o’r Trawscoed a gwneud ei orau glas i gael benthyg Llyfr Llandaf, gan nad oedd copi ohono yn unman yng Nghymru y gwyddai ef amdano; os methai, i gyfrif ei ddail a chael copïwr gonest, medrus ac iddo law deg; gallai ei gefnder Peter Morris, yn llety’r Serjeant Littleton yn Serjeants’ Inn, helpu i gael copïwr; ni fyddai copi gan un anghyfarwydd â hen lawysgrif wrth ei fodd, oherwydd yr hen enwau dynion, lleoedd a therfynau tir a ysgrifennwyd ynddo gan amlaf yn yr iaith Frythoneg. Mae’r un llythyr yn gofyn i Lloyd holi ‘Mr. Jno. Vaughan, our parliament man’, a fu’n holi Primas Iwerddon ar ran Vaughan, ble y gellid cael traethawd ‘Merlines Caledonius’ a ddyfynnwyd gan John Leland yn ei Assertio Arturi, a’i fenthyg i’w gopïo, a Vaughan yn talu’r gost gyda diolch. Vaughan at John Vaughan o’r Trawscoed, 20 Mai 1658: ‘it is the love of my countrey, and our ancestors, that drives me thus’. Ateb John Vaughan: roedd y llawysgrif bellach yn eiddo i’r llyfrgell gyhoeddus yn Rhydychen, lle rhoddwyd holl lyfrgell Mr Selden.",
    _CAMREG)

CITES["ml-dwb-tvaughan"] = src("Dictionary of Welsh Biography", "Y Bywgraffiadur",
    "VAUGHAN, HENRY (1621-1695), poet; with THOMAS VAUGHAN (1621-1666), alchemist and poet", _BY[0].format(a="Herbert Gladstone Wright"),
    _BY[1].format(a="Herbert Gladstone Wright"),
    "Thomas Vaughan, twin of the poet Henry Vaughan: entered Jesus College, Oxford, at the end of 1638 and graduated in 1642; rector of his native parish of Llansantffraed about 1644; fought for Charles I in the Civil War; then studied alchemy, first in Oxford and then in London; died 27 February 1665/6 at Albury, Oxfordshire, and was buried there; a kind of mystic who rejected the teaching of Aristotle and Descartes, whose experiments were directed more towards analysing the secrets of nature than to finding the philosopher’s stone; published some eight books as Eugenius Philalethes; wrote poetry in Latin and in Welsh, accounted himself a Welshman and claimed Welsh as his native tongue.",
    "Thomas Vaughan, gefell y bardd Henry Vaughan: aeth i Goleg Iesu, Rhydychen, ar ddiwedd 1638 a graddio yn 1642; rheithor ei blwyf genedigol, Llansantffraed, tua 1644; ymladdodd dros Siarl I yn y Rhyfel Cartref; wedyn astudiodd alcemi, yn Rhydychen yn gyntaf ac yna yn Llundain; bu farw 27 Chwefror 1665/6 yn Albury, swydd Rydychen, a’i gladdu yno; math o gyfriniwr a wrthododd ddysgeidiaeth Aristotlys a Descartes, ac a anelai ei arbrofion yn fwy at ddadansoddi cyfrinachau natur nag at gael maen yr athronydd; cyhoeddodd ryw wyth llyfr dan yr enw Eugenius Philalethes; ysgrifennodd farddoniaeth yn Lladin ac yn Gymraeg, cyfrifai ei hun yn Gymro a hawliai mai’r Gymraeg oedd ei famiaith.",
    "https://biography.wales/article/s-VAUG-HEN-1621.html")

CITES["ml-dwb-williams"] = src("Dictionary of Welsh Biography", "Y Bywgraffiadur",
    "WILLIAMS, Sir WILLIAM (1634-1700), lawyer and politician", "Dictionary of Welsh Biography, National Library of Wales",
    "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
    "Eldest son of Hugh Williams, rector of Llantrisant and Llanrhuddlad, Anglesey; Jesus College and Gray’s Inn, called to the Bar in 1658; Recorder of Chester 1667–1684 and its Member of Parliament from 1675; Speaker of the House of Commons in 1680 and again in the Oxford Parliament of 1681; later solicitor-general; helped to draft the Bill of Rights; bought Llanforda in 1665; died 11 July 1700; his elder surviving son was the father of the first Sir Watkin Williams Wynn.",
    "Mab hynaf Hugh Williams, rheithor Llantrisant a Llanrhuddlad, Môn; Coleg Iesu a Gray’s Inn, galwyd i’r Bar yn 1658; Cofiadur Caer 1667–1684 a’i Aelod Seneddol o 1675; Llefarydd Tŷ’r Cyffredin yn 1680 ac eto yn Senedd Rhydychen yn 1681; yn ddiweddarach yn gyfreithiwr cyffredinol; helpodd i lunio’r Mesur Hawliau; prynodd Lanforda yn 1665; bu farw 11 Gorffennaf 1700; ei fab hynaf a oroesodd oedd tad y Syr Watkin Williams Wynn cyntaf.",
    "https://biography.wales/article/s-WILL-WIL-1634.html")


ELLIS = (B, "Huw Ellis", "The Alchemist of Welsh Antiquity: Meredith Lloyd (1619–fl. 1691) of Brynelen and the World of Early Modern Antiquarianism",
         "Heritage Hunter, 2026",
         "A full-length life of Meredith Lloyd: lawyer, scholar of Middle Welsh, alchemist and friend of Robert Vaughan of Hengwrt.",
         "Bywgraffiad llyfr cyfan o Meredith Lloyd: cyfreithiwr, ysgolhaig Cymraeg Canol, alcemydd a chyfaill Robert Vaughan o Hengwrt.",
         _HH)
CAMREG3 = (P, "The Cambrian Register", "The Cambrian Register, vol. III", "London, 1818",
           "The Hengwrt catalogue with its notes, and Robert Vaughan’s letters to Meredith Lloyd and on the Book of Llandaff, printed from the originals.",
           "Catalog Hengwrt gyda’i nodiadau, a llythyrau Robert Vaughan at Meredith Lloyd ac am Lyfr Llandaf, wedi’u hargraffu o’r rhai gwreiddiol.",
           _CAMREG)
BROG = (W, "National Library of Wales", "Brogyntyn MS II.55: Barddoniaeth a rhyddiaith", "Archives and Manuscripts catalogue",
        "The manuscript that keeps Lloyd’s address to Thomas Vaughan of 17 December 1652 and his copy of Hanes Taliesin.",
        "Y llawysgrif sy’n cadw cyfarchiad Lloyd at Thomas Vaughan, 17 Rhagfyr 1652, a’i gopi o Hanes Taliesin.",
        _BROG)


# ---------------------------------------------------------------- Meredith Lloyd
LONG["meredith-lloyd"] = dict(
    refs=[ELLIS, CAMREG3, BROG, DWB],
    en=[
        "Meredith Lloyd of Welshpool was one of the great Welsh scholars of the seventeenth century. A lawyer who could read the oldest Welsh, he translated the verses of Taliesin for Robert Vaughan of Hengwrt, gave Hengwrt the manuscripts of Thomas Wiliems, worked to bring the Book of Llandaff within reach of Welsh scholars, and in 1652 sent Hanes Taliesin to the alchemist Thomas Vaughan, asking what Ceridwen’s cauldron could teach the science of his day.[[cite:ml-dwb,ml-ellis]]",
        "|| Name | Meredith Lloyd, also written Meredydd Lloyd[[cite:ml-dwb,td2711t-camreg]]",
        "|| Born | 1619[[cite:ml-ellis]]",
        "|| Home | Welshpool, Montgomeryshire; Brynelen[[cite:ml-dwb,ml-ellis]]",
        "|| Work | Lawyer, antiquary, genealogist, bard and alchemist[[cite:ml-dwb,ml-ellis]]",
        "|| Kinsman | Robert Vaughan of Hengwrt, who called him ‘Honoured Cosin’[[cite:ml-dwb,td2711t-camreg]]",
        "|| Letter to Thomas Vaughan | London, 17 December 1652, with a copy of Hanes Taliesin[[cite:ml-brog]]",
        "|| Still at work | 1691[[cite:ml-ellis]]",
        "## A Lawyer of Welshpool",
        "Meredith Lloyd was born in 1619 and was a native of Welshpool, in Montgomeryshire.[[cite:ml-ellis,ml-dwb]] Huw Ellis, who has written a full book about him, names his home as Brynelen.[[cite:ml-ellis]] He came of the same wide family as Robert Vaughan of Hengwrt, the greatest collector of Welsh manuscripts, and in his letters Vaughan called him cousin.[[cite:ml-dwb,td2711t-camreg]]",
        "-> town-welshpool.html | Welshpool",
        "He was trained in the law. The man who catalogued the Hengwrt library in the Cambrian Register, working from Lloyd’s own letters and papers kept by a descendant in Radnorshire, called him ‘an eminent lawyer, an intimate friend and correspondent of Mr. Robert Vaughan’, who ‘lived at Welsh Pool, in Montgomeryshire’.[[cite:ml-camreg-cat]]",
        "He was much more than a lawyer. Ellis lists the parts he played in the learned life of his day: antiquary, collector of manuscripts, specialist in Middle Welsh, etymologist, philologist, bard and genealogist; an expert in the Laws of Hywel Dda; a hearth-tax commissioner; and an alchemist, chemist and metallurgist. His friends in England and in Wales relied on his learning and used the medieval manuscripts to recover the histories, traditions and antiquities of the Britons.[[cite:ml-ellis]]",
        "## In London, Over Against the Temple",
        "Much of Lloyd’s work was done in London, near the Inns of Court where lawyers trained and practised. In the 1650s Robert Vaughan sent his letters ‘To Mr. Meredydd Lloyd, at Thos. Jones the Girdler’s Shop, under the King’s Head Tavern in Fleete Street, over-against the Temple’.[[cite:ml-camreg-llandaf]]",
        "From London he served the scholars of Wales at home. He was a close friend of John Jones of Gellilyfdy, the great copyist who left more than a hundred volumes in his own hand, most of them now among the Hengwrt–Peniarth manuscripts, and he went to see him at the Fleet prison in London.[[cite:ml-dwb,g1a-dwb-gellilyfdy]]",
        "## Hanes Taliesin and the Cauldron of Ceridwen",
        "On 17 December 1652, in London, Meredith Lloyd wrote an address to Thomas Vaughan and sent with it a copy of Hanes Taliesin, the History of Taliesin. Both are kept today in Brogyntyn MS II.55 in the National Library of Wales.[[cite:ml-brog]]",
        "Thomas Vaughan was a Welshman of Brecknockshire, twin brother of the poet Henry Vaughan. He studied at Jesus College, Oxford, became rector of his home parish of Llansantffraed, and fought for King Charles I in the Civil War. Then he turned to alchemy, first in Oxford and then in London. He published some eight books under the name Eugenius Philalethes, wrote poetry in Latin and in Cymraeg, and said that Cymraeg was his native tongue.[[cite:ml-dwb-tvaughan]]",
        "-> person-henry-vaughan.html | Henry Vaughan, Thomas’s twin",
        "Lloyd addressed Thomas Vaughan as a ‘Master in the art of the Druids’, and asked whether the hidden knowledge of Ceridwen’s cauldron applied to alchemy.[[cite:ml-ellis]] It was a question only a Welsh scholar could ask, for the answer lay in a Welsh story.",
        "Hanes Taliesin tells how Ceridwen set a boy, Gwion Bach, to stir her cauldron of inspiration for a year. Three drops of the brew leapt onto his finger; he put it to his mouth and knew all things. Ceridwen chased him through many shapes, swallowed him as a grain of wheat, and bore him again as a child. He was found in a leather bag on the weir of Gwyddno, and Elffin, who found him, named him for his radiant brow: Taliesin.[[cite:g38-hanes-taliesin,g64-wcd-gwionbach]]",
        "The story gave Lloyd a link of his own. Hanes Taliesin calls the boy ‘Gwion Bach the son of Gwreang of Llanfair in Caereinion’, a parish a few miles west of Welshpool, in Lloyd’s own country.[[cite:g38-hanes-taliesin]]",
        "-> person-taliesin.html | Taliesin, chief of bards",
        "## Alchemy, the Science of His Day",
        "In the seventeenth century alchemy stood where chemistry stands now. It was the patient work of the furnace and the flask, the study of metals and of how one substance turns into another. Thomas Vaughan’s experiments, in the Dictionary of Welsh Biography’s words, were aimed more at analysing the secrets of nature than at finding the philosopher’s stone.[[cite:ml-dwb-tvaughan]]",
        "Lloyd was an alchemist, a chemist and a metallurgist as well as a scholar of the old books.[[cite:ml-ellis]] In his letter of 1652 the two sides of his learning met. He read the cauldron of Ceridwen, the old Welsh picture of awen, the inspiration of the poet, beside the learning of the laboratory.[[cite:ml-ellis,ml-brog]]",
        "Ellis shows from this letter that Welsh scholars were deeply drawn to the Druids long before the Romantic age of Iolo Morganwg.[[cite:ml-ellis]] More than a century before the first Gorsedd, a lawyer of Welshpool was already looking to the Druid learning of the Britons for answers.",
        "-> person-iolo-morganwg.html | Iolo Morganwg",
        "Lloyd had good reason to look there. Julius Caesar wrote that the Druid learning was believed to have been devised in Britain, that those who wished to know it best travelled here to study it, and that the Druids taught about the stars, the size of the world and the nature of things.[[cite:dr-caesar]] For a seventeenth-century scholar of nature, the wisdom of the Druids was learning worth recovering.",
        "## Robert Vaughan’s Honoured Cousin",
        "The letters between Lloyd and Robert Vaughan show how highly the master of Hengwrt thought of him. Vaughan consulted him again and again about his researches.[[cite:ml-dwb]] Some of their letters of 1655 were printed in the Cambrian Register and in The Cambro-Briton, and two more, of 1655 and 1658, are bound with Peniarth MS 275 in the National Library of Wales.[[cite:ml-dwb]]",
        "In one letter Vaughan thanked his ‘Honoured Cosin’ for taking more pains than he had asked: for ‘your translation of the Verses of Taliessin, and alsoe your Exposition of Crosse fixed on Lands’.[[cite:td2711t-camreg]]",
        "The oldest book of Taliesin’s poems was then in Vaughan’s keeping. The Book of Taliesin, copied by a single scribe in the first half of the fourteenth century, was at Hengwrt by 1655, the year of these letters.[[cite:nlw-taliesin,ml-dwb]]",
        "-> book-taliesin.html | The Book of Taliesin",
        "Then he urged Lloyd to take up the old laws of Wales. It was, he wrote, ‘a studie much requiring the paynes and industrie of some ingenious man, well seene in the practise of our owne tymes, and also in the nature of all pleadings, suites, and actions, wherein mee thinke I find you very well versed already’.[[cite:td2711t-camreg]] Lloyd’s legal training and his knowledge of Old Welsh fitted him admirably for the work.[[cite:ml-dwb]]",
        "To help him Vaughan sent the ‘declarations’ from the White Book of Hergest that Lloyd had asked for, and certain laws of Hywel Dda with Hywel Dda’s charter, ‘all written with my owne hand’, asking him to take care that they were not blotted. With them went the notes of John Lewis, a counsellor, on the laws of Dyfnwal, and a little book of the Life of Gruffudd ap Cynan.[[cite:td2711t-camreg]]",
        "-> person-hywel-dda.html | Hywel Dda and his laws",
        "-> book-gwyn-hergest.html | The White Book of Hergest",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan",
        "Vaughan also asked Lloyd for help with the story of Adar Llwch Gwin, the two griffins of Drudwas ap Tryffin, who killed their own master on the field where he was to meet King Arthur. A tune on the crwth, Caniad Adar Llwch Gwin, kept its memory, and Vaughan asked Lloyd to send the old Welsh verses about it if he had them.[[cite:td2711t-camreg]]",
        "-> person-robert-vaughan-hengwrt.html | Robert Vaughan of Hengwrt",
        "## The Book of Llandaff",
        "The Book of Llandaff, the Liber Landavensis, is the great book of the church of Teilo, full of old charters and gifts of land with their bounds written in Cymraeg. In the 1650s it was in England, in the library of the scholar John Selden.[[cite:ml-camreg-llandaf]]",
        "-> book-llandaf.html | The Book of Llandaff",
        "Robert Vaughan longed to copy it, and he turned to Lloyd. In a letter dated ‘Fa. 3, 1654’ he asked him to deliver a letter to Mr Vaughan of Trawsgoed and to ‘apply all your endeavours for obtaining the loane of the Booke of Landaffe (for it being long since conveyed to England, there is not a copy of it in any parte of Wales that I do know)’.[[cite:ml-camreg-llandaf]] If it could not be lent, Lloyd was to count its leaves and find ‘some honest man, well skilled in reading of manuscripts, that hath a fine and legible hand’ to copy it.[[cite:ml-camreg-llandaf]]",
        "Vaughan would far rather have copied the book with his own hand. A scribe ‘unskilfull in reading of an old manuscript’, he warned Lloyd, would stumble over ‘the old and obsolete names of men, places, meares, and bounds of lands, which most commonly are written in it in the Brittish tongue’. For help in finding a scribe and agreeing a price, Lloyd could turn to Vaughan’s cousin Peter Morris, at Serjeant Littleton’s lodgings in Serjeants’ Inn.[[cite:ml-camreg-llandaf]]",
        "The same letter gave Lloyd a second task. Vaughan had written to the Archbishop of Armagh to ask where a tract of Merlinus Caledonius, cited by John Leland in his defence of Arthur, could be found. Lloyd was to ask Mr John Vaughan, a Member of Parliament who had taken up the question, what he had learnt, and to borrow the tract for copying, ‘and whatsoever it will cost him or you I will repay with thanks’.[[cite:ml-camreg-llandaf]]",
        "-> person-myrddin.html | Myrddin",
        "The Dictionary of Welsh Biography records that it was Lloyd who was entrusted with the negotiations for the loan from John Vaughan of Trawsgoed in 1655.[[cite:ml-dwb]] The talks went on for years. ‘It is the love of my countrey, and our ancestors, that drives me thus’, Robert Vaughan wrote to Trawsgoed in May 1658.[[cite:ml-camreg-llandaf]]",
        "At last John Vaughan secured the book, which by then belonged to the public library at Oxford, where Selden’s whole library had gone. Robert Vaughan copied it word for word, in the same letters as the original, on vellum, in 1660.[[cite:ml-camreg-llandaf]]",
        "## Gifts to Hengwrt",
        "Lloyd was a collector himself, and much of what he gathered went to Hengwrt. The Cambrian Register records that the manuscripts which had belonged to Thomas Wiliems of Trefriw were a present to Robert Vaughan from Meredith Lloyd.[[cite:ml-camreg-cat,ml-dwb]]",
        "Thomas Wiliems, priest, scribe and physician, spent fifty years gathering a great Latin–Welsh dictionary, the Thesaurus Linguae Latinae et Cambrobrytannicae, full of words from the old Welsh manuscripts he had read.[[cite:wd-dwb-wiliems]] Through Lloyd’s gift his manuscripts joined the finest Welsh library ever brought together by one person.[[cite:ml-camreg-cat,d3b-vaughan-dwb]]",
        "-> town-trefriw.html | Trefriw",
        "Lloyd also owned a Latin Life of Saint Cadog, the Vita Sancti Cadoci, now Peniarth MS 385. He lent it to Vaughan, who made his own copy, now Peniarth MS 275, and the manuscript stayed at Hengwrt.[[cite:ml-dwb]]",
        "-> person-cadog.html | Saint Cadog",
        "## A Cousin at Llansilin",
        "Lloyd helped another great collector too. William Maurice of Cefn-y-braich, in Llansilin, who took Robert Vaughan as his master, had a manuscript of the laws from his cousin Meredith Lloyd of Bryn Elen. Maurice went on to make a pioneering study of the laws of Hywel, his Deddfgrawn, in 1660–3.[[cite:f12c-dwb-maurice]]",
        "Robert Vaughan died in 1667.[[cite:d3b-vaughan-dwb]] Ten years later, in 1677, Lloyd wrote to his kinsman William Maurice about the contents of the Hengwrt library and urged that it be sold to William Williams. The letter is kept in the Wynnstay papers in the National Library of Wales.[[cite:ml-dwb]]",
        "William Williams was an Anglesey man, a lawyer of Gray’s Inn and the Member of Parliament for Chester, who became Speaker of the House of Commons in 1680 and again in 1681. His grandson was the first Sir Watkin Williams Wynn.[[cite:ml-dwb-williams]] Lloyd’s concern in his letter was the future of the greatest library of Welsh manuscripts.[[cite:ml-dwb]]",
        "## Still at Work",
        "Lloyd was still at work in 1691, more than seventy years after his birth.[[cite:ml-ellis]] By then he had served the scholarship of Wales for some forty years, from his letter to Thomas Vaughan in 1652 to the last years of the century.[[cite:ml-brog,ml-ellis]]",
        "His papers were kept by his family. A descendant of his, ‘a gentleman of Radnorshire’, lent his letters and papers to the man who catalogued the Hengwrt library for the Cambrian Register, and the cataloguer wrote that he owed to them most of the interesting particulars of his catalogue.[[cite:ml-camreg-cat,ml-dwb]]",
        "## The Library That Stayed in Wales",
        "The Hengwrt library that Lloyd helped to fill stayed together. In 1859 it passed to W. W. E. Wynne of Peniarth, and in the early 1900s Sir John Williams secured the Hengwrt–Peniarth manuscripts for a national library at Aberystwyth, one of the deciding reasons why the National Library of Wales was set up there.[[cite:d3b-vaughan-dwb]] The Life of Cadog that Lloyd lent to Vaughan, Vaughan’s copy of it, and the letters bound with it are there today.[[cite:ml-dwb]]",
        "-> book-peniarth.html | The Peniarth manuscripts",
        "## Remembered Again",
        "In December 2026 Huw Ellis published a full-length life of Meredith Lloyd, The Alchemist of Welsh Antiquity, a book of 284 pages from Heritage Hunter.[[cite:ml-ipn,ml-ellis]] It brings together the threads of Lloyd’s life: classical learning, medieval manuscripts, the Druids, the awen of the poets and the alchemist’s furnace.[[cite:ml-ellis]]",
        "Meredith Lloyd belongs in the line of Welsh scholars who saved and read the old books of Wales: Thomas Wiliems before him, Robert Vaughan and William Maurice beside him, Edward Lhuyd after him. He translated Taliesin, served the laws of Hywel Dda, sought the Book of Llandaff for Wales and gave Hengwrt some of its treasures. And in the cauldron of Ceridwen, a story from his own corner of Powys, he looked for the secrets of nature. The manuscripts he gave and lent, and his letters, are kept in Aberystwyth today.[[cite:ml-dwb,ml-ellis,ml-camreg-cat]]",
        "-> person-edward-lhuyd.html | Edward Lhuyd",
    ],
    cy=[
        "Roedd Meredith Lloyd o’r Trallwng yn un o ysgolheigion mawr Cymru yn yr ail ganrif ar bymtheg. Yn gyfreithiwr a allai ddarllen yr hen Gymraeg, cyfieithodd benillion Taliesin i Robert Vaughan o Hengwrt, rhoddodd lawysgrifau Thomas Wiliems i Hengwrt, gweithiodd i ddod â Llyfr Llandaf o fewn cyrraedd ysgolheigion Cymru, ac yn 1652 anfonodd Hanes Taliesin at yr alcemydd Thomas Vaughan, gan ofyn beth a allai pair Ceridwen ei ddysgu i wyddoniaeth ei oes.[[cite:ml-dwb,ml-ellis]]",
        "|| Enw | Meredith Lloyd, a ysgrifennid hefyd Meredydd Lloyd[[cite:ml-dwb,td2711t-camreg]]",
        "|| Ganed | 1619[[cite:ml-ellis]]",
        "|| Cartref | Y Trallwng, sir Drefaldwyn; Brynelen[[cite:ml-dwb,ml-ellis]]",
        "|| Gwaith | Cyfreithiwr, hynafiaethydd, achyddwr, bardd ac alcemydd[[cite:ml-dwb,ml-ellis]]",
        "|| Perthynas | Robert Vaughan o Hengwrt, a’i galwai’n ‘Honoured Cosin’[[cite:ml-dwb,td2711t-camreg]]",
        "|| Llythyr at Thomas Vaughan | Llundain, 17 Rhagfyr 1652, gyda chopi o Hanes Taliesin[[cite:ml-brog]]",
        "|| Yn dal wrth ei waith | 1691[[cite:ml-ellis]]",
        "## Cyfreithiwr o’r Trallwng",
        "Ganed Meredith Lloyd yn 1619, ac roedd yn frodor o’r Trallwng, yn sir Drefaldwyn.[[cite:ml-ellis,ml-dwb]] Mae Huw Ellis, a ysgrifennodd lyfr cyfan amdano, yn enwi ei gartref yn Frynelen.[[cite:ml-ellis]] Roedd o’r un teulu eang â Robert Vaughan o Hengwrt, casglwr mwyaf llawysgrifau Cymraeg, ac yn ei lythyrau galwai Vaughan ef yn gefnder.[[cite:ml-dwb,td2711t-camreg]]",
        "-> town-welshpool.html | Y Trallwng",
        "Cafodd ei hyfforddi yn y gyfraith. Galwodd y gŵr a gatalogiodd lyfrgell Hengwrt yn y Cambrian Register, gan weithio o lythyrau a phapurau Lloyd ei hun a gadwyd gan ddisgynnydd iddo yn sir Faesyfed, ef yn ‘an eminent lawyer, an intimate friend and correspondent of Mr. Robert Vaughan’, a oedd yn byw yn y Trallwng, yn sir Drefaldwyn.[[cite:ml-camreg-cat]]",
        "Roedd yn llawer mwy na chyfreithiwr. Mae Ellis yn rhestru’r rhannau a chwaraeodd ym mywyd dysg ei oes: hynafiaethydd, casglwr llawysgrifau, arbenigwr mewn Cymraeg Canol, geirdarddwr, ieithegydd, bardd ac achyddwr; arbenigwr yng Nghyfreithiau Hywel Dda; comisiynydd treth yr aelwyd; ac alcemydd, cemegydd a metelegydd. Roedd ei gyfeillion yn Lloegr ac yng Nghymru yn dibynnu ar ei ddysg ac yn defnyddio’r llawysgrifau canoloesol i adfer hanesion, traddodiadau a hynafiaethau’r Brythoniaid.[[cite:ml-ellis]]",
        "## Yn Llundain, Gyferbyn â’r Temple",
        "Gwnaed llawer o waith Lloyd yn Llundain, ger Ysbytai’r Frawdlys lle hyfforddai ac y gweithiai cyfreithwyr. Yn y 1650au anfonai Robert Vaughan ei lythyrau ‘To Mr. Meredydd Lloyd, at Thos. Jones the Girdler’s Shop, under the King’s Head Tavern in Fleete Street, over-against the Temple’.[[cite:ml-camreg-llandaf]]",
        "O Lundain gwasanaethai ysgolheigion Cymru gartref. Roedd yn gyfaill agos i John Jones o Gellilyfdy, y copïwr mawr a adawodd dros gant o gyfrolau yn ei law ei hun, y rhan fwyaf ohonynt heddiw ymhlith llawysgrifau Hengwrt–Peniarth, ac aeth i’w weld yng ngharchar y Fleet yn Llundain.[[cite:ml-dwb,g1a-dwb-gellilyfdy]]",
        "## Hanes Taliesin a Phair Ceridwen",
        "Ar 17 Rhagfyr 1652, yn Llundain, ysgrifennodd Meredith Lloyd gyfarchiad at Thomas Vaughan ac anfon gydag ef gopi o Hanes Taliesin. Cedwir y ddau heddiw yn Llawysgrif Brogyntyn II.55 yn Llyfrgell Genedlaethol Cymru.[[cite:ml-brog]]",
        "Cymro o sir Frycheiniog oedd Thomas Vaughan, gefell y bardd Henry Vaughan. Astudiodd yng Ngholeg Iesu, Rhydychen, daeth yn rheithor ei blwyf genedigol, Llansantffraed, ac ymladdodd dros y Brenin Siarl I yn y Rhyfel Cartref. Yna trodd at alcemi, yn Rhydychen yn gyntaf ac yna yn Llundain. Cyhoeddodd ryw wyth llyfr dan yr enw Eugenius Philalethes, ysgrifennodd farddoniaeth yn Lladin ac yn Gymraeg, a dywedai mai’r Gymraeg oedd ei famiaith.[[cite:ml-dwb-tvaughan]]",
        "-> person-henry-vaughan.html | Henry Vaughan, gefell Thomas",
        "Cyfarchodd Lloyd Thomas Vaughan yn ‘Feistr yng nghelfyddyd y Derwyddon’, a gofyn a oedd gwybodaeth gudd pair Ceridwen yn perthyn i alcemi.[[cite:ml-ellis]] Cwestiwn na allai neb ond ysgolhaig o Gymro ei ofyn oedd hwn, oherwydd mewn stori Gymraeg yr oedd yr ateb.",
        "Mae Hanes Taliesin yn adrodd sut y gosododd Ceridwen fachgen, Gwion Bach, i droi ei phair awen am flwyddyn. Neidiodd tri diferyn o’r trwyth ar ei fys; rhoddodd ef yn ei geg a gwybod pob peth. Ymlidiodd Ceridwen ef drwy lawer ffurf, ei lyncu fel gronyn gwenith a’i eni eto’n blentyn. Fe’i cafwyd mewn cwd lledr ar gored Gwyddno, a’i enwodd Elffin, a’i cafodd, am ei dalcen disglair: Taliesin.[[cite:g38-hanes-taliesin,g64-wcd-gwionbach]]",
        "Rhoddai’r stori gyswllt i Lloyd ei hun. Mae Hanes Taliesin yn galw’r bachgen yn ‘Gwion Bach fab Gwreang o Lanfair yng Nghaereinion’, plwyf ychydig filltiroedd i’r gorllewin o’r Trallwng, ym mro Lloyd ei hun.[[cite:g38-hanes-taliesin]]",
        "-> person-taliesin.html | Taliesin, pen beirdd",
        "## Alcemi, Gwyddoniaeth ei Oes",
        "Yn yr ail ganrif ar bymtheg safai alcemi lle saif cemeg heddiw. Gwaith amyneddgar y ffwrnais a’r fflasg ydoedd, astudio metelau a sut y try un sylwedd yn un arall. Anelai arbrofion Thomas Vaughan, yng ngeiriau’r Bywgraffiadur, yn fwy at ddadansoddi cyfrinachau natur nag at gael maen yr athronydd.[[cite:ml-dwb-tvaughan]]",
        "Roedd Lloyd yn alcemydd, yn gemegydd ac yn fetelegydd yn ogystal ag yn ysgolhaig yr hen lyfrau.[[cite:ml-ellis]] Yn ei lythyr yn 1652 cyfarfu dwy ochr ei ddysg. Darllenodd bair Ceridwen, hen ddarlun Cymru o’r awen, ysbrydoliaeth y bardd, ochr yn ochr â dysg y labordy.[[cite:ml-ellis,ml-brog]]",
        "Mae Ellis yn dangos o’r llythyr hwn fod ysgolheigion Cymru wedi’u denu’n ddwfn at y Derwyddon ymhell cyn oes ramantaidd Iolo Morganwg.[[cite:ml-ellis]] Dros ganrif cyn yr Orsedd gyntaf, roedd cyfreithiwr o’r Trallwng eisoes yn troi at ddysg Dderwyddol y Brythoniaid am atebion.",
        "-> person-iolo-morganwg.html | Iolo Morganwg",
        "Roedd gan Lloyd reswm da dros edrych yno. Ysgrifennodd Iŵl Cesar y credid i ddysg y Derwyddon gael ei dyfeisio ym Mhrydain, fod y rhai a fynnai ei hadnabod orau yn teithio yma i’w hastudio, a bod y Derwyddon yn dysgu am y sêr, maint y byd a natur pethau.[[cite:dr-caesar]] I ysgolhaig natur yn yr ail ganrif ar bymtheg, roedd doethineb y Derwyddon yn ddysg werth ei hadfer.",
        "## Cefnder Anrhydeddus Robert Vaughan",
        "Mae’r llythyrau rhwng Lloyd a Robert Vaughan yn dangos cymaint oedd parch meistr Hengwrt ato. Ymgynghorai Vaughan ag ef dro ar ôl tro am ei ymchwil.[[cite:ml-dwb]] Argraffwyd rhai o’u llythyrau o 1655 yn y Cambrian Register ac yn The Cambro-Briton, ac mae dau arall, o 1655 a 1658, wedi’u rhwymo gyda Peniarth MS 275 yn Llyfrgell Genedlaethol Cymru.[[cite:ml-dwb]]",
        "Mewn un llythyr diolchodd Vaughan i’w ‘Honoured Cosin’ am gymryd mwy o drafferth nag a ofynnodd: am ‘your translation of the Verses of Taliessin, and alsoe your Exposition of Crosse fixed on Lands’.[[cite:td2711t-camreg]]",
        "Roedd y llyfr hynaf o gerddi Taliesin yng ngofal Vaughan bryd hynny. Roedd Llyfr Taliesin, a gopïwyd gan un copïydd yn hanner cyntaf y bedwaredd ganrif ar ddeg, yn Hengwrt erbyn 1655, blwyddyn y llythyrau hyn.[[cite:nlw-taliesin,ml-dwb]]",
        "-> book-taliesin.html | Llyfr Taliesin",
        "Yna anogodd Lloyd i droi at hen gyfreithiau Cymru. Roedd, meddai, ‘a studie much requiring the paynes and industrie of some ingenious man, well seene in the practise of our owne tymes, and also in the nature of all pleadings, suites, and actions, wherein mee thinke I find you very well versed already’.[[cite:td2711t-camreg]] Roedd hyfforddiant Lloyd yn y gyfraith a’i wybodaeth o Hen Gymraeg yn ei gymhwyso’n rhagorol i’r gwaith.[[cite:ml-dwb]]",
        "I’w helpu anfonodd Vaughan y ‘declarations’ o Lyfr Gwyn Hergest y gofynasai Lloyd amdanynt, a rhai o gyfreithiau Hywel Dda gyda siarter Hywel Dda, ‘all written with my owne hand’, gan ofyn iddo ofalu na châi’r dalennau eu staenio. Gyda hwy aeth nodiadau John Lewis, cwnselwr, ar gyfreithiau Dyfnwal, a llyfr bach o Fuchedd Gruffudd ap Cynan.[[cite:td2711t-camreg]]",
        "-> person-hywel-dda.html | Hywel Dda a’i gyfreithiau",
        "-> book-gwyn-hergest.html | Llyfr Gwyn Hergest",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan",
        "Gofynnodd Vaughan hefyd am help Lloyd gyda hanes Adar Llwch Gwin, dau griffwn Drudwas ap Tryffin, a laddodd eu meistr eu hunain ar y maes lle roedd i gyfarfod â’r Brenin Arthur. Cadwai alaw ar y crwth, Caniad Adar Llwch Gwin, y cof amdano, a gofynnodd Vaughan i Lloyd anfon yr hen benillion Cymraeg amdano pe baent ganddo.[[cite:td2711t-camreg]]",
        "-> person-robert-vaughan-hengwrt.html | Robert Vaughan o Hengwrt",
        "## Llyfr Llandaf",
        "Llyfr Llandaf, y Liber Landavensis, yw llyfr mawr eglwys Teilo, yn llawn hen siarteri a rhoddion tir a’u terfynau wedi’u hysgrifennu yn Gymraeg. Yn y 1650au roedd yn Lloegr, yn llyfrgell yr ysgolhaig John Selden.[[cite:ml-camreg-llandaf]]",
        "-> book-llandaf.html | Llyfr Llandaf",
        "Hiraethai Robert Vaughan am ei gopïo, a throdd at Lloyd. Mewn llythyr dyddiedig ‘Fa. 3, 1654’ gofynnodd iddo gyflwyno llythyr i Mr Vaughan o’r Trawscoed a gwneud ei orau glas i gael benthyg Llyfr Llandaf, gan nad oedd, er pan aethpwyd ag ef i Loegr ers talwm, gopi ohono yn unman yng Nghymru y gwyddai ef amdano.[[cite:ml-camreg-llandaf]] Os na ellid ei fenthyg, roedd Lloyd i gyfrif ei ddail a chael ‘some honest man, well skilled in reading of manuscripts, that hath a fine and legible hand’ i’w gopïo.[[cite:ml-camreg-llandaf]]",
        "Byddai’n well o lawer gan Vaughan gopïo’r llyfr â’i law ei hun. Rhybuddiodd Lloyd y byddai copïwr anghyfarwydd â darllen hen lawysgrif yn baglu dros hen enwau darfodedig dynion, lleoedd, ffiniau a therfynau tiroedd, a’r rheini gan amlaf wedi’u hysgrifennu ynddo yn yr iaith Frythoneg. I gael help i ddod o hyd i gopïwr a chytuno ar bris, gallai Lloyd droi at gefnder Vaughan, Peter Morris, yn llety’r Serjeant Littleton yn Serjeants’ Inn.[[cite:ml-camreg-llandaf]]",
        "Rhoddodd yr un llythyr ail orchwyl i Lloyd. Roedd Vaughan wedi ysgrifennu at Archesgob Armagh i ofyn ble y gellid cael traethawd gan Ferddin Caledonius, a ddyfynnwyd gan John Leland yn ei amddiffyniad o Arthur. Roedd Lloyd i holi Mr John Vaughan, Aelod Seneddol a fu’n dilyn y mater, beth a ddysgasai, ac i fenthyg y traethawd i’w gopïo, a byddai Vaughan yn talu’n ôl beth bynnag a gostiai, gyda diolch.[[cite:ml-camreg-llandaf]]",
        "-> person-myrddin.html | Myrddin",
        "Mae’r Bywgraffiadur yn cofnodi mai i Lloyd yr ymddiriedwyd y trafodaethau am y benthyg gan John Vaughan o’r Trawscoed yn 1655.[[cite:ml-dwb]] Aeth y trafod ymlaen am flynyddoedd. ‘It is the love of my countrey, and our ancestors, that drives me thus’, ysgrifennodd Robert Vaughan at y Trawscoed ym Mai 1658.[[cite:ml-camreg-llandaf]]",
        "O’r diwedd sicrhaodd John Vaughan y llyfr, a oedd erbyn hynny’n eiddo i’r llyfrgell gyhoeddus yn Rhydychen, lle’r aeth holl lyfrgell Selden. Copïodd Robert Vaughan ef air am air, yn yr un llythrennau â’r gwreiddiol, ar femrwn, yn 1660.[[cite:ml-camreg-llandaf]]",
        "## Rhoddion i Hengwrt",
        "Roedd Lloyd yn gasglwr ei hun, ac aeth llawer o’r hyn a gasglodd i Hengwrt. Mae’r Cambrian Register yn cofnodi mai rhodd gan Meredith Lloyd i Robert Vaughan oedd y llawysgrifau a fu’n eiddo i Thomas Wiliems o Drefriw.[[cite:ml-camreg-cat,ml-dwb]]",
        "Treuliodd Thomas Wiliems, offeiriad, copïwr a meddyg, hanner can mlynedd yn casglu geiriadur Lladin–Cymraeg mawr, y Thesaurus Linguae Latinae et Cambrobrytannicae, yn llawn geiriau o’r hen lawysgrifau Cymraeg a ddarllenasai.[[cite:wd-dwb-wiliems]] Drwy rodd Lloyd ymunodd ei lawysgrifau â’r llyfrgell Gymraeg wychaf a gasglwyd erioed gan un person.[[cite:ml-camreg-cat,d3b-vaughan-dwb]]",
        "-> town-trefriw.html | Trefriw",
        "Roedd Lloyd hefyd yn berchen ar Fuchedd Ladin Sant Cadog, y Vita Sancti Cadoci, sef Peniarth MS 385 heddiw. Fe’i benthyciodd i Vaughan, a wnaeth ei gopi ei hun, Peniarth MS 275 heddiw, ac arhosodd y llawysgrif yn Hengwrt.[[cite:ml-dwb]]",
        "-> person-cadog.html | Sant Cadog",
        "## Cefnder yn Llansilin",
        "Helpodd Lloyd gasglwr mawr arall hefyd. Cafodd William Maurice o Gefn-y-braich, yn Llansilin, a gymerodd Robert Vaughan yn athro iddo, lawysgrif o’r cyfreithiau gan ei gefnder Meredith Lloyd o Fryn Elen. Aeth Maurice ymlaen i wneud astudiaeth arloesol o gyfreithiau Hywel, ei Ddeddfgrawn, yn 1660–3.[[cite:f12c-dwb-maurice]]",
        "Bu farw Robert Vaughan yn 1667.[[cite:d3b-vaughan-dwb]] Ddeng mlynedd wedyn, yn 1677, ysgrifennodd Lloyd at ei berthynas William Maurice am gynnwys llyfrgell Hengwrt ac awgrymu ei gwerthu i William Williams. Cedwir y llythyr ym mhapurau Wynnstay yn Llyfrgell Genedlaethol Cymru.[[cite:ml-dwb]]",
        "Gŵr o Fôn oedd William Williams, cyfreithiwr o Gray’s Inn ac Aelod Seneddol Caer, a ddaeth yn Llefarydd Tŷ’r Cyffredin yn 1680 ac eto yn 1681. Ei ŵyr oedd y Syr Watkin Williams Wynn cyntaf.[[cite:ml-dwb-williams]] Pryder Lloyd yn ei lythyr oedd dyfodol y llyfrgell fwyaf o lawysgrifau Cymraeg.[[cite:ml-dwb]]",
        "## Yn Dal Wrth ei Waith",
        "Roedd Lloyd yn dal wrth ei waith yn 1691, dros saith deg mlynedd wedi ei eni.[[cite:ml-ellis]] Erbyn hynny roedd wedi gwasanaethu ysgolheictod Cymru am ryw ddeugain mlynedd, o’i lythyr at Thomas Vaughan yn 1652 hyd at flynyddoedd olaf y ganrif.[[cite:ml-brog,ml-ellis]]",
        "Cadwyd ei bapurau gan ei deulu. Rhoddodd un o’i ddisgynyddion, ‘a gentleman of Radnorshire’, fenthyg ei lythyrau a’i bapurau i’r gŵr a gatalogiodd lyfrgell Hengwrt i’r Cambrian Register, ac ysgrifennodd y catalogydd mai iddynt hwy yr oedd yn ddyledus am y rhan fwyaf o fanylion diddorol ei gatalog.[[cite:ml-camreg-cat,ml-dwb]]",
        "## Y Llyfrgell a Arhosodd yng Nghymru",
        "Arhosodd llyfrgell Hengwrt, y helpodd Lloyd i’w llenwi, yn un. Yn 1859 aeth i W. W. E. Wynne o Beniarth, ac ar ddechrau’r 1900au sicrhaodd Syr John Williams lawysgrifau Hengwrt–Peniarth i lyfrgell genedlaethol yn Aberystwyth, un o’r prif resymau dros sefydlu Llyfrgell Genedlaethol Cymru yno.[[cite:d3b-vaughan-dwb]] Mae Buchedd Cadog a fenthyciodd Lloyd i Vaughan, copi Vaughan ohoni, a’r llythyrau a rwymwyd gyda hi yno heddiw.[[cite:ml-dwb]]",
        "-> book-peniarth.html | Llawysgrifau Peniarth",
        "## Ei Gofio Eto",
        "Ym mis Rhagfyr 2026 cyhoeddodd Huw Ellis fywgraffiad llyfr cyfan o Meredith Lloyd, The Alchemist of Welsh Antiquity, llyfr 284 tudalen gan Heritage Hunter.[[cite:ml-ipn,ml-ellis]] Mae’n dwyn ynghyd edafedd bywyd Lloyd: dysg glasurol, llawysgrifau canoloesol, y Derwyddon, awen y beirdd a ffwrnais yr alcemydd.[[cite:ml-ellis]]",
        "Mae Meredith Lloyd yn perthyn i linach ysgolheigion Cymru a achubodd ac a ddarllenodd hen lyfrau Cymru: Thomas Wiliems o’i flaen, Robert Vaughan a William Maurice wrth ei ochr, Edward Lhuyd ar ei ôl. Cyfieithodd Daliesin, gwasanaethodd gyfreithiau Hywel Dda, ceisiodd Lyfr Llandaf i Gymru a rhoddodd rai o’i thrysorau i Hengwrt. Ac ym mhair Ceridwen, stori o’i gornel ei hun o Bowys, chwiliodd am gyfrinachau natur. Cedwir y llawysgrifau a roddodd ac a fenthyciodd, a’i lythyrau, yn Aberystwyth heddiw.[[cite:ml-dwb,ml-ellis,ml-camreg-cat]]",
        "-> person-edward-lhuyd.html | Edward Lhuyd",
    ],
)
