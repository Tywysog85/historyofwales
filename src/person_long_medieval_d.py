"""The fuller person pages of three Poets of the Princes and a bishop of Bangor, from the Dictionary of Welsh Biography
research of day 15 (25 December 2026, _research/day15/): Elidir Sais (fl. 1195–1246), poet of the princes; Llygad Gŵr
(fl. 1268), poet of the lords of Powys Fadog and of Llywelyn ap Gruffudd; Bleddyn Fardd (fl. 1268–1283), poet of the
princes, who mourned Llywelyn and his brothers; and Anian, bishop of Bangor from 1267 (last heard of in 1305). Same format
as src/person_long.py; their P(...) entries are in src/people2zm.py, their In Brief boxes in src/inbrief_dd15a.py and
their questions in src/faq_dd15a.py. Era "medieval" (the Age of Princes).

Sources (new keys d15a-*): David Myrddin Lloyd's Dictionary articles on Elidir Sais and Llygad Gŵr, Evan David Jones's on
Bleddyn Fardd and Sir John Edward Lloyd's on Anian, each with its Cymraeg article. Beside them, chips already checked by
earlier threads and kept in other files: the Myvyrian Archaiology and Anwyl (gg-myv, gg-anwyl; the poems quoted are those
given on the site's own text pages, src/welshtexts_u.py and src/welshtexts_v.py, with their English renderings), J. E.
Lloyd's History of Wales (gg-lloyd2, mrg-lloyd-1267, cp-lloyd-753), the Dictionary's articles on Gwalchmai, Rhodri ab
Owain, Dafydd ab Owain Gwynedd, Madog ap Gruffudd, Ednyfed Fychan, Llywelyn ap Gruffudd, Dafydd ap Gruffudd, Owain Goch,
Dafydd Benfras, Rhys ap Maredudd and Sir Gruffudd Llwyd, Thomas Stephens's Literature of the Kymry, Gerald's Itinerary,
the Brut on Bryn Derwin, Coflein on Irfon Bridge, Theophilus Jones on Aberedw and Builth, Cadw on the Treaty of
Aberconwy and on Bangor Cathedral, Samuel Lewis on Bangor and the National Library on the Hendregadredd Manuscript.
Left out (no source beside Wikipedia, or house rules): any birth year; Elidir's view of Llywelyn's death in 1240; the
Dictionary's guess that Elidir lived for a time in England; the losses among Anian's kinsmen in 1277; a death year for
Anian (the Dictionary gives "1306?"; the page gives the years he is recorded instead).
"""
from refs2 import LLOYD, DWB, GUIDE, NLW
from person_long_common import src

CITES, LONG = {}, {}

CITES["d15a-elid"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur", "ELIDIR SAIS, a poet of the end of the 12th century and the first half of the 13th",
    "David Myrddin Lloyd, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "David Myrddin Lloyd, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959",
    "Parent: Gwalchmai ap Meilyr. He composed elegies on Rhodri ab Owain Gwynedd (died 1195) and Ednyfed Fychan (died "
    "1246); he was not English, for Gwilym Ddu (Myvyrian Archaiology 277b) says he sprang ‘from the wise men of Anglesey in "
    "the bosom of the sea’ and ranks his work with that of other leading poets as a ‘correct canon’, a model of poetry; most "
    "of his poems are religious and are in Henry Lewis’s Hen Gerddi Crefyddol (1931); he mourns Rhodri bitterly and laments "
    "that no one is left to ‘curb aggressors’; Dafydd ab Owain Gwynedd’s retreat to England before his nephew Llywelyn he "
    "counts a wrong second only to the capture of the Holy Sepulchre by Saladin (Myvyrian 243a); he had to plead for "
    "Llywelyn’s favour; local boundaries were not to be violated (‘Think what you are doing when you violate a border’); he "
    "gave of his best to his religious poetry: ‘I shall be a poet to God while I remain a man’; he speaks of ‘learned books’ "
    "not to be doubted, and some of his ideas show knowledge of the religious writings of his day; his elegy on Ednyfed "
    "Fychan bears out the tradition (J. E. Lloyd, History of Wales, 684) that the statesman had a military career; a son of "
    "the Lord Rhys was called Hywel Sais because he had lived for years in England; the Record of Caernarvon, 48, names "
    "Meilyr, Dafydd and Elidir as three sons of Gwalchmai, which explains Gwilym Ddu’s ‘wise men of Anglesey’. Sources: the "
    "Myvyrian (Denbigh 1870), 240b–5b; The Poetry in the Red Book of Hergest (1911), 1143–6; Hen Gerddi Crefyddol (1931).",
    "Rhiant: Gwalchmai ap Meilyr. Canodd farwnadau i Rodri ab Owain Gwynedd (bu farw 1195) ac i Ednyfed Fychan; nid Sais "
    "mohono, oblegid dywed Gwilym Ddu (Myvyrian Archaiology 277B) ei fod yn ‘ŵr o ddoethion Môn, mynwes eigion’, a rhydd ei "
    "waith gyda chynnyrch prifeirdd eraill yn ‘iawn ganon’, yn safon i feirdd; canu crefyddol yw’r rhan fwyaf o’i gynnyrch, "
    "yng nghasgliad Henry Lewis; cwyna farwolaeth Rhodri yn dost, gan ddweud nad oes neb ar ôl i ‘ystwng treiswyr’; ystyria "
    "gilio Dafydd ab Owain Gwynedd i Loegr rhag ei nai yn drais ail yn unig i gipio bedd Crist gan Syladin (Myvyrian 243A); "
    "bu’n rhaid iddo ganu dadolwch i Lywelyn; nid oedd ffiniau i’w treisio (‘Ystyrych pan dreisych dros ffin’); rhoes ei "
    "orau i’w ganu crefyddol: ‘Bardd fyddaf i Dduw hyd tra fwyf ddyn’; sonia am lyfrau llên na ddylid eu hamau, ac mae rhai "
    "o’i syniadau’n dangos gwybodaeth o lenyddiaeth grefyddol ei oes; ategir yn ei farwnad i Ednyfed Fychan y traddodiad i’r "
    "gwleidydd gael gyrfa filwrol; galwyd un o feibion Rhys ap Gruffudd yn ‘Sais’ am iddo dreulio blynyddoedd yn Lloegr; "
    "enwa Rec. Caern., 48, dri mab i Walchmai, Meilir, Dafydd ac Elidir.",
    url="https://biography.wales/article/s-ELID-SAI-1200", lang=None)
CITES["d15a-elid"]["url_cy"] = "https://bywgraffiadur.cymru/article/c-ELID-SAI-1200"

CITES["d15a-llyg"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur", "LLYGAD GWR (fl. - 1268 -), eulogist",
    "David Myrddin Lloyd, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "David Myrddin Lloyd, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959",
    "Gwilym Ddu associates him with ‘Twr Edeirnion’, that is Hendwr, Llandrillo, Meirionnydd; his poems fall into two "
    "groups: (a) in praise of minor princes of northern Powys, Gruffudd (died 1269) and Hywel (died about 1268), sons of "
    "Madog ap Gruffudd Maelor, and Llywelyn, son of Gruffudd ap Madog, usually loyal to Llywelyn ap Gruffydd and praised "
    "for their staunch defence of the border; (b) the five awdlau to Llywelyn ap Gruffydd himself, the most forthright "
    "expression in Welsh poetry of the great upsurge of the Welsh spirit that came with that prince’s success at the height "
    "of his power; Wales is one, Llywelyn is supreme from Pulford to Kidwelly, ‘the English attempt not to seize an inch of "
    "his land’, he is leader of Gwynedd, Powys and the South; the like had not been seen since the days of the "
    "‘Flamebearer’ and the battle of Arfderydd; he is like Arthur and ‘the true king of Wales’; his quarrel is with a "
    "‘foreign nation of alien speech’; the word Cymro occurs several times, used with great pride; the poet even urges the "
    "new Arthur to annex Cornwall; the most ‘nationalist’ poetry in Welsh before Glyndŵr. Sources: NLW MS 6680B, "
    "Llawysgrif Hendregadredd 25–6, 85–7; the Myvyrian (1870), 237–40, 255–6, 277; the Red Book of Hergest (1911), "
    "1383–4; J. Lloyd-Jones, The Court Poets of the Welsh Princes; further reading, Rhian M. Andrews (ed.), Gwaith Bleddyn "
    "Fardd a beirdd eraill ail hanner y drydedd ganrif ar ddeg (Cardiff 1996).",
    "Mae Gwilym Ddu yn ei gysylltu â’r Tŵr, Edeirnion, sef Hendwr, Llandrillo; syrth ei waith i ddau ddosbarth: (a) canu i "
    "dri o fân dywysogion gogledd Powys, Gruffudd (bu farw 1269) a Hywel (bu farw tua 1268), feibion Madog ap Gruffudd "
    "Maelor, a Llywelyn fab Gruffudd ap Madog, a fu gan amlaf yn ffyddlon i’r Llyw Olaf ac a folir am ‘gadw terfyn heb "
    "wathrudd’; (b) y pum awdl i Lywelyn ap Gruffudd, prif fynegiant barddoniaeth Gymraeg o benllanw’r ysbryd Cymreig "
    "gorfoleddus a gydredai â llwyddiant y tywysog; i’r bardd mae Cymru’n un, Llywelyn yn ben o Hwlffordd i Gydweli, ‘ni "
    "chais Sais droedfedd o’i fro’, llyw Gwynedd, Powys a’r Deau; ni bu dim tebyg er dyddiau ‘Fflamddwyn’ a ‘Gwaith "
    "Arfderydd’; mae ‘mal Arthur’ ac yn ‘wir Frenin Cymru’; yn erbyn ‘estron genedl anghyfiaith’ mae ei gweryl; daw’r gair "
    "‘Cymro’ i’r canu droeon, yn afieithus; mae’r bardd yn annog yr Arthur newydd i feddiannu Cernyw; y canu mwyaf "
    "‘cenedlaethol’ yn Gymraeg cyn amser Glyndŵr. Ffynonellau: Llawysgrif Hendregadredd 25–6, 85–7; y Myvyrian (1870).",
    url="https://biography.wales/article/s-LLYG-GWR-1268", lang=None)
CITES["d15a-llyg"]["url_cy"] = "https://bywgraffiadur.cymru/article/c-LLYG-GWR-1268"

CITES["d15a-bled"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur", "BLEDDYN FARDD (fl. 1268-1283), one of the bards of the independent Welsh princes",
    "Evan David Jones, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Evan David Jones, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959",
    "Thirteen of his odes are preserved in NLW MS 6680B, the Hendregadredd Manuscript; he sang chiefly to the sons of "
    "Gruffydd ap Llywelyn ap Iorwerth and to the lords of Gwynedd, with one ode to Rhys ap Maredudd ap Rhys of South Wales; "
    "his whole work is eulogies and elegies, except his ‘Marwysgafn’ or last confession; the earliest ode that can be "
    "dated is his elegy on Goronwy ab Ednyfed (died 1268), the latest his ode to the three sons of Gruffydd ap Llywelyn, "
    "after the execution of Prince Dafydd in 1283; the Bleddyn Fardd whose elegy Cynddelw Brydydd Mawr composed was a "
    "different man. Sources: Llawysgrif Hendregadredd; J. E. Lloyd, A History of Wales (1911); J. Lloyd-Jones, Geirfa "
    "Barddoniaeth Gynnar Gymraeg (1931); further "
    "reading, Rhian M. Andrews (ed.), Gwaith Bleddyn Fardd a beirdd eraill ail hanner y drydedd ganrif ar ddeg (1996).",
    "Cadwyd 13 o’i awdlau yn Llawysgrif Hendregadredd (LlGC 6680B); canai yn arbennig i feibion Gruffudd ap Llywelyn ab "
    "Iorwerth ac i uchelwyr Gwynedd, ond mae ganddo un awdl i Rys ap Maredudd ap Rhys o Ddeheubarth; canu i wŷr yw’r cwbl "
    "o’i waith ac eithrio’r farwysgafn; yr awdl gyntaf y gellir ei dyddio yw ei farwnad i Oronwy ab Ednyfed (bu farw "
    "1268), a’r olaf ei awdl i dri mab Gruffudd ap Llywelyn wedi dienyddio’r Tywysog Dafydd yn 1283; gŵr arall oedd y "
    "Bleddyn Fardd y canodd Cynddelw Brydydd Mawr ei farwnad.",
    url="https://biography.wales/article/s-BLED-FAR-1268", lang=None)
CITES["d15a-bled"]["url_cy"] = "https://bywgraffiadur.cymru/article/c-BLED-FAR-1268"

CITES["d15a-anian"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur", "ANIAN (died 1306?), bishop of Bangor",
    "Sir John Edward Lloyd, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Syr John Edward Lloyd, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959",
    "Succeeded Richard (died 1267); the chapter had leave to elect on 8 November 1267, on 12 December the Crown assented to "
    "the choice of Master Anian, archdeacon of Anglesey, and he was consecrated at Canterbury before the end of the year; "
    "after the peace of Montgomery Llywelyn ap Gruffydd was the dominant figure in Welsh affairs and for a few years Anian "
    "acted in close accord with him: arbitrator for the prince under the agreement with the earl of Gloucester in Cantref "
    "Selyf on 27 September 1268; with the bishop of St Asaph he negotiated a settlement between Llywelyn and his brother "
    "David at Berriew in 1269; concerned in the compact of April 1272 between the prince and his brother Rhodri; with the "
    "prince and of his counsel in September 1273; a Welshman and Llywelyn’s confessor, he was not prepared to defy the royal "
    "power, and soon after 21 March 1277 he went to England and found refuge in the abbey of St Albans; his income cut off, "
    "he was in financial straits; in July 1280 Archbishop Peckham expressed pleasure at the healing of old sores; in 1282 "
    "he went again to the king’s side and appears at Rhuddlan on 28 July; after Llywelyn’s death he came back to his "
    "diocese with the king and was active in the settlement of North Wales, receiving the return of writs and other legal "
    "rights in the lands of the bishopric, licence to make a will and a share of the tithes of royal dues in Englefield; "
    "there is no warrant for the story that he was given manors for baptising the infant Edward at Caernarfon; in July 1291 "
    "he held a synod of the clergy of the diocese in the church of Llanfair Garthbrannan, Old St Mary’s, a little north of "
    "the cathedral, as a note on a blank leaf of his Pontifical, now a treasured possession of the see, records; in 1298, "
    "an old man and far from robust, he complained of royal officials encroaching on his rights; he swore fealty at Conwy "
    "on 28 April 1301 to the new prince of Wales, and is last heard of in May 1305; his successor was consecrated on 26 March "
    "1307; in July 1280 the see acquired the property in Shoe Lane, London, on which Bangor House, the bishops’ London home "
    "until the early 17th century, was built. Sources: Haddan and Stubbs, Councils and Ecclesiastical Documents, i; Browne "
    "Willis, A Survey of the Cathedral Church of Bangor (1721).",
    "Olynydd Richard (bu farw 1267); cafodd y cabidwl ganiatâd i ethol ar 8 Tachwedd 1267, ar 12 Rhagfyr cadarnhaodd y "
    "brenin ddewis Anian, archddiacon Môn, a chysegrwyd ef yng Nghaergaint cyn diwedd y flwyddyn; wedi cymod Trefaldwyn bu "
    "Anian a Llywelyn ap Gruffudd mewn cytgord clos am rai blynyddoedd: cymrodeddwr dros y tywysog dan y cytundeb ag iarll "
    "Gloucester yng Nghantref Selyf, 27 Medi 1268; gydag esgob Llanelwy trefnodd ddealltwriaeth rhwng Llywelyn a Dafydd yn "
    "Aberriw yn 1269; rhan yn y cyfamod rhwng Llywelyn a Rhodri, Ebrill 1272; gyda’r tywysog ac yn ei gyngor, Medi 1273; "
    "Cymro a chyffeswr y tywysog, ond nid oedd yn barod i herio gallu’r brenin, ac yn fuan wedi 21 Mawrth 1277 aeth i Loegr "
    "a chael noddfa yn abaty S. Alban; ym mis Gorffennaf 1280 datganodd yr archesgob Peckham ei lawenydd am wella hen glwyf; "
    "yn 1282 aeth eto at y brenin, ac mae yn Rhuddlan ar 28 Gorffennaf; wedi marw Llywelyn daeth yn ôl i’w esgobaeth gyda’r "
    "brenin a bu’n ddygn yn ailsefydlu’r Gogledd; derbyniodd hawliau cyfreithiol, caniatâd i wneud ei ewyllys a chyfran o "
    "ddegwm taliadau’r brenin yn Nhegeingl; nid oes dim yn tystio iddo gael maenorau am fedyddio plentyn Edward I yng "
    "Nghaernarfon; ym mis Gorffennaf 1291 cynhaliodd synod yn eglwys Llanfair Garthbrannan, hen eglwys y Santes Fair, fel y "
    "dywed dalen wag yn ei ‘Pontifical’; yn 1298, yn hen a heb fod yn gryf, achwynodd am swyddogion y brenin; talodd "
    "wrogaeth yng Nghonwy, 28 Ebrill 1301, i Dywysog Cymru newydd; ni chlywir sôn amdano wedi mis Mai 1305; cysegrwyd ei "
    "olynydd 26 Mawrth 1307; ym mis Gorffennaf 1280 prynwyd tir yn Shoe Lane, Llundain, lle codwyd Bangor House.",
    url="https://biography.wales/article/s-ANIA-N00-1306", lang=None)
CITES["d15a-anian"]["url_cy"] = "https://bywgraffiadur.cymru/article/c-ANIA-N00-1306"


# ---------------------------------------------------------------- Elidir Sais
_ELI = [
    ("Elidir Sais was one of the Poets of the Princes. He sang from the end of the twelfth century into the first half of the thirteenth, and his elegies run from Rhodri ab Owain Gwynedd, who died in 1195, to Ednyfed Fychan, who died in 1246. Most of his poems are songs to God.[[cite:d15a-elid]]",
     "Roedd Elidir Sais yn un o Feirdd y Tywysogion. Canai o ddiwedd y ddeuddegfed ganrif hyd hanner cyntaf y drydedd ar ddeg, ac mae ei farwnadau’n rhedeg o Rodri ab Owain Gwynedd, a fu farw yn 1195, hyd Ednyfed Fychan, a fu farw yn 1246. Caneuon i Dduw yw’r rhan fwyaf o’i gerddi.[[cite:d15a-elid]]"),
    ("|| Name | Elidir Sais[[cite:d15a-elid]]", "|| Enw | Elidir Sais[[cite:d15a-elid]]"),
    ("|| Father | Gwalchmai ap Meilyr, court poet[[cite:d15a-elid,g2a-dwb-gwalchmai]]", "|| Tad | Gwalchmai ap Meilyr, bardd llys[[cite:d15a-elid,g2a-dwb-gwalchmai]]"),
    ("|| Home | Anglesey[[cite:d15a-elid]]", "|| Cartref | Môn[[cite:d15a-elid]]"),
    ("|| Flourished | 1195 to 1246[[cite:d15a-elid]]", "|| Yn ei flodau | 1195 hyd 1246[[cite:d15a-elid]]"),
    ("|| Elegies | Rhodri ab Owain Gwynedd, Ednyfed Fychan[[cite:d15a-elid]]", "|| Marwnadau | Rhodri ab Owain Gwynedd, Ednyfed Fychan[[cite:d15a-elid]]"),
    ("|| Poems | Mostly religious, with a plea to Llywelyn ab Iorwerth[[cite:d15a-elid]]", "|| Cerddi | Crefyddol gan mwyaf, gyda dadolwch i Lywelyn ab Iorwerth[[cite:d15a-elid]]"),
    ("## A Son of Gwalchmai", "## Mab i Walchmai"),
    ("Elidir came of the family of poets of Anglesey. The Dictionary of Welsh Biography gives his father as Gwalchmai ap Meilyr, and the Record of Caernarvon names Meilyr, Dafydd and Elidir as three of Gwalchmai’s sons.[[cite:d15a-elid]] Gwalchmai sang to Owain Gwynedd and his sons, and his own father, Meilyr Brydydd, had been chief poet to Gruffudd ap Cynan. Gwalchmai’s sons were Goronwy, Elidir Sais, Dafydd, Meilir and Einion.[[cite:g2a-dwb-gwalchmai]]",
     "Deuai Elidir o deulu beirdd Môn. Mae’r Bywgraffiadur yn rhoi Gwalchmai ap Meilyr yn dad iddo, ac mae Cofnod Caernarfon yn enwi Meilir, Dafydd ac Elidir yn dri o feibion Gwalchmai.[[cite:d15a-elid]] Canai Gwalchmai i Owain Gwynedd a’i feibion, a bu ei dad yntau, Meilyr Brydydd, yn bencerdd i Ruffudd ap Cynan. Meibion Gwalchmai oedd Goronwy, Elidir Sais, Dafydd, Meilir ac Einion.[[cite:g2a-dwb-gwalchmai]]"),
    ("His byname Sais means Englishman, but he was no Englishman. The poet Gwilym Ddu says that Elidir sprang ‘from the wise men of Anglesey in the bosom of the sea’.[[cite:d15a-elid]] The name Sais was given to Welshmen who had lived in England or spoke English. A son of the Lord Rhys, Hywel Sais, who died in 1204, carried it because he had spent years in England.[[cite:d15a-elid,gg-myv,gg-anwyl]]",
     "Ystyr ei lysenw yw gŵr o Loegr, ond nid Sais mohono. Dywed y bardd Gwilym Ddu fod Elidir yn ‘ŵr o ddoethion Môn, mynwes eigion’.[[cite:d15a-elid]] Rhoddid yr enw Sais i Gymry a fu’n byw yn Lloegr neu a siaradai Saesneg. Roedd mab i’r Arglwydd Rhys, Hywel Sais, a fu farw yn 1204, yn ei ddwyn am iddo dreulio blynyddoedd yn Lloegr.[[cite:d15a-elid,gg-myv,gg-anwyl]]"),
    ("-> person-gwalchmai-ap-meilyr.html | Gwalchmai ap Meilyr, his father", "-> person-gwalchmai-ap-meilyr.html | Gwalchmai ap Meilyr, ei dad"),
    ("-> person-einion-ap-gwalchmai.html | Einion ap Gwalchmai, his brother", "-> person-einion-ap-gwalchmai.html | Einion ap Gwalchmai, ei frawd"),
    ("## The Elegy for Rhodri", "## Y Farwnad i Rodri"),
    ("Rhodri ab Owain was a son of Owain Gwynedd by Christina. His share of his father’s lands lay in Anglesey and Arfon, and he died in 1195.[[cite:d13a-rhod]] Elidir mourned him bitterly, and lamented that no one was left to ‘curb aggressors’.[[cite:d15a-elid]]",
     "Roedd Rhodri ab Owain yn fab i Owain Gwynedd o Christina. Ym Môn ac Arfon yr oedd ei gyfran o diroedd ei dad, a bu farw yn 1195.[[cite:d13a-rhod]] Galarodd Elidir amdano’n dost, gan gwyno nad oedd neb ar ôl i ‘ystwng treiswyr’.[[cite:d15a-elid]]"),
    ("The elegy starts in heaven. After a first line to Mary, the poet turns to God, the pillar of heaven, and remembers the five loaves and the fishes, ‘Y pum torth ar pysg’. Then the grief: ‘Hir ydd wyf oddnwyf yn alaeth’, long have I been without joy, in mourning, and ‘Gwae brydain’, woe to Britain. Rhodri gave horses and harness for riding, ‘Rhoddi seirch a meirch marchogaeth’, and the poet asks, ‘Och Dduw a ddaw ef etwaeth’, O God, will he come again?[[cite:gg-myv]]",
     "Mae’r farwnad yn dechrau yn y nef. Ar ôl llinell gyntaf i Fair, mae’r bardd yn troi at Dduw, colofn nef, ac yn cofio’r pum torth a’r pysgod, ‘Y pum torth ar pysg’. Yna’r galar: ‘Hir ydd wyf oddnwyf yn alaeth’, a ‘Gwae brydain’. Roedd Rhodri’n ‘Rhoddi seirch a meirch marchogaeth’, ac mae’r bardd yn gofyn, ‘Och Dduw a ddaw ef etwaeth’.[[cite:gg-myv]]"),
    ("-> text-elidir-rhodri-ab-owain.html | Elidir Sais’s elegy for Rhodri ab Owain", "-> text-elidir-rhodri-ab-owain.html | Marwnad Rhodri ab Owain gan Elidir Sais"),
    ("-> person-rhodri-ab-owain-gwynedd.html | Rhodri ab Owain Gwynedd", "-> person-rhodri-ab-owain-gwynedd.html | Rhodri ab Owain Gwynedd"),
    ("## Loyal to Dafydd ab Owain", "## Yn Ffyddlon i Ddafydd ab Owain"),
    ("Elidir stood by the sons of Owain Gwynedd. Dafydd ab Owain Gwynedd, Rhodri’s brother, lost Gwynedd to his nephew Llywelyn ab Iorwerth, who defeated him at Aberconwy in 1194, and withdrew to his manors in England, where he died in or about May 1203.[[cite:d14a-dafy]] Elidir counted Dafydd’s going a wrong second only to the capture of the Holy Sepulchre by Saladin.[[cite:d15a-elid]]",
     "Safodd Elidir gyda meibion Owain Gwynedd. Collodd Dafydd ab Owain Gwynedd, brawd Rhodri, Wynedd i’w nai Llywelyn ab Iorwerth, a’i trechodd yn Aberconwy yn 1194, ac aeth i’w faenorau yn Lloegr, lle bu farw tua mis Mai 1203.[[cite:d14a-dafy]] Cyfrifai Elidir fynd Dafydd yn drais ail yn unig i gipio bedd Crist gan Syladin.[[cite:d15a-elid]]"),
    ("He held to the old bounds of the lordships of Wales, and one of his lines warns a ruler: ‘Think what you are doing when you violate a border.’[[cite:d15a-elid]]",
     "Glynai wrth hen ffiniau arglwyddiaethau Cymru, ac mae un o’i linellau’n rhybuddio rheolwr: ‘Ystyrych pan dreisych dros ffin.’[[cite:d15a-elid]]"),
    ("-> person-dafydd-ab-owain-gwynedd.html | Dafydd ab Owain Gwynedd", "-> person-dafydd-ab-owain-gwynedd.html | Dafydd ab Owain Gwynedd"),
    ("## A Plea to Llywelyn the Great", "## Dadolwch i Lywelyn Fawr"),
    ("Llywelyn ab Iorwerth went on to rule all Gwynedd, and Elidir had to plead for his favour.[[cite:d15a-elid]] His plea is a dadolwch, a poem of reconciliation, the song a poet made to win back a lord whose favour he had lost.[[cite:gg-myv,gg-anwyl]]",
     "Aeth Llywelyn ab Iorwerth ymlaen i reoli Gwynedd gyfan, a bu’n rhaid i Elidir ganu i ennill ei ffafr.[[cite:d15a-elid]] Dadolwch yw ei gerdd, y gân a luniai bardd i ennill yn ôl arglwydd a gollasai ei ffafr.[[cite:gg-myv,gg-anwyl]]"),
    ("It opens with the way of the world: a lord drinks bright wine from the horn, ‘Gnawd yr yfawdd glyw gloyw win o fual’, and cuckoos sing in May, ‘Gnawd cathleu cogeu cyntefin’. But the poet has only longing, ‘Hiraeth’. He looks to the songs of Taliesin and to what Myrddin foretold, and gives the prince counsel: be fair to the weak, be bold in battle, ‘Dilein Loegr’, drive out England. Llywelyn’s anger, he says, weighed on him more than any loss of wealth, and the poem ends with the prince as the brave lord of the great line of Merfyn, ‘cenedl fawr Merfyn’.[[cite:gg-myv]]",
     "Mae’n agor â threfn y byd: ‘Gnawd yr yfawdd glyw gloyw win o fual’, a ‘Gnawd cathleu cogeu cyntefin’. Ond dim ond ‘Hiraeth’ sydd gan y bardd. Mae’n edrych at ‘cerddau Taliessin’ ac at yr hyn a ddywedodd Myrddin, ac yn rhoi cyngor i’r tywysog: bydd deg wrth y gwan, bydd ddewr yn y frwydr, ‘Dilein Loegr’. Pwysodd llid Llywelyn arno, medd ef, yn drymach na cholli cyfoeth, ac mae’r gerdd yn gorffen â’r tywysog yn arglwydd dewr ‘cenedl fawr Merfyn’.[[cite:gg-myv]]"),
    ("In his godly awdl ‘Brenhin gogonhet’ he looks back on his own life: ‘Gueleis Lyuelyn luoed eil Mervyn’, I saw Llywelyn of the hosts, a second Merfyn, and the chiefs of Gwynedd and the south, pillars of battle, with war horses, wine and feasting every day.[[cite:gg-myv]]",
     "Yn ei awdl dduwiol ‘Brenhin gogonhet’ mae’n edrych yn ôl ar ei fywyd ei hun: ‘Gueleis Lyuelyn luoed eil Mervyn’, a ‘Gueleis bennaetheu guyned a deheu / Colofynnan cadeu’, gyda meirch rhyfel, gwin a gwledd bob dydd.[[cite:gg-myv]]"),
    ("-> text-elidir-dadolwch-llywelyn.html | Elidir Sais’s plea to Llywelyn the Great", "-> text-elidir-dadolwch-llywelyn.html | Dadolwch Elidir Sais i Lywelyn ab Iorwerth"),
    ("-> text-elidir-awdl-dduwiol.html | Elidir Sais’s godly awdl: I saw Llywelyn", "-> text-elidir-awdl-dduwiol.html | Awdyl dduwiol Elidir Sais"),
    ("-> person-llywelyn-fawr.html | Llywelyn Fawr", "-> person-llywelyn-fawr.html | Llywelyn Fawr"),
    ("## The Englynion for Ednyfed Fychan", "## Englynion Ednyfed Fychan"),
    ("Ednyfed Fychan was seneschal of Gwynedd from about 1215 until his death in 1246, and from his son Goronwy came the Tudors of Penmynydd.[[cite:g50-dwb-ednyfed]] Elidir’s elegy for him bears out the tradition that the great statesman had a career as a soldier too.[[cite:d15a-elid]]",
     "Roedd Ednyfed Fychan yn ddistain Gwynedd o tua 1215 hyd ei farw yn 1246, ac o’i fab Goronwy y daeth Tuduriaid Penmynydd.[[cite:g50-dwb-ednyfed]] Mae marwnad Elidir iddo’n ategu’r traddodiad i’r gwleidydd mawr gael gyrfa filwrol hefyd.[[cite:d15a-elid]]"),
    ("The englynion begin at the graveside, ‘Uwch ben bedd newydd Ednyfed y bum’: the poet is above Ednyfed’s new grave, and his tears run down to his lap, ‘Ym bu deigr hyd arffed’. Ednyfed was the dread of England, and beside him the poet mourns Tegwared ab Iarddur, whose blows were like those of Cai and Bedwyr, ‘Arfod Cai a Bedwyr’, Arthur’s men. Now the two lie close as honeysuckle round a branch, ‘Fal gwyddfid cylch gwrysgen’.[[cite:gg-myv]]",
     "Mae’r englynion yn dechrau wrth y bedd: ‘Uwch ben bedd newydd Ednyfed y bum / Ym bu deigr hyd arffed’. Roedd Ednyfed yn ‘Cymraw Lloegr’, ac wrth ei ochr mae’r bardd yn galaru am Degwared ab Iarddur, yr oedd ei ergydion fel ‘Arfod Cai a Bedwyr’, gwŷr Arthur. Yn awr mae’r ddau’n gorwedd ‘Fal gwyddfid cylch gwrysgen’.[[cite:gg-myv]]"),
    ("-> text-elidir-ednyfed-fychan.html | Elidir Sais’s englynion for Ednyfed Fychan and Tegwared", "-> text-elidir-ednyfed-fychan.html | Englynion marwnad Ednyfed Fychan a Thegwared ab Iarddur"),
    ("-> person-ednyfed-fychan.html | Ednyfed Fychan", "-> person-ednyfed-fychan.html | Ednyfed Fychan"),
    ("## A Poet to God", "## Bardd i Dduw"),
    ("Elidir gave of his best to his religious poetry, and most of his poems are songs to God, gathered in Henry Lewis’s Hen Gerddi Crefyddol of 1931. He speaks of ‘learned books’ that are not to be doubted, and some of his ideas show that he knew the religious writings of his day. One line sums up his calling: ‘I shall be a poet to God while I remain a man.’[[cite:d15a-elid]]",
     "Rhoes Elidir ei orau i’w ganu crefyddol, a chaneuon i Dduw yw’r rhan fwyaf o’i gerddi, a gasglwyd yn Hen Gerddi Crefyddol Henry Lewis yn 1931. Sonia am lyfrau llên na ddylid eu hamau, ac mae rhai o’i syniadau’n dangos iddo adnabod llenyddiaeth grefyddol ei oes. Mae un llinell yn crynhoi ei alwedigaeth: ‘Bardd fyddaf i Dduw hyd tra fwyf ddyn.’[[cite:d15a-elid]]"),
    ("That line comes in his awdl ‘Dir fydd ym brofi’. It sees Christ coming on the Day of Judgement, ‘Crist a ddaw yn war yn wrawl dyddbrawd’, and sets the poet’s word bright after Myrddin’s, ‘Llathraid fy marddair wedi merddin’.[[cite:gg-myv]] The same poem grieves for the tomb of Christ, ‘Am fedd Crist creawdr’, and for Jerusalem taken by Saladin, ‘Trais Ierusalem gan sy ladin’.[[cite:gg-myv]] Gerald of Wales opens his Journey through Wales in 1188, in the very year, as he puts it, that Saladin won the kingdom of Jerusalem, and Thomas Stephens read Elidir’s lines as a sign of how deep the cause of the crusade had sunk into the mind of Wales.[[cite:g2a-itin-hay,pt1223u-stephens-327]]",
     "Daw’r llinell honno yn ei awdl ‘Dir fydd ym brofi’. Mae’n gweld Crist yn dod ar Ddydd y Farn, ‘Crist a ddaw yn war yn wrawl dyddbrawd’, ac yn gosod gair y bardd yn llachar wedi gair Myrddin, ‘Llathraid fy marddair wedi merddin’.[[cite:gg-myv]] Mae’r un gerdd yn galaru am fedd Crist, ‘Am fedd Crist creawdr’, ac am Gaersalem a gipiwyd gan Saladin, ‘Trais Ierusalem gan sy ladin’.[[cite:gg-myv]] Mae Gerallt Gymro yn agor ei Daith drwy Gymru yn 1188, yr union flwyddyn, yn ei eiriau ef, yr enillodd Saladin deyrnas Caersalem, a gwelodd Thomas Stephens yn llinellau Elidir arwydd o ba mor ddwfn yr aethai achos y groesgad i feddwl Cymru.[[cite:g2a-itin-hay,pt1223u-stephens-327]]"),
    ("Another awdl, ‘Rhaid yw ymddillwng’, walks through Holy Week day by day: on Wednesday Judas planned the betrayal, on Friday there was blood and the cross, and on Sunday, at the hour the sun rises, Christ rose from his grave, ‘Cyfodes oi weryd’. In ‘Mawr o wr’ line after line begins ‘Ef’, He: He made the earth, the great sun, the moon, and the ebb and the flood, ‘Ef gwnaeth trai a llanw’.[[cite:gg-myv]]",
     "Mae awdl arall, ‘Rhaid yw ymddillwng’, yn cerdded drwy’r Wythnos Fawr ddydd wrth ddydd: ddydd Mercher cynlluniodd Jwdas y brad, ddydd Gwener bu gwaed a’r groes, a ddydd Sul, yr awr y cyfyd yr haul, cododd Crist o’i fedd, ‘Cyfodes oi weryd’. Yn ‘Mawr o wr’ mae llinell ar ôl llinell yn dechrau ag ‘Ef’: ‘Ef wnaeth daear’, ‘Ef gwnaeth haul hwylfawr lewychu’, ‘Ef gwnaeth lloer’, ‘Ef gwnaeth trai a llanw’.[[cite:gg-myv]]"),
    ("A short awdl of prayer, kept in the Red Book of Hergest, opens ‘Gogonaul Argluyd gogonaul’, glorious Lord, glorious, and every line of it ends on the same rhyme. The poet asks his King to defend him from the treachery of the frail world, remembers the Friday of the passion, and claims God’s protection, ‘Ardeluaf o'th nawd’, against the cold swamp of hell. It ends with a poor man who asks as he always does: ‘Erglyu die tlaud yn gnodaul erchi’, hear him.[[cite:gg-myv]]",
     "Mae awdl fer o weddi, a gedwir yn Llyfr Coch Hergest, yn agor ‘Gogonaul Argluyd gogonaul’, ac mae pob llinell ohoni’n gorffen ar yr un odl. Mae’r bardd yn gofyn i’w Frenin ei amddiffyn rhag brad y byd brau, yn cofio dydd Gwener y dioddefaint, ‘dyd gueneraul’, ac yn hawlio nawdd Duw, ‘Ardeluaf o'th nawd’, rhag oerwern uffern. Mae’n gorffen â thlotyn sy’n gofyn fel y gwna bob amser: ‘Erglyu die tlaud yn gnodaul erchi’.[[cite:gg-myv]]"),
    ("-> text-elidir-jerusalem.html | Elidir Sais to God: the Judgement and the fall of Jerusalem", "-> text-elidir-jerusalem.html | Awdl Elidir Sais i Dduw: ‘Dir fydd ym brofi’"),
    ("-> text-elidir-holy-week.html | Elidir Sais to God: the days of Holy Week", "-> text-elidir-holy-week.html | Awdl Elidir Sais i Dduw: ‘Rhaid yw ymddillwng’"),
    ("-> text-elidir-mawr-o-wr.html | Elidir Sais to God: the maker of sun and moon", "-> text-elidir-mawr-o-wr.html | Awdl Elidir Sais i Dduw: ‘Mawr o wr’"),
    ("-> text-elidir-gogonawl-arglwydd.html | Elidir Sais: glorious Lord", "-> text-elidir-gogonawl-arglwydd.html | Elidir Sais: ‘Gogonawl Arglwydd’"),
    ("## A Model for Poets", "## Safon i Feirdd"),
    ("Gwilym Ddu ranked Elidir’s work with that of the other leading poets as a ‘correct canon’, a model of poetry for those who came after.[[cite:d15a-elid]] His poems were printed in the Myvyrian Archaiology of Wales in 1870 and are kept in the Red Book of Hergest.[[cite:d15a-elid,gg-myv]] His elegy for Hywel ab Arthen, fourteen lines on one rhyme, ends with a wish to stand before the knees of God at the age of thirty, ‘Rhag deulin fy Arglwydd’.[[cite:gg-myv]]",
     "Rhoddodd Gwilym Ddu waith Elidir gyda gwaith y prifeirdd eraill yn ‘iawn ganon’, yn safon i’r beirdd a ddaeth ar eu hôl.[[cite:d15a-elid]] Argraffwyd ei gerddi yn y Myvyrian Archaiology of Wales yn 1870, ac fe’u cedwir yn Llyfr Coch Hergest.[[cite:d15a-elid,gg-myv]] Mae ei farwnad i Hywel ab Arthen, pedair llinell ar ddeg ar un odl, yn gorffen â dymuniad i sefyll gerbron gliniau Duw yn ddeg ar hugain oed, ‘Rhag deulin fy Arglwydd’.[[cite:gg-myv]]"),
    ("-> text-elidir-hywel-ab-arthen.html | Elidir Sais’s elegy for Hywel ab Arthen", "-> text-elidir-hywel-ab-arthen.html | Marwnad Hywel ab Arthen gan Elidir Sais"),
    ("-> texts.html#poems-llygad-elidir-llywelyn | Every poem of Llygad Gŵr, Elidir Sais and Llywelyn Fardd", "-> texts.html#poems-llygad-elidir-llywelyn | Holl gerddi Llygad Gŵr, Elidir Sais a Llywelyn Fardd"),
    ("## A Poet of Two Ages", "## Bardd Dwy Oes"),
    ("Elidir Sais carried the craft of Meilyr and Gwalchmai across half a century, from the sons of Owain Gwynedd to the court of Llywelyn the Great and the death of Ednyfed Fychan. He mourned Rhodri, stood by Dafydd, made his peace with Llywelyn and wept at the grave of Gwynedd’s greatest statesman. Above all he was, in his own words, a poet to God, and the later poets held his work up as a model of their art.[[cite:d15a-elid,g2a-dwb-gwalchmai,gg-myv]]",
     "Dygodd Elidir Sais grefft Meilyr a Gwalchmai ar draws hanner canrif, o feibion Owain Gwynedd hyd lys Llywelyn Fawr a marw Ednyfed Fychan. Galarodd am Rodri, safodd gyda Dafydd, cymododd â Llywelyn ac wylodd wrth fedd gwleidydd mwyaf Gwynedd. Yn anad dim roedd, yn ei eiriau ei hun, yn fardd i Dduw, a daliodd y beirdd diweddarach ei waith yn safon i’w crefft.[[cite:d15a-elid,g2a-dwb-gwalchmai,gg-myv]]"),
]

LONG["elidir-sais"] = dict(
    refs=[DWB, LLOYD, GUIDE, NLW],
    en=[a for a, b in _ELI], cy=[b for a, b in _ELI],
)


# ---------------------------------------------------------------- Llygad Gŵr
_LLY = [
    ("Llygad Gŵr was one of the Poets of the Princes, flourishing about 1268. He sang to the lords of Powys Fadog and made five awdlau to Llywelyn ap Gruffudd, Prince of Wales, which call him ‘the true king of Wales’. They are the most forthright poetry of Welsh nationhood before the days of Owain Glyndŵr.[[cite:d15a-llyg]]",
     "Roedd Llygad Gŵr yn un o Feirdd y Tywysogion, yn ei flodau tua 1268. Canodd i arglwyddi Powys Fadog a lluniodd bum awdl i Lywelyn ap Gruffudd, Tywysog Cymru, sy’n ei alw’n ‘wir Frenin Cymru’. Dyma ganu cenedlaethol mwyaf eofn y Gymraeg cyn dyddiau Owain Glyndŵr.[[cite:d15a-llyg]]"),
    ("|| Name | Llygad Gŵr, a byname meaning a man’s eye[[cite:d15a-llyg,gg-myv,gg-anwyl]]", "|| Enw | Llygad Gŵr, llysenw[[cite:d15a-llyg,gg-myv,gg-anwyl]]"),
    ("|| Home | Hendwr, Llandrillo, in Edeirnion[[cite:d15a-llyg]]", "|| Cartref | Hendwr, Llandrillo, yn Edeirnion[[cite:d15a-llyg]]"),
    ("|| Flourished | About 1268[[cite:d15a-llyg]]", "|| Yn ei flodau | Tua 1268[[cite:d15a-llyg]]"),
    ("|| Patrons | Gruffudd and Hywel, sons of Madog; Llywelyn ap Gruffudd ap Madog; Llywelyn ap Gruffudd, Prince of Wales[[cite:d15a-llyg]]", "|| Noddwyr | Gruffudd a Hywel, meibion Madog; Llywelyn ap Gruffudd ap Madog; Llywelyn ap Gruffudd, Tywysog Cymru[[cite:d15a-llyg]]"),
    ("|| Poems kept in | The Hendregadredd Manuscript, pages 25–26 and 85–87[[cite:d15a-llyg]]", "|| Cedwir y cerddi yn | Llawysgrif Hendregadredd, tudalennau 25–26 ac 85–87[[cite:d15a-llyg]]"),
    ("## A Poet of Edeirnion", "## Bardd o Edeirnion"),
    ("Llygad Gŵr is a byname, a man’s eye, and nothing more is known of him than his poems.[[cite:gg-myv,gg-anwyl]] The poet Gwilym Ddu links him with ‘Twr Edeirnion’, the tower of Edeirnion, which is Hendwr in the parish of Llandrillo, in the upper valley of the Dee.[[cite:d15a-llyg]]",
     "Llysenw yw Llygad Gŵr, ac ni wyddys dim mwy amdano na’i gerddi.[[cite:gg-myv,gg-anwyl]] Mae’r bardd Gwilym Ddu yn ei gysylltu â’r Tŵr, Edeirnion, sef Hendwr ym mhlwyf Llandrillo, yn nyffryn uchaf Dyfrdwy.[[cite:d15a-llyg]]"),
    ("His poems fall into two groups. The first praises the lords of northern Powys, the sons and grandson of Madog ap Gruffudd Maelor. The second is his sequence of five awdlau to Llywelyn ap Gruffudd himself.[[cite:d15a-llyg]]",
     "Syrth ei gerddi’n ddau ddosbarth. Mae’r cyntaf yn moli arglwyddi gogledd Powys, meibion ac ŵyr Madog ap Gruffudd Maelor. Yr ail yw ei gyfres o bum awdl i Lywelyn ap Gruffudd ei hun.[[cite:d15a-llyg]]"),
    ("Edeirnion, the land of the upper Dee about Llandrillo and Corwen, belonged to the house of Powys. After 1160 Owain Brogyntyn, a son of Madog ap Maredudd, the last king of all Powys, held lands there, and his descendants were still lords in Edeirnion and Dinmael long after the Edwardian conquest.[[cite:d14a-brog]]",
     "Roedd Edeirnion, gwlad Dyfrdwy uchaf o amgylch Llandrillo a Chorwen, yn perthyn i dŷ Powys. Wedi 1160 daliai Owain Brogyntyn, mab Madog ap Maredudd, brenin olaf Powys gyfan, diroedd yno, ac roedd ei ddisgynyddion yn arglwyddi yn Edeirnion a Dinmael o hyd ymhell wedi’r goncwest gan Edward I.[[cite:d14a-brog]]"),
    ("-> person-owain-brogyntyn.html | Owain Brogyntyn, lord of Edeirnion", "-> person-owain-brogyntyn.html | Owain Brogyntyn, arglwydd Edeirnion"),
    ("## The Lords of Powys Fadog", "## Arglwyddi Powys Fadog"),
    ("Madog ap Gruffudd Maelor ruled northern Powys and founded Valle Crucis, the last Cistercian house founded in Wales. Under his son Gruffudd the land of Welsh and English Maelor, Iâl, Cynllaith, Nanheudwy and part of Mochnant came to be called Powys Fadog.[[cite:d14a-madg]] Llygad Gŵr sang to Gruffudd, who died in 1269, and to his brother Hywel, who died about 1268. These lords were usually loyal to Llywelyn ap Gruffudd, and the poet praises them for their staunch defence of the border, ‘gadw terfyn heb wathrudd’.[[cite:d15a-llyg]]",
     "Rheolai Madog ap Gruffudd Maelor ogledd Powys a sefydlodd Lyn y Groes, y tŷ Sistersaidd olaf a sefydlwyd yng Nghymru. Dan ei fab Gruffudd daeth gwlad Maelor Gymraeg a Maelor Saesneg, Iâl, Cynllaith, Nanheudwy a rhan o Fochnant i’w galw’n Bowys Fadog.[[cite:d14a-madg]] Canodd Llygad Gŵr i Ruffudd, a fu farw yn 1269, ac i’w frawd Hywel, a fu farw tua 1268. Roedd yr arglwyddi hyn gan amlaf yn ffyddlon i Lywelyn ap Gruffudd, ac mae’r bardd yn eu moli am ‘gadw terfyn heb wathrudd’.[[cite:d15a-llyg]]"),
    ("His awdl to Gruffudd opens ‘Ysyt yn argluyt eurglet ganllau’, there is a lord with a golden sword, a stay to his people, and line after line ends on the same sound. Gruffudd is golden and open-handed, the hero of Maelor, ‘Guaur maelaur’. He rules near the land of Tysilio, the saint of Meifod, and the poem names Carreg Hofa, a castle on the border of Powys, as a place of his triumph over the English raiders. It ends with a prayer: ‘Duu o nef a uo nerth itau’, may God of heaven be his strength.[[cite:gg-myv]]",
     "Mae ei awdl i Ruffudd yn agor ‘Ysyt yn argluyt eurglet ganllau’, ac mae llinell ar ôl llinell yn gorffen ar yr un sain. Mae Gruffudd yn euraid ac yn hael ei law, yn ‘Guaur maelaur’. Mae’n rheoli ‘ker tir Tyssilyau’, tir sant Meifod, ac mae’r gerdd yn enwi Carreg Hofa, castell ar ffin Powys, yn lle ei fuddugoliaeth dros ysbeilwyr Seisnig. Mae’n gorffen â gweddi: ‘Duu o nef a uo nerth itau’.[[cite:gg-myv]]"),
    ("His three awdlau to Gruffudd run one after another. The first hails him as ‘Post prydein’, pillar of Britain, lord of Powys by right, with a court full of guests and mead-horns. The second calls him the famous descendant of Madog ap Maredudd. The third prays that he may hold Powys, and sings ‘Beilch yw y gadweilch gadarnglo maelawr’, proud are the battle-hawks of Maelor, its strong lock.[[cite:gg-myv]]",
     "Mae ei dair awdl i Ruffudd yn rhedeg y naill ar ôl y llall. Mae’r gyntaf yn ei gyfarch yn ‘Post prydein’, perchen Powys trwy hawl, gyda llys yn llawn gwesteion a ‘metgyrn teyrn’. Mae’r ail yn ei alw’n ‘Enwawc wyr madawc uap maredut’. Mae’r drydedd yn gweddïo iddo ‘a dalyo powys’, ac yn canu ‘Beilch yw y gadweilch gadarnglo maelawr’.[[cite:gg-myv]]"),
    ("-> text-llygad-gwr-gruffudd-maelor.html | Llygad Gŵr’s awdl to Gruffudd of Maelor", "-> text-llygad-gwr-gruffudd-maelor.html | Awdl Llygad Gŵr i Ruffudd ap Madog o Faelor"),
    ("-> text-llygad-gwr-deirawdl.html | Llygad Gŵr’s three awdlau to Gruffudd ap Madog", "-> text-llygad-gwr-deirawdl.html | Deirawdl Llygad Gŵr i Ruffudd ap Madog"),
    ("-> person-gruffudd-ap-madog.html | Gruffudd ap Madog, lord of Powys Fadog", "-> person-gruffudd-ap-madog.html | Gruffudd ap Madog, arglwydd Powys Fadog"),
    ("-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, founder of Valle Crucis", "-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, sylfaenydd Glyn y Groes"),
    ("## Hywel and the Young Llywelyn", "## Hywel a’r Llywelyn Ifanc"),
    ("His elegy for Hywel ap Madog is a long cry of grief. ‘Gwae ui duw or diruawr golled’, woe to me, God, for the great loss, it begins. Hywel’s court was easy to reach, with its mead-horns and its welcome, and his spear was red as blood in the wind. Then line after line begins ‘Och’, alas: ‘Och ueith byth bellach ny dychwel’, alas, for ever now he will not return.[[cite:gg-myv]]",
     "Cri hir o alar yw ei farwnad i Hywel ap Madog. ‘Gwae ui duw or diruawr golled’, mae’n dechrau. Roedd llys Hywel yn hawdd ei gyrraedd, gyda’i fedgyrn a’i groeso, a’i waywffon yn goch fel gwaed yn y gwynt. Yna mae llinell ar ôl llinell yn dechrau ag ‘Och’: ‘Och ueith byth bellach ny dychwel’.[[cite:gg-myv]]"),
    ("Llywelyn, son of Gruffudd ap Madog, held Maelor and his share of Powys Fadog with his brothers after 1269.[[cite:gg-lloyd2,gg-myv]] Llygad Gŵr’s greeting to him, ‘Hanbych well o bell’, greetings from afar, praises Llywelyn of the armed horsemen about the vale of Ceiriog, and remembers raids over the border, Drewen in flames and a wound struck at Ellesmere. The dread of him will grow as far as York, ‘hyd gaer efrawc’, and the poet speaks of himself as a learned master with a memory fit for the chair.[[cite:gg-myv]]",
     "Daliai Llywelyn, mab Gruffudd ap Madog, Faelor a’i gyfran o Bowys Fadog gyda’i frodyr wedi 1269.[[cite:gg-lloyd2,gg-myv]] Mae cyfarchiad Llygad Gŵr iddo, ‘Hanbych well o bell’, yn moli ‘Llywelyn lluyt ueirch aruawc’ am ‘geiryawc ddyffrynt’, ac yn cofio cyrchoedd dros y ffin, ‘Ar drewen yn boeth’ ac ‘Ac ar elsmer glwyf’. Bydd ei fri’n tyfu ‘hyd gaer efrawc’, ac mae’r bardd yn sôn amdano’i hun ‘mal athro ethrylithawc’ â ‘cof cadeiryawc’.[[cite:gg-myv]]"),
    ("-> text-llygad-gwr-hywel-ap-madog.html | Llygad Gŵr’s elegy for Hywel ap Madog", "-> text-llygad-gwr-hywel-ap-madog.html | Marwnad Hywel ap Madog gan Lygad Gŵr"),
    ("-> text-llygad-gwr-llywelyn-maelor.html | Llygad Gŵr to Llywelyn of Maelor: as far as York", "-> text-llygad-gwr-llywelyn-maelor.html | Awdl Llygad Gŵr i Lywelyn ap Gruffudd ap Madog"),
    ("## The Prince of Wales", "## Tywysog Cymru"),
    ("Llywelyn ap Gruffudd was the second son of Gruffudd ap Llywelyn and a grandson of Llywelyn the Great. By his victory over his brothers at Bryn Derwin in 1255 he began to reunite Gwynedd. In 1258 the other princes did homage to him and he took the title Prince of Wales, which Henry III recognised in the Treaty of Montgomery in 1267.[[cite:g05-dwb-llew2]] At Bryn Derwin, says the chronicle, Llywelyn and his men waited ‘without fear, confiding in God’, and the battle was over before the end of one hour.[[cite:bk-llywelyn-conquest-brut1255]]",
     "Roedd Llywelyn ap Gruffudd yn ail fab i Ruffudd ap Llywelyn ac yn ŵyr i Lywelyn Fawr. Trwy ei fuddugoliaeth dros ei frodyr ym Mryn Derwin yn 1255 dechreuodd ailuno Gwynedd. Yn 1258 talodd y tywysogion eraill wrogaeth iddo a chymerodd y teitl Tywysog Cymru, a gydnabu Harri III yng Nghytundeb Trefaldwyn yn 1267.[[cite:g05-dwb-llew2]] Ym Mryn Derwin, medd y cronicl, arhosodd Llywelyn a’i wŷr yn ddi-ofn gan ymddiried yn Nuw, ac roedd y frwydr drosodd cyn pen awr.[[cite:bk-llywelyn-conquest-brut1255]]"),
    ("By the Treaty of Montgomery the crown acknowledged his right to the title of Prince of Wales, with overlordship over the other Welsh princes.[[cite:mrg-lloyd-1267]] Llygad Gŵr’s five awdlau were made in the years of that power, between 1258 and 1282, and the Dictionary of Welsh Biography calls them the most forthright expression in Welsh poetry of the great upsurge of the Welsh spirit that came with the prince’s success.[[cite:d15a-llyg]]",
     "Trwy Gytundeb Trefaldwyn cydnabu’r goron ei hawl i’r teitl Tywysog Cymru, gydag arglwyddiaeth dros dywysogion eraill Cymru.[[cite:mrg-lloyd-1267]] Lluniwyd pum awdl Llygad Gŵr ym mlynyddoedd y grym hwnnw, rhwng 1258 a 1282, ac mae’r Bywgraffiadur yn eu galw’n brif fynegiant barddoniaeth Gymraeg o benllanw’r ysbryd Cymreig a gydredai â llwyddiant y tywysog.[[cite:d15a-llyg]]"),
    ("-> battle-bryn-derwin.html | The battle of Bryn Derwin, 1255", "-> battle-bryn-derwin.html | Brwydr Bryn Derwin, 1255"),
    ("-> event-treaty-of-montgomery.html | The Treaty of Montgomery, 1267", "-> event-treaty-of-montgomery.html | Cytundeb Trefaldwyn, 1267"),
    ("## Five Awdlau", "## Pum Awdl"),
    ("The first awdl asks God for the gift of joy to praise ‘uy ri’, my king, the heir of Gruffudd, bold as Caesar. Around Degannwy his mead runs ever more freely, and ‘Ny cheif seis y dreis y droeduet oe vro’, no Englishman takes a foot of his land by force. The second calls him ‘o hil Beli hir’, of the line of Beli, the hero of Eryri, whose rule runs to the Teifi and from Haverfordwest to the far end of Kidwelly. The third remembers Bryn Derwin among the men of Arfon and Eifionydd.[[cite:gg-myv]]",
     "Mae’r awdl gyntaf yn gofyn i Dduw am ddawn gorfoledd i foli ‘uy ri’, ‘Ruthyrlym grym gruffut etiuet’, ‘Ryuyg ut kessar’. ‘Amgylch dyganwy mwyfwy y met’, a ‘Ny cheif seis y dreis y droeduet oe vro’. Mae’r ail yn ei alw’n ‘haelryw o hil Beli hir’, arwr ‘o eryri’, a’i rym yn cyrraedd ‘hyd teiui’ ac o Hwlffordd ‘Hyd eithaf kedweli’. Mae’r drydedd yn cofio ‘Brynn derwin’ ‘Yg gymysc aruon ac eityonyt’.[[cite:gg-myv]]"),
    ("The fourth awdl gives him the three crowns of Wales: crowned lord of Aberffraw in Gwynedd, of Dinefwr in the south and of Mathrafal in Powys, ‘y teir taleith’, the three diadems. The fifth sings of a prince who fights in Rhos and in Pembroke, whose horses would go as far as Cornwall, ‘hyd gernyw’, and who is like Arthur with a spear of steel, ‘Mai arthur waew dur’. Then comes the line that made the poem famous: ‘Gwir urenin kymry kymreisc donyeu’, the true king of the Welsh, with Welsh gifts.[[cite:gg-myv]]",
     "Mae’r bedwaredd awdl yn rhoi iddo dair taleith Cymru: ‘Taleithawc … aberfraw’ yng Ngwynedd, ‘Talheithawc … dinefwr’ yn y de, a ‘Talheithawc mathraual’ ym Mhowys, ‘y teir taleith’. Mae’r bumed yn canu i dywysog sy’n ymladd ‘Yn ros a phenuro’, y byddai ei feirch yn mynd ‘hyd gernyw’, ac sydd ‘Mai arthur waew dur’. Yna daw’r llinell a wnaeth y gerdd yn enwog: ‘Gwir urenin kymry kymreisc donyeu’.[[cite:gg-myv]]"),
    ("-> text-llygad-gwr-bymhawdl.html | Llygad Gŵr’s five awdlau to Llywelyn ap Gruffudd: the true king of the Welsh", "-> text-llygad-gwr-bymhawdl.html | Pumawdl Llygad Gŵr i Lywelyn ap Gruffudd"),
    ("-> place-aberffraw.html | Aberffraw, the first of the three crowns", "-> place-aberffraw.html | Aberffraw, y gyntaf o’r tair taleith"),
    ("-> place-dinefwr.html | Dinefwr, the crown of the south", "-> place-dinefwr.html | Dinefwr, taleith y de"),
    ("-> place-mathrafal.html | Mathrafal, the crown of Powys", "-> place-mathrafal.html | Mathrafal, taleith Powys"),
    ("## One Wales", "## Un Gymru"),
    ("For this poet Wales is one. Llywelyn is supreme from Pulford to Kidwelly, the leader of Gwynedd, Powys and the South, and the English do not try to seize an inch of his land. The like had not been seen since the days of the Flamebearer, Fflamddwyn, and the battle of Arfderydd. Llywelyn is like Arthur and ‘the true king of Wales’.[[cite:d15a-llyg]]",
     "I’r bardd hwn mae Cymru’n un. Llywelyn sydd ben o Hwlffordd i Gydweli, llyw Gwynedd, Powys a’r Deau, a ‘ni chais Sais droedfedd o’i fro’. Ni bu dim tebyg er dyddiau ‘Fflamddwyn’ a ‘Gwaith Arfderydd’. Mae Llywelyn ‘mal Arthur’ ac yn ‘wir Frenin Cymru’.[[cite:d15a-llyg]]"),
    ("His quarrel is with a ‘foreign nation of alien speech’. The word Cymro comes into his poems again and again, and always with pride, and he even urges the new Arthur to add Cornwall to his lands. The Dictionary of Welsh Biography calls it the most nationalist poetry in Cymraeg (Welsh) before the days of Glyndŵr.[[cite:d15a-llyg]]",
     "Yn erbyn ‘estron genedl anghyfiaith’ y mae ei gweryl. Daw’r gair ‘Cymro’ i’w ganu droeon, ac yn afieithus bob tro, ac mae’n annog yr Arthur newydd hyd yn oed i feddiannu Cernyw hithau. Mae’r Bywgraffiadur yn ei alw’n ganu mwyaf cenedlaethol y Gymraeg cyn amser Glyndŵr.[[cite:d15a-llyg]]"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales", "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru"),
    ("## The Hendregadredd Manuscript", "## Llawysgrif Hendregadredd"),
    ("His poems are kept in the Hendregadredd Manuscript, on pages 25 to 26 and 85 to 87, and were printed in the Myvyrian Archaiology of Wales in 1870 and in the Poetry of the Red Book of Hergest in 1911.[[cite:d15a-llyg]] The manuscript was begun after 1282 by one main scribe, and nearly forty other hands added to it into the middle of the fourteenth century.[[cite:lt-nlw-hendre]] It came to light in a wardrobe at Hendregadredd near Criccieth, and the Davies sisters of Gregynog bought it for the National Library of Wales in 1923.[[cite:t3e-nlw-hendregadredd]]",
     "Cedwir ei gerddi yn Llawysgrif Hendregadredd, ar dudalennau 25 i 26 ac 85 i 87, ac fe’u hargraffwyd yn y Myvyrian Archaiology of Wales yn 1870 ac yn y Poetry of the Red Book of Hergest yn 1911.[[cite:d15a-llyg]] Fe’i dechreuwyd wedi 1282 gan un prif gopïydd, ac ychwanegodd bron i ddeugain llaw arall ati hyd ganol y bedwaredd ganrif ar ddeg.[[cite:lt-nlw-hendre]] Daeth i’r golwg mewn wardrob yn Hendregadredd ger Cricieth, a phrynodd chwiorydd Davies Gregynog hi i Lyfrgell Genedlaethol Cymru yn 1923.[[cite:t3e-nlw-hendregadredd]]"),
    ("-> book-hendregadredd.html | The Hendregadredd Manuscript", "-> book-hendregadredd.html | Llawysgrif Hendregadredd"),
    ("-> texts.html#poems-llygad-elidir-llywelyn | Every poem of Llygad Gŵr, Elidir Sais and Llywelyn Fardd", "-> texts.html#poems-llygad-elidir-llywelyn | Holl gerddi Llygad Gŵr, Elidir Sais a Llywelyn Fardd"),
    ("## The Voice of a United Wales", "## Llais Cymru Unedig"),
    ("Llygad Gŵr sang from the tower of Edeirnion for the lords who kept the border of Powys Fadog, and then for the prince who gathered all Wales under one rule. In his five awdlau the three crowns of Aberffraw, Dinefwr and Mathrafal meet on one head, Llywelyn rides like Arthur, and the word Cymro rings with pride. His line ‘Gwir urenin kymry’, the true king of the Welsh, still names Llywelyn ap Gruffudd as his own people saw him at the height of his power.[[cite:d15a-llyg,gg-myv]]",
     "Canodd Llygad Gŵr o dŵr Edeirnion i’r arglwyddi a gadwai ffin Powys Fadog, ac yna i’r tywysog a gasglodd Gymru gyfan dan un llywodraeth. Yn ei bum awdl mae tair taleith Aberffraw, Dinefwr a Mathrafal yn cwrdd ar un pen, mae Llywelyn yn marchogaeth fel Arthur, ac mae’r gair Cymro’n atseinio’n falch. Mae ei linell ‘Gwir urenin kymry’ yn dal i enwi Llywelyn ap Gruffudd fel y gwelai ei bobl ef ar anterth ei rym.[[cite:d15a-llyg,gg-myv]]"),
]

LONG["llygad-gwr"] = dict(
    refs=[DWB, LLOYD, GUIDE, NLW],
    en=[a for a, b in _LLY], cy=[b for a, b in _LLY],
)


# ---------------------------------------------------------------- Bleddyn Fardd
_BLE = [
    ("Bleddyn Fardd was one of the last of the Poets of the Princes. He flourished from 1268 to 1283, sang chiefly to the sons of Gruffudd ap Llywelyn and the lords of Gwynedd, and mourned Llywelyn ap Gruffudd and his brothers Dafydd and Owain in the years the princes fell. Thirteen of his odes are kept in the Hendregadredd Manuscript.[[cite:d15a-bled]]",
     "Roedd Bleddyn Fardd yn un o’r olaf o Feirdd y Tywysogion. Bu yn ei flodau rhwng 1268 a 1283, canai yn arbennig i feibion Gruffudd ap Llywelyn ac i uchelwyr Gwynedd, a galarodd am Lywelyn ap Gruffudd a’i frodyr Dafydd ac Owain ym mlynyddoedd cwymp y tywysogion. Cadwyd 13 o’i awdlau yn Llawysgrif Hendregadredd.[[cite:d15a-bled]]"),
    ("|| Name | Bleddyn Fardd, Bleddyn the poet[[cite:d15a-bled,gg-myv,gg-anwyl]]", "|| Enw | Bleddyn Fardd[[cite:d15a-bled,gg-myv,gg-anwyl]]"),
    ("|| Flourished | 1268 to 1283[[cite:d15a-bled]]", "|| Yn ei flodau | 1268 hyd 1283[[cite:d15a-bled]]"),
    ("|| Patrons | The sons of Gruffudd ap Llywelyn, the lords of Gwynedd, Rhys ap Maredudd[[cite:d15a-bled]]", "|| Noddwyr | Meibion Gruffudd ap Llywelyn, uchelwyr Gwynedd, Rhys ap Maredudd[[cite:d15a-bled]]"),
    ("|| Earliest dated poem | Elegy for Goronwy ab Ednyfed, 1268[[cite:d15a-bled]]", "|| Y gerdd gynharaf a ddyddiwyd | Marwnad Goronwy ab Ednyfed, 1268[[cite:d15a-bled]]"),
    ("|| Latest dated poem | Ode to the three sons of Gruffudd, 1283[[cite:d15a-bled]]", "|| Y gerdd olaf a ddyddiwyd | Awdl i dri mab Gruffudd, 1283[[cite:d15a-bled]]"),
    ("|| Poems kept in | Thirteen odes in the Hendregadredd Manuscript[[cite:d15a-bled]]", "|| Cedwir y cerddi yn | 13 awdl yn Llawysgrif Hendregadredd[[cite:d15a-bled]]"),
    ("## A Poet of the Court of Gwynedd", "## Bardd Llys Gwynedd"),
    ("Bleddyn Fardd means Bleddyn the poet. He sang in the second half of the 1200s for the house of Gwynedd and its men: Llywelyn ap Gruffudd and his brothers, the sons of Ednyfed Fychan, and lords in Môn, Powys and the south.[[cite:gg-myv,gg-anwyl]] His whole work is eulogies and elegies, with one exception, his marwysgafn, his own last confession.[[cite:d15a-bled]]",
     "Ystyr Bleddyn Fardd yw Bleddyn y bardd. Canai yn ail hanner y 1200au i dŷ Gwynedd a’i wŷr: Llywelyn ap Gruffudd a’i frodyr, meibion Ednyfed Fychan, ac arglwyddi ym Môn, Powys a’r de.[[cite:gg-myv,gg-anwyl]] Canu i wŷr yw’r cwbl o’i waith, ac eithrio un gerdd, ei farwysgafn, ei gyffes olaf ei hun.[[cite:d15a-bled]]"),
    ("He is not the Bleddyn Fardd whose elegy Cynddelw Brydydd Mawr sang. That was another man, of the century before.[[cite:d15a-bled]]",
     "Nid ef yw’r Bleddyn Fardd y canodd Cynddelw Brydydd Mawr ei farwnad. Gŵr arall oedd hwnnw, o’r ganrif gynt.[[cite:d15a-bled]]"),
    ("-> text-cynddelw-marwnad-bleddyn.html | Cynddelw’s elegy for the earlier Bleddyn", "-> text-cynddelw-marwnad-bleddyn.html | Marwnad Cynddelw i’r Bleddyn cynharach"),
    ("## Goronwy ab Ednyfed", "## Goronwy ab Ednyfed"),
    ("The earliest of Bleddyn’s odes that can be dated is his elegy for Goronwy ab Ednyfed, who died in 1268.[[cite:d15a-bled]] Goronwy was a son of Ednyfed Fychan, seneschal of Gwynedd, and from him came the Tudors of Penmynydd.[[cite:g50-dwb-ednyfed]] Like his father he was steward of Gwynedd, the first man of the court after the prince, serving Llywelyn ap Gruffudd.[[cite:gg-lloyd2,gg-myv]]",
     "Yr awdl gynharaf o waith Bleddyn y gellir ei dyddio yw ei farwnad i Oronwy ab Ednyfed, a fu farw yn 1268.[[cite:d15a-bled]] Roedd Goronwy yn fab i Ednyfed Fychan, distain Gwynedd, ac ohono y daeth Tuduriaid Penmynydd.[[cite:g50-dwb-ednyfed]] Fel ei dad bu’n ddistain Gwynedd, gŵr cyntaf y llys ar ôl y tywysog, yn gwasanaethu Llywelyn ap Gruffudd.[[cite:gg-lloyd2,gg-myv]]"),
    ("‘Kolli goronwy’, the loss of Goronwy, the englynion begin, a man without fault, the dread of the host with his blade, a generous lion of a noble line. Each englyn is linked to the next. Goronwy was a fortress, ‘Dinas’, in the attack, and wise in speech, and the poem ends: ‘Keissyaw bot hebdaw nyt hawd’, it is not easy to try to be without him.[[cite:gg-myv]]",
     "‘Kolli goronwy gwr diemyth vu’, mae’r englynion yn dechrau, ‘Gorofyn llu llafyn dilyth’, ‘Llew hael or llin wehelyth’. Mae pob englyn wedi’i gysylltu â’r nesaf. Roedd Goronwy yn ‘Dinas esbyd gyd gyrchu’, ac yn ‘kwbyldoeth ymadrawd’, ac mae’r gerdd yn gorffen: ‘Keissyaw bot hebdaw nyt hawd’.[[cite:gg-myv]]"),
    ("-> text-bleddyn-goronwy-ab-ednyfed.html | Bleddyn Fardd’s elegy for Goronwy ab Ednyfed", "-> text-bleddyn-goronwy-ab-ednyfed.html | Marwnad Goronwy ab Ednyfed gan Bleddyn Fardd"),
    ("-> person-ednyfed-fychan.html | Ednyfed Fychan, Goronwy’s father", "-> person-ednyfed-fychan.html | Ednyfed Fychan, tad Goronwy"),
    ("## A Poet Mourns a Poet", "## Bardd yn Galaru am Fardd"),
    ("Dafydd Benfras was Llywelyn’s pencerdd, his chief poet, and celebrated the prince’s early victories in 1256 and 1257. His elegy was sung by Bleddyn Fardd, who tells that he was killed in Deheubarth and buried at Llangadog.[[cite:d1p-benfras-dwb]] ‘Mae gwyrda gwynet’, where are the noblemen of Gwynedd, Bleddyn’s englynion begin, and they mourn ‘vnmab llywarch’, the only son of Llywarch, a true friend who will not be seen again, lying in the grave beyond Gwynedd.[[cite:gg-myv]]",
     "Dafydd Benfras oedd pencerdd Llywelyn, a dathlodd fuddugoliaethau cynnar y tywysog yn 1256 a 1257. Bleddyn Fardd a ganodd ei farwnad, gan ddweud iddo gael ei ladd yn y Deheubarth a’i gladdu yn Llangadog.[[cite:d1p-benfras-dwb]] ‘Mae gwyrda gwynet’, mae englynion Bleddyn yn dechrau, ac maent yn galaru am ‘vnmab llywarch’, cyfaill cywir na welir mohono eto, sy’n gorwedd yn y bedd y tu hwnt i Wynedd.[[cite:gg-myv]]"),
    ("-> text-bleddyn-dafydd-benfras.html | Bleddyn Fardd’s elegy for Dafydd Benfras", "-> text-bleddyn-dafydd-benfras.html | Marwnad Dafydd Benfras gan Bleddyn Fardd"),
    ("-> person-dafydd-benfras.html | Dafydd Benfras, chief poet before him", "-> person-dafydd-benfras.html | Dafydd Benfras, y pencerdd o’i flaen"),
    ("## An Ode to the South", "## Awdl i’r De"),
    ("Bleddyn has one ode to a lord of the south, Rhys ap Maredudd ap Rhys.[[cite:d15a-bled]] Rhys was the son of Maredudd ap Rhys Gryg and held Dryslwyn in Ystrad Tywi.[[cite:d1r-rhys-dwb]] In the ode line after line begins ‘Tyyrn’, king: a king generous of hand, a mighty king above the vale of the Tywi. He is ‘Eryr caer vyrddin’, the eagle of Carmarthen, a shield-breaker like Arthur, and the poem ends with him as ‘Dewrddreic deheubarth’, the brave dragon of Deheubarth.[[cite:gg-myv]]",
     "Mae gan Fleddyn un awdl i arglwydd o’r de, Rhys ap Maredudd ap Rhys.[[cite:d15a-bled]] Roedd Rhys yn fab i Faredudd ap Rhys Gryg ac yn dal y Dryslwyn yn Ystrad Tywi.[[cite:d1r-rhys-dwb]] Yn yr awdl mae llinell ar ôl llinell yn dechrau â ‘Tyyrn’: ‘Tyyrnvud llaw rodyat’, ‘Tyyrnwawr trawsuawr tros ystrat tywy’. Ef yw ‘Eryr caer vyrddin’, ‘Aesgur val Arthur’, ac mae’r gerdd yn gorffen ag ef yn ‘Dewrddreic deheubarth’.[[cite:gg-myv]]"),
    ("-> text-bleddyn-rhys-ap-maredudd.html | Bleddyn Fardd’s awdl to Rhys ap Maredudd", "-> text-bleddyn-rhys-ap-maredudd.html | Awdl Bleddyn Fardd i Rys ap Maredudd"),
    ("-> person-rhys-ap-maredudd.html | Rhys ap Maredudd, lord of Dryslwyn", "-> person-rhys-ap-maredudd.html | Rhys ap Maredudd, arglwydd y Dryslwyn"),
    ("## Lords of Gwynedd and Edeirnion", "## Arglwyddi Gwynedd ac Edeirnion"),
    ("Bleddyn sang to the lords of Gwynedd as well as to its princes.[[cite:d15a-bled]] His englynion for Hywel ap Goronwy call him a lion with a red blade, ‘Llew llavyngroch kledyfgoch clod’, as generous as Nudd, and cry ‘Gwae wynet’, woe to Gwynedd that he lies so long in the earth. For Gruffudd ap Iorwerth, a nobleman of Môn, he grieves that the island is left without a fine hawk like Drystan, and ends: ‘Llew prut neud llawn prit a gro’, the wise lion, now earth and gravel are full of him.[[cite:gg-myv]]",
     "Canai Bleddyn i uchelwyr Gwynedd yn ogystal â’i thywysogion.[[cite:d15a-bled]] Mae ei englynion i Hywel ap Goronwy yn ei alw’n ‘Llew llavyngroch kledyfgoch clod’, ‘Rut val nut’, ac yn gweiddi ‘Gwae wynet hir orwet hwnn’. Am Ruffudd ap Iorwerth, uchelwr o Fôn, mae’n galaru bod yr ynys heb ‘walch keinvalch kynhebyc drystan’, ac yn gorffen: ‘Llew prut neud llawn prit a gro’.[[cite:gg-myv]]"),
    ("His elegy for Dafydd ap Gruffudd of Edeirnion names the lord’s forefathers one by one, through Owain and Madog to Maredudd, the royal line of Powys, and calls him ‘Dewrddreic edeirnyawn’, the brave dragon of Edeirnion, with the courage of Bedwyr.[[cite:gg-myv]] Owain Brogyntyn, son of Madog ap Maredudd, held lands in Edeirnion, where his descendants were lords long after the Edwardian conquest.[[cite:d14a-brog]]",
     "Mae ei farwnad i Ddafydd ap Gruffudd o Edeirnion yn enwi hynafiaid yr arglwydd fesul un, drwy Owain a Madog hyd Faredudd, llinach frenhinol Powys, ac yn ei alw’n ‘Dewrddreic edeirnyawn’, â gwroldeb ‘bedwyr’.[[cite:gg-myv]] Daliai Owain Brogyntyn, mab Madog ap Maredudd, diroedd yn Edeirnion, lle bu ei ddisgynyddion yn arglwyddi ymhell wedi’r goncwest gan Edward I.[[cite:d14a-brog]]"),
    ("-> text-bleddyn-hywel-ap-goronwy.html | Bleddyn Fardd’s elegy for Hywel ap Goronwy", "-> text-bleddyn-hywel-ap-goronwy.html | Marwnad Hywel ap Goronwy gan Bleddyn Fardd"),
    ("-> text-bleddyn-dafydd-ap-gruffudd-powys.html | Bleddyn Fardd’s elegy for Dafydd ap Gruffudd of Edeirnion", "-> text-bleddyn-dafydd-ap-gruffudd-powys.html | Marwnad Dafydd ap Gruffudd o Edeirnion gan Bleddyn Fardd"),
    ("## The Sons of Gruffudd", "## Meibion Gruffudd"),
    ("Most of Bleddyn’s songs went to the grandsons of Llywelyn the Great, the sons of Gruffudd ap Llywelyn ab Iorwerth.[[cite:d15a-bled]] Owain Goch was the eldest. After Bryn Derwin in 1255 he spent a long time in confinement, until Llywelyn freed him after the war of 1277 and made him lord over part of Llŷn.[[cite:g05-dwb-owaingoch]] Bleddyn’s englynion for him run as a chain, each picking up a word from the one before, and his awdl counts Owain’s line, the heir of Aberffraw: ‘Hil gruffut’, ‘Hil ywein gwynet’, the line of Gruffudd and of Owain Gwynedd.[[cite:gg-myv]]",
     "Aeth y rhan fwyaf o ganeuon Bleddyn i wyrion Llywelyn Fawr, meibion Gruffudd ap Llywelyn ab Iorwerth.[[cite:d15a-bled]] Owain Goch oedd yr hynaf. Wedi Bryn Derwin yn 1255 bu’n hir mewn caethiwed, nes i Lywelyn ei ryddhau wedi rhyfel 1277 a’i wneud yn arglwydd ar ran o Lŷn.[[cite:g05-dwb-owaingoch]] Mae englynion Bleddyn iddo’n rhedeg yn gadwyn, pob un yn codi gair o’r un o’i flaen, ac mae ei awdl yn cyfrif llinach Owain, etifedd Aberffraw: ‘Hil gruffut’, ‘Hil ywein gwynet’.[[cite:gg-myv]]"),
    ("-> text-bleddyn-owain-goch.html | Bleddyn Fardd’s awdl of mourning for Owain Goch", "-> text-bleddyn-owain-goch.html | Awdl farwnad Bleddyn Fardd i Owain Goch"),
    ("-> place-dolbadarn.html | Castell Dolbadarn, where Owain Goch was held", "-> place-dolbadarn.html | Castell Dolbadarn, lle cadwyd Owain Goch"),
    ("## The Elegy for Llywelyn", "## Y Farwnad i Lywelyn"),
    ("Llywelyn ap Gruffudd, Prince of Wales, led the last war of the princes in 1282. In November he marched out of Eryri to Builth, and sent his men on to receive the homage of the men of Brycheiniog.[[cite:g07-coflein-irfon]] Men of power in Builth had promised him help, but at Aberedw his friends were turned or frightened away, and he was betrayed.[[cite:cbb-tjones-builth]] On 11 December 1282 he was killed near the Irfon, by Cilmeri, not in open battle, by a man who did not know who he was.[[cite:g05-dwb-llew2,g07-coflein-irfon]]",
     "Arweiniodd Llywelyn ap Gruffudd, Tywysog Cymru, ryfel olaf y tywysogion yn 1282. Ym mis Tachwedd gorymdeithiodd allan o Eryri i Fuallt, ac anfonodd ei wŷr ymlaen i dderbyn gwrogaeth gwŷr Brycheiniog.[[cite:g07-coflein-irfon]] Roedd gwŷr grymus ym Muallt wedi addo cymorth iddo, ond yn Aberedw troes ei gyfeillion neu fe’u dychrynwyd ymaith, a bradychwyd ef.[[cite:cbb-tjones-builth]] Ar 11 Rhagfyr 1282 lladdwyd ef ger Irfon, wrth Gilmeri, nid mewn brwydr agored, gan ŵr nad oedd yn gwybod pwy ydoedd.[[cite:g05-dwb-llew2,g07-coflein-irfon]]"),
    ("Bleddyn’s elegy begins with Christ, who bore the deepest pain to free Adam’s people from the prison of hell. Then: ‘Kolles kymry vawr gwawr gwreitaf’, great Wales has lost its bravest lord. And then the line that has made the poem famous: ‘Gwr a las drosom gwr oet drossaf’, a man who was killed for us, a man who was most for us; ‘Gwr oet dros gymry’, a man who stood for the Welsh. His fame went as far as the sun goes, from Caerleon and the Taff to Porth Wygyr at the far end of Môn.[[cite:gg-myv]] His head was sent to London, and his body was buried at Cwm Hir.[[cite:g05-dwb-llew2]]",
     "Mae marwnad Bleddyn yn dechrau gyda Christ, a ddioddefodd y boen ddyfnaf i ryddhau pobl Adda o garchar uffern. Yna: ‘Kolles kymry vawr gwawr gwreitaf’. Ac yna’r llinell sydd wedi gwneud y gerdd yn enwog: ‘Gwr a las drosom gwr oet drossaf / Gwr oet dros gymry hy y henwaf’. Aeth ei glod ‘Hyd yd gertei yr heul’, o ‘caer llion’ a Thaf hyd ‘porth wegyr’ yn eithaf Môn.[[cite:gg-myv]] Anfonwyd ei ben i Lundain, a chladdwyd ei gorff yng Nghwm Hir.[[cite:g05-dwb-llew2]]"),
    ("-> text-bleddyn-marwnad-llywelyn.html | Bleddyn Fardd’s elegy for Llywelyn ap Gruffudd", "-> text-bleddyn-marwnad-llywelyn.html | Marwnad Llywelyn ap Gruffudd gan Bleddyn Fardd"),
    ("-> event-death-at-cilmeri.html | Death at Cilmeri, 1282", "-> event-death-at-cilmeri.html | Marw yng Nghilmeri, 1282"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales", "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru"),
    ("## Dafydd and the Three Brothers", "## Dafydd a’r Tri Brawd"),
    ("After Llywelyn’s death his brother Dafydd held out as Prince of Wales until June 1283. A month before he was betrayed he was still writing as Prince of Wales from Dolbadarn. He was tried at Shrewsbury and put to death on 3 October 1283.[[cite:g05-dwb-dafydd3]] Bleddyn mourned him in englynion that cry ‘Och’, alas, again and again, and in an awdl that grieves: ‘Colleis chwech tyyrn’, I have lost six kings, six eagles, Llywelyn and his children. Dafydd was a man like Cadwallon, fearless, ‘Gwr val kadwallawn’.[[cite:gg-myv]]",
     "Wedi marw Llywelyn daliodd ei frawd Dafydd ati fel Tywysog Cymru hyd fis Mehefin 1283. Fis cyn ei fradychu roedd yn dal i ysgrifennu fel Tywysog Cymru o Ddolbadarn. Fe’i profwyd yn Amwythig a’i roi i farwolaeth ar 3 Hydref 1283.[[cite:g05-dwb-dafydd3]] Galarodd Bleddyn amdano mewn englynion sy’n gweiddi ‘Och’ dro ar ôl tro, ac mewn awdl sy’n galaru: ‘Colleis chwech tyyrn kedyrn kytvar / Chwech eryr ketwyr’, Llywelyn a’i blant. Roedd Dafydd yn ‘Gwr val kadwallawn’, yn ddi-ofn.[[cite:gg-myv]]"),
    ("His last poem with a known date mourns all three sons of Gruffudd together, and was made after Dafydd’s death in 1283.[[cite:d15a-bled]] ‘Neud amser gaeaf’, it is winter now, it opens, the snow on Eryri and the white waves high on the land of Enlli. ‘Trywyr a golleis’, I have lost three men, Owain, Llywelyn and Dafydd, generous kinsmen of the line of Rhodri, brave men who would not bow down. Dafydd had the ways of Drystan and a spear like Arthur’s.[[cite:gg-myv]]",
     "Yr olaf o’i awdlau y gellir ei dyddio yw ei farwnad i dri mab Gruffudd, a luniwyd wedi marw Dafydd yn 1283.[[cite:d15a-bled]] ‘Neud amser gaeaf gwelwaf gweilgi’, mae’n agor, ‘Neud arllen aryen eryri weithyon / Neud vchel gwenndonn gwyndir enlli’. ‘Trywyr a golleis tri dyledogyon’, Owain, Llywelyn a Dafydd, ‘Brodoryon haelon o hil rodri’. Roedd gan Ddafydd ‘Deuodeu drystan’ a ‘Gwaewddur ual arthur’.[[cite:gg-myv]]"),
    ("-> text-bleddyn-marwnad-dafydd.html | Bleddyn Fardd’s awdl of mourning for Dafydd ap Gruffudd", "-> text-bleddyn-marwnad-dafydd.html | Marwnad Dafydd ap Gruffudd gan Bleddyn Fardd"),
    ("-> text-bleddyn-tri-meib-gruffudd.html | Bleddyn Fardd’s elegy for the three sons of Gruffudd", "-> text-bleddyn-tri-meib-gruffudd.html | Marwnad tri meib Gruffudd ab Llywelyn gan Bleddyn Fardd"),
    ("-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd", "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd"),
    ("## His Own Last Confession", "## Ei Gyffes Olaf ei Hun"),
    ("A marwysgafn is a deathbed poem, which the poets of the princes made for themselves, asking God for forgiveness and a place in heaven. Meilyr Brydydd’s is the oldest.[[cite:gg-myv,gg-anwyl]] Bleddyn’s opens ‘Erbyn vi vy ri’, receive me, my King. Before he leaves this world of dreams, ‘o’r byd bryd breuddwydawl’, for the fair churchyard, he asks to make his confession, and he asks Mary to pray for his peace in the kingdom of heaven.[[cite:gg-myv]]",
     "Cerdd gwely angau yw marwysgafn, a luniai beirdd y tywysogion iddynt eu hunain, gan ofyn i Dduw am faddeuant a lle yn y nef. Un Meilyr Brydydd yw’r hynaf.[[cite:gg-myv,gg-anwyl]] Mae un Bleddyn yn agor ‘Erbyn vi vy ri rwyf bedydyawl’. ‘Kyn mynet o'r byd bryd breuddwydawl’, i’r ‘Kein vynwent’, mae’n gofyn am gael gwneud ei gyffes, ac mae’n gofyn i Fair weddïo dros ei hedd ‘Yn teyrnas nef’.[[cite:gg-myv]]"),
    ("-> text-bleddyn-marwysgafn.html | Bleddyn Fardd’s deathbed poem", "-> text-bleddyn-marwysgafn.html | Marwysgafn Bleddyn Fardd"),
    ("## Where His Poems Are Kept", "## Lle Cedwir ei Gerddi"),
    ("Thirteen of Bleddyn’s odes are kept in the Hendregadredd Manuscript.[[cite:d15a-bled]] It is the earliest witness of the poems of the Gogynfeirdd, begun after 1282 and found in a wardrobe at Hendregadredd near Criccieth, and the Davies sisters of Gregynog bought it for the National Library of Wales in 1923.[[cite:t3e-nlw-hendregadredd]] In 1996 Rhian M. Andrews and others edited his poems in Gwaith Bleddyn Fardd a Beirdd Eraill Ail Hanner y Drydedd Ganrif ar Ddeg.[[cite:d15a-bled]]",
     "Cadwyd 13 o awdlau Bleddyn yn Llawysgrif Hendregadredd.[[cite:d15a-bled]] Hi yw’r dyst cynharaf i gerddi’r Gogynfeirdd, a ddechreuwyd wedi 1282 ac a gafwyd mewn wardrob yn Hendregadredd ger Cricieth, a phrynodd chwiorydd Davies Gregynog hi i Lyfrgell Genedlaethol Cymru yn 1923.[[cite:t3e-nlw-hendregadredd]] Yn 1996 golygodd Rhian M. Andrews ac eraill ei gerddi yn Gwaith Bleddyn Fardd a Beirdd Eraill Ail Hanner y Drydedd Ganrif ar Ddeg.[[cite:d15a-bled]]"),
    ("-> book-hendregadredd.html | The Hendregadredd Manuscript", "-> book-hendregadredd.html | Llawysgrif Hendregadredd"),
    ("-> texts.html#poems-bleddyn-phylip | Every poem of Bleddyn Fardd, Gruffudd ap Gwrgenau and Phylip Brydydd", "-> texts.html#poems-bleddyn-phylip | Holl gerddi Bleddyn Fardd, Gruffudd ap Gwrgenau a Phylip Brydydd"),
    ("## The Poet of the Fall of the Princes", "## Bardd Cwymp y Tywysogion"),
    ("Bleddyn Fardd sang at the court of Gwynedd in its last years of power, from the death of Goronwy ab Ednyfed in 1268 to the death of Dafydd in 1283. He mourned his fellow poet Dafydd Benfras, praised the eagle of Carmarthen, and then lost three princes in little more than a year. His line ‘Gwr a las drosom’, a man who was killed for us, gave Wales its lasting words for Llywelyn, and his elegy for the three sons of Gruffudd closes the age of the princes.[[cite:d15a-bled,gg-myv]]",
     "Canai Bleddyn Fardd yn llys Gwynedd yn ei blynyddoedd olaf o rym, o farw Goronwy ab Ednyfed yn 1268 hyd farw Dafydd yn 1283. Galarodd am ei gyd-fardd Dafydd Benfras, molodd eryr Caerfyrddin, ac yna collodd dri thywysog mewn ychydig dros flwyddyn. Rhoddodd ei linell ‘Gwr a las drosom’ i Gymru ei geiriau parhaol am Lywelyn, ac mae ei farwnad i dri mab Gruffudd yn cau oes y tywysogion.[[cite:d15a-bled,gg-myv]]"),
]

LONG["bleddyn-fardd"] = dict(
    refs=[DWB, LLOYD, GUIDE, NLW],
    en=[a for a, b in _BLE], cy=[b for a, b in _BLE],
)


# ---------------------------------------------------------------- Anian, bishop of Bangor
_ANI = [
    ("Anian was bishop of Bangor from 1267, in the years of Llywelyn ap Gruffudd, Prince of Wales, and after him. He was the prince’s confessor and counsellor, and his name lives on in the Bangor Pontifical, the service book that is still a treasure of his cathedral. He is last heard of in May 1305.[[cite:d15a-anian]]",
     "Roedd Anian yn esgob Bangor o 1267, ym mlynyddoedd Llywelyn ap Gruffudd, Tywysog Cymru, ac ar ei ôl. Ef oedd cyffeswr a chynghorwr y tywysog, ac mae ei enw’n fyw yn Pontifical Bangor, y llyfr gwasanaethau sy’n dal yn drysor yn ei eglwys gadeiriol. Ni chlywir sôn amdano wedi mis Mai 1305.[[cite:d15a-anian]]"),
    ("|| Name | Anian, Master Anian[[cite:d15a-anian]]", "|| Enw | Anian, Meistr Anian[[cite:d15a-anian]]"),
    ("|| Before | Archdeacon of Anglesey[[cite:d15a-anian]]", "|| Cyn hynny | Archddiacon Môn[[cite:d15a-anian]]"),
    ("|| Bishop of Bangor | Chosen in 1267, consecrated at Canterbury that year[[cite:d15a-anian]]", "|| Esgob Bangor | Fe’i dewiswyd yn 1267 a’i gysegru yng Nghaergaint y flwyddyn honno[[cite:d15a-anian]]"),
    ("|| Prince | Llywelyn ap Gruffudd, whose confessor he was[[cite:d15a-anian]]", "|| Tywysog | Llywelyn ap Gruffudd, yr oedd yn gyffeswr iddo[[cite:d15a-anian]]"),
    ("|| His book | The Pontifical of Anian, drawn up about 1291[[cite:d15a-anian,f27c-lewis-bangor]]", "|| Ei lyfr | Pontifical Anian, a luniwyd tua 1291[[cite:d15a-anian,f27c-lewis-bangor]]"),
    ("|| Last heard of | May 1305; his successor consecrated 26 March 1307[[cite:d15a-anian]]", "|| Y sôn olaf amdano | Mai 1305; cysegrwyd ei olynydd 26 Mawrth 1307[[cite:d15a-anian]]"),
    ("## Archdeacon of Anglesey", "## Archddiacon Môn"),
    ("Anian followed Bishop Richard, who died in 1267. The chapter of Bangor had leave to elect on 8 November 1267, and on 12 December the Crown assented to their choice of Master Anian, archdeacon of Anglesey. He was consecrated at Canterbury before the end of the year.[[cite:d15a-anian]]",
     "Dilynodd Anian yr Esgob Richard, a fu farw yn 1267. Cafodd cabidwl Bangor ganiatâd i ethol ar 8 Tachwedd 1267, ac ar 12 Rhagfyr cadarnhaodd y Goron eu dewis o Feistr Anian, archddiacon Môn. Fe’i cysegrwyd yng Nghaergaint cyn diwedd y flwyddyn.[[cite:d15a-anian]]"),
    ("Cadw calls Bangor the oldest cathedral foundation in Britain, founded about 525 on the site of a clas and dedicated to Deiniol about 546.[[cite:bgc-cadw-full]] Samuel Lewis records that Mordaf, bishop of Bangor in 940, went to Rome with Hywel Dda to seek the pope’s blessing on his laws. The cathedral lay in ruins until 1102, when a synod at Westminster gave large sums for its restoration.[[cite:f27c-lewis-bangor]]",
     "Mae Cadw yn galw Bangor yn sefydliad eglwys gadeiriol hynaf Prydain, a sefydlwyd tua 525 ar safle clas ac a gysegrwyd i Ddeiniol tua 546.[[cite:bgc-cadw-full]] Mae Samuel Lewis yn cofnodi i Fordaf, esgob Bangor yn 940, fynd i Rufain gyda Hywel Dda i geisio bendith y pab ar ei gyfreithiau. Bu’r eglwys gadeiriol yn adfail hyd 1102, pan roddodd synod yn San Steffan symiau mawr i’w hadfer.[[cite:f27c-lewis-bangor]]"),
    ("-> place-bangor.html | Bangor Cathedral", "-> place-bangor.html | Eglwys Gadeiriol Bangor"),
    ("-> person-deiniol.html | Deiniol, founder of Bangor", "-> person-deiniol.html | Deiniol, sylfaenydd Bangor"),
    ("## At the Prince’s Side", "## Wrth Ochr y Tywysog"),
    ("The Treaty of Montgomery in the autumn of 1267 left Llywelyn ap Gruffudd the leading figure in Welsh affairs, and for some years Anian worked in close accord with him.[[cite:d15a-anian]] By that treaty the crown acknowledged Llywelyn’s right to the title of Prince of Wales, with overlordship over the other Welsh princes.[[cite:mrg-lloyd-1267]]",
     "Gadawodd Cytundeb Trefaldwyn yn hydref 1267 Lywelyn ap Gruffudd yn ŵr pwysicaf materion Cymru, ac am rai blynyddoedd bu Anian mewn cytgord clos ag ef.[[cite:d15a-anian]] Trwy’r cytundeb hwnnw cydnabu’r goron hawl Llywelyn i’r teitl Tywysog Cymru, gydag arglwyddiaeth dros dywysogion eraill Cymru.[[cite:mrg-lloyd-1267]]"),
    ("Llywelyn had won that place by war and by law. Between 1256 and 1267 he reunited north Wales from the Dyfi to the Dee and won wide lands in the middle March, and the Dictionary of Welsh Biography calls the peace of Montgomery ‘the first experiment in Welsh statehood’.[[cite:g05-dwb-llew2]]",
     "Roedd Llywelyn wedi ennill y lle hwnnw drwy ryfel a thrwy gyfraith. Rhwng 1256 a 1267 ailunodd ogledd Cymru o Ddyfi hyd Ddyfrdwy ac enillodd diroedd eang yn y Mers canol, ac mae’r Bywgraffiadur yn galw cymod Trefaldwyn yn ‘arbrawf cyntaf gwladwriaeth Gymreig’.[[cite:g05-dwb-llew2]]"),
    ("On 27 September 1268, in Cantref Selyf in Brycheiniog, Llywelyn and Gilbert de Clare, earl of Gloucester, agreed to put their claims in Glamorgan to arbiters, and Anian was one of the prince’s arbiters.[[cite:d15a-anian,cp-lloyd-753]] Early in 1268 Gilbert had begun his great castle at Caerphilly, and at Gwenddwr in Cantref Selyf the two sides agreed to put their claims to four Welsh and four English arbiters, while Llywelyn kept Senghenydd north of the Caeach.[[cite:cp-lloyd-753]] In 1269 he joined the bishop of St Asaph in making a settlement at Berriew between Llywelyn and his brother Dafydd. He had a part in the agreement of April 1272 between the prince and his brother Rhodri, and in September 1273 he was with Llywelyn and of his counsel.[[cite:d15a-anian]]",
     "Ar 27 Medi 1268, yng Nghantref Selyf ym Mrycheiniog, cytunodd Llywelyn a Gilbert de Clare, iarll Gloucester, i roi eu hawliau ym Morgannwg gerbron cymrodeddwyr, ac roedd Anian yn un o gymrodeddwyr y tywysog.[[cite:d15a-anian,cp-lloyd-753]] Yn gynnar yn 1268 roedd Gilbert wedi dechrau ei gastell mawr yng Nghaerffili, ac yng Ngwenddwr yng Nghantref Selyf cytunodd y ddwy ochr i roi eu hawliau gerbron pedwar cymrodeddwr Cymreig a phedwar Seisnig, tra cadwodd Llywelyn Senghennydd i’r gogledd o Gaeach.[[cite:cp-lloyd-753]] Yn 1269 ymunodd ag esgob Llanelwy i drefnu cymod yn Aberriw rhwng Llywelyn a’i frawd Dafydd. Bu ganddo ran yng nghyfamod Ebrill 1272 rhwng y tywysog a’i frawd Rhodri, ac ym mis Medi 1273 roedd gyda Llywelyn ac yn ei gyngor.[[cite:d15a-anian]]"),
    ("The prince’s brothers had their own stories. Dafydd and the youngest, Rhodri, were handed to Henry III as hostages in 1241, and after 1267 Llywelyn gave Dafydd back a place of influence at his court.[[cite:g05-dwb-dafydd3]]",
     "Roedd gan frodyr y tywysog eu hanesion eu hunain. Rhoddwyd Dafydd a’r ieuengaf, Rhodri, yn wystlon i Harri III yn 1241, ac wedi 1267 rhoddodd Llywelyn le dylanwadol i Ddafydd yn ei lys unwaith eto.[[cite:g05-dwb-dafydd3]]"),
    ("Anian was a Welshman and Llywelyn’s confessor, the priest who heard the prince’s confession.[[cite:d15a-anian]]",
     "Roedd Anian yn Gymro ac yn gyffeswr Llywelyn, yr offeiriad a wrandawai ar gyffes y tywysog.[[cite:d15a-anian]]"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales", "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru"),
    ("-> event-treaty-of-montgomery.html | The Treaty of Montgomery, 1267", "-> event-treaty-of-montgomery.html | Cytundeb Trefaldwyn, 1267"),
    ("-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, the prince’s brother", "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, brawd y tywysog"),
    ("## The War of 1277", "## Rhyfel 1277"),
    ("As the war of 1277 drew near, a bishop of Bangor stood between the prince he served and the power of the English king. Anian was not prepared to defy the royal power, and soon after 21 March 1277 he went to England and found refuge in the abbey of St Albans. With the income of his see cut off, he was in hard straits.[[cite:d15a-anian]]",
     "Wrth i ryfel 1277 nesáu, safai esgob Bangor rhwng y tywysog a wasanaethai a gallu brenin Lloegr. Nid oedd Anian yn barod i herio gallu’r brenin, ac yn fuan wedi 21 Mawrth 1277 aeth i Loegr a chael noddfa yn abaty Sant Alban. Ag incwm ei esgobaeth wedi’i atal, bu mewn cyfyngder.[[cite:d15a-anian]]"),
    ("After the war the Treaty of Aberconwy left Llywelyn the title of Prince of Wales, but took from him much of the land and overlordship recognised at Montgomery.[[cite:lr-country-aberconwy]] Llywelyn agreed to its terms on 7 November 1277, and two of the Four Cantrefs, Rhufoniog and Dyffryn Clwyd, went to his brother Dafydd.[[cite:bk-llywelyn-conquest-lloyd1277]] Friendship between the prince and the bishop did not come back at once, but in July 1280 Archbishop Peckham wrote of his pleasure at the healing of old sores.[[cite:d15a-anian]] By then Llywelyn had married Eleanor de Montfort at Worcester, on 13 October 1278.[[cite:g05-dwb-llew2]]",
     "Wedi’r rhyfel gadawodd Cytundeb Aberconwy y teitl Tywysog Cymru i Lywelyn, ond cymerodd oddi arno lawer o’r tir a’r arglwyddiaeth a gydnabuwyd yn Nhrefaldwyn.[[cite:lr-country-aberconwy]] Cytunodd Llywelyn i’w delerau ar 7 Tachwedd 1277, ac aeth dau o’r Pedwar Cantref, Rhufoniog a Dyffryn Clwyd, i’w frawd Dafydd.[[cite:bk-llywelyn-conquest-lloyd1277]] Ni ddaeth y cyfeillgarwch rhwng y tywysog a’r esgob yn ôl ar unwaith, ond ym mis Gorffennaf 1280 ysgrifennodd yr Archesgob Peckham am ei lawenydd o weld gwella hen glwyf.[[cite:d15a-anian]] Erbyn hynny roedd Llywelyn wedi priodi Elinor de Montfort yng Nghaerwrangon, ar 13 Hydref 1278.[[cite:g05-dwb-llew2]]"),
    ("## Bangor House", "## Bangor House"),
    ("In that same month, July 1280, the see of Bangor acquired land in Shoe Lane in the City of London. On it was built Bangor House, the London home of the bishops of Bangor until the early seventeenth century.[[cite:d15a-anian]]",
     "Yn yr un mis, Gorffennaf 1280, prynwyd i esgobaeth Bangor dir yn Shoe Lane yn ninas Llundain. Arno y codwyd Bangor House, cartref esgobion Bangor yn Llundain hyd ddechrau’r ail ganrif ar bymtheg.[[cite:d15a-anian]]"),
    ("## The Last War", "## Y Rhyfel Olaf"),
    ("The last war began with Dafydd’s attack on Hawarden on Palm Sunday 1282.[[cite:g05-dwb-llew2]] In November that year Archbishop Peckham came with terms of peace, and his own letter book keeps the answers of Llywelyn, his council and the men of Eryri.[[cite:ct-peckham]] He offered Llywelyn an estate in England if he would give up Wales, and Llywelyn refused to abandon the people his forefathers had protected since ‘the days of Kamber son of Brutus’.[[cite:ct-hurlock]] The men of Eryri answered that even if the prince wished to hand them to the king, they themselves would do homage to no stranger, ‘of whose language, customs and laws they are utterly ignorant’.[[cite:senedd-peckham-1282]]",
     "Dechreuodd y rhyfel olaf ag ymosodiad Dafydd ar Benarlâg ar Sul y Blodau 1282.[[cite:g05-dwb-llew2]] Ym mis Tachwedd y flwyddyn honno daeth yr Archesgob Peckham â thelerau heddwch, ac mae ei lyfr llythyrau ei hun yn cadw atebion Llywelyn, ei gyngor a gwŷr Eryri.[[cite:ct-peckham]] Cynigiodd ystad yn Lloegr i Lywelyn pe rhoddai Gymru i fyny, a gwrthododd Llywelyn gefnu ar y bobl a amddiffynasai ei hynafiaid ‘er dyddiau Camber fab Brutus’.[[cite:ct-hurlock]] Atebodd gwŷr Eryri na wnaent hwy wrogaeth i unrhyw estron, hyd yn oed pe dymunai’r tywysog eu rhoi i’r brenin, estron nad oeddent yn gwybod dim am ei iaith, ei arferion na’i gyfreithiau.[[cite:senedd-peckham-1282]]"),
    ("When the Welsh rose in 1282, Anian went once more to the king’s side, and he is found at Rhuddlan on 28 July that year.[[cite:d15a-anian]] Llywelyn was betrayed near Builth and killed by the Irfon on 11 December 1282.[[cite:g05-dwb-llew2,cbb-tjones-builth]] After the prince’s death Anian came back to his diocese in the company of the king, and was active in the settlement of north Wales.[[cite:d15a-anian]]",
     "Pan gododd y Cymry yn 1282, aeth Anian unwaith eto at y brenin, ac fe’i ceir yn Rhuddlan ar 28 Gorffennaf y flwyddyn honno.[[cite:d15a-anian]] Bradychwyd Llywelyn ger Buallt a’i ladd wrth Irfon ar 11 Rhagfyr 1282.[[cite:g05-dwb-llew2,cbb-tjones-builth]] Wedi marw’r tywysog daeth Anian yn ôl i’w esgobaeth yng nghwmni’r brenin, a bu’n ddygn yn y gwaith o ailsefydlu’r gogledd.[[cite:d15a-anian]]"),
    ("For his help he was given rights for the church of Bangor: the return of writs and other legal rights in the lands of the bishopric, leave to make a will, and a share of the tithes of the royal dues in Englefield, the old Tegeingl. A later story said that he was given manors for baptising the infant Edward at Caernarfon, but no record bears it out.[[cite:d15a-anian]]",
     "Am ei gymorth cafodd hawliau i eglwys Bangor: dychwelyd gwritiau a hawliau cyfreithiol eraill yn nhiroedd yr esgobaeth, caniatâd i wneud ei ewyllys, a chyfran o ddegwm taliadau’r brenin yn Nhegeingl. Dywedodd stori ddiweddarach iddo gael maenorau am fedyddio’r Edward bach yng Nghaernarfon, ond nid oes cofnod sy’n tystio i hynny.[[cite:d15a-anian]]"),
    ("-> event-death-at-cilmeri.html | Death at Cilmeri, 1282", "-> event-death-at-cilmeri.html | Marw yng Nghilmeri, 1282"),
    ("-> place-rhuddlan.html | Rhuddlan", "-> place-rhuddlan.html | Rhuddlan"),
    ("## The Synod and the Pontifical", "## Y Synod a’r Pontifical"),
    ("In July 1291 Anian held a synod of the clergy of his diocese in the church of Llanfair Garthbrannan, Old St Mary’s, a little to the north of the cathedral. The fact is written on a blank leaf of his Pontifical, the service book that is a treasured possession of the see.[[cite:d15a-anian]]",
     "Ym mis Gorffennaf 1291 cynhaliodd Anian synod o glerigwyr ei esgobaeth yn eglwys Llanfair Garthbrannan, hen eglwys y Santes Fair, ychydig i’r gogledd o’r eglwys gadeiriol. Mae’r ffaith wedi’i hysgrifennu ar ddalen wag yn ei Pontifical, y llyfr gwasanaethau sy’n drysor yr esgobaeth.[[cite:d15a-anian]]"),
    ("Samuel Lewis describes the book as the Liber Pontificalis of Bishop Anian, drawn up about 1291: a missal with thirty-two offices and many anthems set to music for the use of Bangor and other churches. It was lost in the troubles of the early fifteenth century and restored by Bishop Ednam in 1485, carried away again in the Civil War, and recovered by Bishop Humphreys.[[cite:f27c-lewis-bangor]]",
     "Mae Samuel Lewis yn disgrifio’r llyfr fel Liber Pontificalis yr Esgob Anian, a luniwyd tua 1291: llyfr offeren â deuddeg gwasanaeth ar hugain a llawer o anthemau ar gerddoriaeth at ddefnydd Bangor ac eglwysi eraill. Fe’i collwyd yn helyntion dechrau’r bymthegfed ganrif a’i adfer gan yr Esgob Ednam yn 1485, ei gludo ymaith eto yn y Rhyfel Cartref, a’i adfer gan yr Esgob Humphreys.[[cite:f27c-lewis-bangor]]"),
    ("## A Builder at Bangor", "## Adeiladydd ym Mangor"),
    ("Anian built as well. Cadw records that Bishop Anian began rebuilding the crossing, the central tower and the Lady Chapel of the cathedral, though the tower was burnt down in 1309.[[cite:bgc-cadw-full]] The church he rebuilt was the church of the kings of Gwynedd: a tomb recess in its south transept is said by tradition to hold the body of Owain Gwynedd.[[cite:bgc-cadw-full]]",
     "Adeiladodd Anian hefyd. Mae Cadw yn cofnodi i’r Esgob Anian ddechrau ailgodi croesfa, tŵr canol a Chapel Mair yr eglwys gadeiriol, er i’r tŵr gael ei losgi yn 1309.[[cite:bgc-cadw-full]] Eglwys brenhinoedd Gwynedd oedd yr eglwys a ailgododd: yn ôl traddodiad mae cilfach bedd yn ei thransept deheuol yn dal corff Owain Gwynedd.[[cite:bgc-cadw-full]]"),
    ("-> place-bangor.html | Bangor Cathedral, where Anian built", "-> place-bangor.html | Eglwys Gadeiriol Bangor, lle bu Anian yn adeiladu"),
    ("## His Last Years", "## Ei Flynyddoedd Olaf"),
    ("In 1298, by then an old man and far from strong, Anian complained that royal officials were encroaching on his rights as bishop.[[cite:d15a-anian]] On 28 April 1301 he swore fealty at Conwy to the new Prince of Wales, Edward of Caernarfon.[[cite:d15a-anian,e2-dwb-gllwyd]] That year Welsh lords did homage to the new prince too, among them Sir Gruffudd Llwyd, a great-grandson of Ednyfed Fychan, who became one of the prince’s household.[[cite:e2-dwb-gllwyd]] He is last heard of in May 1305, and his successor was consecrated on 26 March 1307.[[cite:d15a-anian]]",
     "Yn 1298, yn hen erbyn hynny a heb fod yn gryf, achwynodd Anian fod swyddogion y brenin yn ymyrryd â’i hawliau fel esgob.[[cite:d15a-anian]] Ar 28 Ebrill 1301 talodd wrogaeth yng Nghonwy i Dywysog Cymru newydd, Edward o Gaernarfon.[[cite:d15a-anian,e2-dwb-gllwyd]] Y flwyddyn honno talodd arglwyddi Cymreig wrogaeth i’r tywysog newydd hefyd, yn eu plith Syr Gruffudd Llwyd, gorŵyr Ednyfed Fychan, a ddaeth yn un o deulu’r tywysog.[[cite:e2-dwb-gllwyd]] Ni chlywir sôn amdano wedi mis Mai 1305, a chysegrwyd ei olynydd ar 26 Mawrth 1307.[[cite:d15a-anian]]"),
    ("-> place-conwy.html | Conwy", "-> place-conwy.html | Conwy"),
    ("## A Bishop Between Two Worlds", "## Esgob Rhwng Dau Fyd"),
    ("Anian held the see of Deiniol for close on forty years, through the height of Llywelyn’s power, the wars of 1277 and 1282, and the new order that followed. He was the prince’s confessor and arbiter, the bishop who brought his church through the fall of Gwynedd, held its synod, began to rebuild its cathedral and in whose time it gained a London home. His Pontifical, with the note of his synod of 1291, is still kept at Bangor.[[cite:d15a-anian,bgc-cadw-full,f27c-lewis-bangor]]",
     "Daliodd Anian esgobaeth Deiniol am bron i ddeugain mlynedd, drwy anterth grym Llywelyn, rhyfeloedd 1277 a 1282, a’r drefn newydd a ddilynodd. Ef oedd cyffeswr a chymrodeddwr y tywysog, yr esgob a ddygodd ei eglwys drwy gwymp Gwynedd, a gynhaliodd ei synod, a ddechreuodd ailgodi ei heglwys gadeiriol ac yn ei amser ef y cafodd gartref yn Llundain. Cedwir ei Pontifical, gyda nodyn ei synod yn 1291, ym Mangor o hyd.[[cite:d15a-anian,bgc-cadw-full,f27c-lewis-bangor]]"),
]

LONG["anian-bishop-of-bangor"] = dict(
    refs=[DWB, LLOYD, GUIDE, NLW],
    en=[a for a, b in _ANI], cy=[b for a, b in _ANI],
)
